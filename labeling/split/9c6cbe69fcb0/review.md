# Split extraction, a trial — Ambient AI Scribes in Clinical Practice: A Randomized Trial (9c6cbe69fcb0)

Four passes run 2026-11-30 20:09 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 83,558 input and 78,610 output tokens, about $1.11. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Clinical practice and documentation | Physicians treating patients, documenting clinical encounters in the electronic health record, and completing survey assessments of burnout and usability. | Physicians holding at least one half-day of clinic per week | p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups, one provisioned with Microsoft DAX Copilot (N=79) and one provisioned with Nabla (N=79), or to a contemporaneous control group (N=80).” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Contemporaneous control group continuing standard documentation without an AI scribe | Physicians | 80 | p. 2 ✓ “or to a contemporaneous control group (N=80).” | p. 2 ✓ “or to a contemporaneous control group (N=80). To achieve cohort balance, the study statistician performed covariate-constrained random assignment” |
| T1 | T1 |  |  | DAX | Microsoft DAX Copilot version 2.0 | Physicians | 79 | p. 2 ✓ “one provisioned with Microsoft DAX Copilot (N=79)” | p. 3 ✓ “Microsoft DAX Copilot version 2.0 and Nabla version 1.5 were used. Both products were integrated into the EHR, allowing AI scribe–produced text to populate Epic’s native notes.” |
| T2 | T1 |  |  | Nabla | Nabla version 1.5 | Physicians | 79 | p. 2 ✓ “and one provisioned with Nabla (N=79)” | p. 3 ✓ “Nabla version 1.5 were used. Both products were integrated into the EHR, allowing AI scribe–produced text to populate Epic’s native notes.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_1 | Time in notes per note | % | down | performance | duration | productivity_time | worker | Epic Signal EHR utilization metric (time-in-note) | p. 3 ✓ “The prespecified primary outcome was documentation time, specifically the amount of time spent writing each note, routinely measured by an Epic Signal EHR utilization metric” |
| out_2 | Time on unscheduled days | % | down | behaviour |  | productivity_time | worker | Epic Signal EHR utilization metric | p. 4 ✓ “time in the EHR on unscheduled days, which reflects the average number of minutes a physician spends in the EHR on days with no scheduled patients” |
| out_3 | Time outside scheduled hours | % | down | behaviour |  | productivity_time | worker | Epic Signal EHR utilization metric | p. 4 ✓ “and time in EHR outside scheduled hours — were collected; baseline comparisons were conducted as with time-in-note.” |
| out_4 | Supportive work environment (Mini-Z 2.0) | Score change | up | subjective |  | secondary_outcome | worker | Mini-Z 2.0 survey subscale | p. 4 ✓ “Mini-Z 2.0 is often reported as a single-item burnout measure along with the totals of its two five-question subscales — Supportive Work Environment” |
| out_5 | Work pace and EMR stress (Mini-Z 2.0) | Score change | up | subjective |  | secondary_outcome | worker | Mini-Z 2.0 survey subscale | p. 4 ✓ “and Work Pace and EMR Stress. However, the unidimensional composite score can be used to “portray an overall ‘joy score’,”” |
| out_6 | Composite (Mini-Z 2.0) | Score change | up | subjective |  | secondary_outcome | worker | Mini-Z 2.0 composite score | p. 4 ✓ “the unidimensional composite score can be used to “portray an overall ‘joy score’,” representative of the single-item burnout question and the two subscales” |
| out_7 | PFI-WE | Score change | down | subjective |  | secondary_outcome | worker | Professional Fulfillment Index — Work Exhaustion survey | p. 4 ✓ “Professional Fulfillment Index — Work Exhaustion (PFI-WE; 0–4 scale, where lower scores=less exhaustion).” |
| out_8 | PTL | Score change | down | subjective |  | secondary_outcome | worker | Physician Task Load survey | p. 4 ✓ “Four-item PTL to assess cognitive load related to stress from EHR documentation (0–400 scale, where lower scores=less cognitive load).” |
| out_9 | Single-item burnout (Binary Mini-Z 2.0) | Odds Ratio | up | subjective |  | secondary_outcome | worker | Dichotomized Mini-Z 2.0 item | p. 6 ✓ “responses above 3 to the single-item burnout question are interpreted as “not burnt out,” whereas responses 1, 2, and 3 are interpreted as “burnt out.”” |
| out_10 | Supportive work environment (Binary Mini-Z 2.0) | Odds Ratio | up | subjective |  | secondary_outcome | worker | Dichotomized Mini-Z 2.0 subscale | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| out_11 | Work pace and EMR stress (Binary Mini-Z 2.0) | Odds Ratio | up | subjective |  | secondary_outcome | worker | Dichotomized Mini-Z 2.0 subscale | p. 6 ✓ “Binary outcomes are reported as odds ratios, which represent subanalyses of the Mini-Z 2.0.” |
| out_12 | Composite — joyful Workplace (Binary Mini-Z 2.0) | Odds Ratio | up | subjective |  | secondary_outcome | worker | Dichotomized Mini-Z 2.0 composite | p. 6 ✓ “Each of the listed elements of the Mini-Z 2.0 includes a threshold value that defines a dichotomous outcome” |
| out_13 | Clinically significant inaccuracy frequency | Scale (1-5) | down | subjective |  | productivity_quality | worker | Poststudy survey 5-point Likert scale | p. 7 ✓ “In the last 2 months, how often did an ambient scribe-generated note contain at least one clinically significant inaccuracy (e.g., hallucination, omission, or addition)?” |
| out_14 | Bias frequency | Scale (1-5) | down | subjective |  | productivity_quality | worker | Poststudy survey 5-point Likert scale | p. 7 ✓ “In the last 2 months, how often did an ambient scribe-generated note contain bias (e.g., unfair or skewed perspectives)?” |
| out_15 | Used tool as often as I could | Scale (1-5) | up | behaviour |  | adoption_usage | worker | Poststudy survey 5-point Likert scale | p. 7 ✓ “I used the tool as often as I could.” |
| out_16 | Easy to learn | Scale (1-5) | up | subjective |  | secondary_outcome | worker | Poststudy survey 5-point Likert scale | p. 7 ✓ “The tool was easy to learn.” |
| out_17 | Easy to use | Scale (1-5) | up | subjective |  | secondary_outcome | worker | Poststudy survey 5-point Likert scale | p. 7 ✓ “The tool was easy to use.” |
| out_18 | Decreased time working on notes in clinic | Scale (1-5) | up | subjective |  | secondary_outcome | worker | Poststudy survey 5-point Likert scale | p. 7 ✓ “The tool decreased the time I typically spend working on notes in the clinic.” |
| out_19 | Decreased time in EHR outside of work hours | Scale (1-5) | up | subjective |  | secondary_outcome | worker | Poststudy survey 5-point Likert scale | p. 7 ✓ “The tool decreased the time I typically spend in the EHR outside of work hours.” |
| out_20 | Decreased time to close patient encounters | Scale (1-5) | up | subjective |  | secondary_outcome | worker | Poststudy survey 5-point Likert scale | p. 7 ✓ “The tool decreased the time it typically takes me to close patient encounters.” |
| out_21 | Suited for documentation needs of specialty | Scale (1-5) | up | subjective |  | secondary_outcome | worker | Poststudy survey 5-point Likert scale | p. 7 ✓ “The tool is suited for the documentation needs of my specialty.” |
| out_22 | Could see myself using the tool in the future | Scale (1-5) | up | subjective |  | adoption_usage | worker | Poststudy survey 5-point Likert scale | p. 7 ✓ “I could see myself using the tool in the future.” |
| out_23 | Generated notes at least as good as my own | Scale (1-5) | up | subjective |  | productivity_quality | worker | Poststudy survey 5-point Likert scale | p. 7 ✓ “The tool generated notes at least as good as my own.” |
| out_24 | Allowed me to engage more with patients | Scale (1-5) | up | subjective |  | secondary_outcome | worker | Poststudy survey 5-point Likert scale | p. 7 ✓ “The tool allowed me to engage more with my patients.” |
| out_25 | Patients were generally okay with use | Scale (1-5) | up | subjective |  | secondary_outcome | worker | Poststudy survey 5-point Likert scale | p. 7 ✓ “Patients were generally okay with the use of the tool.” |
| out_26 | Percentage of patients who declined use | % | down | behaviour |  | adoption_usage | worker | Poststudy survey slider scale (0-100) | p. 7 ✓ “Estimate the percentage of patients who declined use of this tool.” |
| out_27 | Omission reports | Count | down | performance | error_count | productivity_quality | output | Categorization of open-text survey responses | p. 7 ✓ “Omitted some pertinent information, or at least information I would have liked to have for ‘smaller’ problems.” |
| out_28 | Structure/content issue reports | Count | down | performance | error_count | productivity_quality | output | Categorization of open-text survey responses | p. 7 ✓ “there were frequently health care maintenance problems listed in the assessment and plan that were not relevant. Often too much detail as well.” |
| out_29 | Pronoun resolution error reports | Count | down | performance | error_count | productivity_quality | output | Categorization of open-text survey responses | p. 7 ✓ “Gender was inaccurately identified.” |
| out_30 | Affirmation/negation detection error reports | Count | down | performance | error_count | productivity_quality | output | Categorization of open-text survey responses | p. 7 ✓ “Sometimes mishearing which symptoms are pertinent positives vs. person negatives.” |
| out_31 | Speech recognition error reports | Count | down | performance | error_count | productivity_quality | output | Categorization of open-text survey responses | p. 7 ✓ “Misunderstood ‘not drinking alcohol’ as ‘now drinking alcohol’. Patient caught the error but was not angry, just wanted it corrected.” |
| out_32 | Salience issue reports | Count | down | performance | error_count | productivity_quality | output | Categorization of open-text survey responses | p. 7 ✓ “The AI often prioritized secondary issues and concerns over the primary concern or diagnosis.” |
| out_33 | Clinical attribution error reports | Count | down | performance | error_count | productivity_quality | output | Categorization of open-text survey responses | p. 7 ✓ “AI included information about the parents’ medical history as the patient’s, did not distinguish.” |
| out_34 | Hallucination reports | Count | down | performance | error_count | productivity_quality | output | Categorization of open-text survey responses | p. 7 ✓ “at least a couple of times it mentioned something that wasn’t discussed.” |
| out_35 | Speaker attribution error reports | Count | down | performance | error_count | productivity_quality | output | Categorization of open-text survey responses | p. 7 ✓ “Specific issues often arose from the system not recognizing when I was speaking and when the patient or family was.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | T1 | T1 vs C | out_1 | full sample | second intervention month (December) | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, DAX versus Control on Time in notes per note, at second intervention month (December) | p. 6 ✓ “while the reduction in the DAX group did not significantly differ from the control group” |
| est_2 | T1 | T2 vs C | out_1 | full sample | second intervention month (December) | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, Nabla versus Control on Time in notes per note, at second intervention month (December) | p. 6 ✓ “The reduction in the Nabla group was significantly larger than in the control group (−9.5%” |
| est_3 | T1 | T1 vs C | out_1 | full sample | first intervention month (November) | ai_vs_no_ai |  |  | In Clinical practice and documentation, DAX versus Control on Time in notes per note, at first intervention month (November) | p. 6 ✓ “reductions in November (Nabla=−5.0% [95% CI, −12.7% to +2.7%]; DAX=−0.0%” |
| est_4 | T1 | T2 vs C | out_1 | full sample | first intervention month (November) | ai_vs_no_ai |  |  | In Clinical practice and documentation, Nabla versus Control on Time in notes per note, at first intervention month (November) | p. 6 ✓ “[95% CI, −12.7% to +2.7%]; DAX=−0.0% [95% CI, −7.6% to +7.7%]) were smaller than in December.” |
| est_5 | T1 | T1 vs C | out_2 | full sample | second intervention month (December) | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, DAX versus Control on Time on unscheduled days, at second intervention month (December) | p. 6 ✓ “Time on unscheduled days 0.14 −0.05 to 0.33” |
| est_6 | T1 | T2 vs C | out_2 | full sample | second intervention month (December) | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, Nabla versus Control on Time on unscheduled days, at second intervention month (December) | p. 6 ✓ “Time on unscheduled days... 0.06  −0.13 to 0.26” |
| est_7 | T1 | T1 vs C | out_3 | full sample | second intervention month (December) | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, DAX versus Control on Time outside scheduled hours, at second intervention month (December) | p. 6 ✓ “Time outside scheduled hours 0.09 −0.14 to 0.32” |
| est_8 | T1 | T2 vs C | out_3 | full sample | second intervention month (December) | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, Nabla versus Control on Time outside scheduled hours, at second intervention month (December) | p. 6 ✓ “Time outside scheduled hours... 0.08  −0.15 to 0.31” |
| est_9 | T1 | T1 vs C | out_4 | full sample | postintervention | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, DAX versus Control on Supportive work environment (Mini-Z 2.0), at postintervention | p. 6 ✓ “Supportive work environment 1.51 0.55 to 2.47” |
| est_10 | T1 | T2 vs C | out_4 | full sample | postintervention | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, Nabla versus Control on Supportive work environment (Mini-Z 2.0), at postintervention | p. 6 ✓ “Supportive work environment... 1.55  0.59 to 2.51” |
| est_11 | T1 | T1 vs C | out_5 | full sample | postintervention | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, DAX versus Control on Work pace and EMR stress (Mini-Z 2.0), at postintervention | p. 6 ✓ “Work pace and EMR stress 1.41 0.38 to 2.43” |
| est_12 | T1 | T2 vs C | out_5 | full sample | postintervention | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, Nabla versus Control on Work pace and EMR stress (Mini-Z 2.0), at postintervention | p. 6 ✓ “Work pace and EMR stress... 1.20  0.18 to 2.23” |
| est_13 | T1 | T1 vs C | out_6 | full sample | postintervention | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, DAX versus Control on Composite (Mini-Z 2.0), at postintervention | p. 6 ✓ “Composite 2.83 1.28 to 4.37” |
| est_14 | T1 | T2 vs C | out_6 | full sample | postintervention | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, Nabla versus Control on Composite (Mini-Z 2.0), at postintervention | p. 6 ✓ “Composite... 2.69  1.14 to 4.23” |
| est_15 | T1 | T1 vs C | out_7 | full sample | postintervention | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, DAX versus Control on PFI-WE, at postintervention | p. 6 ✓ “PFI-WE −0.32 −0.55 to −0.08” |
| est_16 | T1 | T2 vs C | out_7 | full sample | postintervention | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, Nabla versus Control on PFI-WE, at postintervention | p. 6 ✓ “PFI-WE... −0.23  −0.46 to 0.01” |
| est_17 | T1 | T1 vs C | out_8 | full sample | postintervention | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, DAX versus Control on PTL, at postintervention | p. 6 ✓ “PTL −39.89 −71.88 to −7.90” |
| est_18 | T1 | T2 vs C | out_8 | full sample | postintervention | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, Nabla versus Control on PTL, at postintervention | p. 6 ✓ “PTL... −31.69  −63.79 to 0.42” |
| est_19 | T1 | T1 vs C | out_9 | full sample | postintervention | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, DAX versus Control on Single-item burnout (Binary Mini-Z 2.0), at postintervention | p. 6 ✓ “Single-item burnout 0.78 0.40 to 1.54” |
| est_20 | T1 | T2 vs C | out_9 | full sample | postintervention | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, Nabla versus Control on Single-item burnout (Binary Mini-Z 2.0), at postintervention | p. 6 ✓ “Single-item burnout... 0.67  0.34 to 1.34” |
| est_21 | T1 | T1 vs C | out_10 | full sample | postintervention | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, DAX versus Control on Supportive work environment (Binary Mini-Z 2.0), at postintervention | p. 6 ✓ “Supportive work environment 1.87 0.83 to 4.23” |
| est_22 | T1 | T2 vs C | out_10 | full sample | postintervention | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, Nabla versus Control on Supportive work environment (Binary Mini-Z 2.0), at postintervention | p. 6 ✓ “Supportive work environment... 1.84  0.82 to 4.14” |
| est_23 | T1 | T1 vs C | out_11 | full sample | postintervention | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, DAX versus Control on Work pace and EMR stress (Binary Mini-Z 2.0), at postintervention | p. 6 ✓ “Work pace and EMR stress 1.90 0.17 to 21.54” |
| est_24 | T1 | T2 vs C | out_11 | full sample | postintervention | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, Nabla versus Control on Work pace and EMR stress (Binary Mini-Z 2.0), at postintervention | p. 6 ✓ “Work pace and EMR stress... 1.87  0.17 to 21.19” |
| est_25 | T1 | T1 vs C | out_12 | full sample | postintervention | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, DAX versus Control on Composite — joyful Workplace (Binary Mini-Z 2.0), at postintervention | p. 6 ✓ “Composite — joyful Workplace 1.64 0.38 to 7.14” |
| est_26 | T1 | T2 vs C | out_12 | full sample | postintervention | ai_vs_no_ai |  | Table 2 | In Clinical practice and documentation, Nabla versus Control on Composite — joyful Workplace (Binary Mini-Z 2.0), at postintervention | p. 6 ✓ “Composite — joyful Workplace... 1.50  0.35 to 6.45” |
| est_27 | T1 | T1 vs T2 | out_13 | full sample | postintervention | ai_vs_ai |  | Table 3 | In Clinical practice and documentation, DAX versus Nabla on Clinically significant inaccuracy frequency, at postintervention | p. 6 ✓ “Inaccuracies were noted “occasionally” (DAX=2.7 [95% CI, 2.4 to 3.0]; Nabla=2.8 [95% CI, 2.6 to 3.0])” |
| est_28 | T1 | T1 vs T2 | out_14 | full sample | postintervention | ai_vs_ai |  | Table 3 | In Clinical practice and documentation, DAX versus Nabla on Bias frequency, at postintervention | p. 6 ✓ “and bias “rarely” (DAX=1.6 [95% CI, 1.4 to 1.8]; Nabla=1.7 [95% CI, 1.5 to 1.9])” |
| est_29 | T1 | T1 vs T2 | out_15 | full sample | postintervention | ai_vs_ai |  | Table 3 | In Clinical practice and documentation, DAX versus Nabla on Used tool as often as I could, at postintervention | p. 7 ✓ “I used the tool as often as I could. 3.8 (1.4) 3.6 (1.4)” |
| est_30 | T1 | T1 vs T2 | out_16 | full sample | postintervention | ai_vs_ai |  | Table 3 | In Clinical practice and documentation, DAX versus Nabla on Easy to learn, at postintervention | p. 7 ✓ “The tool was easy to learn. 4.2 (1.1) 4.1 (0.9)” |
| est_31 | T1 | T1 vs T2 | out_17 | full sample | postintervention | ai_vs_ai |  | Table 3 | In Clinical practice and documentation, DAX versus Nabla on Easy to use, at postintervention | p. 7 ✓ “The tool was easy to use. 4.2 (1.1) 3.9 (1.0)” |
| est_32 | T1 | T1 vs T2 | out_18 | full sample | postintervention | ai_vs_ai |  | Table 3 | In Clinical practice and documentation, DAX versus Nabla on Decreased time working on notes in clinic, at postintervention | p. 7 ✓ “The tool decreased the time I typically spend working on notes in the clinic. 3.7 (1.3) 3.5 (1.2)” |
| est_33 | T1 | T1 vs T2 | out_19 | full sample | postintervention | ai_vs_ai |  | Table 3 | In Clinical practice and documentation, DAX versus Nabla on Decreased time in EHR outside of work hours, at postintervention | p. 7 ✓ “The tool decreased the time I typically spend in the EHR outside of work hours. 3.6 (1.4) 3.4 (1.2)” |
| est_34 | T1 | T1 vs T2 | out_20 | full sample | postintervention | ai_vs_ai |  | Table 3 | In Clinical practice and documentation, DAX versus Nabla on Decreased time to close patient encounters, at postintervention | p. 7 ✓ “The tool decreased the time it typically takes me to close patient encounters. 3.8 (1.3) 3.4 (1.3)” |
| est_35 | T1 | T1 vs T2 | out_21 | full sample | postintervention | ai_vs_ai |  | Table 3 | In Clinical practice and documentation, DAX versus Nabla on Suited for documentation needs of specialty, at postintervention | p. 7 ✓ “The tool is suited for the documentation needs of my specialty. 3.6 (1.3) 3.2 (1.3)” |
| est_36 | T1 | T1 vs T2 | out_22 | full sample | postintervention | ai_vs_ai |  | Table 3 | In Clinical practice and documentation, DAX versus Nabla on Could see myself using the tool in the future, at postintervention | p. 7 ✓ “I could see myself using the tool in the future. 4.1 (1.1) 3.8 (1.3)” |
| est_37 | T1 | T1 vs T2 | out_23 | full sample | postintervention | ai_vs_ai |  | Table 3 | In Clinical practice and documentation, DAX versus Nabla on Generated notes at least as good as my own, at postintervention | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,”” |
| est_38 | T1 | T1 vs T2 | out_24 | full sample | postintervention | ai_vs_ai |  | Table 3 | In Clinical practice and documentation, DAX versus Nabla on Allowed me to engage more with patients, at postintervention | p. 8 ✓ “Users rated both scribes highly on improving physicians’ ability to engage with patients (DAX=4.2 [95% CI, 4.0 to 4.4]; Nabla=3.8 [95% CI, 3.5 to 4.1])” |
| est_39 | T1 | T1 vs T2 | out_25 | full sample | postintervention | ai_vs_ai |  | Table 3 | In Clinical practice and documentation, DAX versus Nabla on Patients were generally okay with use, at postintervention | p. 8 ✓ “and patients’ receptiveness to their use (each scribe=4.4 [95% CI, 4.2–4.6])” |
| est_40 | T1 | T1 vs T2 | out_26 | full sample | postintervention | ai_vs_ai |  | Table 3 | In Clinical practice and documentation, DAX versus Nabla on Percentage of patients who declined use, at postintervention | p. 7 ✓ “Estimate the percentage of patients who declined use of this tool.§ 6.4% (12.1%) 7.2% (15.1%)” |
| est_41 | T1 | T1 vs T2 | out_27 | full sample | postintervention | ai_vs_ai |  | Table 4 | In Clinical practice and documentation, DAX versus Nabla on Omission reports, at postintervention | p. 7 ✓ “Omission 4 8” |
| est_42 | T1 | T1 vs T2 | out_28 | full sample | postintervention | ai_vs_ai |  | Table 4 | In Clinical practice and documentation, DAX versus Nabla on Structure/content issue reports, at postintervention | p. 7 ✓ “Structure/content 7 4” |
| est_43 | T1 | T1 vs T2 | out_29 | full sample | postintervention | ai_vs_ai |  | Table 4 | In Clinical practice and documentation, DAX versus Nabla on Pronoun resolution error reports, at postintervention | p. 7 ✓ “Pronoun resolution 8 0” |
| est_44 | T1 | T1 vs T2 | out_30 | full sample | postintervention | ai_vs_ai |  | Table 4 | In Clinical practice and documentation, DAX versus Nabla on Affirmation/negation detection error reports, at postintervention | p. 7 ✓ “Affirmation/negation detection 0 4” |
| est_45 | T1 | T1 vs T2 | out_31 | full sample | postintervention | ai_vs_ai |  | Table 4 | In Clinical practice and documentation, DAX versus Nabla on Speech recognition error reports, at postintervention | p. 7 ✓ “Speech recognition 1 2” |
| est_46 | T1 | T1 vs T2 | out_32 | full sample | postintervention | ai_vs_ai |  | Table 4 | In Clinical practice and documentation, DAX versus Nabla on Salience issue reports, at postintervention | p. 7 ✓ “Salience 2 1” |
| est_47 | T1 | T1 vs T2 | out_33 | full sample | postintervention | ai_vs_ai |  | Table 4 | In Clinical practice and documentation, DAX versus Nabla on Clinical attribution error reports, at postintervention | p. 7 ✓ “Clinical attribution 0 2” |
| est_48 | T1 | T1 vs T2 | out_34 | full sample | postintervention | ai_vs_ai |  | Table 4 | In Clinical practice and documentation, DAX versus Nabla on Hallucination reports, at postintervention | p. 7 ✓ “Hallucination 1 1” |
| est_49 | T1 | T1 vs T2 | out_35 | full sample | postintervention | ai_vs_ai |  | Table 4 | In Clinical practice and documentation, DAX versus Nabla on Speaker attribution error reports, at postintervention | p. 7 ✓ “Speaker attribution 0 2” |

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

| Category | Example | Vendor (N) DAX (N=26) | Vendor (N) Nabla (N=25) |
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

Flow diagram illustrating the recruitment, randomization, and allocation of study participants.

| label | value |
|---|---|
| Providers expressing interest | N=313 |
| Enrollment | 1 Month |
| Allocation Study Period | 2 Months |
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

- p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups, one provisioned with Microsoft DAX Copilot (N=79) and one provisioned with Nabla (N=79), or to a contemporaneous control group (N=80).” — Trial enrollment and random assignment to intervention arms
- p. 4 ✓ “A sample size of at least 79 physicians per condition (the size of our smallest condition) provides 80% power to detect effect sizes as small as 0.50 standard deviations, assuming a two-sample t-test and a two-sided 0.025 significance level (twofold Bonferroni correction for the comparison of each tool with the control condition) for the primary outcome.” — Power analysis calculation and detectable effect size
- p. 4 ✓ “Using prestudy data from a comparable time frame, the estimated log-scale standard deviation of change for the time-in-note metric was approximately 0.31.” — Estimated baseline variance for the time-in-note metric
- p. 4 ✓ “This design provided sufficient power to detect a 15.5% relative improvement in the primary outcome.” — Detectable relative improvement for the primary outcome
- p. 4 ✓ “Given a baseline-year geometric mean time-in-note of approximately 4 minutes 43 seconds (s), this corresponds to an absolute difference of roughly 44 seconds.” — Baseline mean time-in-note and detectable absolute difference
- p. 5 ✓ “In total, 238 physicians representing 14 specialties were enrolled ( Table 1 ).” — Total enrolled physician count and specialty representation
- p. 5 ✓ “Females were overrepresented (60.5%), and nearly half of the providers (46.6%) reported being 35–44 years old.” — Enrolled physician demographics (sex and age)
- p. 5 ✓ “At baseline, median time-in-note was 4 minutes 23 seconds for the DAX group, 4 minutes 47 seconds for the Nabla group, and 5 minutes 22 seconds for the control group.” — Baseline median time-in-note by group
- p. 6 ✓ “DAX was used at 8271 of 24,696 (33.5%) of patient visits, whereas Nabla was used at 6981 of 23,653 (29.5%) visits.” — AI scribe usage rates during visits
- p. 6 ✓ “Approximately 15% of treatment-group physicians never used their assigned scribe.” — Proportion of treatment-group physicians who never used the tool
- p. 6 ✓ “In our mixed model analysis comparing baseline log time with December data, time-in-note declined by an estimated 18 seconds (from 4 minutes 22 seconds to 4 minutes 4 seconds) in the control group, 23 seconds (from 4 minutes 29 seconds to 4 minutes 6 seconds) in the DAX group, and 41 seconds (from 4 minutes 30 seconds to 3 minutes 49 seconds) in the Nabla group.” — Absolute reductions in time-in-note across groups
- p. 6 ✓ “The reduction in the Nabla group was significantly larger than in the control group (−9.5% [95% confidence interval (CI), −17.2% to −1.8%; P=0.02), while the reduction in the DAX group did not significantly differ from the control group (−1.7%; 95% CI, −9.4% to +5.9%; P=0.66) ( Table 2 ).” — Relative reductions and statistical significance for time-in-note
- p. 6 ✓ “Although not statistically significant in a month-to-month comparison, reductions in November (Nabla=−5.0% [95% CI, −12.7% to +2.7%]; DAX=−0.0% [95% CI, −7.6% to +7.7%]) were smaller than in December.” — Relative reductions in time-in-note during the first intervention month
- p. 6 ✓ “The poststudy survey was completed by 61 of 80 (76%) control-group physicians and 65 of 79 (82%) physicians in each intervention group.” — Poststudy survey response rates
- p. 6 ✓ “Inaccuracies were noted “occasionally” (DAX=2.7 [95% CI, 2.4 to 3.0]; Nabla=2.8 [95% CI, 2.6 to 3.0]) and bias “rarely” (DAX=1.6 [95% CI, 1.4 to 1.8]; Nabla=1.7 [95% CI, 1.5 to 1.9]) ( Table 3 ).” — Survey responses regarding perceived inaccuracies and bias
- p. 6 ✓ “Respondents who noted “inaccuracies” and “bias” most frequently described omissions (N=12); structural concerns (e.g., undesired formatting, oversimplified language, or too much detail) (N=11); and pronoun resolution errors (N=8) ( Table 4 ).” — Frequencies of specific types of inaccuracies and biases reported
- p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral” (DAX=3.4 [95% CI, 3.1 to 3.7]; Nabla=2.9 [95% CI, 2.6 to 3.2]).” — Usability scores regarding note generation quality compared to self
- p. 8 ✓ “Users rated both scribes highly on improving physicians’ ability to engage with patients (DAX=4.2 [95% CI, 4.0 to 4.4]; Nabla=3.8 [95% CI, 3.5 to 4.1]) and patients’ receptiveness to their use (each scribe=4.4 [95% CI, 4.2–4.6]) ( Table 3 ).” — Usability scores regarding patient engagement and receptiveness

## c. The estimates mapped to the estimands

### est_1 — In Clinical practice and documentation, DAX versus Control on Time in notes per note, at second intervention month (December)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_main | main | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time in notes per note† | Linear mixed-effects model of change in log-time-in-note |  | 5.37 |  |  |  |  |  | −0.02 | -0.02 | difference_in_differences | relative proportional changes |  | [-0.09, 0.06] | 0.66 | 0.66 |  |  | p. 6 ✓ “Time in notes per note† \| −0.02 \| −0.09 to 0.06 \| −0.10 \| −0.17 to −0.02 \|” | p. 6 ✓ “while the reduction in the DAX group did not significantly differ from the control group (−1.7%; 95% CI, −9.4% to +5.9%; P=0.66) ( Table 2 )” |

*Why est_1_main is the main estimate:* Primary outcome reported in the main results table.

### est_2 — In Clinical practice and documentation, Nabla versus Control on Time in notes per note, at second intervention month (December)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_main | main | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time in notes per note† | Linear mixed-effects model of change in log-time-in-note |  | 5.37 |  |  |  |  |  | −0.10 | -0.1 | difference_in_differences | relative proportional changes |  | [-0.17, -0.02] | 0.02 | 0.02 |  |  | p. 6 ✓ “Time in notes per note† \| −0.02 \| −0.09 to 0.06 \| −0.10 \| −0.17 to −0.02 \|” | p. 6 ✓ “The reduction in the Nabla group was significantly larger than in the control group (−9.5% [95% confidence interval (CI), −17.2% to −1.8%; P=0.02)” |

*Why est_2_main is the main estimate:* Primary outcome reported in the main results table.

### est_3 — In Clinical practice and documentation, DAX versus Control on Time in notes per note, at first intervention month (November)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_supp | main | text | Linear mixed-effects model of change in log-time-in-note in first intervention month |  | 5.37 |  |  |  |  |  | −0.0% | 0 | difference_in_differences | % |  | [-7.6, 7.7] |  |  |  |  | p. 6 ✓ “Although not statistically significant in a month-to-month comparison, reductions in November (Nabla=−5.0% [95% CI, −12.7% to +2.7%]; DAX=−0.0% [95% CI, −7.6% to +7.7%]) were smaller than in December.” |  |

*Why est_3_supp is the main estimate:* Reported in the text as a secondary timepoint comparison.

### est_4 — In Clinical practice and documentation, Nabla versus Control on Time in notes per note, at first intervention month (November)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_supp | main | text | Linear mixed-effects model of change in log-time-in-note in first intervention month |  | 5.37 |  |  |  |  |  | −5.0% | -5 | difference_in_differences | % |  | [-12.7, 2.7] |  |  |  |  | p. 6 ✓ “Although not statistically significant in a month-to-month comparison, reductions in November (Nabla=−5.0% [95% CI, −12.7% to +2.7%]; DAX=−0.0% [95% CI, −7.6% to +7.7%]) were smaller than in December.” |  |

*Why est_4_supp is the main estimate:* Reported in the text as a secondary timepoint comparison.

### est_5 — In Clinical practice and documentation, DAX versus Control on Time on unscheduled days, at second intervention month (December)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_main | main | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time on unscheduled days | Linear mixed-effects model of change in log time |  |  |  |  |  |  |  | 0.14 | 0.14 | difference_in_differences | relative proportional changes |  | [-0.05, 0.33] |  |  |  |  | p. 6 ✓ “Time on unscheduled days \| 0.14 \| −0.05 to 0.33 \| 0.06 \| −0.13 to 0.26 \|” |  |

*Why est_5_main is the main estimate:* Secondary efficiency outcome reported in the main results table.

### est_6 — In Clinical practice and documentation, Nabla versus Control on Time on unscheduled days, at second intervention month (December)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_main | main | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time on unscheduled days | Linear mixed-effects model of change in log time |  |  |  |  |  |  |  | 0.06 | 0.06 | difference_in_differences | relative proportional changes |  | [-0.13, 0.26] |  |  |  |  | p. 6 ✓ “Time on unscheduled days \| 0.14 \| −0.05 to 0.33 \| 0.06 \| −0.13 to 0.26 \|” |  |

*Why est_6_main is the main estimate:* Secondary efficiency outcome reported in the main results table.

### est_7 — In Clinical practice and documentation, DAX versus Control on Time outside scheduled hours, at second intervention month (December)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_main | main | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time outside scheduled hours | Linear mixed-effects model of change in log time |  |  |  |  |  |  |  | 0.09 | 0.09 | difference_in_differences | relative proportional changes |  | [-0.14, 0.32] |  |  |  |  | p. 6 ✓ “Time outside scheduled hours \| 0.09 \| −0.14 to 0.32 \| 0.08 \| −0.15 to 0.31 \|” |  |

*Why est_7_main is the main estimate:* Secondary efficiency outcome reported in the main results table.

### est_8 — In Clinical practice and documentation, Nabla versus Control on Time outside scheduled hours, at second intervention month (December)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_main | main | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time outside scheduled hours | Linear mixed-effects model of change in log time |  |  |  |  |  |  |  | 0.08 | 0.08 | difference_in_differences | relative proportional changes |  | [-0.15, 0.31] |  |  |  |  | p. 6 ✓ “Time outside scheduled hours \| 0.09 \| −0.14 to 0.32 \| 0.08 \| −0.15 to 0.31 \|” |  |

*Why est_8_main is the main estimate:* Secondary efficiency outcome reported in the main results table.

### est_9 — In Clinical practice and documentation, DAX versus Control on Supportive work environment (Mini-Z 2.0), at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9_main | main | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Supportive work environment | Unadjusted linear regression model of absolute change from baseline |  |  |  |  |  |  |  | 1.51 | 1.51 | difference_in_differences | Score change |  | [0.55, 2.47] |  |  |  |  | p. 6 ✓ “Supportive work environment \| 1.51 \| 0.55 to 2.47 \| 1.55 \| 0.59 to 2.51 \|” |  |

*Why est_9_main is the main estimate:* Secondary survey outcome reported in the main results table.

### est_10 — In Clinical practice and documentation, Nabla versus Control on Supportive work environment (Mini-Z 2.0), at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10_main | main | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Supportive work environment | Unadjusted linear regression model of absolute change from baseline |  |  |  |  |  |  |  | 1.55 | 1.55 | difference_in_differences | Score change |  | [0.59, 2.51] |  |  |  |  | p. 6 ✓ “Supportive work environment \| 1.51 \| 0.55 to 2.47 \| 1.55 \| 0.59 to 2.51 \|” |  |

*Why est_10_main is the main estimate:* Secondary survey outcome reported in the main results table.

### est_11 — In Clinical practice and documentation, DAX versus Control on Work pace and EMR stress (Mini-Z 2.0), at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11_main | main | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Work pace and EMR stress | Unadjusted linear regression model of absolute change from baseline |  |  |  |  |  |  |  | 1.41 | 1.41 | difference_in_differences | Score change |  | [0.38, 2.43] |  |  |  |  | p. 6 ✓ “Work pace and EMR stress \| 1.41 \| 0.38 to 2.43 \| 1.20 \| 0.18 to 2.23 \|” |  |

*Why est_11_main is the main estimate:* Secondary survey outcome reported in the main results table.

### est_12 — In Clinical practice and documentation, Nabla versus Control on Work pace and EMR stress (Mini-Z 2.0), at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12_main | main | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Work pace and EMR stress | Unadjusted linear regression model of absolute change from baseline |  |  |  |  |  |  |  | 1.20 | 1.2 | difference_in_differences | Score change |  | [0.18, 2.23] |  |  |  |  | p. 6 ✓ “Work pace and EMR stress \| 1.41 \| 0.38 to 2.43 \| 1.20 \| 0.18 to 2.23 \|” |  |

*Why est_12_main is the main estimate:* Secondary survey outcome reported in the main results table.

### est_13 — In Clinical practice and documentation, DAX versus Control on Composite (Mini-Z 2.0), at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13_main | main | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Composite | Unadjusted linear regression model of absolute change from baseline |  |  |  |  |  |  |  | 2.83 | 2.83 | difference_in_differences | Score change |  | [1.28, 4.37] |  |  |  |  | p. 6 ✓ “Composite \| 2.83 \| 1.28 to 4.37 \| 2.69 \| 1.14 to 4.23 \|” |  |

*Why est_13_main is the main estimate:* Secondary survey outcome reported in the main results table.

### est_14 — In Clinical practice and documentation, Nabla versus Control on Composite (Mini-Z 2.0), at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14_main | main | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Composite | Unadjusted linear regression model of absolute change from baseline |  |  |  |  |  |  |  | 2.69 | 2.69 | difference_in_differences | Score change |  | [1.14, 4.23] |  |  |  |  | p. 6 ✓ “Composite \| 2.83 \| 1.28 to 4.37 \| 2.69 \| 1.14 to 4.23 \|” |  |

*Why est_14_main is the main estimate:* Secondary survey outcome reported in the main results table.

### est_15 — In Clinical practice and documentation, DAX versus Control on PFI-WE, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15_main | main | Table 2, col DAX vs. Control Difference, row PFI-WE | Unadjusted linear regression model of absolute change from baseline |  |  |  |  |  |  |  | −0.32 | -0.32 | difference_in_differences | Score change |  | [-0.55, -0.08] |  |  |  |  | p. 6 ✓ “PFI-WE \| −0.32 \| −0.55 to −0.08 \| −0.23 \| −0.46 to 0.01 \|” |  |

*Why est_15_main is the main estimate:* Secondary survey outcome reported in the main results table.

### est_16 — In Clinical practice and documentation, Nabla versus Control on PFI-WE, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16_main | main | Table 2, col Nabla vs. Control Difference, row PFI-WE | Unadjusted linear regression model of absolute change from baseline |  |  |  |  |  |  |  | −0.23 | -0.23 | difference_in_differences | Score change |  | [-0.46, 0.01] |  |  |  |  | p. 6 ✓ “PFI-WE \| −0.32 \| −0.55 to −0.08 \| −0.23 \| −0.46 to 0.01 \|” |  |

*Why est_16_main is the main estimate:* Secondary survey outcome reported in the main results table.

### est_17 — In Clinical practice and documentation, DAX versus Control on PTL, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17_main | main | Table 2, col DAX vs. Control Difference, row PTL | Unadjusted linear regression model of absolute change from baseline |  |  |  |  |  |  |  | −39.89 | -39.89 | difference_in_differences | Score change |  | [-71.88, -7.9] |  |  |  |  | p. 6 ✓ “PTL \| −39.89 \| −71.88 to −7.90 \| −31.69 \| −63.79 to 0.42 \|” |  |

*Why est_17_main is the main estimate:* Secondary survey outcome reported in the main results table.

### est_18 — In Clinical practice and documentation, Nabla versus Control on PTL, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18_main | main | Table 2, col Nabla vs. Control Difference, row PTL | Unadjusted linear regression model of absolute change from baseline |  |  |  |  |  |  |  | −31.69 | -31.69 | difference_in_differences | Score change |  | [-63.79, 0.42] |  |  |  |  | p. 6 ✓ “PTL \| −39.89 \| −71.88 to −7.90 \| −31.69 \| −63.79 to 0.42 \|” |  |

*Why est_18_main is the main estimate:* Secondary survey outcome reported in the main results table.

### est_19 — In Clinical practice and documentation, DAX versus Control on Single-item burnout (Binary Mini-Z 2.0), at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19_main | main | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Single-item burnout | Logistic regression model of postintervention responses adjusting for baseline response |  | 3.5 |  |  |  |  |  | 0.78 | 0.78 | ratio | Odds Ratio |  | [0.4, 1.54] |  |  |  |  | p. 6 ✓ “Single-item burnout \| 0.78 \| 0.40 to 1.54 \| 0.67 \| 0.34 to 1.34 \|” |  |

*Why est_19_main is the main estimate:* Secondary survey outcome reported in the main results table.

### est_20 — In Clinical practice and documentation, Nabla versus Control on Single-item burnout (Binary Mini-Z 2.0), at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20_main | main | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Odds Ratio, row Single-item burnout | Logistic regression model of postintervention responses adjusting for baseline response |  | 3.5 |  |  |  |  |  | 0.67 | 0.67 | ratio | Odds Ratio |  | [0.34, 1.34] |  |  |  |  | p. 6 ✓ “Single-item burnout \| 0.78 \| 0.40 to 1.54 \| 0.67 \| 0.34 to 1.34 \|” |  |

*Why est_20_main is the main estimate:* Secondary survey outcome reported in the main results table.

### est_21 — In Clinical practice and documentation, DAX versus Control on Supportive work environment (Binary Mini-Z 2.0), at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21_main | main | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Supportive work environment | Logistic regression model of postintervention responses adjusting for baseline response |  |  |  |  |  |  |  | 1.87 | 1.87 | ratio | Odds Ratio |  | [0.83, 4.23] |  |  |  |  | p. 6 ✓ “Supportive work environment \| 1.51 \| 0.55 to 2.47 \| 1.55 \| 0.59 to 2.51 \|” |  |

*Why est_21_main is the main estimate:* Secondary survey outcome reported in the main results table.

### est_22 — In Clinical practice and documentation, Nabla versus Control on Supportive work environment (Binary Mini-Z 2.0), at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22_main | main | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Odds Ratio, row Supportive work environment | Logistic regression model of postintervention responses adjusting for baseline response |  |  |  |  |  |  |  | 1.84 | 1.84 | ratio | Odds Ratio |  | [0.82, 4.14] |  |  |  |  | p. 6 ✓ “Supportive work environment \| 1.51 \| 0.55 to 2.47 \| 1.55 \| 0.59 to 2.51 \|” |  |

*Why est_22_main is the main estimate:* Secondary survey outcome reported in the main results table.

### est_23 — In Clinical practice and documentation, DAX versus Control on Work pace and EMR stress (Binary Mini-Z 2.0), at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23_main | main | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Work pace and EMR stress | Logistic regression model of postintervention responses adjusting for baseline response |  |  |  |  |  |  |  | 1.90 | 1.9 | ratio | Odds Ratio |  | [0.17, 21.54] |  |  |  |  | p. 6 ✓ “Work pace and EMR stress \| 1.41 \| 0.38 to 2.43 \| 1.20 \| 0.18 to 2.23 \|” |  |

*Why est_23_main is the main estimate:* Secondary survey outcome reported in the main results table.

### est_24 — In Clinical practice and documentation, Nabla versus Control on Work pace and EMR stress (Binary Mini-Z 2.0), at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24_main | main | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Odds Ratio, row Work pace and EMR stress | Logistic regression model of postintervention responses adjusting for baseline response |  |  |  |  |  |  |  | 1.87 | 1.87 | ratio | Odds Ratio |  | [0.17, 21.19] |  |  |  |  | p. 6 ✓ “Work pace and EMR stress \| 1.41 \| 0.38 to 2.43 \| 1.20 \| 0.18 to 2.23 \|” |  |

*Why est_24_main is the main estimate:* Secondary survey outcome reported in the main results table.

### est_25 — In Clinical practice and documentation, DAX versus Control on Composite — joyful Workplace (Binary Mini-Z 2.0), at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25_main | main | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Composite — joyful Workplace | Logistic regression model of postintervention responses adjusting for baseline response |  |  |  |  |  |  |  | 1.64 | 1.64 | ratio | Odds Ratio |  | [0.38, 7.14] |  |  |  |  | p. 6 ✓ “Composite — joyful Workplace \| 1.64 \| 0.38 to 7.14 \| 1.50 \| 0.35 to 6.45 \|” |  |

*Why est_25_main is the main estimate:* Secondary survey outcome reported in the main results table.

### est_26 — In Clinical practice and documentation, Nabla versus Control on Composite — joyful Workplace (Binary Mini-Z 2.0), at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26_main | main | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Odds Ratio, row Composite — joyful Workplace | Logistic regression model of postintervention responses adjusting for baseline response |  |  |  |  |  |  |  | 1.50 | 1.5 | ratio | Odds Ratio |  | [0.35, 6.45] |  |  |  |  | p. 6 ✓ “Composite — joyful Workplace \| 1.64 \| 0.38 to 7.14 \| 1.50 \| 0.35 to 6.45 \|” |  |

*Why est_26_main is the main estimate:* Secondary survey outcome reported in the main results table.

### est_27 — In Clinical practice and documentation, DAX versus Nabla on Clinically significant inaccuracy frequency, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27_main | main | Table 3, panel Inaccuracies and bias†, row In the last 2 months, how often did an ambient scribe-generated note contain at least one clinically significant inaccuracy (e.g., hallucination, omission, or addition)? | Unadjusted poststudy survey response means | 65 | 2.8 | 1.0 | 65 | 2.7 | 1.1 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “In the last 2 months, how often did an ambient scribe-generated note contain at least one clinically significant inaccuracy (e.g., hallucination, omission, or addition)?” |  |

*Why est_27_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_28 — In Clinical practice and documentation, DAX versus Nabla on Bias frequency, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28_main | main | Table 3, panel Inaccuracies and bias†, row In the last 2 months, how often did an ambient scribe-generated note contain bias (e.g., unfair or skewed perspectives)? | Unadjusted poststudy survey response means | 65 | 1.7 | 0.9 | 65 | 1.6 | 0.9 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “In the last 2 months, how often did an ambient scribe-generated note contain bias (e.g., unfair or skewed perspectives)?” |  |

*Why est_28_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_29 — In Clinical practice and documentation, DAX versus Nabla on Used tool as often as I could, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29_main | main | Table 3, panel Usability‡, row I used the tool as often as I could. | Unadjusted poststudy survey response means | 65 | 3.6 | 1.4 | 65 | 3.8 | 1.4 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “I used the tool as often as I could.” |  |

*Why est_29_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_30 — In Clinical practice and documentation, DAX versus Nabla on Easy to learn, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30_main | main | Table 3, panel Usability‡, row The tool was easy to learn. | Unadjusted poststudy survey response means | 65 | 4.1 | 0.9 | 65 | 4.2 | 1.1 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool was easy to learn.” |  |

*Why est_30_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_31 — In Clinical practice and documentation, DAX versus Nabla on Easy to use, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31_main | main | Table 3, panel Usability‡, row The tool was easy to use. | Unadjusted poststudy survey response means | 65 | 3.9 | 1.0 | 65 | 4.2 | 1.1 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool was easy to use.” |  |

*Why est_31_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_32 — In Clinical practice and documentation, DAX versus Nabla on Decreased time working on notes in clinic, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32_main | main | Table 3, panel Usability‡, row The tool decreased the time I typically spend working on notes in the clinic. | Unadjusted poststudy survey response means | 65 | 3.5 | 1.2 | 65 | 3.7 | 1.3 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool decreased the time I typically spend working on notes in the clinic.” |  |

*Why est_32_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_33 — In Clinical practice and documentation, DAX versus Nabla on Decreased time in EHR outside of work hours, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_33_main | main | Table 3, panel Usability‡, row The tool decreased the time I typically spend in the EHR outside of work hours. | Unadjusted poststudy survey response means | 65 | 3.4 | 1.2 | 65 | 3.6 | 1.4 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool decreased the time I typically spend in the EHR outside of work hours.” |  |

*Why est_33_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_34 — In Clinical practice and documentation, DAX versus Nabla on Decreased time to close patient encounters, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34_main | main | Table 3, panel Usability‡, row The tool decreased the time it typically takes me to close patient encounters. | Unadjusted poststudy survey response means | 65 | 3.4 | 1.3 | 65 | 3.8 | 1.3 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool decreased the time it typically takes me to close patient encounters.” |  |

*Why est_34_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_35 — In Clinical practice and documentation, DAX versus Nabla on Suited for documentation needs of specialty, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35_main | main | Table 3, panel Usability‡, row The tool is suited for the documentation needs of my specialty. | Unadjusted poststudy survey response means | 65 | 3.2 | 1.3 | 65 | 3.6 | 1.3 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool is suited for the documentation needs of my specialty.” |  |

*Why est_35_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_36 — In Clinical practice and documentation, DAX versus Nabla on Could see myself using the tool in the future, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36_main | main | Table 3, panel Usability‡, row I could see myself using the tool in the future. | Unadjusted poststudy survey response means | 65 | 3.8 | 1.3 | 65 | 4.1 | 1.1 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “I could see myself using the tool in the future.” |  |

*Why est_36_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_37 — In Clinical practice and documentation, DAX versus Nabla on Generated notes at least as good as my own, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37_main | main | Table 3, panel Usability‡, row The tool generated notes at least as good as my own. | Unadjusted poststudy survey response means | 65 | 2.9 | 1.3 | 65 | 3.4 | 1.4 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool generated notes at least as good as my own.” | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral” (DAX=3.4 [95% CI, 3.1 to 3.7]; Nabla=2.9 [95% CI, 2.6 to 3.2]).” |

*Why est_37_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_38 — In Clinical practice and documentation, DAX versus Nabla on Allowed me to engage more with patients, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38_main | main | Table 3, panel Usability‡, row The tool allowed me to engage more with my patients. | Unadjusted poststudy survey response means | 65 | 3.8 | 1.1 | 65 | 4.2 | 1.0 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool allowed me to engage more with my patients.” |  |

*Why est_38_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_39 — In Clinical practice and documentation, DAX versus Nabla on Patients were generally okay with use, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_39_main | main | Table 3, panel Usability‡, row Patients were generally okay with the use of the tool. | Unadjusted poststudy survey response means | 65 | 4.4 | 0.9 | 65 | 4.4 | 0.9 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Patients were generally okay with the use of the tool.” |  |

*Why est_39_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_40 — In Clinical practice and documentation, DAX versus Nabla on Percentage of patients who declined use, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_40_main | main | Table 3, panel Usability‡, row Estimate the percentage of patients who declined use of this tool.§ | Unadjusted poststudy survey response means | 65 | 7.2 | 15.1 | 65 | 6.4 | 12.1 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Estimate the percentage of patients who declined use of this tool.§” |  |

*Why est_40_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_41 — In Clinical practice and documentation, DAX versus Nabla on Omission reports, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41_main | main | Table 4, row Omission | Unadjusted open-text survey response categorization counts | 25 | 8 |  | 26 | 4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Omission” |  |

*Why est_41_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_42 — In Clinical practice and documentation, DAX versus Nabla on Structure/content issue reports, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_42_main | main | Table 4, row Structure/content | Unadjusted open-text survey response categorization counts | 25 | 4 |  | 26 | 7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Structure/content” |  |

*Why est_42_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_43 — In Clinical practice and documentation, DAX versus Nabla on Pronoun resolution error reports, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_43_main | main | Table 4, row Pronoun resolution | Unadjusted open-text survey response categorization counts | 25 | 0 |  | 26 | 8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Pronoun resolution” |  |

*Why est_43_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_44 — In Clinical practice and documentation, DAX versus Nabla on Affirmation/negation detection error reports, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_44_main | main | Table 4, row Affirmation/negation detection | Unadjusted open-text survey response categorization counts | 25 | 4 |  | 26 | 0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Affirmation/negation detection” |  |

*Why est_44_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_45 — In Clinical practice and documentation, DAX versus Nabla on Speech recognition error reports, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_45_main | main | Table 4, row Speech recognition | Unadjusted open-text survey response categorization counts | 25 | 2 |  | 26 | 1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Speech recognition” |  |

*Why est_45_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_46 — In Clinical practice and documentation, DAX versus Nabla on Salience issue reports, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_46_main | main | Table 4, row Salience | Unadjusted open-text survey response categorization counts | 25 | 1 |  | 26 | 2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Salience” |  |

*Why est_46_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_47 — In Clinical practice and documentation, DAX versus Nabla on Clinical attribution error reports, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_47_main | main | Table 4, row Clinical attribution | Unadjusted open-text survey response categorization counts | 25 | 2 |  | 26 | 0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Clinical attribution” |  |

*Why est_47_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_48 — In Clinical practice and documentation, DAX versus Nabla on Hallucination reports, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_48_main | main | Table 4, row Hallucination | Unadjusted open-text survey response categorization counts | 25 | 1 |  | 26 | 1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Hallucination” |  |

*Why est_48_main is the main estimate:* Main survey outcome comparing the two AI tools.

### est_49 — In Clinical practice and documentation, DAX versus Nabla on Speaker attribution error reports, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_49_main | main | Table 4, row Speaker attribution | Unadjusted open-text survey response categorization counts | 25 | 2 |  | 26 | 0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Speaker attribution” |  |

*Why est_49_main is the main estimate:* Main survey outcome comparing the two AI tools.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "field_rct" (p. 8 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data", "worker_household_survey", "private_admin_data"] (p. 3 ✓) |
| period_start_year | 2024 (p. 2 ✓) |
| period_start_month | 11 |
| period_end_year | 2025 (p. 2 ✓) |
| period_end_month | 1 |
| sample_size | 238 (p. 2 ✓) |
| preregistered | "yes" (p. 2 ✓) |
| preregistration_id | "NCT06792890" (p. 2 ✓) |
| also_reported_in | null |
| incentivized | "not_stated" (p. 2 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study evaluates two AI scribes (DAX and Nabla) compared to a control group on documentation time and burnout metrics in clinical practice." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "clinical documentation and practice" |
| task_label | "writing_editing" (p. 3 ✓) |
| soc_major_group | "29" (p. 5 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "co_present" (p. 3 ✓) |
| task_notes | "Physicians saw patients and documented the clinical encounters with or without ambient AI scribes." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "Physicians representing 14 specialties" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 80 (p. 2 ✓) |
| arm_description | "Contemporaneous control group continuing standard documentation without an AI scribe" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "DAX" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "Physicians representing 14 specialties" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 79 (p. 2 ✓) |
| arm_description | "Microsoft DAX Copilot version 2.0" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "Microsoft DAX Copilot version 2.0" (p. 3 ✓) |
| ai_role | "human_review" (p. 3 ✓) |
| ai_use_required | "optional" (p. 9 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Nabla" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "Physicians representing 14 specialties" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 79 (p. 2 ✓) |
| arm_description | "Nabla version 1.5" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "Nabla version 1.5" (p. 3 ✓) |
| ai_role | "human_review" (p. 3 ✓) |
| ai_use_required | "optional" (p. 9 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 85 result row(s) (36 reference-arm rows, 85 marked main). Quotes found: 191/191.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Time in notes per note | full sample | second intervention month (December) | reference | ✓ |  | 5.37 |  |  |  |  | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time in notes per note† |
| T1 | T1 | C | Time in notes per note | full sample | second intervention month (December) | main | ✓ |  |  |  | −0.02 |  | 0.66 | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time in notes per note† |
| T1 | T2 | C | Time in notes per note | full sample | second intervention month (December) | main | ✓ |  |  |  | −0.10 |  | 0.02 | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time in notes per note† |
| T1 | C |  | Time in notes per note | full sample | first intervention month (November) | reference | ✓ |  | 5.37 |  |  |  |  | text |
| T1 | T1 | C | Time in notes per note | full sample | first intervention month (November) | main | ✓ |  |  |  | −0.0% |  |  | text |
| T1 | T2 | C | Time in notes per note | full sample | first intervention month (November) | main | ✓ |  |  |  | −5.0% |  |  | text |
| T1 | C |  | Time on unscheduled days | full sample | second intervention month (December) | reference | ✓ |  |  |  |  |  |  | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time on unscheduled days |
| T1 | T1 | C | Time on unscheduled days | full sample | second intervention month (December) | main | ✓ |  |  |  | 0.14 |  |  | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time on unscheduled days |
| T1 | T2 | C | Time on unscheduled days | full sample | second intervention month (December) | main | ✓ |  |  |  | 0.06 |  |  | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time on unscheduled days |
| T1 | C |  | Time outside scheduled hours | full sample | second intervention month (December) | reference | ✓ |  |  |  |  |  |  | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time outside scheduled hours |
| T1 | T1 | C | Time outside scheduled hours | full sample | second intervention month (December) | main | ✓ |  |  |  | 0.09 |  |  | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time outside scheduled hours |
| T1 | T2 | C | Time outside scheduled hours | full sample | second intervention month (December) | main | ✓ |  |  |  | 0.08 |  |  | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time outside scheduled hours |
| T1 | C |  | Supportive work environment (Mini-Z 2.0) | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Supportive work environment |
| T1 | T1 | C | Supportive work environment (Mini-Z 2.0) | full sample | postintervention | main | ✓ |  |  |  | 1.51 |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Supportive work environment |
| T1 | T2 | C | Supportive work environment (Mini-Z 2.0) | full sample | postintervention | main | ✓ |  |  |  | 1.55 |  |  | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Supportive work environment |
| T1 | C |  | Work pace and EMR stress (Mini-Z 2.0) | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Work pace and EMR stress |
| T1 | T1 | C | Work pace and EMR stress (Mini-Z 2.0) | full sample | postintervention | main | ✓ |  |  |  | 1.41 |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Work pace and EMR stress |
| T1 | T2 | C | Work pace and EMR stress (Mini-Z 2.0) | full sample | postintervention | main | ✓ |  |  |  | 1.20 |  |  | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Work pace and EMR stress |
| T1 | C |  | Composite (Mini-Z 2.0) | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Composite |
| T1 | T1 | C | Composite (Mini-Z 2.0) | full sample | postintervention | main | ✓ |  |  |  | 2.83 |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Composite |
| T1 | T2 | C | Composite (Mini-Z 2.0) | full sample | postintervention | main | ✓ |  |  |  | 2.69 |  |  | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Composite |
| T1 | C |  | PFI-WE | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, col DAX vs. Control Difference, row PFI-WE |
| T1 | T1 | C | PFI-WE | full sample | postintervention | main | ✓ |  |  |  | −0.32 |  |  | Table 2, col DAX vs. Control Difference, row PFI-WE |
| T1 | T2 | C | PFI-WE | full sample | postintervention | main | ✓ |  |  |  | −0.23 |  |  | Table 2, col Nabla vs. Control Difference, row PFI-WE |
| T1 | C |  | PTL | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, col DAX vs. Control Difference, row PTL |
| T1 | T1 | C | PTL | full sample | postintervention | main | ✓ |  |  |  | −39.89 |  |  | Table 2, col DAX vs. Control Difference, row PTL |
| T1 | T2 | C | PTL | full sample | postintervention | main | ✓ |  |  |  | −31.69 |  |  | Table 2, col Nabla vs. Control Difference, row PTL |
| T1 | C |  | Single-item burnout (Binary Mini-Z 2.0) | full sample | postintervention | reference | ✓ |  | 3.5 |  |  |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Single-item burnout |
| T1 | T1 | C | Single-item burnout (Binary Mini-Z 2.0) | full sample | postintervention | main | ✓ |  |  |  | 0.78 |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Single-item burnout |
| T1 | T2 | C | Single-item burnout (Binary Mini-Z 2.0) | full sample | postintervention | main | ✓ |  |  |  | 0.67 |  |  | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Odds Ratio, row Single-item burnout |
| T1 | C |  | Supportive work environment (Binary Mini-Z 2.0) | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Supportive work environment |
| T1 | T1 | C | Supportive work environment (Binary Mini-Z 2.0) | full sample | postintervention | main | ✓ |  |  |  | 1.87 |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Supportive work environment |
| T1 | T2 | C | Supportive work environment (Binary Mini-Z 2.0) | full sample | postintervention | main | ✓ |  |  |  | 1.84 |  |  | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Odds Ratio, row Supportive work environment |
| T1 | C |  | Work pace and EMR stress (Binary Mini-Z 2.0) | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Work pace and EMR stress |
| T1 | T1 | C | Work pace and EMR stress (Binary Mini-Z 2.0) | full sample | postintervention | main | ✓ |  |  |  | 1.90 |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Work pace and EMR stress |
| T1 | T2 | C | Work pace and EMR stress (Binary Mini-Z 2.0) | full sample | postintervention | main | ✓ |  |  |  | 1.87 |  |  | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Odds Ratio, row Work pace and EMR stress |
| T1 | C |  | Composite — joyful Workplace (Binary Mini-Z 2.0) | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Composite — joyful Workplace |
| T1 | T1 | C | Composite — joyful Workplace (Binary Mini-Z 2.0) | full sample | postintervention | main | ✓ |  |  |  | 1.64 |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Composite — joyful Workplace |
| T1 | T2 | C | Composite — joyful Workplace (Binary Mini-Z 2.0) | full sample | postintervention | main | ✓ |  |  |  | 1.50 |  |  | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Odds Ratio, row Composite — joyful Workplace |
| T1 | T2 |  | Clinically significant inaccuracy frequency | full sample | postintervention | reference | ✓ | 65 | 2.8 | 1.0 |  |  |  | Table 3, panel Inaccuracies and bias†, row In the last 2 months, how often did an ambient scribe-generated note contain at least one clinically significant inaccuracy (e.g., hallucination, omission, or addition)? |
| T1 | T1 | T2 | Clinically significant inaccuracy frequency | full sample | postintervention | main | ✓ | 65 | 2.7 | 1.1 |  |  |  | Table 3, panel Inaccuracies and bias†, row In the last 2 months, how often did an ambient scribe-generated note contain at least one clinically significant inaccuracy (e.g., hallucination, omission, or addition)? |
| T1 | T2 |  | Bias frequency | full sample | postintervention | reference | ✓ | 65 | 1.7 | 0.9 |  |  |  | Table 3, panel Inaccuracies and bias†, row In the last 2 months, how often did an ambient scribe-generated note contain bias (e.g., unfair or skewed perspectives)? |
| T1 | T1 | T2 | Bias frequency | full sample | postintervention | main | ✓ | 65 | 1.6 | 0.9 |  |  |  | Table 3, panel Inaccuracies and bias†, row In the last 2 months, how often did an ambient scribe-generated note contain bias (e.g., unfair or skewed perspectives)? |
| T1 | T2 |  | Used tool as often as I could | full sample | postintervention | reference | ✓ | 65 | 3.6 | 1.4 |  |  |  | Table 3, panel Usability‡, row I used the tool as often as I could. |
| T1 | T1 | T2 | Used tool as often as I could | full sample | postintervention | main | ✓ | 65 | 3.8 | 1.4 |  |  |  | Table 3, panel Usability‡, row I used the tool as often as I could. |
| T1 | T2 |  | Easy to learn | full sample | postintervention | reference | ✓ | 65 | 4.1 | 0.9 |  |  |  | Table 3, panel Usability‡, row The tool was easy to learn. |
| T1 | T1 | T2 | Easy to learn | full sample | postintervention | main | ✓ | 65 | 4.2 | 1.1 |  |  |  | Table 3, panel Usability‡, row The tool was easy to learn. |
| T1 | T2 |  | Easy to use | full sample | postintervention | reference | ✓ | 65 | 3.9 | 1.0 |  |  |  | Table 3, panel Usability‡, row The tool was easy to use. |
| T1 | T1 | T2 | Easy to use | full sample | postintervention | main | ✓ | 65 | 4.2 | 1.1 |  |  |  | Table 3, panel Usability‡, row The tool was easy to use. |
| T1 | T2 |  | Decreased time working on notes in clinic | full sample | postintervention | reference | ✓ | 65 | 3.5 | 1.2 |  |  |  | Table 3, panel Usability‡, row The tool decreased the time I typically spend working on notes in the clinic. |
| T1 | T1 | T2 | Decreased time working on notes in clinic | full sample | postintervention | main | ✓ | 65 | 3.7 | 1.3 |  |  |  | Table 3, panel Usability‡, row The tool decreased the time I typically spend working on notes in the clinic. |
| T1 | T2 |  | Decreased time in EHR outside of work hours | full sample | postintervention | reference | ✓ | 65 | 3.4 | 1.2 |  |  |  | Table 3, panel Usability‡, row The tool decreased the time I typically spend in the EHR outside of work hours. |
| T1 | T1 | T2 | Decreased time in EHR outside of work hours | full sample | postintervention | main | ✓ | 65 | 3.6 | 1.4 |  |  |  | Table 3, panel Usability‡, row The tool decreased the time I typically spend in the EHR outside of work hours. |
| T1 | T2 |  | Decreased time to close patient encounters | full sample | postintervention | reference | ✓ | 65 | 3.4 | 1.3 |  |  |  | Table 3, panel Usability‡, row The tool decreased the time it typically takes me to close patient encounters. |
| T1 | T1 | T2 | Decreased time to close patient encounters | full sample | postintervention | main | ✓ | 65 | 3.8 | 1.3 |  |  |  | Table 3, panel Usability‡, row The tool decreased the time it typically takes me to close patient encounters. |
| T1 | T2 |  | Suited for documentation needs of specialty | full sample | postintervention | reference | ✓ | 65 | 3.2 | 1.3 |  |  |  | Table 3, panel Usability‡, row The tool is suited for the documentation needs of my specialty. |
| T1 | T1 | T2 | Suited for documentation needs of specialty | full sample | postintervention | main | ✓ | 65 | 3.6 | 1.3 |  |  |  | Table 3, panel Usability‡, row The tool is suited for the documentation needs of my specialty. |
| T1 | T2 |  | Could see myself using the tool in the future | full sample | postintervention | reference | ✓ | 65 | 3.8 | 1.3 |  |  |  | Table 3, panel Usability‡, row I could see myself using the tool in the future. |
| T1 | T1 | T2 | Could see myself using the tool in the future | full sample | postintervention | main | ✓ | 65 | 4.1 | 1.1 |  |  |  | Table 3, panel Usability‡, row I could see myself using the tool in the future. |
| T1 | T2 |  | Generated notes at least as good as my own | full sample | postintervention | reference | ✓ | 65 | 2.9 | 1.3 |  |  |  | Table 3, panel Usability‡, row The tool generated notes at least as good as my own. |
| T1 | T1 | T2 | Generated notes at least as good as my own | full sample | postintervention | main | ✓ | 65 | 3.4 | 1.4 |  |  |  | Table 3, panel Usability‡, row The tool generated notes at least as good as my own. |
| T1 | T2 |  | Allowed me to engage more with patients | full sample | postintervention | reference | ✓ | 65 | 3.8 | 1.1 |  |  |  | Table 3, panel Usability‡, row The tool allowed me to engage more with my patients. |
| T1 | T1 | T2 | Allowed me to engage more with patients | full sample | postintervention | main | ✓ | 65 | 4.2 | 1.0 |  |  |  | Table 3, panel Usability‡, row The tool allowed me to engage more with my patients. |
| T1 | T2 |  | Patients were generally okay with use | full sample | postintervention | reference | ✓ | 65 | 4.4 | 0.9 |  |  |  | Table 3, panel Usability‡, row Patients were generally okay with the use of the tool. |
| T1 | T1 | T2 | Patients were generally okay with use | full sample | postintervention | main | ✓ | 65 | 4.4 | 0.9 |  |  |  | Table 3, panel Usability‡, row Patients were generally okay with the use of the tool. |
| T1 | T2 |  | Percentage of patients who declined use | full sample | postintervention | reference | ✓ | 65 | 7.2 | 15.1 |  |  |  | Table 3, panel Usability‡, row Estimate the percentage of patients who declined use of this tool.§ |
| T1 | T1 | T2 | Percentage of patients who declined use | full sample | postintervention | main | ✓ | 65 | 6.4 | 12.1 |  |  |  | Table 3, panel Usability‡, row Estimate the percentage of patients who declined use of this tool.§ |
| T1 | T2 |  | Omission reports | full sample | postintervention | reference | ✓ | 25 | 8 |  |  |  |  | Table 4, row Omission |
| T1 | T1 | T2 | Omission reports | full sample | postintervention | main | ✓ | 26 | 4 |  |  |  |  | Table 4, row Omission |
| T1 | T2 |  | Structure/content issue reports | full sample | postintervention | reference | ✓ | 25 | 4 |  |  |  |  | Table 4, row Structure/content |
| T1 | T1 | T2 | Structure/content issue reports | full sample | postintervention | main | ✓ | 26 | 7 |  |  |  |  | Table 4, row Structure/content |
| T1 | T2 |  | Pronoun resolution error reports | full sample | postintervention | reference | ✓ | 25 | 0 |  |  |  |  | Table 4, row Pronoun resolution |
| T1 | T1 | T2 | Pronoun resolution error reports | full sample | postintervention | main | ✓ | 26 | 8 |  |  |  |  | Table 4, row Pronoun resolution |
| T1 | T2 |  | Affirmation/negation detection error reports | full sample | postintervention | reference | ✓ | 25 | 4 |  |  |  |  | Table 4, row Affirmation/negation detection |
| T1 | T1 | T2 | Affirmation/negation detection error reports | full sample | postintervention | main | ✓ | 26 | 0 |  |  |  |  | Table 4, row Affirmation/negation detection |
| T1 | T2 |  | Speech recognition error reports | full sample | postintervention | reference | ✓ | 25 | 2 |  |  |  |  | Table 4, row Speech recognition |
| T1 | T1 | T2 | Speech recognition error reports | full sample | postintervention | main | ✓ | 26 | 1 |  |  |  |  | Table 4, row Speech recognition |
| T1 | T2 |  | Salience issue reports | full sample | postintervention | reference | ✓ | 25 | 1 |  |  |  |  | Table 4, row Salience |
| T1 | T1 | T2 | Salience issue reports | full sample | postintervention | main | ✓ | 26 | 2 |  |  |  |  | Table 4, row Salience |
| T1 | T2 |  | Clinical attribution error reports | full sample | postintervention | reference | ✓ | 25 | 2 |  |  |  |  | Table 4, row Clinical attribution |
| T1 | T1 | T2 | Clinical attribution error reports | full sample | postintervention | main | ✓ | 26 | 0 |  |  |  |  | Table 4, row Clinical attribution |
| T1 | T2 |  | Hallucination reports | full sample | postintervention | reference | ✓ | 25 | 1 |  |  |  |  | Table 4, row Hallucination |
| T1 | T1 | T2 | Hallucination reports | full sample | postintervention | main | ✓ | 26 | 1 |  |  |  |  | Table 4, row Hallucination |
| T1 | T2 |  | Speaker attribution error reports | full sample | postintervention | reference | ✓ | 25 | 2 |  |  |  |  | Table 4, row Speaker attribution |
| T1 | T1 | T2 | Speaker attribution error reports | full sample | postintervention | main | ✓ | 26 | 0 |  |  |  |  | Table 4, row Speaker attribution |

### Checks: 84 failing, 145 warnings

- **fail** `tasks[0].results[31].effect:effect_value` number_not_in_quote: effect_value = 1.87 does not appear in its quote
- **fail** `tasks[0].results[32].effect:effect_value` number_not_in_quote: effect_value = 1.84 does not appear in its quote
- **fail** `tasks[0].results[34].effect:effect_value` number_not_in_quote: effect_value = 1.9 does not appear in its quote
- **fail** `tasks[0].results[35].effect:effect_value` number_not_in_quote: effect_value = 1.87 does not appear in its quote
- **fail** `tasks[0].results[39].stats:mean` number_not_in_quote: mean = 2.8 does not appear in its quote
- **fail** `tasks[0].results[39].stats:sd` number_not_in_quote: sd = 1.0 does not appear in its quote
- **fail** `tasks[0].results[40].stats:mean` number_not_in_quote: mean = 2.7 does not appear in its quote
- **fail** `tasks[0].results[40].stats:sd` number_not_in_quote: sd = 1.1 does not appear in its quote
- **fail** `tasks[0].results[41].stats:mean` number_not_in_quote: mean = 1.7 does not appear in its quote
- **fail** `tasks[0].results[41].stats:sd` number_not_in_quote: sd = 0.9 does not appear in its quote
- **fail** `tasks[0].results[42].stats:mean` number_not_in_quote: mean = 1.6 does not appear in its quote
- **fail** `tasks[0].results[42].stats:sd` number_not_in_quote: sd = 0.9 does not appear in its quote
- **fail** `tasks[0].results[43].stats:mean` number_not_in_quote: mean = 3.6 does not appear in its quote
- **fail** `tasks[0].results[43].stats:sd` number_not_in_quote: sd = 1.4 does not appear in its quote
- **fail** `tasks[0].results[44].stats:mean` number_not_in_quote: mean = 3.8 does not appear in its quote
- **fail** `tasks[0].results[44].stats:sd` number_not_in_quote: sd = 1.4 does not appear in its quote
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = 4.1 does not appear in its quote
- **fail** `tasks[0].results[45].stats:sd` number_not_in_quote: sd = 0.9 does not appear in its quote
- **fail** `tasks[0].results[46].stats:mean` number_not_in_quote: mean = 4.2 does not appear in its quote
- **fail** `tasks[0].results[46].stats:sd` number_not_in_quote: sd = 1.1 does not appear in its quote
- **fail** `tasks[0].results[47].stats:mean` number_not_in_quote: mean = 3.9 does not appear in its quote
- **fail** `tasks[0].results[47].stats:sd` number_not_in_quote: sd = 1.0 does not appear in its quote
- **fail** `tasks[0].results[48].stats:mean` number_not_in_quote: mean = 4.2 does not appear in its quote
- **fail** `tasks[0].results[48].stats:sd` number_not_in_quote: sd = 1.1 does not appear in its quote
- **fail** `tasks[0].results[49].stats:mean` number_not_in_quote: mean = 3.5 does not appear in its quote
- **fail** `tasks[0].results[49].stats:sd` number_not_in_quote: sd = 1.2 does not appear in its quote
- **fail** `tasks[0].results[50].stats:mean` number_not_in_quote: mean = 3.7 does not appear in its quote
- **fail** `tasks[0].results[50].stats:sd` number_not_in_quote: sd = 1.3 does not appear in its quote
- **fail** `tasks[0].results[51].stats:mean` number_not_in_quote: mean = 3.4 does not appear in its quote
- **fail** `tasks[0].results[51].stats:sd` number_not_in_quote: sd = 1.2 does not appear in its quote
- **fail** `tasks[0].results[52].stats:mean` number_not_in_quote: mean = 3.6 does not appear in its quote
- **fail** `tasks[0].results[52].stats:sd` number_not_in_quote: sd = 1.4 does not appear in its quote
- **fail** `tasks[0].results[53].stats:mean` number_not_in_quote: mean = 3.4 does not appear in its quote
- **fail** `tasks[0].results[53].stats:sd` number_not_in_quote: sd = 1.3 does not appear in its quote
- **fail** `tasks[0].results[54].stats:mean` number_not_in_quote: mean = 3.8 does not appear in its quote
- **fail** `tasks[0].results[54].stats:sd` number_not_in_quote: sd = 1.3 does not appear in its quote
- **fail** `tasks[0].results[55].stats:mean` number_not_in_quote: mean = 3.2 does not appear in its quote
- **fail** `tasks[0].results[55].stats:sd` number_not_in_quote: sd = 1.3 does not appear in its quote
- **fail** `tasks[0].results[56].stats:mean` number_not_in_quote: mean = 3.6 does not appear in its quote
- **fail** `tasks[0].results[56].stats:sd` number_not_in_quote: sd = 1.3 does not appear in its quote
- **fail** `tasks[0].results[57].stats:mean` number_not_in_quote: mean = 3.8 does not appear in its quote
- **fail** `tasks[0].results[57].stats:sd` number_not_in_quote: sd = 1.3 does not appear in its quote
- **fail** `tasks[0].results[58].stats:mean` number_not_in_quote: mean = 4.1 does not appear in its quote
- **fail** `tasks[0].results[58].stats:sd` number_not_in_quote: sd = 1.1 does not appear in its quote
- **fail** `tasks[0].results[59].stats:sd` number_not_in_quote: sd = 1.3 does not appear in its quote
- **fail** `tasks[0].results[60].stats:sd` number_not_in_quote: sd = 1.4 does not appear in its quote
- **fail** `tasks[0].results[61].stats:mean` number_not_in_quote: mean = 3.8 does not appear in its quote
- **fail** `tasks[0].results[61].stats:sd` number_not_in_quote: sd = 1.1 does not appear in its quote
- **fail** `tasks[0].results[62].stats:mean` number_not_in_quote: mean = 4.2 does not appear in its quote
- **fail** `tasks[0].results[62].stats:sd` number_not_in_quote: sd = 1.0 does not appear in its quote
- **fail** `tasks[0].results[63].stats:mean` number_not_in_quote: mean = 4.4 does not appear in its quote
- **fail** `tasks[0].results[63].stats:sd` number_not_in_quote: sd = 0.9 does not appear in its quote
- **fail** `tasks[0].results[64].stats:mean` number_not_in_quote: mean = 4.4 does not appear in its quote
- **fail** `tasks[0].results[64].stats:sd` number_not_in_quote: sd = 0.9 does not appear in its quote
- **fail** `tasks[0].results[65].stats:mean` number_not_in_quote: mean = 7.2 does not appear in its quote
- **fail** `tasks[0].results[65].stats:sd` number_not_in_quote: sd = 15.1 does not appear in its quote
- **fail** `tasks[0].results[66].stats:mean` number_not_in_quote: mean = 6.4 does not appear in its quote
- **fail** `tasks[0].results[66].stats:sd` number_not_in_quote: sd = 12.1 does not appear in its quote
- **fail** `tasks[0].results[67].stats:mean` number_not_in_quote: mean = 8 does not appear in its quote
- **fail** `tasks[0].results[68].stats:mean` number_not_in_quote: mean = 4 does not appear in its quote
- **fail** `tasks[0].results[69].stats:mean` number_not_in_quote: mean = 4 does not appear in its quote
- **fail** `tasks[0].results[70].stats:mean` number_not_in_quote: mean = 7 does not appear in its quote
- **fail** `tasks[0].results[71].stats:mean` number_not_in_quote: mean = 0 does not appear in its quote
- **fail** `tasks[0].results[72].stats:mean` number_not_in_quote: mean = 8 does not appear in its quote
- **fail** `tasks[0].results[73].stats:mean` number_not_in_quote: mean = 4 does not appear in its quote
- **fail** `tasks[0].results[74].stats:mean` number_not_in_quote: mean = 0 does not appear in its quote
- **fail** `tasks[0].results[75].stats:mean` number_not_in_quote: mean = 2 does not appear in its quote
- **fail** `tasks[0].results[76].stats:mean` number_not_in_quote: mean = 1 does not appear in its quote
- **fail** `tasks[0].results[77].stats:mean` number_not_in_quote: mean = 1 does not appear in its quote
- **fail** `tasks[0].results[78].stats:mean` number_not_in_quote: mean = 2 does not appear in its quote
- **fail** `tasks[0].results[79].stats:mean` number_not_in_quote: mean = 2 does not appear in its quote
- **fail** `tasks[0].results[80].stats:mean` number_not_in_quote: mean = 0 does not appear in its quote
- **fail** `tasks[0].results[81].stats:mean` number_not_in_quote: mean = 1 does not appear in its quote
- **fail** `tasks[0].results[82].stats:mean` number_not_in_quote: mean = 1 does not appear in its quote
- **fail** `tasks[0].results[83].stats:mean` number_not_in_quote: mean = 2 does not appear in its quote
- **fail** `tasks[0].results[84].stats:mean` number_not_in_quote: mean = 0 does not appear in its quote
- **fail** `estimates[est_19_main]` source_cell_mismatch: effect 0.78 is not printed in the cited cell “0.40 to 1.54” (Table 2, row “Single-item burnout”, column “DAX vs. Control Odds Ratio”)
- **fail** `estimates[est_20_main]` source_cell_mismatch: effect 0.67 is not printed in the cited cell “0.34 to 1.34” (Table 2, row “Single-item burnout”, column “Nabla vs. Control Odds Ratio”)
- **fail** `estimates[est_21_main]` source_cell_mismatch: effect 1.87 is not printed in the cited cell “0.55 to 2.47” (Table 2, row “Supportive work environment”, column “DAX vs. Control Odds Ratio”)
- **fail** `estimates[est_22_main]` source_cell_mismatch: effect 1.84 is not printed in the cited cell “0.59 to 2.51” (Table 2, row “Supportive work environment”, column “Nabla vs. Control Odds Ratio”)
- **fail** `estimates[est_23_main]` source_cell_mismatch: effect 1.9 is not printed in the cited cell “0.38 to 2.43” (Table 2, row “Work pace and EMR stress”, column “DAX vs. Control Odds Ratio”)
- **fail** `estimates[est_24_main]` source_cell_mismatch: effect 1.87 is not printed in the cited cell “0.18 to 2.23” (Table 2, row “Work pace and EMR stress”, column “Nabla vs. Control Odds Ratio”)
- **fail** `estimates[est_25_main]` source_cell_mismatch: effect 1.64 is not printed in the cited cell “0.38 to 7.14” (Table 2, row “Composite — joyful Workplace”, column “DAX vs. Control Odds Ratio”)
- **fail** `estimates[est_26_main]` source_cell_mismatch: effect 1.5 is not printed in the cited cell “0.35 to 6.45” (Table 2, row “Composite — joyful Workplace”, column “Nabla vs. Control Odds Ratio”)
- **warn** `tasks[0].results[31].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.83 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:ci_high` number_on_page_not_in_quote: ci_high = 4.23 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.82 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:ci_high` number_on_page_not_in_quote: ci_high = 4.14 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:ci_high` number_on_page_not_in_quote: ci_high = 21.54 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:ci_high` number_on_page_not_in_quote: ci_high = 21.19 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[62].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[68].stats:n` number_on_page_not_in_quote: n = 26 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[70].stats:n` number_on_page_not_in_quote: n = 26 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[72].stats:n` number_on_page_not_in_quote: n = 26 is on the cited page but not in the quote
- **warn** `tasks[0].results[73].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[74].stats:n` number_on_page_not_in_quote: n = 26 is on the cited page but not in the quote
- **warn** `tasks[0].results[75].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[76].stats:n` number_on_page_not_in_quote: n = 26 is on the cited page but not in the quote
- **warn** `tasks[0].results[77].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[78].stats:n` number_on_page_not_in_quote: n = 26 is on the cited page but not in the quote
- **warn** `tasks[0].results[79].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[80].stats:n` number_on_page_not_in_quote: n = 26 is on the cited page but not in the quote
- **warn** `tasks[0].results[81].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[82].stats:n` number_on_page_not_in_quote: n = 26 is on the cited page but not in the quote
- **warn** `tasks[0].results[83].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[84].stats:n` number_on_page_not_in_quote: n = 26 is on the cited page but not in the quote
- **warn** `estimates[est_1_main]` number_not_in_source_row: p_value = 0.66 is not in the cited row “Time in notes per note†” nor its SE row
- **warn** `estimates[est_1_main]` number_not_in_source_row: mean_ref = 5.37 is not in the cited row “Time in notes per note†” nor its SE row
- **warn** `estimates[est_2_main]` number_not_in_source_row: mean_ref = 5.37 is not in the cited row “Time in notes per note†” nor its SE row
- **warn** `estimates[est_19_main]` number_not_in_source_row: mean_ref = 3.5 is not in the cited row “Single-item burnout” nor its SE row
- **warn** `estimates[est_20_main]` number_not_in_source_row: mean_ref = 3.5 is not in the cited row “Single-item burnout” nor its SE row
- **warn** `estimates[est_21_main]` number_not_in_source_row: ci_low = 0.83 is not in the cited row “Supportive work environment” nor its SE row
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 35 of 35
- estimands: 49 in both runs, 0 only here, 0 only in r2
- estimates: 49 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 24/24
- design cells over 0 runs and the primary: 41 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('other',) (1)
