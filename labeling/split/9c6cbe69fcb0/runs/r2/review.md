# Split extraction, a trial — Ambient AI Scribes in Clinical Practice: A Randomized Trial (9c6cbe69fcb0)

Four passes run 2026-11-04 01:09 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 36,360 input and 6,268 output tokens, about $0.15. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Clinical documentation in EHR | Physicians wrote clinical notes for patient visits in the electronic health record. | Enrolled physicians | p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups... or to a contemporaneous control group (N=80).” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | Contemporaneous control group | Enrolled physicians | 80 | p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups... or to a contemporaneous control group (N=80).” | p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups... or to a contemporaneous control group (N=80).” |
| T1 | T1 |  |  | DAX Copilot | Microsoft DAX Copilot version 2.0 | Enrolled physicians | 79 | p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups, one provisioned with Microsoft DAX Copilot (N=79)...” | p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups, one provisioned with Microsoft DAX Copilot (N=79)...” |
| T2 | T1 |  |  | Nabla | Nabla version 1.5 | Enrolled physicians | 79 | p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups... and one provisioned with Nabla (N=79)...” | p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups... and one provisioned with Nabla (N=79)...” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_time_in_note | Time in notes per note | % | down | performance | duration | productivity_time | worker | Epic Signal EHR utilization metric | p. 3 ✓ “The prespecified primary outcome was documentation time, specifically the amount of time spent writing each note, routinely measured by an Epic Signal EHR utilization metric (time-in-note).” |
| out_time_unscheduled | Time on unscheduled days | % | down | performance | duration | productivity_time | worker | Epic Signal EHR metric | p. 4 ✓ “Two additional Epic Signal metrics — time in the EHR on unscheduled days, which reflects the average number of minutes a physician spends in the EHR on days with no scheduled patients...” |
| out_time_outside | Time outside scheduled hours | % | down | performance | duration | productivity_time | worker | Epic Signal EHR metric | p. 4 ✓ “...and time in EHR outside scheduled hours — were collected; baseline comparisons were conducted as with time-in-note.” |
| out_miniz_supportive | Mini-Z 2.0 - Supportive work environment | points | up | subjective |  | secondary_outcome | worker | Validated survey instrument (Mini-Z 2.0 subscale) | p. 4 ✓ “Mini-Z 2.0 is often reported as a single-item burnout measure along with the totals of its two five-question subscales — Supportive Work Environment and Work Pace and EMR Stress.” |
| out_miniz_work_pace | Mini-Z 2.0 - Work pace and EMR stress | points | up | subjective |  | secondary_outcome | worker | Validated survey instrument (Mini-Z 2.0 subscale) | p. 4 ✓ “Mini-Z 2.0 is often reported as a single-item burnout measure along with the totals of its two five-question subscales — Supportive Work Environment and Work Pace and EMR Stress.” |
| out_miniz_composite | Mini-Z 2.0 - Composite | points | up | subjective |  | secondary_outcome | worker | Validated survey instrument (Mini-Z 2.0 composite score) | p. 4 ✓ “However, the unidimensional composite score can be used to “portray an overall ‘joy score’,” 44 representative of the single-item burnout question and the two subscales” |
| out_pfi_we | PFI-WE | points | down | subjective |  | secondary_outcome | worker | Validated survey instrument | p. 4 ✓ “Professional Fulfillment Index — Work Exhaustion (PFI-WE; 0–4 scale, where lower scores=less exhaustion).” |
| out_ptl | PTL | points | down | subjective |  | secondary_outcome | worker | Four-item validated survey instrument | p. 4 ✓ “Four-item PTL to assess cognitive load related to stress from EHR documentation (0–400 scale, where lower scores=less cognitive load).” |
| out_miniz_burnout_bin | Binary Mini-Z 2.0 - Single-item burnout | odds ratio | up | subjective |  | secondary_outcome | worker | Mini-Z 2.0 survey, dichotomized | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| out_miniz_supportive_bin | Binary Mini-Z 2.0 - Supportive work environment | odds ratio | up | subjective |  | secondary_outcome | worker | Mini-Z 2.0 survey, dichotomized | p. 6 ✓ “Each of the listed elements of the Mini-Z 2.0 includes a threshold value that defines a dichotomous outcome, for example, responses above 3 to the single-item burnout question are interpreted as “not burnt out,” whereas responses 1, 2, and 3 are interpreted as “burnt out.”” |
| out_miniz_work_pace_bin | Binary Mini-Z 2.0 - Work pace and EMR stress | odds ratio | up | subjective |  | secondary_outcome | worker | Mini-Z 2.0 survey, dichotomized | p. 6 ✓ “Each of the listed elements of the Mini-Z 2.0 includes a threshold value that defines a dichotomous outcome, for example, responses above 3 to the single-item burnout question are interpreted as “not burnt out,” whereas responses 1, 2, and 3 are interpreted as “burnt out.”” |
| out_miniz_composite_bin | Binary Mini-Z 2.0 - Composite — joyful Workplace | odds ratio | up | subjective |  | secondary_outcome | worker | Mini-Z 2.0 survey, dichotomized | p. 6 ✓ “Each of the listed elements of the Mini-Z 2.0 includes a threshold value that defines a dichotomous outcome, for example, responses above 3 to the single-item burnout question are interpreted as “not burnt out,” whereas responses 1, 2, and 3 are interpreted as “burnt out.”” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_dax_time_in_note | T1 | T1 vs C | out_time_in_note | full sample | second month | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, DAX Copilot versus Control group on Time in notes per note, for full sample, at second month | p. 4 ✓ “Linear contrasts were used to evaluate the effect of each tool versus the control in the second month (primary hypothesis).” |
| est_dax_time_unscheduled | T1 | T1 vs C | out_time_unscheduled | full sample | second month | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, DAX Copilot versus Control group on Time on unscheduled days, for full sample, at second month | p. 4 ✓ “Linear contrasts were used to evaluate the effect of each tool versus the control in the second month (primary hypothesis).” |
| est_dax_time_outside | T1 | T1 vs C | out_time_outside | full sample | second month | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, DAX Copilot versus Control group on Time outside scheduled hours, for full sample, at second month | p. 4 ✓ “Linear contrasts were used to evaluate the effect of each tool versus the control in the second month (primary hypothesis).” |
| est_dax_miniz_supportive | T1 | T1 vs C | out_miniz_supportive | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, DAX Copilot versus Control group on Mini-Z 2.0 - Supportive work environment, for full sample, at postintervention | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| est_dax_miniz_work_pace | T1 | T1 vs C | out_miniz_work_pace | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, DAX Copilot versus Control group on Mini-Z 2.0 - Work pace and EMR stress, for full sample, at postintervention | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| est_dax_miniz_composite | T1 | T1 vs C | out_miniz_composite | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, DAX Copilot versus Control group on Mini-Z 2.0 - Composite, for full sample, at postintervention | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| est_dax_pfi_we | T1 | T1 vs C | out_pfi_we | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, DAX Copilot versus Control group on PFI-WE, for full sample, at postintervention | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| est_dax_ptl | T1 | T1 vs C | out_ptl | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, DAX Copilot versus Control group on PTL, for full sample, at postintervention | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| est_dax_miniz_burnout_bin | T1 | T1 vs C | out_miniz_burnout_bin | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, DAX Copilot versus Control group on Binary Mini-Z 2.0 - Single-item burnout, for full sample, at postintervention | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| est_dax_miniz_supportive_bin | T1 | T1 vs C | out_miniz_supportive_bin | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, DAX Copilot versus Control group on Binary Mini-Z 2.0 - Supportive work environment, for full sample, at postintervention | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| est_dax_miniz_work_pace_bin | T1 | T1 vs C | out_miniz_work_pace_bin | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, DAX Copilot versus Control group on Binary Mini-Z 2.0 - Work pace and EMR stress, for full sample, at postintervention | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| est_dax_miniz_composite_bin | T1 | T1 vs C | out_miniz_composite_bin | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, DAX Copilot versus Control group on Binary Mini-Z 2.0 - Composite — joyful Workplace, for full sample, at postintervention | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| est_nabla_time_in_note | T1 | T2 vs C | out_time_in_note | full sample | second month | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, Nabla versus Control group on Time in notes per note, for full sample, at second month | p. 4 ✓ “Linear contrasts were used to evaluate the effect of each tool versus the control in the second month (primary hypothesis).” |
| est_nabla_time_unscheduled | T1 | T2 vs C | out_time_unscheduled | full sample | second month | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, Nabla versus Control group on Time on unscheduled days, for full sample, at second month | p. 4 ✓ “Linear contrasts were used to evaluate the effect of each tool versus the control in the second month (primary hypothesis).” |
| est_nabla_time_outside | T1 | T2 vs C | out_time_outside | full sample | second month | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, Nabla versus Control group on Time outside scheduled hours, for full sample, at second month | p. 4 ✓ “Linear contrasts were used to evaluate the effect of each tool versus the control in the second month (primary hypothesis).” |
| est_nabla_miniz_supportive | T1 | T2 vs C | out_miniz_supportive | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, Nabla versus Control group on Mini-Z 2.0 - Supportive work environment, for full sample, at postintervention | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| est_nabla_miniz_work_pace | T1 | T2 vs C | out_miniz_work_pace | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, Nabla versus Control group on Mini-Z 2.0 - Work pace and EMR stress, for full sample, at postintervention | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| est_nabla_miniz_composite | T1 | T2 vs C | out_miniz_composite | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, Nabla versus Control group on Mini-Z 2.0 - Composite, for full sample, at postintervention | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| est_nabla_pfi_we | T1 | T2 vs C | out_pfi_we | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, Nabla versus Control group on PFI-WE, for full sample, at postintervention | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| est_nabla_ptl | T1 | T2 vs C | out_ptl | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, Nabla versus Control group on PTL, for full sample, at postintervention | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| est_nabla_miniz_burnout_bin | T1 | T2 vs C | out_miniz_burnout_bin | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, Nabla versus Control group on Binary Mini-Z 2.0 - Single-item burnout, for full sample, at postintervention | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| est_nabla_miniz_supportive_bin | T1 | T2 vs C | out_miniz_supportive_bin | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, Nabla versus Control group on Binary Mini-Z 2.0 - Supportive work environment, for full sample, at postintervention | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| est_nabla_miniz_work_pace_bin | T1 | T2 vs C | out_miniz_work_pace_bin | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, Nabla versus Control group on Binary Mini-Z 2.0 - Work pace and EMR stress, for full sample, at postintervention | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| est_nabla_miniz_composite_bin | T1 | T2 vs C | out_miniz_composite_bin | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation in EHR, Nabla versus Control group on Binary Mini-Z 2.0 - Composite — joyful Workplace, for full sample, at postintervention | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| est_dax_time_in_note_first_month | T1 | T1 vs C | out_time_in_note | full sample | first month | ai_vs_no_ai | itt |  | In Clinical documentation in EHR, DAX Copilot versus Control group on Time in notes per note, for full sample, at first month | p. 6 ✓ “Although not statistically significant in a month-to-month comparison, reductions in November (Nabla=−5.0% [95% CI, −12.7% to +2.7%]; DAX=−0.0% [95% CI, −7.6% to +7.7%]) were smaller than in December.” |
| est_nabla_time_in_note_first_month | T1 | T2 vs C | out_time_in_note | full sample | first month | ai_vs_no_ai | itt |  | In Clinical documentation in EHR, Nabla versus Control group on Time in notes per note, for full sample, at first month | p. 6 ✓ “Although not statistically significant in a month-to-month comparison, reductions in November (Nabla=−5.0% [95% CI, −12.7% to +2.7%]; DAX=−0.0% [95% CI, −7.6% to +7.7%]) were smaller than in December.” |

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

