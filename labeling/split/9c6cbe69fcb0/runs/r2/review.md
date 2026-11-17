# Split extraction, a trial — Ambient AI Scribes in Clinical Practice: A Randomized Trial (9c6cbe69fcb0)

Four passes run 2026-11-17 05:48 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 94,244 input and 90,323 output tokens, about $1.27. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Clinical documentation | Physicians performed clinical documentation during patient encounters either with their usual practice or assisted by an ambient AI scribe (DAX Copilot or Nabla), and completed pre- and post-study surveys on their experience. | 238 physicians representing 14 specialties | p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups, one provisioned with Microsoft DAX Copilot (N=79) and one provisioned with Nabla (N=79), or to a contemporaneous control group (N=80).” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Usual practice without an ambient AI scribe | Physicians | 80 | p. 2 ✓ “or to a contemporaneous control group (N=80).” | p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups, one provisioned with Microsoft DAX Copilot (N=79) and one provisioned with Nabla (N=79), or to a contemporaneous control group (N=80).” |
| T1 | T1 |  |  | DAX Copilot | Microsoft DAX Copilot version 2.0 ambient AI scribe | Physicians | 79 | p. 2 ✓ “one provisioned with Microsoft DAX Copilot (N=79)” | p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups, one provisioned with Microsoft DAX Copilot (N=79) and one provisioned with Nabla (N=79), or to a contemporaneous control group (N=80).” |
| T2 | T1 |  |  | Nabla | Nabla version 1.5 ambient AI scribe | Physicians | 79 | p. 2 ✓ “and one provisioned with Nabla (N=79)” | p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups, one provisioned with Microsoft DAX Copilot (N=79) and one provisioned with Nabla (N=79), or to a contemporaneous control group (N=80).” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Time in notes per note | % change | down | performance | duration | productivity_time | worker | Epic Signal EHR utilization metric | p. 3 ✓ “The prespecified primary outcome was documentation time, specifically the amount of time spent writing each note, routinely measured by an Epic Signal EHR utilization metric (time-in-note).” |
| O2 | Time on unscheduled days | % change | down | performance | duration | productivity_time | worker | Epic Signal EHR utilization metric | p. 8 ✓ “There were no differences in time spent in the EHR during unscheduled days or time spent in the EHR outside scheduled work hours (Table 2).” |
| O3 | Time outside scheduled hours | % change | down | performance | duration | productivity_time | worker | Epic Signal EHR utilization metric | p. 8 ✓ “There were no differences in time spent in the EHR during unscheduled days or time spent in the EHR outside scheduled work hours (Table 2).” |
| O4 | Mini-Z 2.0: Supportive work environment | score change | up | subjective |  | secondary_outcome | worker | Mini-Z 2.0 survey subscale | p. 4 ✓ “Mini-Z 2.0 to assess burnout, work environment, work pace, and EHR stress (10–50 scale, where lower scores=worse burnout, more stressful workplace).” |
| O5 | Mini-Z 2.0: Work pace and EMR stress | score change | up | subjective |  | secondary_outcome | worker | Mini-Z 2.0 survey subscale | p. 4 ✓ “Mini-Z 2.0 to assess burnout, work environment, work pace, and EHR stress (10–50 scale, where lower scores=worse burnout, more stressful workplace).” |
| O6 | Mini-Z 2.0: Composite | score change | up | subjective |  | secondary_outcome | worker | Mini-Z 2.0 composite score | p. 4 ✓ “Mini-Z 2.0 to assess burnout, work environment, work pace, and EHR stress (10–50 scale, where lower scores=worse burnout, more stressful workplace).” |
| O7 | PFI-WE | score change | down | subjective |  | secondary_outcome | worker | Professional Fulfillment Index — Work Exhaustion survey | p. 4 ✓ “Professional Fulfillment Index — Work Exhaustion (PFI-WE; 0–4 scale, where lower scores=less exhaustion).” |
| O8 | PTL | score change | down | subjective |  | secondary_outcome | worker | Four-item Physician Task Load survey | p. 4 ✓ “Four-item PTL to assess cognitive load related to stress from EHR documentation (0–400 scale, where lower scores=less cognitive load).” |
| O9 | Binary Mini-Z 2.0: Single-item burnout | odds ratio | down | subjective |  | secondary_outcome | worker | Dichotomized Mini-Z 2.0 single-item burnout question | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| O10 | Binary Mini-Z 2.0: Supportive work environment | odds ratio | up | subjective |  | secondary_outcome | worker | Dichotomized Mini-Z 2.0 subscale | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| O11 | Binary Mini-Z 2.0: Work pace and EMR stress | odds ratio | up | subjective |  | secondary_outcome | worker | Dichotomized Mini-Z 2.0 subscale | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| O12 | Binary Mini-Z 2.0: Composite — joyful Workplace | odds ratio | up | subjective |  | secondary_outcome | worker | Dichotomized Mini-Z 2.0 composite | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| O13 | Note inaccuracy frequency | score (1-5) | down | subjective |  | secondary_outcome | worker | Poststudy survey (5-point scale) | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O14 | Note bias frequency | score (1-5) | down | subjective |  | secondary_outcome | worker | Poststudy survey (5-point scale) | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O15 | Used tool as often as possible | score (1-5) | up | subjective |  | adoption_usage | worker | Poststudy survey (5-point Likert) | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O16 | Tool was easy to learn | score (1-5) | up | subjective |  | secondary_outcome | worker | Poststudy survey (5-point Likert) | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O17 | Tool was easy to use | score (1-5) | up | subjective |  | secondary_outcome | worker | Poststudy survey (5-point Likert) | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O18 | Decreased time working on notes in clinic | score (1-5) | up | subjective |  | secondary_outcome | worker | Poststudy survey (5-point Likert) | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O19 | Decreased time in EHR outside work hours | score (1-5) | up | subjective |  | secondary_outcome | worker | Poststudy survey (5-point Likert) | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O20 | Decreased time to close encounters | score (1-5) | up | subjective |  | secondary_outcome | worker | Poststudy survey (5-point Likert) | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O21 | Suited for documentation needs of specialty | score (1-5) | up | subjective |  | secondary_outcome | worker | Poststudy survey (5-point Likert) | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O22 | See myself using tool in future | score (1-5) | up | subjective |  | adoption_usage | worker | Poststudy survey (5-point Likert) | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O23 | Notes at least as good as own | score (1-5) | up | subjective |  | secondary_outcome | worker | Poststudy survey (5-point Likert) | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O24 | Engage more with patients | score (1-5) | up | subjective |  | secondary_outcome | worker | Poststudy survey (5-point Likert) | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O25 | Patients okay with tool | score (1-5) | up | subjective |  | secondary_outcome | worker | Poststudy survey (5-point Likert) | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O26 | Percentage of patients who declined | % | down | subjective |  | secondary_outcome | worker | Poststudy survey (slider 0-100) | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O27 | Scribe usage rate at visits | % | up | behaviour |  | adoption_usage | worker | EHR and platform usage logs | p. 6 ✓ “DAX was used at 8271 of 24,696 (33.5%) of patient visits, whereas Nabla was used at 6981 of 23,653 (29.5%) visits.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | second intervention month | ai_vs_no_ai |  | Table 2 | In clinical documentation, DAX Copilot versus Control on Time in notes per note, for full sample, at second intervention month. | p. 6 ✓ “The reduction in the DAX group did not significantly differ from the control group (−1.7%; 95% CI, −9.4% to +5.9%; P=0.66) (Table 2).” |
| E2 | T1 | T2 vs C | O1 | full sample | second intervention month | ai_vs_no_ai |  | Table 2 | In clinical documentation, Nabla versus Control on Time in notes per note, for full sample, at second intervention month. | p. 6 ✓ “The reduction in the Nabla group was significantly larger than in the con trol group (−9.5% [95% confidence interval” |
| E3 | T1 | T1 vs C | O1 | full sample | first intervention month (November) | ai_vs_no_ai |  |  | In clinical documentation, DAX Copilot versus Control on Time in notes per note, for full sample, at first intervention month (November). | p. 6 ✓ “Although not statistically significant in a month-to-month comparison, reductions in November (Nabla=−5.0% [95% CI, −12.7% to +2.7%]; DAX=−0.0% [95% CI, −7.6% to +7.7%]) were smaller than in December.” |
| E4 | T1 | T2 vs C | O1 | full sample | first intervention month (November) | ai_vs_no_ai |  |  | In clinical documentation, Nabla versus Control on Time in notes per note, for full sample, at first intervention month (November). | p. 6 ✓ “Although not statistically significant in a month-to-month comparison, reductions in November (Nabla=−5.0% [95% CI, −12.7% to +2.7%]; DAX=−0.0% [95% CI, −7.6% to +7.7%]) were smaller than in December.” |
| E5 | T1 | T1 vs C | O2 | full sample | second intervention month | ai_vs_no_ai |  | Table 2 | In clinical documentation, DAX Copilot versus Control on Time on unscheduled days, for full sample, at second intervention month. | p. 8 ✓ “There were no differences in time spent in the EHR during unscheduled days or time spent in the EHR outside scheduled work hours (Table 2).” |
| E6 | T1 | T2 vs C | O2 | full sample | second intervention month | ai_vs_no_ai |  | Table 2 | In clinical documentation, Nabla versus Control on Time on unscheduled days, for full sample, at second intervention month. | p. 8 ✓ “There were no differences in time spent in the EHR during unscheduled days or time spent in the EHR outside scheduled work hours (Table 2).” |
| E7 | T1 | T1 vs C | O3 | full sample | second intervention month | ai_vs_no_ai |  | Table 2 | In clinical documentation, DAX Copilot versus Control on Time outside scheduled hours, for full sample, at second intervention month. | p. 8 ✓ “There were no differences in time spent in the EHR during unscheduled days or time spent in the EHR outside scheduled work hours (Table 2).” |
| E8 | T1 | T2 vs C | O3 | full sample | second intervention month | ai_vs_no_ai |  | Table 2 | In clinical documentation, Nabla versus Control on Time outside scheduled hours, for full sample, at second intervention month. | p. 8 ✓ “There were no differences in time spent in the EHR during unscheduled days or time spent in the EHR outside scheduled work hours (Table 2).” |
| E9 | T1 | T1 vs C | O4 | full sample | poststudy | ai_vs_no_ai |  | Table 2 | In clinical documentation, DAX Copilot versus Control on Mini-Z 2.0: Supportive work environment, for full sample, at poststudy. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control (Table 2).” |
| E10 | T1 | T2 vs C | O4 | full sample | poststudy | ai_vs_no_ai |  | Table 2 | In clinical documentation, Nabla versus Control on Mini-Z 2.0: Supportive work environment, for full sample, at poststudy. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control (Table 2).” |
| E11 | T1 | T1 vs C | O5 | full sample | poststudy | ai_vs_no_ai |  | Table 2 | In clinical documentation, DAX Copilot versus Control on Mini-Z 2.0: Work pace and EMR stress, for full sample, at poststudy. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control (Table 2).” |
| E12 | T1 | T2 vs C | O5 | full sample | poststudy | ai_vs_no_ai |  | Table 2 | In clinical documentation, Nabla versus Control on Mini-Z 2.0: Work pace and EMR stress, for full sample, at poststudy. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control (Table 2).” |
| E13 | T1 | T1 vs C | O6 | full sample | poststudy | ai_vs_no_ai |  | Table 2 | In clinical documentation, DAX Copilot versus Control on Mini-Z 2.0: Composite, for full sample, at poststudy. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control (Table 2).” |
| E14 | T1 | T2 vs C | O6 | full sample | poststudy | ai_vs_no_ai |  | Table 2 | In clinical documentation, Nabla versus Control on Mini-Z 2.0: Composite, for full sample, at poststudy. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control (Table 2).” |
| E15 | T1 | T1 vs C | O7 | full sample | poststudy | ai_vs_no_ai |  | Table 2 | In clinical documentation, DAX Copilot versus Control on PFI-WE, for full sample, at poststudy. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control (Table 2).” |
| E16 | T1 | T2 vs C | O7 | full sample | poststudy | ai_vs_no_ai |  | Table 2 | In clinical documentation, Nabla versus Control on PFI-WE, for full sample, at poststudy. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control (Table 2).” |
| E17 | T1 | T1 vs C | O8 | full sample | poststudy | ai_vs_no_ai |  | Table 2 | In clinical documentation, DAX Copilot versus Control on PTL, for full sample, at poststudy. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control (Table 2).” |
| E18 | T1 | T2 vs C | O8 | full sample | poststudy | ai_vs_no_ai |  | Table 2 | In clinical documentation, Nabla versus Control on PTL, for full sample, at poststudy. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control (Table 2).” |
| E19 | T1 | T1 vs C | O9 | full sample | poststudy | ai_vs_no_ai |  | Table 2 | In clinical documentation, DAX Copilot versus Control on Binary Mini-Z 2.0: Single-item burnout, for full sample, at poststudy. | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| E20 | T1 | T2 vs C | O9 | full sample | poststudy | ai_vs_no_ai |  | Table 2 | In clinical documentation, Nabla versus Control on Binary Mini-Z 2.0: Single-item burnout, for full sample, at poststudy. | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| E21 | T1 | T1 vs C | O10 | full sample | poststudy | ai_vs_no_ai |  | Table 2 | In clinical documentation, DAX Copilot versus Control on Binary Mini-Z 2.0: Supportive work environment, for full sample, at poststudy. | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| E22 | T1 | T2 vs C | O10 | full sample | poststudy | ai_vs_no_ai |  | Table 2 | In clinical documentation, Nabla versus Control on Binary Mini-Z 2.0: Supportive work environment, for full sample, at poststudy. | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| E23 | T1 | T1 vs C | O11 | full sample | poststudy | ai_vs_no_ai |  | Table 2 | In clinical documentation, DAX Copilot versus Control on Binary Mini-Z 2.0: Work pace and EMR stress, for full sample, at poststudy. | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| E24 | T1 | T2 vs C | O11 | full sample | poststudy | ai_vs_no_ai |  | Table 2 | In clinical documentation, Nabla versus Control on Binary Mini-Z 2.0: Work pace and EMR stress, for full sample, at poststudy. | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| E25 | T1 | T1 vs C | O12 | full sample | poststudy | ai_vs_no_ai |  | Table 2 | In clinical documentation, DAX Copilot versus Control on Binary Mini-Z 2.0: Composite — joyful Workplace, for full sample, at poststudy. | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| E26 | T1 | T2 vs C | O12 | full sample | poststudy | ai_vs_no_ai |  | Table 2 | In clinical documentation, Nabla versus Control on Binary Mini-Z 2.0: Composite — joyful Workplace, for full sample, at poststudy. | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| E27 | T1 | T2 vs T1 | O13 | full sample | poststudy | ai_vs_ai |  | Table 3 | In clinical documentation, Nabla versus DAX Copilot on Note inaccuracy frequency, for full sample, at poststudy. | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| E28 | T1 | T2 vs T1 | O14 | full sample | poststudy | ai_vs_ai |  | Table 3 | In clinical documentation, Nabla versus DAX Copilot on Note bias frequency, for full sample, at poststudy. | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| E29 | T1 | T2 vs T1 | O15 | full sample | poststudy | ai_vs_ai |  | Table 3 | In clinical documentation, Nabla versus DAX Copilot on Used tool as often as possible, for full sample, at poststudy. | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| E30 | T1 | T2 vs T1 | O16 | full sample | poststudy | ai_vs_ai |  | Table 3 | In clinical documentation, Nabla versus DAX Copilot on Tool was easy to learn, for full sample, at poststudy. | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| E31 | T1 | T2 vs T1 | O17 | full sample | poststudy | ai_vs_ai |  | Table 3 | In clinical documentation, Nabla versus DAX Copilot on Tool was easy to use, for full sample, at poststudy. | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| E32 | T1 | T2 vs T1 | O18 | full sample | poststudy | ai_vs_ai |  | Table 3 | In clinical documentation, Nabla versus DAX Copilot on Decreased time working on notes in clinic, for full sample, at poststudy. | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| E33 | T1 | T2 vs T1 | O19 | full sample | poststudy | ai_vs_ai |  | Table 3 | In clinical documentation, Nabla versus DAX Copilot on Decreased time in EHR outside work hours, for full sample, at poststudy. | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| E34 | T1 | T2 vs T1 | O20 | full sample | poststudy | ai_vs_ai |  | Table 3 | In clinical documentation, Nabla versus DAX Copilot on Decreased time to close encounters, for full sample, at poststudy. | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| E35 | T1 | T2 vs T1 | O21 | full sample | poststudy | ai_vs_ai |  | Table 3 | In clinical documentation, Nabla versus DAX Copilot on Suited for documentation needs of specialty, for full sample, at poststudy. | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| E36 | T1 | T2 vs T1 | O22 | full sample | poststudy | ai_vs_ai |  | Table 3 | In clinical documentation, Nabla versus DAX Copilot on See myself using tool in future, for full sample, at poststudy. | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| E37 | T1 | T2 vs T1 | O23 | full sample | poststudy | ai_vs_ai |  | Table 3 | In clinical documentation, Nabla versus DAX Copilot on Notes at least as good as own, for full sample, at poststudy. | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| E38 | T1 | T2 vs T1 | O24 | full sample | poststudy | ai_vs_ai |  | Table 3 | In clinical documentation, Nabla versus DAX Copilot on Engage more with patients, for full sample, at poststudy. | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| E39 | T1 | T2 vs T1 | O25 | full sample | poststudy | ai_vs_ai |  | Table 3 | In clinical documentation, Nabla versus DAX Copilot on Patients okay with tool, for full sample, at poststudy. | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| E40 | T1 | T2 vs T1 | O26 | full sample | poststudy | ai_vs_ai |  | Table 3 | In clinical documentation, Nabla versus DAX Copilot on Percentage of patients who declined, for full sample, at poststudy. | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| E41 | T1 | T2 vs T1 | O27 | full sample | study period | ai_vs_ai |  |  | In clinical documentation, Nabla versus DAX Copilot on Scribe usage rate at visits, for full sample, at study period. | p. 6 ✓ “DAX was used at 8271 of 24,696 (33.5%) of patient visits, whereas Nabla was used at 6981 of 23,653 (29.5%) visits.” |

## b. The exhibits as printed

### Table 1 (p. 5) — Study Physician Demographics.*

Cells found on the page: 60/60 (table_cells).

**Panel Sex**

**Sex**
| Characteristic, N (%) | DAX (N=79) | Nabla (N=79) | Control (N=80) |
|---|---|---|---|
| Male | 31 (39) | 22 (28) | 34 (43) |
| Female | 45 (57) | 55 (70) | 44 (55) |
| Prefer not to answer | 3 (4) | 2 (3) | 2 (3) |

**Panel Age range (years)**

**Age range (years)**
| Characteristic, N (%) | DAX (N=79) | Nabla (N=79) | Control (N=80) |
|---|---|---|---|
| 25–34 | 8 (10) | 12 (15) | 17 (21) |
| 35–44 | 37 (47) | 35 (44) | 39 (49) |
| 45–54 | 24 (30) | 21 (27) | 14 (18) |
| 55–64 | 4 (5) | 6 (8) | 7 (9) |
| 65+ | 3 (3.8) | 0 | 1 (1) |
| Prefer not to answer | 3 (3.8) | 5 (6) | 2 (3) |

**Panel Race†**

**Race†**
| Characteristic, N (%) | DAX (N=79) | Nabla (N=79) | Control (N=80) |
|---|---|---|---|
| Asian | 34 (43) | 33 (42) | 31 (39) |
| Black | 2 (3) | 0 | 3 (4) |
| White | 31 (39) | 25 (32) | 28 (35) |
| Multiple/Other | 6 (8) | 7 (9) | 10 (13) |
| Prefer not to answer | 6 (8) | 14 (18) | 8 (10) |

**Panel Hispanic**

**Hispanic**
| Characteristic, N (%) | DAX (N=79) | Nabla (N=79) | Control (N=80) |
|---|---|---|---|
| Yes | 7 (9) | 5 (6) | 6 (8) |
| No | 68 (86) | 66 (84) | 70 (88) |
| Prefer not to answer | 4 (5) | 8 (10) | 4 (5) |

**Panel Specialty**

**Specialty**
| Characteristic, N (%) | DAX (N=79) | Nabla (N=79) | Control (N=80) |
|---|---|---|---|
| Primary care | 34 (43) | 37 (47) | 30 (38) |
| Medical specialty | 28 (35) | 33 (42) | 38 (48) |
| Surgical specialty | 17 (22) | 9 (11) | 12 (15) |

**Panel Randomization metrics‡**

**Randomization metrics‡**
| Characteristic, N (%) | DAX (N=79) | Nabla (N=79) | Control (N=80) |
|---|---|---|---|
| Baseline time-in-note (minutes) | 4.38 (3.43, 6.05) | 4.78 (2.80, 6.78) | 5.37 (3.20, 7.52) |
| Baseline single-item burnout | 3.49 (0.77) | 3.49 (0.81) | 3.50 (0.78) |
| Clinic days per week | 3.35 (1.35) | 3.45 (1.36) | 3.36 (1.38) |

*Notes:* * Demographic data compiled via mandatory prestudy surveys. SD denotes standard deviation; Q, quartile. † Race was a multi-select question on the prestudy survey. ‡ Time-in-note reported as median (Q1, Q3); single-item burnout and clinic days per week were reported as mean (SD).

### Table 2 (p. 6) — Documentation Efficiency Metrics and Psychometric Outcomes from Survey Assessments.*

Cells found on the page: 48/48 (table_cells).

**Panel Efficiency Metrics (%)**

**Efficiency Metrics (%)**
| Measure | DAX vs. Control Difference | DAX vs. Control 95% CI | Nabla vs. Control Difference | Nabla vs. Control 95% CI |
|---|---|---|---|---|
| Time in notes per note† | -0.02 | -0.09 to 0.06 | -0.10 | -0.17 to -0.02 |
| Time on unscheduled days | 0.14 | -0.05 to 0.33 | 0.06 | -0.13 to 0.26 |
| Time outside scheduled hours | 0.09 | -0.14 to 0.32 | 0.08 | -0.15 to 0.31 |

**Panel Mini-Z 2.0**

**Mini-Z 2.0**
| Measure | DAX vs. Control Difference | DAX vs. Control 95% CI | Nabla vs. Control Difference | Nabla vs. Control 95% CI |
|---|---|---|---|---|
| Supportive work environment | 1.51 | 0.55 to 2.47 | 1.55 | 0.59 to 2.51 |
| Work pace and EMR stress | 1.41 | 0.38 to 2.43 | 1.20 | 0.18 to 2.23 |
| Composite | 2.83 | 1.28 to 4.37 | 2.69 | 1.14 to 4.23 |

| Measure | DAX vs. Control Difference | DAX vs. Control 95% CI | Nabla vs. Control Difference | Nabla vs. Control 95% CI |
|---|---|---|---|---|
| PFI-WE | -0.32 | -0.55 to -0.08 | -0.23 | -0.46 to 0.01 |
| PTL | -39.89 | -71.88 to -7.90 | -31.69 | -63.79 to 0.42 |

**Panel Binary Mini-Z 2.0**

**Binary Mini-Z 2.0**
| Measure | DAX vs. Control Odds Ratio | DAX vs. Control 95% CI | Nabla vs. Control Odds Ratio | Nabla vs. Control 95% CI |
|---|---|---|---|---|
| Single-item burnout | 0.78 | 0.40 to 1.54 | 0.67 | 0.34 to 1.34 |
| Supportive work environment | 1.87 | 0.83 to 4.23 | 1.84 | 0.82 to 4.14 |
| Work pace and EMR stress | 1.90 | 0.17 to 21.54 | 1.87 | 0.17 to 21.19 |
| Composite — joyful Workplace | 1.64 | 0.38 to 7.14 | 1.50 | 0.35 to 6.45 |

*Notes:* * Values for efficiency metric differences represent relative proportional changes, e.g., −0.10 indicates a 10% decrease. Mini-Z 2.0, PFI-WE, and PTL differences represent the incremental change in prestudy (baseline) and poststudy survey response scores. Binary outcomes are reported as odds ratios, which represent subanalyses of the Mini-Z 2.0. Each of the listed elements of the Mini-Z 2.0 includes a threshold value that defines a dichotomous outcome, for example, responses above 3 to the single-item burnout question are interpreted as “not burnt out,” whereas responses 1, 2, and 3 are interpreted as “burnt out.” Full descriptions of each validated survey element can be found in Table S1. CI denotes confidence interval; EMR, electronic medical record; OR, odds ratio; PFI-WE, Professional Fulfillment Index — Work Exhaustion; and PTL, physician task load. † Primary outcome P values: DAX vs. Control=0.66; and Nabla vs. Control=0.02.

### Table 3 (p. 7) — Accuracy, Bias, and Usability.*

Cells found on the page: 30/30 (table_cells).

**Panel Inaccuracies and bias†**

**Inaccuracies and bias†**
| Question | DAX (N=65) Mean (SD) | Nabla (N=65) Mean (SD) |
|---|---|---|
| In the last 2 months, how often did an ambient scribe-generated note contain at least one clinically significant inaccuracy (e.g., hallucination, omission, or addition)? | 2.7 (1.1) | 2.8 (1.0) |
| In the last 2 months, how often did an ambient scribe-generated note contain bias (e.g., unfair or skewed perspectives)? | 1.6 (0.9) | 1.7 (0.9) |

**Panel Usability‡**

**Usability‡**
| Question | DAX (N=65) Mean (SD) | Nabla (N=65) Mean (SD) |
|---|---|---|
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

### Figure 1 (p. 3) — Figure 1. CONSORT-AI Flow Diagram Flow diagram illustrating the recruitment, randomization, and allocation of study participants. CONSORT-AI denotes Consolidated Standards of Reporting Trials–Artificial Intelligence.

Flow diagram showing recruitment, enrollment exclusions, randomization into three groups (DAX, Nabla, Control), and study period durations.

| label | value |
|---|---|
| Providers expressing interest | N=313 |
| Decision-makers | N=20 |
| Did not complete survey | N=33 |
| Declined | N=17 |
| Ineligible | N=5 |
| Providers excluded from the study | N=75 |
| Random assignment | N=238 |
| Group A: DAX | N=79 |
| Group B: Nabla | N=79 |
| Group C: Control | N=80 |
| Enrollment | 1 Month |
| Allocation Study Period | 2 Months |

Numbers found on the page: 12/12.

### Numbers stated in the text

- p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups, one provisioned with Microsoft DAX Copilot (N=79) and one provisioned with Nabla (N=79), or to a contemporaneous control group (N=80).” — Sample size and randomization into three arms
- p. 4 ✓ “A sample size of at least 79 physicians per condition (the size of our smallest condition) provides 80% power to detect effect sizes as small as 0.50 standard deviations, assuming a two-sample t-test and a two-sided 0.025 significance level (twofold Bonferroni correction for the comparison of each tool with the control condition) for the primary outcome.” — Statistical power and detectable effect size
- p. 4 ✓ “Using prestudy data from a comparable time frame, the estimated log-scale standard deviation of change for the time-in-note metric was approximately 0.31.” — Standard deviation for time-in-note
- p. 4 ✓ “This design provided sufficient power to detect a 15.5% relative improvement in the primary outcome.” — Detectable relative improvement in primary outcome
- p. 4 ✓ “Given a baseline-year geometric mean time-in-note of approximately 4 minutes 43 seconds (s), this corresponds to an absolute difference of roughly 44 seconds.” — Detectable absolute difference in time-in-note
- p. 5 ✓ “In total, 238 physicians representing 14 specialties were enrolled (Table 1).” — Total enrolled physicians and specialties
- p. 5 ✓ “Females were overrepresented (60.5%), and nearly half of the providers (46.6%) reported being 35–44 years old.” — Demographics of enrolled providers
- p. 5 ✓ “At baseline, median time-in-note was 4 minutes 23 seconds for the DAX group, 4 minutes 47 seconds for the Nabla group, and 5 minutes 22 seconds for the control group.” — Baseline time-in-note medians by group
- p. 6 ✓ “DAX was used at 8271 of 24,696 (33.5%) of patient visits, whereas Nabla was used at 6981 of 23,653 (29.5%) visits.” — Scribe usage rates at patient visits
- p. 6 ✓ “Control group encounters totaled 24,020.” — Total encounters in control group
- p. 6 ✓ “Approximately 15% of treatment-group physicians never used their assigned scribe.” — Rate of non-use among treatment group physicians
- p. 6 ✓ “In our mixed model analysis comparing baseline log time with December data, time-in-note declined by an estimated 18 seconds (from 4 minutes 22 seconds to 4 minutes 4 seconds) in the control group, 23 seconds (from 4 minutes 29 seconds to 4 minutes 6 seconds) in the DAX group, and 41 seconds (from 4 minutes 30 seconds to 3 minutes 49 seconds) in the Nabla group.” — Absolute decline in time-in-note by group
- p. 6 ✓ “The reduction in the Nabla group was significantly larger than in the control group (−9.5% [95% confidence interval (CI), −17.2% to −1.8%; P=0.02), while the reduction in the DAX group did not significantly differ from the control group (−1.7%; 95% CI, −9.4% to +5.9%; P=0.66) (Table 2).” — Relative reduction in time-in-note for Nabla and DAX vs control
- p. 6 ✓ “Although not statistically significant in a month-to-month comparison, reductions in November (Nabla=−5.0% [95% CI, −12.7% to +2.7%]; DAX=−0.0% [95% CI, −7.6% to +7.7%]) were smaller than in December.” — Relative time-in-note reductions in November
- p. 6 ✓ “The poststudy survey was completed by 61 of 80 (76%) control-group physicians and 65 of 79 (82%) physicians in each intervention group.” — Survey completion rates by group
- p. 6 ✓ “Inaccuracies were noted “occasionally” (DAX=2.7 [95% CI, 2.4 to 3.0]; Nabla=2.8 [95% CI, 2.6 to 3.0]) and bias “rarely” (DAX=1.6 [95% CI, 1.4 to 1.8]; Nabla=1.7 [95% CI, 1.5 to 1.9]) (Table 3).” — Frequency scores for inaccuracies and bias
- p. 6 ✓ “Respondents who noted “inaccuracies” and “bias” most frequently described omissions (N=12); structural concerns (e.g., undesired formatting, oversimplified language, or too much detail) (N=11); and pronoun resolution errors (N=8) (Table 4).” — Types and frequencies of reported inaccuracies
- p. 6 ✓ “One adverse patient safety event was reported.” — Number of adverse safety events reported
- p. 6 ✓ “Five physician co-authors (P.J.L., J.N.M., C.S., E.C., and A.C.) independently deemed the event, described as “extensive patient counseling was not included in the assessment/plan or the patient instructions,” to be grade 1 (mild).” — Grading of the single reported adverse event
- p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral” (DAX=3.4 [95% CI, 3.1 to 3.7]; Nabla=2.9 [95% CI, 2.6 to 3.2]).” — User ratings on generated note quality
- p. 8 ✓ “Users rated both scribes highly on improving physicians’ ability to engage with patients (DAX=4.2 [95% CI, 4.0 to 4.4]; Nabla=3.8 [95% CI, 3.5 to 4.1]) and patients’ receptiveness to their use (each scribe=4.4 [95% CI, 4.2–4.6]) (Table 3).” — User ratings on patient engagement and receptiveness
- p. 8 ✓ “Prior research suggests that burnout costs U.S. health systems $7600 per physician per year (2015 dollars), 7 translating to $36.5 million annually if applied to the 4800 physicians at UCLA.” — Estimated financial cost of physician burnout

## c. The estimates mapped to the estimands

### E1 — In clinical documentation, DAX Copilot versus Control on Time in notes per note, for full sample, at second intervention month.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_01 | main | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time in notes per note† | Linear mixed-effects model |  |  |  |  |  |  |  | -0.02 | -0.02 | percent_change |  |  | [-0.09, 0.06] | 0.66 |  |  |  | p. 6 ✓ “Time in notes per note† \| -0.02 \| -0.09 to 0.06” | p. 6 ✓ “while the reduction in the DAX group did not significantly differ from the control group (−1.7%; 95% CI, −9.4% to +5.9%; P=0.66) (Table 2).” |

*Why est_01 is the main estimate:* Primary outcome presented in the main results table.

### E2 — In clinical documentation, Nabla versus Control on Time in notes per note, for full sample, at second intervention month.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_02 | main | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time in notes per note† | Linear mixed-effects model |  |  |  |  |  |  |  | -0.10 | -0.1 | percent_change |  |  | [-0.17, -0.02] | 0.02 |  |  |  | p. 6 ✓ “Time in notes per note† \| ... \| -0.10 \| -0.17 to -0.02” | p. 6 ✓ “The reduction in the Nabla group was significantly larger than in the control group (−9.5% [95% confidence interval (CI), −17.2% to −1.8%; P=0.02)” |

*Why est_02 is the main estimate:* Primary outcome presented in the main results table.

### E3 — In clinical documentation, DAX Copilot versus Control on Time in notes per note, for full sample, at first intervention month (November).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_03 | supporting | text | Linear mixed-effects model |  |  |  |  |  |  |  | −0.0 | 0.0 | percent_change | percent |  | [-7.6, 7.7] |  |  |  |  | p. 6 ✓ “Although not statistically significant in a month-to-month comparison, reductions in November (Nabla=−5.0% [95% CI, −12.7% to +2.7%]; DAX=−0.0% [95% CI, −7.6% to +7.7%]) were smaller than in December.” |  |

### E4 — In clinical documentation, Nabla versus Control on Time in notes per note, for full sample, at first intervention month (November).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_04 | supporting | text | Linear mixed-effects model |  |  |  |  |  |  |  | −5.0 | -5.0 | percent_change | percent |  | [-12.7, 2.7] |  |  |  |  | p. 6 ✓ “Although not statistically significant in a month-to-month comparison, reductions in November (Nabla=−5.0% [95% CI, −12.7% to +2.7%]; DAX=−0.0% [95% CI, −7.6% to +7.7%]) were smaller than in December.” |  |

### E5 — In clinical documentation, DAX Copilot versus Control on Time on unscheduled days, for full sample, at second intervention month.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_05 | main | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time on unscheduled days | Linear mixed-effects model |  |  |  |  |  |  |  | 0.14 | 0.14 | percent_change |  |  | [-0.05, 0.33] |  |  |  |  | p. 6 ✓ “Time on unscheduled days \| 0.14 \| -0.05 to 0.33” |  |

*Why est_05 is the main estimate:* Presented in the main results table.

### E6 — In clinical documentation, Nabla versus Control on Time on unscheduled days, for full sample, at second intervention month.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_06 | main | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time on unscheduled days | Linear mixed-effects model |  |  |  |  |  |  |  | 0.06 | 0.06 | percent_change |  |  | [-0.13, 0.26] |  |  |  |  | p. 6 ✓ “Time on unscheduled days \| ... \| 0.06 \| -0.13 to 0.26” |  |

*Why est_06 is the main estimate:* Presented in the main results table.

### E7 — In clinical documentation, DAX Copilot versus Control on Time outside scheduled hours, for full sample, at second intervention month.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_07 | main | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time outside scheduled hours | Linear mixed-effects model |  |  |  |  |  |  |  | 0.09 | 0.09 | percent_change |  |  | [-0.14, 0.32] |  |  |  |  | p. 6 ✓ “Time outside scheduled hours \| 0.09 \| -0.14 to 0.32” |  |

*Why est_07 is the main estimate:* Presented in the main results table.

### E8 — In clinical documentation, Nabla versus Control on Time outside scheduled hours, for full sample, at second intervention month.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_08 | main | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time outside scheduled hours | Linear mixed-effects model |  |  |  |  |  |  |  | 0.08 | 0.08 | percent_change |  |  | [-0.15, 0.31] |  |  |  |  | p. 6 ✓ “Time outside scheduled hours \| ... \| 0.08 \| -0.15 to 0.31” |  |

*Why est_08 is the main estimate:* Presented in the main results table.

### E9 — In clinical documentation, DAX Copilot versus Control on Mini-Z 2.0: Supportive work environment, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_09 | main | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Supportive work environment | Unadjusted linear regression of absolute change |  |  |  |  |  |  |  | 1.51 | 1.51 | difference_in_differences |  |  | [0.55, 2.47] |  |  |  |  | p. 6 ✓ “Supportive work environment \| 1.51 \| 0.55 to 2.47” |  |

*Why est_09 is the main estimate:* Presented in the main results table.

### E10 — In clinical documentation, Nabla versus Control on Mini-Z 2.0: Supportive work environment, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Supportive work environment | Unadjusted linear regression of absolute change |  |  |  |  |  |  |  | 1.55 | 1.55 | difference_in_differences |  |  | [0.59, 2.51] |  |  |  |  | p. 6 ✓ “Supportive work environment \| ... \| 1.55 \| 0.59 to 2.51” |  |

*Why est_10 is the main estimate:* Presented in the main results table.

### E11 — In clinical documentation, DAX Copilot versus Control on Mini-Z 2.0: Work pace and EMR stress, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Work pace and EMR stress | Unadjusted linear regression of absolute change |  |  |  |  |  |  |  | 1.41 | 1.41 | difference_in_differences |  |  | [0.38, 2.43] |  |  |  |  | p. 6 ✓ “Work pace and EMR stress \| 1.41 \| 0.38 to 2.43” |  |

*Why est_11 is the main estimate:* Presented in the main results table.

### E12 — In clinical documentation, Nabla versus Control on Mini-Z 2.0: Work pace and EMR stress, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Work pace and EMR stress | Unadjusted linear regression of absolute change |  |  |  |  |  |  |  | 1.20 | 1.2 | difference_in_differences |  |  | [0.18, 2.23] |  |  |  |  | p. 6 ✓ “Work pace and EMR stress \| ... \| 1.20 \| 0.18 to 2.23” |  |

*Why est_12 is the main estimate:* Presented in the main results table.

### E13 — In clinical documentation, DAX Copilot versus Control on Mini-Z 2.0: Composite, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Composite | Unadjusted linear regression of absolute change |  |  |  |  |  |  |  | 2.83 | 2.83 | difference_in_differences |  |  | [1.28, 4.37] |  |  |  |  | p. 6 ✓ “Composite \| 2.83 \| 1.28 to 4.37” |  |

*Why est_13 is the main estimate:* Presented in the main results table.

### E14 — In clinical documentation, Nabla versus Control on Mini-Z 2.0: Composite, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Composite | Unadjusted linear regression of absolute change |  |  |  |  |  |  |  | 2.69 | 2.69 | difference_in_differences |  |  | [1.14, 4.23] |  |  |  |  | p. 6 ✓ “Composite \| ... \| 2.69 \| 1.14 to 4.23” |  |

*Why est_14 is the main estimate:* Presented in the main results table.

### E15 — In clinical documentation, DAX Copilot versus Control on PFI-WE, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 2, col DAX vs. Control Difference, row PFI-WE | Unadjusted linear regression of absolute change |  |  |  |  |  |  |  | -0.32 | -0.32 | difference_in_differences |  |  | [-0.55, -0.08] |  |  |  |  | p. 6 ✓ “PFI-WE \| -0.32 \| -0.55 to -0.08” |  |

*Why est_15 is the main estimate:* Presented in the main results table.

### E16 — In clinical documentation, Nabla versus Control on PFI-WE, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table 2, col Nabla vs. Control Difference, row PFI-WE | Unadjusted linear regression of absolute change |  |  |  |  |  |  |  | -0.23 | -0.23 | difference_in_differences |  |  | [-0.46, 0.01] |  |  |  |  | p. 6 ✓ “PFI-WE \| ... \| -0.23 \| -0.46 to 0.01” |  |

*Why est_16 is the main estimate:* Presented in the main results table.

### E17 — In clinical documentation, DAX Copilot versus Control on PTL, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 2, col DAX vs. Control Difference, row PTL | Unadjusted linear regression of absolute change |  |  |  |  |  |  |  | -39.89 | -39.89 | difference_in_differences |  |  | [-71.88, -7.9] |  |  |  |  | p. 6 ✓ “PTL \| -39.89 \| -71.88 to -7.90” |  |

*Why est_17 is the main estimate:* Presented in the main results table.

### E18 — In clinical documentation, Nabla versus Control on PTL, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table 2, col Nabla vs. Control Difference, row PTL | Unadjusted linear regression of absolute change |  |  |  |  |  |  |  | -31.69 | -31.69 | difference_in_differences |  |  | [-63.79, 0.42] |  |  |  |  | p. 6 ✓ “PTL \| ... \| -31.69 \| -63.79 to 0.42” |  |

*Why est_18 is the main estimate:* Presented in the main results table.

### E19 — In clinical documentation, DAX Copilot versus Control on Binary Mini-Z 2.0: Single-item burnout, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Single-item burnout | Logistic regression adjusting for baseline |  |  |  |  |  |  |  | 0.78 | 0.78 | ratio |  |  | [0.4, 1.54] |  |  |  |  | p. 6 ✓ “Single-item burnout \| 0.78 \| 0.40 to 1.54” |  |

*Why est_19 is the main estimate:* Presented in the main results table.

### E20 — In clinical documentation, Nabla versus Control on Binary Mini-Z 2.0: Single-item burnout, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Odds Ratio, row Single-item burnout | Logistic regression adjusting for baseline |  |  |  |  |  |  |  | 0.67 | 0.67 | ratio |  |  | [0.34, 1.34] |  |  |  |  | p. 6 ✓ “Single-item burnout \| ... \| 0.67 \| 0.34 to 1.34” |  |

*Why est_20 is the main estimate:* Presented in the main results table.

### E21 — In clinical documentation, DAX Copilot versus Control on Binary Mini-Z 2.0: Supportive work environment, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Supportive work environment | Logistic regression adjusting for baseline |  |  |  |  |  |  |  | 1.87 | 1.87 | ratio |  |  | [0.83, 4.23] |  |  |  |  | p. 6 ✓ “Supportive work environment \| 1.87 \| 0.83 to 4.23” |  |

*Why est_21 is the main estimate:* Presented in the main results table.

### E22 — In clinical documentation, Nabla versus Control on Binary Mini-Z 2.0: Supportive work environment, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Odds Ratio, row Supportive work environment | Logistic regression adjusting for baseline |  |  |  |  |  |  |  | 1.84 | 1.84 | ratio |  |  | [0.82, 4.14] |  |  |  |  | p. 6 ✓ “Supportive work environment \| ... \| 1.84 \| 0.82 to 4.14” |  |

*Why est_22 is the main estimate:* Presented in the main results table.

### E23 — In clinical documentation, DAX Copilot versus Control on Binary Mini-Z 2.0: Work pace and EMR stress, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Work pace and EMR stress | Logistic regression adjusting for baseline |  |  |  |  |  |  |  | 1.90 | 1.9 | ratio |  |  | [0.17, 21.54] |  |  |  |  | p. 6 ✓ “Work pace and EMR stress \| 1.90 \| 0.17 to 21.54” |  |

*Why est_23 is the main estimate:* Presented in the main results table.

### E24 — In clinical documentation, Nabla versus Control on Binary Mini-Z 2.0: Work pace and EMR stress, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Odds Ratio, row Work pace and EMR stress | Logistic regression adjusting for baseline |  |  |  |  |  |  |  | 1.87 | 1.87 | ratio |  |  | [0.17, 21.19] |  |  |  |  | p. 6 ✓ “Work pace and EMR stress \| ... \| 1.87 \| 0.17 to 21.19” |  |

*Why est_24 is the main estimate:* Presented in the main results table.

### E25 — In clinical documentation, DAX Copilot versus Control on Binary Mini-Z 2.0: Composite — joyful Workplace, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Composite — joyful Workplace | Logistic regression adjusting for baseline |  |  |  |  |  |  |  | 1.64 | 1.64 | ratio |  |  | [0.38, 7.14] |  |  |  |  | p. 6 ✓ “Composite — joyful Workplace \| 1.64 \| 0.38 to 7.14” |  |

*Why est_25 is the main estimate:* Presented in the main results table.

### E26 — In clinical documentation, Nabla versus Control on Binary Mini-Z 2.0: Composite — joyful Workplace, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Odds Ratio, row Composite — joyful Workplace | Logistic regression adjusting for baseline |  |  |  |  |  |  |  | 1.50 | 1.5 | ratio |  |  | [0.35, 6.45] |  |  |  |  | p. 6 ✓ “Composite — joyful Workplace \| ... \| 1.50 \| 0.35 to 6.45” |  |

*Why est_26 is the main estimate:* Presented in the main results table.

### E27 — In clinical documentation, Nabla versus DAX Copilot on Note inaccuracy frequency, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | Table 3, panel Inaccuracies and bias†, col Nabla (N=65) Mean (SD), row In the last 2 months, how often did an ambient scribe-generated note contain at least one clinically significant inaccuracy (e.g., hallucination, omission, or addition)? | Unadjusted descriptive statistics | 65 | 2.7 | 1.1 | 65 | 2.8 | 1.0 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “In the last 2 months, how often did an ambient scribe-generated note contain at least one clinically significant inaccuracy (e.g., hallucination, omission, or addition)? \| 2.7 (1.1) \| 2.8 (1.0)” | p. 6 ✓ “Inaccuracies were noted “occasionally” (DAX=2.7 [95% CI, 2.4 to 3.0]; Nabla=2.8 [95% CI, 2.6 to 3.0]) and bias “rarely” (DAX=1.6 [95% CI, 1.4 to 1.8]; Nabla=1.7 [95% CI, 1.5 to 1.9]) (Table 3).” |

*Why est_27 is the main estimate:* Descriptive outcomes presented in the secondary results table.

### E28 — In clinical documentation, Nabla versus DAX Copilot on Note bias frequency, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | Table 3, panel Inaccuracies and bias†, col Nabla (N=65) Mean (SD), row In the last 2 months, how often did an ambient scribe-generated note contain bias (e.g., unfair or skewed perspectives)? | Unadjusted descriptive statistics | 65 | 1.6 | 0.9 | 65 | 1.7 | 0.9 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “In the last 2 months, how often did an ambient scribe-generated note contain bias (e.g., unfair or skewed perspectives)? \| 1.6 (0.9) \| 1.7 (0.9)” | p. 6 ✓ “Inaccuracies were noted “occasionally” (DAX=2.7 [95% CI, 2.4 to 3.0]; Nabla=2.8 [95% CI, 2.6 to 3.0]) and bias “rarely” (DAX=1.6 [95% CI, 1.4 to 1.8]; Nabla=1.7 [95% CI, 1.5 to 1.9]) (Table 3).” |

*Why est_28 is the main estimate:* Descriptive outcomes presented in the secondary results table.

### E29 — In clinical documentation, Nabla versus DAX Copilot on Used tool as often as possible, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row I used the tool as often as I could. | Unadjusted descriptive statistics | 65 | 3.8 | 1.4 | 65 | 3.6 | 1.4 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “I used the tool as often as I could. \| 3.8 (1.4) \| 3.6 (1.4)” |  |

*Why est_29 is the main estimate:* Descriptive outcomes presented in the secondary results table.

### E30 — In clinical documentation, Nabla versus DAX Copilot on Tool was easy to learn, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool was easy to learn. | Unadjusted descriptive statistics | 65 | 4.2 | 1.1 | 65 | 4.1 | 0.9 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool was easy to learn. \| 4.2 (1.1) \| 4.1 (0.9)” |  |

*Why est_30 is the main estimate:* Descriptive outcomes presented in the secondary results table.

### E31 — In clinical documentation, Nabla versus DAX Copilot on Tool was easy to use, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool was easy to use. | Unadjusted descriptive statistics | 65 | 4.2 | 1.1 | 65 | 3.9 | 1.0 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool was easy to use. \| 4.2 (1.1) \| 3.9 (1.0)” |  |

*Why est_31 is the main estimate:* Descriptive outcomes presented in the secondary results table.

### E32 — In clinical documentation, Nabla versus DAX Copilot on Decreased time working on notes in clinic, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool decreased the time I typically spend working on notes in the clinic. | Unadjusted descriptive statistics | 65 | 3.7 | 1.3 | 65 | 3.5 | 1.2 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool decreased the time I typically spend working on notes in the clinic. \| 3.7 (1.3) \| 3.5 (1.2)” |  |

*Why est_32 is the main estimate:* Descriptive outcomes presented in the secondary results table.

### E33 — In clinical documentation, Nabla versus DAX Copilot on Decreased time in EHR outside work hours, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_33 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool decreased the time I typically spend in the EHR outside of work hours. | Unadjusted descriptive statistics | 65 | 3.6 | 1.4 | 65 | 3.4 | 1.2 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool decreased the time I typically spend in the EHR outside of work hours. \| 3.6 (1.4) \| 3.4 (1.2)” |  |

*Why est_33 is the main estimate:* Descriptive outcomes presented in the secondary results table.

### E34 — In clinical documentation, Nabla versus DAX Copilot on Decreased time to close encounters, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool decreased the time it typically takes me to close patient encounters. | Unadjusted descriptive statistics | 65 | 3.8 | 1.3 | 65 | 3.4 | 1.3 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool decreased the time it typically takes me to close patient encounters. \| 3.8 (1.3) \| 3.4 (1.3)” |  |

*Why est_34 is the main estimate:* Descriptive outcomes presented in the secondary results table.

### E35 — In clinical documentation, Nabla versus DAX Copilot on Suited for documentation needs of specialty, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool is suited for the documentation needs of my specialty. | Unadjusted descriptive statistics | 65 | 3.6 | 1.3 | 65 | 3.2 | 1.3 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool is suited for the documentation needs of my specialty. \| 3.6 (1.3) \| 3.2 (1.3)” |  |

*Why est_35 is the main estimate:* Descriptive outcomes presented in the secondary results table.

### E36 — In clinical documentation, Nabla versus DAX Copilot on See myself using tool in future, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row I could see myself using the tool in the future. | Unadjusted descriptive statistics | 65 | 4.1 | 1.1 | 65 | 3.8 | 1.3 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “I could see myself using the tool in the future. \| 4.1 (1.1) \| 3.8 (1.3)” |  |

*Why est_36 is the main estimate:* Descriptive outcomes presented in the secondary results table.

### E37 — In clinical documentation, Nabla versus DAX Copilot on Notes at least as good as own, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool generated notes at least as good as my own. | Unadjusted descriptive statistics | 65 | 3.4 | 1.4 | 65 | 2.9 | 1.3 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool generated notes at least as good as my own. \| 3.4 (1.4) \| 2.9 (1.3)” | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral” (DAX=3.4 [95% CI, 3.1 to 3.7]; Nabla=2.9 [95% CI, 2.6 to 3.2]).” |

*Why est_37 is the main estimate:* Descriptive outcomes presented in the secondary results table.

### E38 — In clinical documentation, Nabla versus DAX Copilot on Engage more with patients, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool allowed me to engage more with my patients. | Unadjusted descriptive statistics | 65 | 4.2 | 1.0 | 65 | 3.8 | 1.1 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool allowed me to engage more with my patients. \| 4.2 (1.0) \| 3.8 (1.1)” | p. 8 ✓ “Users rated both scribes highly on improving physicians’ ability to engage with patients (DAX=4.2 [95% CI, 4.0 to 4.4]; Nabla=3.8 [95% CI, 3.5 to 4.1]) and patients’ receptiveness to their use (each scribe=4.4 [95% CI, 4.2–4.6]) (Table 3).” |

*Why est_38 is the main estimate:* Descriptive outcomes presented in the secondary results table.

### E39 — In clinical documentation, Nabla versus DAX Copilot on Patients okay with tool, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_39 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row Patients were generally okay with the use of the tool. | Unadjusted descriptive statistics | 65 | 4.4 | 0.9 | 65 | 4.4 | 0.9 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Patients were generally okay with the use of the tool. \| 4.4 (0.9) \| 4.4 (0.9)” | p. 8 ✓ “Users rated both scribes highly on improving physicians’ ability to engage with patients (DAX=4.2 [95% CI, 4.0 to 4.4]; Nabla=3.8 [95% CI, 3.5 to 4.1]) and patients’ receptiveness to their use (each scribe=4.4 [95% CI, 4.2–4.6]) (Table 3).” |

*Why est_39 is the main estimate:* Descriptive outcomes presented in the secondary results table.

### E40 — In clinical documentation, Nabla versus DAX Copilot on Percentage of patients who declined, for full sample, at poststudy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_40 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row Estimate the percentage of patients who declined use of this tool.§ | Unadjusted descriptive statistics | 65 | 6.4 | 12.1 | 65 | 7.2 | 15.1 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Estimate the percentage of patients who declined use of this tool.§ \| 6.4% (12.1%) \| 7.2% (15.1%)” |  |

*Why est_40 is the main estimate:* Descriptive outcomes presented in the secondary results table.

### E41 — In clinical documentation, Nabla versus DAX Copilot on Scribe usage rate at visits, for full sample, at study period.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41 | main | text | Unadjusted descriptive statistics |  | 33.5 |  |  | 29.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “DAX was used at 8271 of 24,696 (33.5%) of patient visits, whereas Nabla was used at 6981 of 23,653 (29.5%) visits.” |  |

*Why est_41 is the main estimate:* Descriptive usage rate reported in the text.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data", "private_admin_data"] (p. 3 ✓) |
| period_start_year | 2024 (p. 2 ✓) |
| period_start_month | 11 |
| period_end_year | 2025 (p. 2 ✓) |
| period_end_month | 1 |
| sample_size | 238 (p. 2 ✓) |
| preregistered | "yes" (p. 2 ✓) |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study is a randomized clinical trial evaluating the effects of two ambient AI scribes (DAX Copilot and Nabla) against a usual care control group." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Clinical documentation" |
| task_label | "writing" (p. 2 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "co_present" (p. 6 ✓) |
| task_notes | "Clinical documentation by physicians during and after patient encounters." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "physicians" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 2 ✓) |
| n_arm | 80 (p. 2 ✓) |
| arm_description | "Usual practice without an ambient AI scribe" (p. 2 ✓) |
| arm_notes | "Physicians not provided an AI scribe." |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "DAX Copilot" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "physicians" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 2 ✓) |
| n_arm | 79 (p. 2 ✓) |
| arm_description | "Microsoft DAX Copilot version 2.0 ambient AI scribe" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "Microsoft DAX Copilot version 2.0" (p. 3 ✓) |
| ai_role | "human_review" (p. 3 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Nabla" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "physicians" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 2 ✓) |
| n_arm | 79 (p. 2 ✓) |
| arm_description | "Nabla version 1.5 ambient AI scribe" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "Nabla version 1.5" (p. 3 ✓) |
| ai_role | "human_review" (p. 3 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 68 result row(s) (27 reference-arm rows, 66 marked main). Quotes found: 162/162.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Time in notes per note | full sample | second intervention month | reference | ✓ |  |  |  |  |  |  | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time in notes per note† |
| T1 | T1 | C | Time in notes per note | full sample | second intervention month | main | ✓ |  |  |  | -0.02 |  | 0.66 | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time in notes per note† |
| T1 | T2 | C | Time in notes per note | full sample | second intervention month | main | ✓ |  |  |  | -0.10 |  | 0.02 | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time in notes per note† |
| T1 | T1 | C | Time in notes per note | full sample | first intervention month (November) | supporting |  |  |  |  | −0.0 |  |  | text |
| T1 | T2 | C | Time in notes per note | full sample | first intervention month (November) | supporting |  |  |  |  | −5.0 |  |  | text |
| T1 | C |  | Time on unscheduled days | full sample | second intervention month | reference | ✓ |  |  |  |  |  |  | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time on unscheduled days |
| T1 | T1 | C | Time on unscheduled days | full sample | second intervention month | main | ✓ |  |  |  | 0.14 |  |  | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time on unscheduled days |
| T1 | T2 | C | Time on unscheduled days | full sample | second intervention month | main | ✓ |  |  |  | 0.06 |  |  | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time on unscheduled days |
| T1 | C |  | Time outside scheduled hours | full sample | second intervention month | reference | ✓ |  |  |  |  |  |  | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time outside scheduled hours |
| T1 | T1 | C | Time outside scheduled hours | full sample | second intervention month | main | ✓ |  |  |  | 0.09 |  |  | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time outside scheduled hours |
| T1 | T2 | C | Time outside scheduled hours | full sample | second intervention month | main | ✓ |  |  |  | 0.08 |  |  | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time outside scheduled hours |
| T1 | C |  | Mini-Z 2.0: Supportive work environment | full sample | poststudy | reference | ✓ |  |  |  |  |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Supportive work environment |
| T1 | T1 | C | Mini-Z 2.0: Supportive work environment | full sample | poststudy | main | ✓ |  |  |  | 1.51 |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Supportive work environment |
| T1 | T2 | C | Mini-Z 2.0: Supportive work environment | full sample | poststudy | main | ✓ |  |  |  | 1.55 |  |  | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Supportive work environment |
| T1 | C |  | Mini-Z 2.0: Work pace and EMR stress | full sample | poststudy | reference | ✓ |  |  |  |  |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Work pace and EMR stress |
| T1 | T1 | C | Mini-Z 2.0: Work pace and EMR stress | full sample | poststudy | main | ✓ |  |  |  | 1.41 |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Work pace and EMR stress |
| T1 | T2 | C | Mini-Z 2.0: Work pace and EMR stress | full sample | poststudy | main | ✓ |  |  |  | 1.20 |  |  | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Work pace and EMR stress |
| T1 | C |  | Mini-Z 2.0: Composite | full sample | poststudy | reference | ✓ |  |  |  |  |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Composite |
| T1 | T1 | C | Mini-Z 2.0: Composite | full sample | poststudy | main | ✓ |  |  |  | 2.83 |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Composite |
| T1 | T2 | C | Mini-Z 2.0: Composite | full sample | poststudy | main | ✓ |  |  |  | 2.69 |  |  | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Composite |
| T1 | C |  | PFI-WE | full sample | poststudy | reference | ✓ |  |  |  |  |  |  | Table 2, col DAX vs. Control Difference, row PFI-WE |
| T1 | T1 | C | PFI-WE | full sample | poststudy | main | ✓ |  |  |  | -0.32 |  |  | Table 2, col DAX vs. Control Difference, row PFI-WE |
| T1 | T2 | C | PFI-WE | full sample | poststudy | main | ✓ |  |  |  | -0.23 |  |  | Table 2, col Nabla vs. Control Difference, row PFI-WE |
| T1 | C |  | PTL | full sample | poststudy | reference | ✓ |  |  |  |  |  |  | Table 2, col DAX vs. Control Difference, row PTL |
| T1 | T1 | C | PTL | full sample | poststudy | main | ✓ |  |  |  | -39.89 |  |  | Table 2, col DAX vs. Control Difference, row PTL |
| T1 | T2 | C | PTL | full sample | poststudy | main | ✓ |  |  |  | -31.69 |  |  | Table 2, col Nabla vs. Control Difference, row PTL |
| T1 | C |  | Binary Mini-Z 2.0: Single-item burnout | full sample | poststudy | reference | ✓ |  |  |  |  |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Single-item burnout |
| T1 | T1 | C | Binary Mini-Z 2.0: Single-item burnout | full sample | poststudy | main | ✓ |  |  |  | 0.78 |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Single-item burnout |
| T1 | T2 | C | Binary Mini-Z 2.0: Single-item burnout | full sample | poststudy | main | ✓ |  |  |  | 0.67 |  |  | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Odds Ratio, row Single-item burnout |
| T1 | C |  | Binary Mini-Z 2.0: Supportive work environment | full sample | poststudy | reference | ✓ |  |  |  |  |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Supportive work environment |
| T1 | T1 | C | Binary Mini-Z 2.0: Supportive work environment | full sample | poststudy | main | ✓ |  |  |  | 1.87 |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Supportive work environment |
| T1 | T2 | C | Binary Mini-Z 2.0: Supportive work environment | full sample | poststudy | main | ✓ |  |  |  | 1.84 |  |  | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Odds Ratio, row Supportive work environment |
| T1 | C |  | Binary Mini-Z 2.0: Work pace and EMR stress | full sample | poststudy | reference | ✓ |  |  |  |  |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Work pace and EMR stress |
| T1 | T1 | C | Binary Mini-Z 2.0: Work pace and EMR stress | full sample | poststudy | main | ✓ |  |  |  | 1.90 |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Work pace and EMR stress |
| T1 | T2 | C | Binary Mini-Z 2.0: Work pace and EMR stress | full sample | poststudy | main | ✓ |  |  |  | 1.87 |  |  | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Odds Ratio, row Work pace and EMR stress |
| T1 | C |  | Binary Mini-Z 2.0: Composite — joyful Workplace | full sample | poststudy | reference | ✓ |  |  |  |  |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Composite — joyful Workplace |
| T1 | T1 | C | Binary Mini-Z 2.0: Composite — joyful Workplace | full sample | poststudy | main | ✓ |  |  |  | 1.64 |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Odds Ratio, row Composite — joyful Workplace |
| T1 | T2 | C | Binary Mini-Z 2.0: Composite — joyful Workplace | full sample | poststudy | main | ✓ |  |  |  | 1.50 |  |  | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Odds Ratio, row Composite — joyful Workplace |
| T1 | T1 |  | Note inaccuracy frequency | full sample | poststudy | reference | ✓ | 65 | 2.7 | 1.1 |  |  |  | Table 3, panel Inaccuracies and bias†, col Nabla (N=65) Mean (SD), row In the last 2 months, how often did an ambient scribe-generated note contain at least one clinically significant inaccuracy (e.g., hallucination, omission, or addition)? |
| T1 | T2 | T1 | Note inaccuracy frequency | full sample | poststudy | main | ✓ | 65 | 2.8 | 1.0 |  |  |  | Table 3, panel Inaccuracies and bias†, col Nabla (N=65) Mean (SD), row In the last 2 months, how often did an ambient scribe-generated note contain at least one clinically significant inaccuracy (e.g., hallucination, omission, or addition)? |
| T1 | T1 |  | Note bias frequency | full sample | poststudy | reference | ✓ | 65 | 1.6 | 0.9 |  |  |  | Table 3, panel Inaccuracies and bias†, col Nabla (N=65) Mean (SD), row In the last 2 months, how often did an ambient scribe-generated note contain bias (e.g., unfair or skewed perspectives)? |
| T1 | T2 | T1 | Note bias frequency | full sample | poststudy | main | ✓ | 65 | 1.7 | 0.9 |  |  |  | Table 3, panel Inaccuracies and bias†, col Nabla (N=65) Mean (SD), row In the last 2 months, how often did an ambient scribe-generated note contain bias (e.g., unfair or skewed perspectives)? |
| T1 | T1 |  | Used tool as often as possible | full sample | poststudy | reference | ✓ | 65 | 3.8 | 1.4 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row I used the tool as often as I could. |
| T1 | T2 | T1 | Used tool as often as possible | full sample | poststudy | main | ✓ | 65 | 3.6 | 1.4 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row I used the tool as often as I could. |
| T1 | T1 |  | Tool was easy to learn | full sample | poststudy | reference | ✓ | 65 | 4.2 | 1.1 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool was easy to learn. |
| T1 | T2 | T1 | Tool was easy to learn | full sample | poststudy | main | ✓ | 65 | 4.1 | 0.9 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool was easy to learn. |
| T1 | T1 |  | Tool was easy to use | full sample | poststudy | reference | ✓ | 65 | 4.2 | 1.1 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool was easy to use. |
| T1 | T2 | T1 | Tool was easy to use | full sample | poststudy | main | ✓ | 65 | 3.9 | 1.0 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool was easy to use. |
| T1 | T1 |  | Decreased time working on notes in clinic | full sample | poststudy | reference | ✓ | 65 | 3.7 | 1.3 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool decreased the time I typically spend working on notes in the clinic. |
| T1 | T2 | T1 | Decreased time working on notes in clinic | full sample | poststudy | main | ✓ | 65 | 3.5 | 1.2 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool decreased the time I typically spend working on notes in the clinic. |
| T1 | T1 |  | Decreased time in EHR outside work hours | full sample | poststudy | reference | ✓ | 65 | 3.6 | 1.4 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool decreased the time I typically spend in the EHR outside of work hours. |
| T1 | T2 | T1 | Decreased time in EHR outside work hours | full sample | poststudy | main | ✓ | 65 | 3.4 | 1.2 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool decreased the time I typically spend in the EHR outside of work hours. |
| T1 | T1 |  | Decreased time to close encounters | full sample | poststudy | reference | ✓ | 65 | 3.8 | 1.3 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool decreased the time it typically takes me to close patient encounters. |
| T1 | T2 | T1 | Decreased time to close encounters | full sample | poststudy | main | ✓ | 65 | 3.4 | 1.3 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool decreased the time it typically takes me to close patient encounters. |
| T1 | T1 |  | Suited for documentation needs of specialty | full sample | poststudy | reference | ✓ | 65 | 3.6 | 1.3 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool is suited for the documentation needs of my specialty. |
| T1 | T2 | T1 | Suited for documentation needs of specialty | full sample | poststudy | main | ✓ | 65 | 3.2 | 1.3 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool is suited for the documentation needs of my specialty. |
| T1 | T1 |  | See myself using tool in future | full sample | poststudy | reference | ✓ | 65 | 4.1 | 1.1 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row I could see myself using the tool in the future. |
| T1 | T2 | T1 | See myself using tool in future | full sample | poststudy | main | ✓ | 65 | 3.8 | 1.3 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row I could see myself using the tool in the future. |
| T1 | T1 |  | Notes at least as good as own | full sample | poststudy | reference | ✓ | 65 | 3.4 | 1.4 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool generated notes at least as good as my own. |
| T1 | T2 | T1 | Notes at least as good as own | full sample | poststudy | main | ✓ | 65 | 2.9 | 1.3 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool generated notes at least as good as my own. |
| T1 | T1 |  | Engage more with patients | full sample | poststudy | reference | ✓ | 65 | 4.2 | 1.0 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool allowed me to engage more with my patients. |
| T1 | T2 | T1 | Engage more with patients | full sample | poststudy | main | ✓ | 65 | 3.8 | 1.1 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool allowed me to engage more with my patients. |
| T1 | T1 |  | Patients okay with tool | full sample | poststudy | reference | ✓ | 65 | 4.4 | 0.9 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row Patients were generally okay with the use of the tool. |
| T1 | T2 | T1 | Patients okay with tool | full sample | poststudy | main | ✓ | 65 | 4.4 | 0.9 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row Patients were generally okay with the use of the tool. |
| T1 | T1 |  | Percentage of patients who declined | full sample | poststudy | reference | ✓ | 65 | 6.4 | 12.1 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row Estimate the percentage of patients who declined use of this tool.§ |
| T1 | T2 | T1 | Percentage of patients who declined | full sample | poststudy | main | ✓ | 65 | 7.2 | 15.1 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row Estimate the percentage of patients who declined use of this tool.§ |
| T1 | T1 |  | Scribe usage rate at visits | full sample | study period | reference | ✓ |  | 33.5 |  |  |  |  | text |
| T1 | T2 | T1 | Scribe usage rate at visits | full sample | study period | main | ✓ |  | 29.5 |  |  |  |  | text |

### Checks: 0 failing, 71 warnings

- **warn** `tasks[0].results[38].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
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
- **warn** `estimates[est_01]` number_not_in_source_row: p_value = 0.66 is not in the cited row “Time in notes per note†” nor its SE row
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “DAX vs. Control 95% CI” of Table 2 Efficiency Metrics (%) is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[4]` exhibit_column_unreferenced: column “Nabla vs. Control 95% CI” of Table 2 Efficiency Metrics (%) is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[1].header[2]` exhibit_column_unreferenced: column “DAX vs. Control 95% CI” of Table 2 Mini-Z 2.0 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[1].header[4]` exhibit_column_unreferenced: column “Nabla vs. Control 95% CI” of Table 2 Mini-Z 2.0 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[2].header[2]` exhibit_column_unreferenced: column “DAX vs. Control 95% CI” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[2].header[4]` exhibit_column_unreferenced: column “Nabla vs. Control 95% CI” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[3].header[2]` exhibit_column_unreferenced: column “DAX vs. Control 95% CI” of Table 2 Binary Mini-Z 2.0 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[3].header[4]` exhibit_column_unreferenced: column “Nabla vs. Control 95% CI” of Table 2 Binary Mini-Z 2.0 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “DAX (N=65) Mean (SD)” of Table 3 Inaccuracies and bias† is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[1].header[1]` exhibit_column_unreferenced: column “DAX (N=65) Mean (SD)” of Table 3 Usability‡ is never cited although the panel is in use
- **warn** `estimands[E3]` no_main: 1 estimates, none marked main
- **warn** `estimands[E4]` no_main: 1 estimates, none marked main
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O22
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O17
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O21
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O18
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O24
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O27
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O16
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O25
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O19
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O23
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O26
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O20
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O22
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O17
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O21
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O18
- …