Cells found on the page: 49/49 (table_cells).

**Panel Efficiency Metrics (%)**

**Efficiency Metrics (%)**
| Efficiency Metrics (%) | Difference | 95% CI | Difference | 95% CI |
|---|---|---|---|---|
| Time in notes per note† | −0.02 | −0.09 to 0.06 | −0.10 | −0.17 to −0.02 |
| Time on unscheduled days | 0.14 | −0.05 to 0.33 | 0.06 | −0.13 to 0.26 |
| Time outside scheduled hours | 0.09 | −0.14 to 0.32 | 0.08 | −0.15 to 0.31 |
| Mini-Z 2.0 |  |  |  |  |
| Supportive work environment | 1.51 | 0.55 to 2.47 | 1.55 | 0.59 to 2.51 |
| Work pace and EMR stress | 1.41 | 0.38 to 2.43 | 1.20 | 0.18 to 2.23 |
| Composite | 2.83 | 1.28 to 4.37 | 2.69 | 1.14 to 4.23 |
| PFI-WE | −0.32 | −0.55 to −0.08 | −0.23 | −0.46 to 0.01 |
| PTL | −39.89 | −71.88 to −7.90 | −31.69 | −63.79 to 0.42 |

**Panel Binary Mini-Z 2.0**

**Binary Mini-Z 2.0**
| Binary Mini-Z 2.0 | Odds Ratio |  | Odds Ratio |  |
|---|---|---|---|---|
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

CONSORT-AI flow diagram showing participant recruitment, exclusion, and randomization across three arms.

| label | value |
|---|---|
| Providers expressing interest | N=313 |
| Random assignment | N=238 |
| Decision-makers | N=20 |
| Group A: DAX | N=79 |
| Group B: Nabla | N=79 |
| Group C: Control | N=80 |
| Did not complete survey | N=33 |
| Declined | N=17 |
| Ineligible | N=5 |
| Providers excluded from the study | N=75 |

Numbers found on the page: 10/10.

### Numbers stated in the text

- p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups, one provisioned with Microsoft DAX Copilot (N=79) and one provisioned with Nabla (N=79), or to a contemporaneous control group (N=80).” — Enrollment and random assignment of physicians into study groups.
- p. 4 ✓ “A sample size of at least 79 physicians per condition (the size of our smallest condition) provides 80% power to detect effect sizes as small as 0.50 standard deviations, assuming a two-sample t-test and a two-sided 0.025 significance level (twofold Bonferroni correction for the comparison of each tool with the control condition) for the primary outcome.” — Sample size justification and statistical power.
- p. 4 ✓ “Using prestudy data from a comparable time frame, the estimated log-scale standard deviation of change for the time-in-note metric was approximately 0.31.” — Estimated baseline standard deviation for the time-in-note metric.
- p. 4 ✓ “This design provided sufficient power to detect a 15.5% relative improvement in the primary outcome.” — Detectable relative improvement for the primary outcome.
- p. 4 ✓ “Given a baseline-year geometric mean time-in-note of approximately 4 minutes 43 seconds (s), this corresponds to an absolute difference of roughly 44 seconds.” — Baseline geometric mean time-in-note and corresponding absolute effect size.
- p. 5 ✓ “In total, 238 physicians representing 14 specialties were enrolled (Table 1).” — Total enrolled physicians and represented specialties.
- p. 5 ✓ “Females were overrepresented (60.5%), and nearly half of the providers (46.6%) reported being 35–44 years old.” — Demographic distribution of age and sex among study participants.
- p. 5 ✓ “At baseline, median time-in-note was 4 minutes 23 seconds for the DAX group, 4 minutes 47 seconds for the Nabla group, and 5 minutes 22 seconds for the control group.” — Baseline median time-in-note for the DAX, Nabla, and control groups.
- p. 6 ✓ “DAX was used at 8271 of 24,696 (33.5%) of patient visits, whereas Nabla was used at 6981 of 23,653 (29.5%) visits.” — Frequency of scribe utilization across patient visits.
- p. 6 ✓ “Control group encounters totaled 24,020.” — Total patient encounters for the control group.
- p. 6 ✓ “Approximately 15% of treatment-group physicians never used their assigned scribe.” — Proportion of intervention physicians who did not use their assigned AI scribe.
- p. 6 ✓ “In our mixed model analysis comparing baseline log time with December data, time-in-note declined by an estimated 18 seconds (from 4 minutes 22 seconds to 4 minutes 4 seconds) in the control group, 23 seconds (from 4 minutes 29 seconds to 4 minutes 6 seconds) in the DAX group, and 41 seconds (from 4 minutes 30 seconds to 3 minutes 49 seconds) in the Nabla group.” — Modeled absolute reductions in time-in-note from baseline to December.
- p. 6 ✓ “The reduction in the Nabla group was significantly larger than in the control group (−9.5% [95% confidence interval (CI), −17.2% to −1.8%; P=0.02), while the reduction in the DAX group did not significantly differ from the control group (−1.7%; 95% CI, −9.4% to +5.9%; P=0.66) (Table 2).” — Relative reductions in time-in-note for Nabla and DAX versus control.
- p. 6 ✓ “Although not statistically significant in a month-to-month comparison, reductions in November (Nabla=−5.0% [95% CI, −12.7% to +2.7%]; DAX=−0.0% [95% CI, −7.6% to +7.7%]) were smaller than in December.” — Time-in-note reductions for November for both scribe tools.
- p. 6 ✓ “The poststudy survey was completed by 61 of 80 (76%) control-group physicians and 65 of 79 (82%) physicians in each intervention group.” — Response rates for the poststudy survey across study groups.
- p. 6 ✓ “Inaccuracies were noted “occasionally” (DAX=2.7 [95% CI, 2.4 to 3.0]; Nabla=2.8 [95% CI, 2.6 to 3.0]) and bias “rarely” (DAX=1.6 [95% CI, 1.4 to 1.8]; Nabla=1.7 [95% CI, 1.5 to 1.9]) (Table 3).” — Surveyed frequency of inaccuracies and bias in scribe notes.
- p. 6 ✓ “Respondents who noted “inaccuracies” and “bias” most frequently described omissions (N=12); structural concerns (e.g., undesired formatting, oversimplified language, or too much detail) (N=11); and pronoun resolution errors (N=8) (Table 4).” — Types and frequencies of reported inaccuracies and bias.
- p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral” (DAX=3.4 [95% CI, 3.1 to 3.7]; Nabla=2.9 [95% CI, 2.6 to 3.2]).” — Usability ratings for the quality of generated notes compared to physicians' own.
- p. 8 ✓ “Users rated both scribes highly on improving physicians’ ability to engage with patients (DAX=4.2 [95% CI, 4.0 to 4.4]; Nabla=3.8 [95% CI, 3.5 to 4.1]) and patients’ receptiveness to their use (each scribe=4.4 [95% CI, 4.2–4.6]) (Table 3).” — Usability ratings regarding patient engagement and patient receptiveness.
- p. 9 ✓ “Second, our participants were mostly female, which could reduce generalizability given that females represent 38.1% of all physicians nationally.” — Proportion of female physicians nationally compared to the study.

## c. The estimates mapped to the estimands

### est_dax_time_in_note — In Clinical documentation in EHR, DAX Copilot versus Control group on Time in notes per note, for full sample, at second month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_dax_time_in_note_main | main | Table 2, panel Efficiency Metrics (%), col Difference, row Time in notes per note† | Linear mixed-effects model of change in log-time-in-note |  |  |  |  |  |  |  | −0.02 | -0.02 | percent_change | proportion |  | [-0.09, 0.06] | 0.66 |  |  |  | p. 6 ✓ “−0.02 \| −0.09 to 0.06” | p. 6 ✓ “while the reduction in the DAX group did not significantly differ from the control group (−1.7%; 95% CI, −9.4% to +5.9%; P=0.66) (Table 2).” |

*Why est_dax_time_in_note_main is the main estimate:* Primary outcome evaluated for this comparison in the main table.

### est_dax_time_unscheduled — In Clinical documentation in EHR, DAX Copilot versus Control group on Time on unscheduled days, for full sample, at second month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_dax_time_unscheduled_main | main | Table 2, panel Efficiency Metrics (%), col Difference, row Time on unscheduled days | Linear mixed-effects model of change in log-time |  |  |  |  |  |  |  | 0.14 | 0.14 | percent_change | proportion |  | [-0.05, 0.33] |  |  |  |  | p. 6 ✓ “0.14 \| −0.05 to 0.33” |  |

*Why est_dax_time_unscheduled_main is the main estimate:* Secondary outcome evaluated for this comparison in the main table.

### est_dax_time_outside — In Clinical documentation in EHR, DAX Copilot versus Control group on Time outside scheduled hours, for full sample, at second month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_dax_time_outside_main | main | Table 2, panel Efficiency Metrics (%), col Difference, row Time outside scheduled hours | Linear mixed-effects model of change in log-time |  |  |  |  |  |  |  | 0.09 | 0.09 | percent_change | proportion |  | [-0.14, 0.32] |  |  |  |  | p. 6 ✓ “0.09 \| −0.14 to 0.32” |  |

*Why est_dax_time_outside_main is the main estimate:* Secondary outcome evaluated for this comparison in the main table.

### est_dax_miniz_supportive — In Clinical documentation in EHR, DAX Copilot versus Control group on Mini-Z 2.0 - Supportive work environment, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_dax_miniz_supportive_main | main | Table 2, panel Mini-Z 2.0, col Difference, row Supportive work environment | Unadjusted linear regression models of the absolute change from baseline to postintervention |  |  |  |  |  |  |  | 1.51 | 1.51 | difference_in_differences | points |  | [0.55, 2.47] |  |  |  |  | p. 6 ✓ “1.51 \| 0.55 to 2.47” |  |

*Why est_dax_miniz_supportive_main is the main estimate:* Secondary psychometric outcome evaluated in the main table.

### est_dax_miniz_work_pace — In Clinical documentation in EHR, DAX Copilot versus Control group on Mini-Z 2.0 - Work pace and EMR stress, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_dax_miniz_work_pace_main | main | Table 2, panel Mini-Z 2.0, col Difference, row Work pace and EMR stress | Unadjusted linear regression models of the absolute change from baseline to postintervention |  |  |  |  |  |  |  | 1.41 | 1.41 | difference_in_differences | points |  | [0.38, 2.43] |  |  |  |  | p. 6 ✓ “1.41 \| 0.38 to 2.43” |  |

*Why est_dax_miniz_work_pace_main is the main estimate:* Secondary psychometric outcome evaluated in the main table.

### est_dax_miniz_composite — In Clinical documentation in EHR, DAX Copilot versus Control group on Mini-Z 2.0 - Composite, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_dax_miniz_composite_main | main | Table 2, panel Mini-Z 2.0, col Difference, row Composite | Unadjusted linear regression models of the absolute change from baseline to postintervention |  |  |  |  |  |  |  | 2.83 | 2.83 | difference_in_differences | points |  | [1.28, 4.37] |  |  |  |  | p. 6 ✓ “2.83 \| 1.28 to 4.37” |  |

*Why est_dax_miniz_composite_main is the main estimate:* Secondary psychometric outcome evaluated in the main table.

### est_dax_pfi_we — In Clinical documentation in EHR, DAX Copilot versus Control group on PFI-WE, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_dax_pfi_we_main | main | Table 2, col Difference, row PFI-WE | Unadjusted linear regression models of the absolute change from baseline to postintervention |  |  |  |  |  |  |  | −0.32 | -0.32 | difference_in_differences | points |  | [-0.55, -0.08] |  |  |  |  | p. 6 ✓ “−0.32 \| −0.55 to −0.08” |  |

*Why est_dax_pfi_we_main is the main estimate:* Secondary psychometric outcome evaluated in the main table.

### est_dax_ptl — In Clinical documentation in EHR, DAX Copilot versus Control group on PTL, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_dax_ptl_main | main | Table 2, col Difference, row PTL | Unadjusted linear regression models of the absolute change from baseline to postintervention |  |  |  |  |  |  |  | −39.89 | -39.89 | difference_in_differences | points |  | [-71.88, -7.9] |  |  |  |  | p. 6 ✓ “−39.89 \| −71.88 to −7.90” |  |

*Why est_dax_ptl_main is the main estimate:* Secondary psychometric outcome evaluated in the main table.

### est_dax_miniz_burnout_bin — In Clinical documentation in EHR, DAX Copilot versus Control group on Binary Mini-Z 2.0 - Single-item burnout, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_dax_miniz_burnout_bin_main | main | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Single-item burnout | Logistic regression models of postintervention responses, adjusting for baseline response |  |  |  |  |  |  |  | 0.78 | 0.78 | ratio | odds ratio |  | [0.4, 1.54] |  |  |  |  | p. 6 ✓ “0.78 \| 0.40 to 1.54” |  |

*Why est_dax_miniz_burnout_bin_main is the main estimate:* Secondary psychometric outcome evaluated in the main table.

### est_dax_miniz_supportive_bin — In Clinical documentation in EHR, DAX Copilot versus Control group on Binary Mini-Z 2.0 - Supportive work environment, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_dax_miniz_supportive_bin_main | main | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Supportive work environment | Logistic regression models of postintervention responses, adjusting for baseline response |  |  |  |  |  |  |  | 1.87 | 1.87 | ratio | odds ratio |  | [0.83, 4.23] |  |  |  |  | p. 6 ✓ “1.87 \| 0.83 to 4.23” |  |

*Why est_dax_miniz_supportive_bin_main is the main estimate:* Secondary psychometric outcome evaluated in the main table.

### est_dax_miniz_work_pace_bin — In Clinical documentation in EHR, DAX Copilot versus Control group on Binary Mini-Z 2.0 - Work pace and EMR stress, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_dax_miniz_work_pace_bin_main | main | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Work pace and EMR stress | Logistic regression models of postintervention responses, adjusting for baseline response |  |  |  |  |  |  |  | 1.90 | 1.9 | ratio | odds ratio |  | [0.17, 21.54] |  |  |  |  | p. 6 ✓ “1.90 \| 0.17 to 21.54” |  |

*Why est_dax_miniz_work_pace_bin_main is the main estimate:* Secondary psychometric outcome evaluated in the main table.

### est_dax_miniz_composite_bin — In Clinical documentation in EHR, DAX Copilot versus Control group on Binary Mini-Z 2.0 - Composite — joyful Workplace, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_dax_miniz_composite_bin_main | main | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Composite — joyful Workplace | Logistic regression models of postintervention responses, adjusting for baseline response |  |  |  |  |  |  |  | 1.64 | 1.64 | ratio | odds ratio |  | [0.38, 7.14] |  |  |  |  | p. 6 ✓ “1.64 \| 0.38 to 7.14” |  |

*Why est_dax_miniz_composite_bin_main is the main estimate:* Secondary psychometric outcome evaluated in the main table.

### est_nabla_time_in_note — In Clinical documentation in EHR, Nabla versus Control group on Time in notes per note, for full sample, at second month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nabla_time_in_note_main | main | Table 2, panel Efficiency Metrics (%), col Difference, row Time in notes per note† | Linear mixed-effects model of change in log-time-in-note |  |  |  |  |  |  |  | −0.10 | -0.1 | percent_change | proportion |  | [-0.17, -0.02] | 0.02 |  |  |  | p. 6 ✓ “−0.10 \| −0.17 to −0.02” | p. 6 ✓ “The reduction in the Nabla group was significantly larger than in the control group (−9.5% [95% confidence interval (CI), −17.2% to −1.8%; P=0.02)” |

*Why est_nabla_time_in_note_main is the main estimate:* Primary outcome evaluated for this comparison in the main table.

### est_nabla_time_unscheduled — In Clinical documentation in EHR, Nabla versus Control group on Time on unscheduled days, for full sample, at second month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nabla_time_unscheduled_main | main | Table 2, panel Efficiency Metrics (%), col Difference, row Time on unscheduled days | Linear mixed-effects model of change in log-time |  |  |  |  |  |  |  | 0.06 | 0.06 | percent_change | proportion |  | [-0.13, 0.26] |  |  |  |  | p. 6 ✓ “0.06 \| −0.13 to 0.26” |  |

*Why est_nabla_time_unscheduled_main is the main estimate:* Secondary outcome evaluated for this comparison in the main table.

### est_nabla_time_outside — In Clinical documentation in EHR, Nabla versus Control group on Time outside scheduled hours, for full sample, at second month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nabla_time_outside_main | main | Table 2, panel Efficiency Metrics (%), col Difference, row Time outside scheduled hours | Linear mixed-effects model of change in log-time |  |  |  |  |  |  |  | 0.08 | 0.08 | percent_change | proportion |  | [-0.15, 0.31] |  |  |  |  | p. 6 ✓ “0.08 \| −0.15 to 0.31” |  |

*Why est_nabla_time_outside_main is the main estimate:* Secondary outcome evaluated for this comparison in the main table.

### est_nabla_miniz_supportive — In Clinical documentation in EHR, Nabla versus Control group on Mini-Z 2.0 - Supportive work environment, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nabla_miniz_supportive_main | main | Table 2, panel Mini-Z 2.0, col Difference, row Supportive work environment | Unadjusted linear regression models of the absolute change from baseline to postintervention |  |  |  |  |  |  |  | 1.55 | 1.55 | difference_in_differences | points |  | [0.59, 2.51] |  |  |  |  | p. 6 ✓ “1.55 \| 0.59 to 2.51” |  |

*Why est_nabla_miniz_supportive_main is the main estimate:* Secondary psychometric outcome evaluated in the main table.

### est_nabla_miniz_work_pace — In Clinical documentation in EHR, Nabla versus Control group on Mini-Z 2.0 - Work pace and EMR stress, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nabla_miniz_work_pace_main | main | Table 2, panel Mini-Z 2.0, col Difference, row Work pace and EMR stress | Unadjusted linear regression models of the absolute change from baseline to postintervention |  |  |  |  |  |  |  | 1.20 | 1.2 | difference_in_differences | points |  | [0.18, 2.23] |  |  |  |  | p. 6 ✓ “1.20 \| 0.18 to 2.23” |  |

*Why est_nabla_miniz_work_pace_main is the main estimate:* Secondary psychometric outcome evaluated in the main table.

### est_nabla_miniz_composite — In Clinical documentation in EHR, Nabla versus Control group on Mini-Z 2.0 - Composite, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nabla_miniz_composite_main | main | Table 2, panel Mini-Z 2.0, col Difference, row Composite | Unadjusted linear regression models of the absolute change from baseline to postintervention |  |  |  |  |  |  |  | 2.69 | 2.69 | difference_in_differences | points |  | [1.14, 4.23] |  |  |  |  | p. 6 ✓ “2.69 \| 1.14 to 4.23” |  |

*Why est_nabla_miniz_composite_main is the main estimate:* Secondary psychometric outcome evaluated in the main table.

### est_nabla_pfi_we — In Clinical documentation in EHR, Nabla versus Control group on PFI-WE, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nabla_pfi_we_main | main | Table 2, col Difference, row PFI-WE | Unadjusted linear regression models of the absolute change from baseline to postintervention |  |  |  |  |  |  |  | −0.23 | -0.23 | difference_in_differences | points |  | [-0.46, 0.01] |  |  |  |  | p. 6 ✓ “−0.23 \| −0.46 to 0.01” |  |

*Why est_nabla_pfi_we_main is the main estimate:* Secondary psychometric outcome evaluated in the main table.

### est_nabla_ptl — In Clinical documentation in EHR, Nabla versus Control group on PTL, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nabla_ptl_main | main | Table 2, col Difference, row PTL | Unadjusted linear regression models of the absolute change from baseline to postintervention |  |  |  |  |  |  |  | −31.69 | -31.69 | difference_in_differences | points |  | [-63.79, 0.42] |  |  |  |  | p. 6 ✓ “−31.69 \| −63.79 to 0.42” |  |

*Why est_nabla_ptl_main is the main estimate:* Secondary psychometric outcome evaluated in the main table.

### est_nabla_miniz_burnout_bin — In Clinical documentation in EHR, Nabla versus Control group on Binary Mini-Z 2.0 - Single-item burnout, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nabla_miniz_burnout_bin_main | main | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Single-item burnout | Logistic regression models of postintervention responses, adjusting for baseline response |  |  |  |  |  |  |  | 0.67 | 0.67 | ratio | odds ratio |  | [0.34, 1.34] |  |  |  |  | p. 6 ✓ “0.67 \| 0.34 to 1.34” |  |

*Why est_nabla_miniz_burnout_bin_main is the main estimate:* Secondary psychometric outcome evaluated in the main table.

### est_nabla_miniz_supportive_bin — In Clinical documentation in EHR, Nabla versus Control group on Binary Mini-Z 2.0 - Supportive work environment, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nabla_miniz_supportive_bin_main | main | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Supportive work environment | Logistic regression models of postintervention responses, adjusting for baseline response |  |  |  |  |  |  |  | 1.84 | 1.84 | ratio | odds ratio |  | [0.82, 4.14] |  |  |  |  | p. 6 ✓ “1.84 \| 0.82 to 4.14” |  |

*Why est_nabla_miniz_supportive_bin_main is the main estimate:* Secondary psychometric outcome evaluated in the main table.

### est_nabla_miniz_work_pace_bin — In Clinical documentation in EHR, Nabla versus Control group on Binary Mini-Z 2.0 - Work pace and EMR stress, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nabla_miniz_work_pace_bin_main | main | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Work pace and EMR stress | Logistic regression models of postintervention responses, adjusting for baseline response |  |  |  |  |  |  |  | 1.87 | 1.87 | ratio | odds ratio |  | [0.17, 21.19] |  |  |  |  | p. 6 ✓ “1.87 \| 0.17 to 21.19” |  |

*Why est_nabla_miniz_work_pace_bin_main is the main estimate:* Secondary psychometric outcome evaluated in the main table.

### est_nabla_miniz_composite_bin — In Clinical documentation in EHR, Nabla versus Control group on Binary Mini-Z 2.0 - Composite — joyful Workplace, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nabla_miniz_composite_bin_main | main | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Composite — joyful Workplace | Logistic regression models of postintervention responses, adjusting for baseline response |  |  |  |  |  |  |  | 1.50 | 1.5 | ratio | odds ratio |  | [0.35, 6.45] |  |  |  |  | p. 6 ✓ “1.50 \| 0.35 to 6.45” |  |

*Why est_nabla_miniz_composite_bin_main is the main estimate:* Secondary psychometric outcome evaluated in the main table.

### est_dax_time_in_note_first_month — In Clinical documentation in EHR, DAX Copilot versus Control group on Time in notes per note, for full sample, at first month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_dax_time_in_note_first_month_main | main | text | Linear mixed-effects model of change in log-time-in-note |  |  |  |  |  |  |  | −0.0% | 0.0 | percent_change | percent |  | [-7.6, 7.7] |  |  |  |  | p. 6 ✓ “reductions in November (Nabla=−5.0% [95% CI, −12.7% to +2.7%]; DAX=−0.0% [95% CI, −7.6% to +7.7%]) were smaller than in December.” |  |

*Why est_dax_time_in_note_first_month_main is the main estimate:* Exploratory reporting of the primary outcome at the first month in the text.

### est_nabla_time_in_note_first_month — In Clinical documentation in EHR, Nabla versus Control group on Time in notes per note, for full sample, at first month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nabla_time_in_note_first_month_main | main | text | Linear mixed-effects model of change in log-time-in-note |  |  |  |  |  |  |  | −5.0% | -5.0 | percent_change | percent |  | [-12.7, 2.7] |  |  |  |  | p. 6 ✓ “reductions in November (Nabla=−5.0% [95% CI, −12.7% to +2.7%]; DAX=−0.0% [95% CI, −7.6% to +7.7%]) were smaller than in December.” |  |

*Why est_nabla_time_in_note_first_month_main is the main estimate:* Exploratory reporting of the primary outcome at the first month in the text.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data", "private_admin_data", "worker_household_survey"] (p. 3 ✓) |
| period_start_year | 2024 (p. 2 ✓) |
| period_start_month | 11 |
| period_end_year | 2025 (p. 2 ✓) |
| period_end_month | 1 |
| sample_size | 238 (p. 2 ✓) |
| preregistered | "yes" (p. 2 ✓) |
| incentivized | "not_stated" (p. 3 ✓) |
| focus_topic | ["productivity", "other"] [proposed: burnout and well-being] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The trial collected data during November 2024 - January 2025 while baseline data was from the 6 months prior." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Clinical documentation in EHR" |
| task_label | "writing" (p. 3 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "co_present" (p. 3 ✓) |
| task_notes | "Writing clinical documentation during or after patient visits." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "Enrolled physicians" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["USA"] (p. 2 ✓) |
| n_arm | 80 (p. 2 ✓) |
| arm_description | "Contemporaneous control group" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 2 ✓) |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null (p. 2 ✓) |
| ai_measure | null (p. 2 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "DAX Copilot" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "Enrolled physicians" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["USA"] (p. 2 ✓) |
| n_arm | 79 (p. 2 ✓) |
| arm_description | "Microsoft DAX Copilot version 2.0" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "Microsoft DAX Copilot version 2.0" (p. 3 ✓) |
| ai_role | "human_review" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Nabla" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "Enrolled physicians" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["USA"] (p. 2 ✓) |
| n_arm | 79 (p. 2 ✓) |
| arm_description | "Nabla version 1.5" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "Nabla version 1.5" (p. 3 ✓) |
| ai_role | "human_review" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 39 result row(s) (13 reference-arm rows, 39 marked main). Quotes found: 121/122.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Time in notes per note | full sample | second month | reference | ✓ |  |  |  |  |  |  | Table 2, panel Efficiency Metrics (%), col Difference, row Time in notes per note† |
| T1 | T1 | C | Time in notes per note | full sample | second month | main | ✓ |  |  |  | −0.02 |  | 0.66 | Table 2, panel Efficiency Metrics (%), col Difference, row Time in notes per note† |
| T1 | T2 | C | Time in notes per note | full sample | second month | main | ✓ |  |  |  | −0.10 |  | 0.02 | Table 2, panel Efficiency Metrics (%), col Difference, row Time in notes per note† |
| T1 | C |  | Time on unscheduled days | full sample | second month | reference | ✓ |  |  |  |  |  |  | Table 2, panel Efficiency Metrics (%), col Difference, row Time on unscheduled days |
| T1 | T1 | C | Time on unscheduled days | full sample | second month | main | ✓ |  |  |  | 0.14 |  |  | Table 2, panel Efficiency Metrics (%), col Difference, row Time on unscheduled days |
| T1 | T2 | C | Time on unscheduled days | full sample | second month | main | ✓ |  |  |  | 0.06 |  |  | Table 2, panel Efficiency Metrics (%), col Difference, row Time on unscheduled days |
| T1 | C |  | Time outside scheduled hours | full sample | second month | reference | ✓ |  |  |  |  |  |  | Table 2, panel Efficiency Metrics (%), col Difference, row Time outside scheduled hours |
| T1 | T1 | C | Time outside scheduled hours | full sample | second month | main | ✓ |  |  |  | 0.09 |  |  | Table 2, panel Efficiency Metrics (%), col Difference, row Time outside scheduled hours |
| T1 | T2 | C | Time outside scheduled hours | full sample | second month | main | ✓ |  |  |  | 0.08 |  |  | Table 2, panel Efficiency Metrics (%), col Difference, row Time outside scheduled hours |
| T1 | C |  | Mini-Z 2.0 - Supportive work environment | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, panel Mini-Z 2.0, col Difference, row Supportive work environment |
| T1 | T1 | C | Mini-Z 2.0 - Supportive work environment | full sample | postintervention | main | ✓ |  |  |  | 1.51 |  |  | Table 2, panel Mini-Z 2.0, col Difference, row Supportive work environment |
| T1 | T2 | C | Mini-Z 2.0 - Supportive work environment | full sample | postintervention | main | ✓ |  |  |  | 1.55 |  |  | Table 2, panel Mini-Z 2.0, col Difference, row Supportive work environment |
| T1 | C |  | Mini-Z 2.0 - Work pace and EMR stress | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, panel Mini-Z 2.0, col Difference, row Work pace and EMR stress |
| T1 | T1 | C | Mini-Z 2.0 - Work pace and EMR stress | full sample | postintervention | main | ✓ |  |  |  | 1.41 |  |  | Table 2, panel Mini-Z 2.0, col Difference, row Work pace and EMR stress |
| T1 | T2 | C | Mini-Z 2.0 - Work pace and EMR stress | full sample | postintervention | main | ✓ |  |  |  | 1.20 |  |  | Table 2, panel Mini-Z 2.0, col Difference, row Work pace and EMR stress |
| T1 | C |  | Mini-Z 2.0 - Composite | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, panel Mini-Z 2.0, col Difference, row Composite |
| T1 | T1 | C | Mini-Z 2.0 - Composite | full sample | postintervention | main | ✓ |  |  |  | 2.83 |  |  | Table 2, panel Mini-Z 2.0, col Difference, row Composite |
| T1 | T2 | C | Mini-Z 2.0 - Composite | full sample | postintervention | main | ✓ |  |  |  | 2.69 |  |  | Table 2, panel Mini-Z 2.0, col Difference, row Composite |
| T1 | C |  | PFI-WE | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, col Difference, row PFI-WE |
| T1 | T1 | C | PFI-WE | full sample | postintervention | main | ✓ |  |  |  | −0.32 |  |  | Table 2, col Difference, row PFI-WE |
| T1 | T2 | C | PFI-WE | full sample | postintervention | main | ✓ |  |  |  | −0.23 |  |  | Table 2, col Difference, row PFI-WE |
| T1 | C |  | PTL | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, col Difference, row PTL |
| T1 | T1 | C | PTL | full sample | postintervention | main | ✓ |  |  |  | −39.89 |  |  | Table 2, col Difference, row PTL |
| T1 | T2 | C | PTL | full sample | postintervention | main | ✓ |  |  |  | −31.69 |  |  | Table 2, col Difference, row PTL |
| T1 | C |  | Binary Mini-Z 2.0 - Single-item burnout | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Single-item burnout |
| T1 | T1 | C | Binary Mini-Z 2.0 - Single-item burnout | full sample | postintervention | main | ✓ |  |  |  | 0.78 |  |  | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Single-item burnout |
| T1 | T2 | C | Binary Mini-Z 2.0 - Single-item burnout | full sample | postintervention | main | ✓ |  |  |  | 0.67 |  |  | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Single-item burnout |
| T1 | C |  | Binary Mini-Z 2.0 - Supportive work environment | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Supportive work environment |
| T1 | T1 | C | Binary Mini-Z 2.0 - Supportive work environment | full sample | postintervention | main | ✓ |  |  |  | 1.87 |  |  | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Supportive work environment |
| T1 | T2 | C | Binary Mini-Z 2.0 - Supportive work environment | full sample | postintervention | main | ✓ |  |  |  | 1.84 |  |  | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Supportive work environment |
| T1 | C |  | Binary Mini-Z 2.0 - Work pace and EMR stress | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Work pace and EMR stress |
| T1 | T1 | C | Binary Mini-Z 2.0 - Work pace and EMR stress | full sample | postintervention | main | ✓ |  |  |  | 1.90 |  |  | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Work pace and EMR stress |
| T1 | T2 | C | Binary Mini-Z 2.0 - Work pace and EMR stress | full sample | postintervention | main | ✓ |  |  |  | 1.87 |  |  | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Work pace and EMR stress |
| T1 | C |  | Binary Mini-Z 2.0 - Composite — joyful Workplace | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Composite — joyful Workplace |
| T1 | T1 | C | Binary Mini-Z 2.0 - Composite — joyful Workplace | full sample | postintervention | main | ✓ |  |  |  | 1.64 |  |  | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Composite — joyful Workplace |
| T1 | T2 | C | Binary Mini-Z 2.0 - Composite — joyful Workplace | full sample | postintervention | main | ✓ |  |  |  | 1.50 |  |  | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Composite — joyful Workplace |
| T1 | C |  | Time in notes per note | full sample | first month | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Time in notes per note | full sample | first month | main | ✓ |  |  |  | −0.0% |  |  | text |
| T1 | T2 | C | Time in notes per note | full sample | first month | main | ✓ |  |  |  | −5.0% |  |  | text |

### Checks: 19 failing, 23 warnings

- **fail** `tasks[0].knowledge_education` quote_not_found: quote not found in the PDF text (p. 2): "Physicians were recruited via department-wide emails and nominations from department leaders. Physicians were required t"
- **fail** `estimates[est_nabla_time_in_note_main]` source_cell_mismatch: effect -0.1 is not printed in the cited cell “−0.02” (Table 2, row “Time in notes per note†”, column “Difference”)
- **fail** `estimates[est_nabla_time_unscheduled_main]` source_cell_mismatch: effect 0.06 is not printed in the cited cell “0.14” (Table 2, row “Time on unscheduled days”, column “Difference”)
- **fail** `estimates[est_nabla_time_outside_main]` source_cell_mismatch: effect 0.08 is not printed in the cited cell “0.09” (Table 2, row “Time outside scheduled hours”, column “Difference”)
- **fail** `estimates[est_nabla_pfi_we_main]` source_cell_mismatch: effect -0.23 is not printed in the cited cell “−0.32” (Table 2, row “PFI-WE”, column “Difference”)
- **fail** `estimates[est_nabla_ptl_main]` source_cell_mismatch: effect -31.69 is not printed in the cited cell “−39.89” (Table 2, row “PTL”, column “Difference”)
- **fail** `estimates[est_nabla_miniz_burnout_bin_main]` source_cell_mismatch: effect 0.67 is not printed in the cited cell “0.78” (Table 2, row “Single-item burnout”, column “Odds Ratio”)
- **fail** `estimates[est_nabla_miniz_supportive_bin_main]` source_cell_mismatch: effect 1.84 is not printed in the cited cell “1.87” (Table 2, row “Supportive work environment”, column “Odds Ratio”)
- **fail** `estimates[est_nabla_miniz_work_pace_bin_main]` source_cell_mismatch: effect 1.87 is not printed in the cited cell “1.90” (Table 2, row “Work pace and EMR stress”, column “Odds Ratio”)
- **fail** `estimates[est_nabla_miniz_composite_bin_main]` source_cell_mismatch: effect 1.5 is not printed in the cited cell “1.64” (Table 2, row “Composite — joyful Workplace”, column “Odds Ratio”)
- **fail** `estimates[est_dax_time_in_note_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 0, column 1): est_dax_time_in_note_main, est_nabla_time_in_note_main
- **fail** `estimates[est_dax_time_unscheduled_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 1, column 1): est_dax_time_unscheduled_main, est_nabla_time_unscheduled_main
- **fail** `estimates[est_dax_time_outside_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 2, column 1): est_dax_time_outside_main, est_nabla_time_outside_main
- **fail** `estimates[est_dax_pfi_we_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 7, column 1): est_dax_pfi_we_main, est_nabla_pfi_we_main
- **fail** `estimates[est_dax_ptl_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 8, column 1): est_dax_ptl_main, est_nabla_ptl_main
- **fail** `estimates[est_dax_miniz_burnout_bin_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 0, column 1): est_dax_miniz_burnout_bin_main, est_nabla_miniz_burnout_bin_main
- **fail** `estimates[est_dax_miniz_supportive_bin_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 1, column 1): est_dax_miniz_supportive_bin_main, est_nabla_miniz_supportive_bin_main
- **fail** `estimates[est_dax_miniz_work_pace_bin_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 2, column 1): est_dax_miniz_work_pace_bin_main, est_nabla_miniz_work_pace_bin_main
- **fail** `estimates[est_dax_miniz_composite_bin_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 3, column 1): est_dax_miniz_composite_bin_main, est_nabla_miniz_composite_bin_main
- **warn** `estimates[est_dax_time_in_note_main]` number_not_in_source_row: p_value = 0.66 is not in the cited row “Time in notes per note†” nor its SE row
- **warn** `estimates[est_dax_miniz_supportive_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'Mini-Z 2.0', 'column': 'Difference', 'row': 'Supportive work environment', 'page': 6}
- **warn** `estimates[est_dax_miniz_supportive_main]` number_not_in_source_row: ci_low = 0.55 is not in the cited row “Supportive work environment” nor its SE row
- **warn** `estimates[est_dax_miniz_supportive_main]` number_not_in_source_row: ci_high = 2.47 is not in the cited row “Supportive work environment” nor its SE row
- **warn** `estimates[est_nabla_miniz_supportive_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'Mini-Z 2.0', 'column': 'Difference', 'row': 'Supportive work environment', 'page': 6}
- **warn** `estimates[est_nabla_miniz_supportive_main]` number_not_in_source_row: ci_low = 0.59 is not in the cited row “Supportive work environment” nor its SE row
- **warn** `estimates[est_nabla_miniz_supportive_main]` number_not_in_source_row: ci_high = 2.51 is not in the cited row “Supportive work environment” nor its SE row
- **warn** `estimates[est_dax_miniz_work_pace_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'Mini-Z 2.0', 'column': 'Difference', 'row': 'Work pace and EMR stress', 'page': 6}
- **warn** `estimates[est_dax_miniz_work_pace_main]` number_not_in_source_row: ci_low = 0.38 is not in the cited row “Work pace and EMR stress” nor its SE row
- **warn** `estimates[est_dax_miniz_work_pace_main]` number_not_in_source_row: ci_high = 2.43 is not in the cited row “Work pace and EMR stress” nor its SE row
- **warn** `estimates[est_nabla_miniz_work_pace_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'Mini-Z 2.0', 'column': 'Difference', 'row': 'Work pace and EMR stress', 'page': 6}
- **warn** `estimates[est_nabla_miniz_work_pace_main]` number_not_in_source_row: ci_low = 0.18 is not in the cited row “Work pace and EMR stress” nor its SE row
- **warn** `estimates[est_nabla_miniz_work_pace_main]` number_not_in_source_row: ci_high = 2.23 is not in the cited row “Work pace and EMR stress” nor its SE row
- **warn** `estimates[est_dax_miniz_composite_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'Mini-Z 2.0', 'column': 'Difference', 'row': 'Composite', 'page': 6}
- **warn** `estimates[est_dax_miniz_composite_main]` number_not_in_source_row: ci_low = 1.28 is not in the cited row “Composite — joyful Workplace” nor its SE row
- **warn** `estimates[est_dax_miniz_composite_main]` number_not_in_source_row: ci_high = 4.37 is not in the cited row “Composite — joyful Workplace” nor its SE row
- **warn** `estimates[est_nabla_miniz_composite_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'Mini-Z 2.0', 'column': 'Difference', 'row': 'Composite', 'page': 6}
- **warn** `estimates[est_nabla_miniz_composite_main]` number_not_in_source_row: ci_low = 1.14 is not in the cited row “Composite — joyful Workplace” nor its SE row
- **warn** `estimates[est_nabla_miniz_composite_main]` number_not_in_source_row: ci_high = 4.23 is not in the cited row “Composite — joyful Workplace” nor its SE row
- **warn** `exhibits[Table 2].panels[0].header[3]` exhibit_column_unreferenced: column “Difference” of Table 2 Efficiency Metrics (%) is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[1].header[2]` exhibit_column_unreferenced: column “” of Table 2 Binary Mini-Z 2.0 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[1].header[3]` exhibit_column_unreferenced: column “Odds Ratio” of Table 2 Binary Mini-Z 2.0 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[1].header[4]` exhibit_column_unreferenced: column “” of Table 2 Binary Mini-Z 2.0 is never cited although the panel is in use
