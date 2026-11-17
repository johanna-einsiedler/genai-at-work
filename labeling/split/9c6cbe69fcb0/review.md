# Split extraction, a trial — Ambient AI Scribes in Clinical Practice: A Randomized Trial (9c6cbe69fcb0)

Four passes run 2026-11-17 04:57 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 96,118 input and 114,345 output tokens, about $1.56. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Clinical Practice with Ambient AI Scribes | Physicians used either an ambient AI scribe (DAX or Nabla) or standard unassisted EHR charting during scheduled patient encounters for two months, and completed pre- and post-study surveys on well-being and tool usability. | Enrolled physicians representing 14 specialties | p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups, one provisioned with Microsoft DAX Copilot (N=79) and one provisioned with Nabla (N=79), or to a contemporaneous control group (N=80).” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Contemporaneous control group using standard EHR without ambient AI scribes | Physicians randomized to standard charting | 80 | p. 2 ✓ “or to a contemporaneous control group (N=80).” | p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups, one provisioned with Microsoft DAX Copilot (N=79) and one provisioned with Nabla (N=79), or to a contemporaneous control group (N=80).” |
| C2 | T1 | yes | none | No comparison (descriptive) | None (descriptive baseline for single arm estimates) | Physicians evaluating the tool descriptively |  |  | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| T1 | T1 |  |  | DAX | Microsoft DAX Copilot version 2.0 | Physicians provisioned with DAX Copilot | 79 | p. 2 ✓ “one provisioned with Microsoft DAX Copilot (N=79)” | p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups, one provisioned with Microsoft DAX Copilot (N=79) and one provisioned with Nabla (N=79), or to a contemporaneous control group (N=80).” |
| T2 | T1 |  |  | Nabla | Nabla version 1.5 | Physicians provisioned with Nabla | 79 | p. 2 ✓ “and one provisioned with Nabla (N=79)” | p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups, one provisioned with Microsoft DAX Copilot (N=79) and one provisioned with Nabla (N=79), or to a contemporaneous control group (N=80).” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Time in notes per note | % | down | performance | duration | productivity_time | worker | Epic Signal EHR utilization metric | p. 3 ✓ “The prespecified primary outcome was documentation time, specifically the amount of time spent writing each note, routinely measured by an Epic Signal EHR utilization metric (time-in-note).” |
| O2 | Time on unscheduled days | % | down | performance | duration | productivity_time | worker | Epic Signal metric for time in EHR on unscheduled days | p. 8 ✓ “There were no differences in time spent in the EHR during unscheduled days or time spent in the EHR outside scheduled work hours” |
| O3 | Time outside scheduled hours | % | down | performance | duration | productivity_time | worker | Epic Signal metric for time in EHR outside scheduled hours | p. 8 ✓ “There were no differences in time spent in the EHR during unscheduled days or time spent in the EHR outside scheduled work hours” |
| O4 | Mini-Z 2.0 Supportive work environment | points | up | subjective |  | secondary_outcome | worker | Poststudy survey instrument (Mini-Z 2.0 subscale) | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| O5 | Mini-Z 2.0 Work pace and EMR stress | points | up | subjective |  | secondary_outcome | worker | Poststudy survey instrument (Mini-Z 2.0 subscale) | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| O6 | Mini-Z 2.0 Composite | points | up | subjective |  | secondary_outcome | worker | Poststudy survey instrument (Mini-Z 2.0 scale) | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| O7 | PFI-WE (Work Exhaustion) | points | down | subjective |  | secondary_outcome | worker | Poststudy survey instrument (0-4 scale) | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| O8 | PTL (Physician Task Load) | points | down | subjective |  | secondary_outcome | worker | Four-item survey assessing cognitive load (0-400 scale) | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| O9 | Binary Mini-Z 2.0 Single-item burnout | Odds Ratio | up | subjective |  | secondary_outcome | worker | Dichotomized poststudy survey response | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| O10 | Binary Mini-Z 2.0 Supportive work environment | Odds Ratio | up | subjective |  | secondary_outcome | worker | Dichotomized poststudy survey response | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| O11 | Binary Mini-Z 2.0 Work pace and EMR stress | Odds Ratio | up | subjective |  | secondary_outcome | worker | Dichotomized poststudy survey response | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| O12 | Binary Mini-Z 2.0 Composite — joyful Workplace | Odds Ratio | up | subjective |  | secondary_outcome | worker | Dichotomized poststudy survey response | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| O13 | Clinically significant inaccuracy frequency | Mean rating (1-5) | down | performance | error_count | productivity_quality | output | 5-point Likert scale on poststudy survey | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O14 | Bias frequency | Mean rating (1-5) | down | performance | error_count | productivity_quality | output | 5-point Likert scale on poststudy survey | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O15 | Usability: I used the tool as often as I could | Mean rating (1-5) | up | behaviour |  | adoption_usage | worker | 5-point Likert scale | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O16 | Usability: The tool was easy to learn | Mean rating (1-5) | up | subjective |  | secondary_outcome | worker | 5-point Likert scale | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O17 | Usability: The tool was easy to use | Mean rating (1-5) | up | subjective |  | secondary_outcome | worker | 5-point Likert scale | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O18 | Usability: The tool decreased the time I typically spend working on notes | Mean rating (1-5) | up | subjective |  | secondary_outcome | worker | 5-point Likert scale | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O19 | Usability: The tool decreased the time I typically spend in the EHR outside of work hours | Mean rating (1-5) | up | subjective |  | secondary_outcome | worker | 5-point Likert scale | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O20 | Usability: The tool decreased the time it typically takes me to close patient encounters | Mean rating (1-5) | up | subjective |  | secondary_outcome | worker | 5-point Likert scale | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O21 | Usability: The tool is suited for the documentation needs of my specialty | Mean rating (1-5) | up | subjective |  | secondary_outcome | worker | 5-point Likert scale | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O22 | Usability: I could see myself using the tool in the future | Mean rating (1-5) | up | subjective |  | secondary_outcome | worker | 5-point Likert scale | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O23 | Usability: The tool generated notes at least as good as my own | Mean rating (1-5) | up | subjective |  | secondary_outcome | worker | 5-point Likert scale | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O24 | Usability: The tool allowed me to engage more with my patients | Mean rating (1-5) | up | subjective |  | secondary_outcome | worker | 5-point Likert scale | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O25 | Usability: Patients were generally okay with the use of the tool | Mean rating (1-5) | up | subjective |  | secondary_outcome | worker | 5-point Likert scale | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O26 | Estimate the percentage of patients who declined use | % | down | behaviour |  | adoption_usage | worker | Slider scale 0 to 100 on poststudy survey | p. 4 ✓ “The poststudy survey addressed other prespecified topics via five-point Likert questions, such as usability, occurrence of inaccuracies and biases, and perceived risks to safety.” |
| O27 | Reports of omission inaccuracies | N | down | performance | error_count | productivity_quality | output | Categorized free-text responses from poststudy survey | p. 6 ✓ “Respondents who noted “inaccuracies” and “bias” most frequently described omissions (N=12); structural concerns (e.g., undesired formatting, oversimplified language, or too much detail) (N=11); and pronoun resolution errors (N=8)” |
| O28 | Reports of structure/content inaccuracies | N | down | performance | error_count | productivity_quality | output | Categorized free-text responses from poststudy survey | p. 6 ✓ “Respondents who noted “inaccuracies” and “bias” most frequently described omissions (N=12); structural concerns (e.g., undesired formatting, oversimplified language, or too much detail) (N=11); and pronoun resolution errors (N=8)” |
| O29 | Reports of pronoun resolution inaccuracies | N | down | performance | error_count | productivity_quality | output | Categorized free-text responses from poststudy survey | p. 6 ✓ “Respondents who noted “inaccuracies” and “bias” most frequently described omissions (N=12); structural concerns (e.g., undesired formatting, oversimplified language, or too much detail) (N=11); and pronoun resolution errors (N=8)” |
| O30 | Reports of affirmation/negation detection inaccuracies | N | down | performance | error_count | productivity_quality | output | Categorized free-text responses from poststudy survey | p. 6 ✓ “Respondents who noted “inaccuracies” and “bias” most frequently described omissions (N=12); structural concerns (e.g., undesired formatting, oversimplified language, or too much detail) (N=11); and pronoun resolution errors (N=8)” |
| O31 | Reports of speech recognition inaccuracies | N | down | performance | error_count | productivity_quality | output | Categorized free-text responses from poststudy survey | p. 6 ✓ “Respondents who noted “inaccuracies” and “bias” most frequently described omissions (N=12); structural concerns (e.g., undesired formatting, oversimplified language, or too much detail) (N=11); and pronoun resolution errors (N=8)” |
| O32 | Reports of salience inaccuracies | N | down | performance | error_count | productivity_quality | output | Categorized free-text responses from poststudy survey | p. 6 ✓ “Respondents who noted “inaccuracies” and “bias” most frequently described omissions (N=12); structural concerns (e.g., undesired formatting, oversimplified language, or too much detail) (N=11); and pronoun resolution errors (N=8)” |
| O33 | Reports of clinical attribution inaccuracies | N | down | performance | error_count | productivity_quality | output | Categorized free-text responses from poststudy survey | p. 6 ✓ “Respondents who noted “inaccuracies” and “bias” most frequently described omissions (N=12); structural concerns (e.g., undesired formatting, oversimplified language, or too much detail) (N=11); and pronoun resolution errors (N=8)” |
| O34 | Reports of hallucination inaccuracies | N | down | performance | error_count | productivity_quality | output | Categorized free-text responses from poststudy survey | p. 6 ✓ “Respondents who noted “inaccuracies” and “bias” most frequently described omissions (N=12); structural concerns (e.g., undesired formatting, oversimplified language, or too much detail) (N=11); and pronoun resolution errors (N=8)” |
| O35 | Reports of speaker attribution inaccuracies | N | down | performance | error_count | productivity_quality | output | Categorized free-text responses from poststudy survey | p. 6 ✓ “Respondents who noted “inaccuracies” and “bias” most frequently described omissions (N=12); structural concerns (e.g., undesired formatting, oversimplified language, or too much detail) (N=11); and pronoun resolution errors (N=8)” |
| O36 | Scribe usage rate at patient visits | % | up | behaviour |  | adoption_usage | worker | Proportion of encounters where the AI scribe was used | p. 6 ✓ “DAX was used at 8271 of 24,696 (33.5%) of patient visits, whereas Nabla was used at 6981 of 23,653 (29.5%) visits.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | December (second intervention month) | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, DAX versus Control on Time in notes per note, for full sample, at December (second intervention month). | p. 4 ✓ “Linear contrasts were used to evaluate the effect of each tool versus the control in the second month (primary hypothesis).” |
| E2 | T1 | T2 vs C | O1 | full sample | December (second intervention month) | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, Nabla versus Control on Time in notes per note, for full sample, at December (second intervention month). | p. 4 ✓ “Linear contrasts were used to evaluate the effect of each tool versus the control in the second month (primary hypothesis).” |
| E3 | T1 | T1 vs C | O1 | full sample | November (first intervention month) | ai_vs_no_ai |  |  | In Clinical Practice with Ambient AI Scribes, DAX versus Control on Time in notes per note, for full sample, at November (first intervention month). | p. 6 ✓ “Although not statistically significant in a month-to-month comparison, reductions in November (Nabla=−5.0% [95% CI, −12.7% to +2.7%]; DAX=−0.0% [95% CI, −7.6% to +7.7%]) were smaller than in December.” |
| E4 | T1 | T2 vs C | O1 | full sample | November (first intervention month) | ai_vs_no_ai |  |  | In Clinical Practice with Ambient AI Scribes, Nabla versus Control on Time in notes per note, for full sample, at November (first intervention month). | p. 6 ✓ “Although not statistically significant in a month-to-month comparison, reductions in November (Nabla=−5.0% [95% CI, −12.7% to +2.7%]; DAX=−0.0% [95% CI, −7.6% to +7.7%]) were smaller than in December.” |
| E5 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, DAX versus Control on Time on unscheduled days, for full sample. | p. 8 ✓ “There were no differences in time spent in the EHR during unscheduled days or time spent in the EHR outside scheduled work hours ( Table 2 ).” |
| E6 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, Nabla versus Control on Time on unscheduled days, for full sample. | p. 8 ✓ “There were no differences in time spent in the EHR during unscheduled days or time spent in the EHR outside scheduled work hours ( Table 2 ).” |
| E7 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, DAX versus Control on Time outside scheduled hours, for full sample. | p. 8 ✓ “There were no differences in time spent in the EHR during unscheduled days or time spent in the EHR outside scheduled work hours ( Table 2 ).” |
| E8 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, Nabla versus Control on Time outside scheduled hours, for full sample. | p. 8 ✓ “There were no differences in time spent in the EHR during unscheduled days or time spent in the EHR outside scheduled work hours ( Table 2 ).” |
| E9 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, DAX versus Control on Mini-Z 2.0 Supportive work environment, for full sample. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |
| E10 | T1 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, Nabla versus Control on Mini-Z 2.0 Supportive work environment, for full sample. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |
| E11 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, DAX versus Control on Mini-Z 2.0 Work pace and EMR stress, for full sample. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |
| E12 | T1 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, Nabla versus Control on Mini-Z 2.0 Work pace and EMR stress, for full sample. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |
| E13 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, DAX versus Control on Mini-Z 2.0 Composite, for full sample. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |
| E14 | T1 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, Nabla versus Control on Mini-Z 2.0 Composite, for full sample. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |
| E15 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, DAX versus Control on PFI-WE (Work Exhaustion), for full sample. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |
| E16 | T1 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, Nabla versus Control on PFI-WE (Work Exhaustion), for full sample. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |
| E17 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, DAX versus Control on PTL (Physician Task Load), for full sample. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |
| E18 | T1 | T2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, Nabla versus Control on PTL (Physician Task Load), for full sample. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |
| E19 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, DAX versus Control on Binary Mini-Z 2.0 Single-item burnout, for full sample. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |
| E20 | T1 | T2 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, Nabla versus Control on Binary Mini-Z 2.0 Single-item burnout, for full sample. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |
| E21 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, DAX versus Control on Binary Mini-Z 2.0 Supportive work environment, for full sample. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |
| E22 | T1 | T2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, Nabla versus Control on Binary Mini-Z 2.0 Supportive work environment, for full sample. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |
| E23 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, DAX versus Control on Binary Mini-Z 2.0 Work pace and EMR stress, for full sample. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |
| E24 | T1 | T2 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical Practice with Ambient AI Scribes, Nabla versus Control on Binary Mini-Z 2.0 Work pace and EMR stress, for full sample. | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |
| E25 | T1 | T1 vs C2 | O13 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Clinically significant inaccuracy frequency, for full sample. | p. 6 ✓ “Inaccuracies were noted “occasionally” (DAX=2.7 [95% CI, 2.4 to 3.0]; Nabla=2.8 [95% CI, 2.6 to 3.0]) and bias “rarely” (DAX=1.6 [95% CI, 1.4 to 1.8]; Nabla=1.7 [95% CI, 1.5 to 1.9]) ( Table 3 ).” |
| E26 | T1 | T2 vs C2 | O13 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Clinically significant inaccuracy frequency, for full sample. | p. 6 ✓ “Inaccuracies were noted “occasionally” (DAX=2.7 [95% CI, 2.4 to 3.0]; Nabla=2.8 [95% CI, 2.6 to 3.0]) and bias “rarely” (DAX=1.6 [95% CI, 1.4 to 1.8]; Nabla=1.7 [95% CI, 1.5 to 1.9]) ( Table 3 ).” |
| E27 | T1 | T1 vs C2 | O14 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Bias frequency, for full sample. | p. 6 ✓ “Inaccuracies were noted “occasionally” (DAX=2.7 [95% CI, 2.4 to 3.0]; Nabla=2.8 [95% CI, 2.6 to 3.0]) and bias “rarely” (DAX=1.6 [95% CI, 1.4 to 1.8]; Nabla=1.7 [95% CI, 1.5 to 1.9]) ( Table 3 ).” |
| E28 | T1 | T2 vs C2 | O14 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Bias frequency, for full sample. | p. 6 ✓ “Inaccuracies were noted “occasionally” (DAX=2.7 [95% CI, 2.4 to 3.0]; Nabla=2.8 [95% CI, 2.6 to 3.0]) and bias “rarely” (DAX=1.6 [95% CI, 1.4 to 1.8]; Nabla=1.7 [95% CI, 1.5 to 1.9]) ( Table 3 ).” |
| E29 | T1 | T1 vs C2 | O15 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: I used the tool as often as I could, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E30 | T1 | T2 vs C2 | O15 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: I used the tool as often as I could, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E31 | T1 | T1 vs C2 | O16 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: The tool was easy to learn, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E32 | T1 | T2 vs C2 | O16 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: The tool was easy to learn, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E33 | T1 | T1 vs C2 | O17 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: The tool was easy to use, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E34 | T1 | T2 vs C2 | O17 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: The tool was easy to use, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E35 | T1 | T1 vs C2 | O18 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: The tool decreased the time I typically spend working on notes, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E36 | T1 | T2 vs C2 | O18 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: The tool decreased the time I typically spend working on notes, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E37 | T1 | T1 vs C2 | O19 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: The tool decreased the time I typically spend in the EHR outside of work hours, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E38 | T1 | T2 vs C2 | O19 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: The tool decreased the time I typically spend in the EHR outside of work hours, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E39 | T1 | T1 vs C2 | O20 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: The tool decreased the time it typically takes me to close patient encounters, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E40 | T1 | T2 vs C2 | O20 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: The tool decreased the time it typically takes me to close patient encounters, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E41 | T1 | T1 vs C2 | O21 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: The tool is suited for the documentation needs of my specialty, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E42 | T1 | T2 vs C2 | O21 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: The tool is suited for the documentation needs of my specialty, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E43 | T1 | T1 vs C2 | O22 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: I could see myself using the tool in the future, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E44 | T1 | T2 vs C2 | O22 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: I could see myself using the tool in the future, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E45 | T1 | T1 vs C2 | O23 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: The tool generated notes at least as good as my own, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E46 | T1 | T2 vs C2 | O23 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: The tool generated notes at least as good as my own, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E47 | T1 | T1 vs C2 | O24 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: The tool allowed me to engage more with my patients, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E48 | T1 | T2 vs C2 | O24 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: The tool allowed me to engage more with my patients, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E49 | T1 | T1 vs C2 | O25 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: Patients were generally okay with the use of the tool, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E50 | T1 | T2 vs C2 | O25 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: Patients were generally okay with the use of the tool, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E51 | T1 | T1 vs C2 | O26 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Estimate the percentage of patients who declined use, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E52 | T1 | T2 vs C2 | O26 | full sample |  | other |  | Table 3 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Estimate the percentage of patients who declined use, for full sample. | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral”” |
| E53 | T1 | T1 vs C2 | O27 | full sample |  | other |  | Table 4 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Reports of omission inaccuracies, for full sample. | p. 8 ✓ “When our physicians reported on inaccuracies, they highlighted multiple manifestations, ranging from omissions to pronoun errors, magnifying the ambiguity and nuance in the clinical output of LLMs” |
| E54 | T1 | T2 vs C2 | O27 | full sample |  | other |  | Table 4 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Reports of omission inaccuracies, for full sample. | p. 8 ✓ “When our physicians reported on inaccuracies, they highlighted multiple manifestations, ranging from omissions to pronoun errors, magnifying the ambiguity and nuance in the clinical output of LLMs” |
| E55 | T1 | T1 vs C2 | O28 | full sample |  | other |  | Table 4 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Reports of structure/content inaccuracies, for full sample. | p. 8 ✓ “When our physicians reported on inaccuracies, they highlighted multiple manifestations, ranging from omissions to pronoun errors, magnifying the ambiguity and nuance in the clinical output of LLMs” |
| E56 | T1 | T2 vs C2 | O28 | full sample |  | other |  | Table 4 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Reports of structure/content inaccuracies, for full sample. | p. 8 ✓ “When our physicians reported on inaccuracies, they highlighted multiple manifestations, ranging from omissions to pronoun errors, magnifying the ambiguity and nuance in the clinical output of LLMs” |
| E57 | T1 | T1 vs C2 | O29 | full sample |  | other |  | Table 4 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Reports of pronoun resolution inaccuracies, for full sample. | p. 8 ✓ “When our physicians reported on inaccuracies, they highlighted multiple manifestations, ranging from omissions to pronoun errors, magnifying the ambiguity and nuance in the clinical output of LLMs” |
| E58 | T1 | T2 vs C2 | O29 | full sample |  | other |  | Table 4 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Reports of pronoun resolution inaccuracies, for full sample. | p. 8 ✓ “When our physicians reported on inaccuracies, they highlighted multiple manifestations, ranging from omissions to pronoun errors, magnifying the ambiguity and nuance in the clinical output of LLMs” |
| E59 | T1 | T1 vs C2 | O30 | full sample |  | other |  | Table 4 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Reports of affirmation/negation detection inaccuracies, for full sample. | p. 8 ✓ “When our physicians reported on inaccuracies, they highlighted multiple manifestations, ranging from omissions to pronoun errors, magnifying the ambiguity and nuance in the clinical output of LLMs” |
| E60 | T1 | T2 vs C2 | O30 | full sample |  | other |  | Table 4 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Reports of affirmation/negation detection inaccuracies, for full sample. | p. 8 ✓ “When our physicians reported on inaccuracies, they highlighted multiple manifestations, ranging from omissions to pronoun errors, magnifying the ambiguity and nuance in the clinical output of LLMs” |
| E61 | T1 | T1 vs C2 | O31 | full sample |  | other |  | Table 4 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Reports of speech recognition inaccuracies, for full sample. | p. 8 ✓ “When our physicians reported on inaccuracies, they highlighted multiple manifestations, ranging from omissions to pronoun errors, magnifying the ambiguity and nuance in the clinical output of LLMs” |
| E62 | T1 | T2 vs C2 | O31 | full sample |  | other |  | Table 4 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Reports of speech recognition inaccuracies, for full sample. | p. 8 ✓ “When our physicians reported on inaccuracies, they highlighted multiple manifestations, ranging from omissions to pronoun errors, magnifying the ambiguity and nuance in the clinical output of LLMs” |
| E63 | T1 | T1 vs C2 | O32 | full sample |  | other |  | Table 4 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Reports of salience inaccuracies, for full sample. | p. 8 ✓ “When our physicians reported on inaccuracies, they highlighted multiple manifestations, ranging from omissions to pronoun errors, magnifying the ambiguity and nuance in the clinical output of LLMs” |
| E64 | T1 | T2 vs C2 | O32 | full sample |  | other |  | Table 4 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Reports of salience inaccuracies, for full sample. | p. 8 ✓ “When our physicians reported on inaccuracies, they highlighted multiple manifestations, ranging from omissions to pronoun errors, magnifying the ambiguity and nuance in the clinical output of LLMs” |
| E65 | T1 | T1 vs C2 | O33 | full sample |  | other |  | Table 4 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Reports of clinical attribution inaccuracies, for full sample. | p. 8 ✓ “When our physicians reported on inaccuracies, they highlighted multiple manifestations, ranging from omissions to pronoun errors, magnifying the ambiguity and nuance in the clinical output of LLMs” |
| E66 | T1 | T2 vs C2 | O33 | full sample |  | other |  | Table 4 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Reports of clinical attribution inaccuracies, for full sample. | p. 8 ✓ “When our physicians reported on inaccuracies, they highlighted multiple manifestations, ranging from omissions to pronoun errors, magnifying the ambiguity and nuance in the clinical output of LLMs” |
| E67 | T1 | T1 vs C2 | O34 | full sample |  | other |  | Table 4 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Reports of hallucination inaccuracies, for full sample. | p. 8 ✓ “When our physicians reported on inaccuracies, they highlighted multiple manifestations, ranging from omissions to pronoun errors, magnifying the ambiguity and nuance in the clinical output of LLMs” |
| E68 | T1 | T2 vs C2 | O34 | full sample |  | other |  | Table 4 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Reports of hallucination inaccuracies, for full sample. | p. 8 ✓ “When our physicians reported on inaccuracies, they highlighted multiple manifestations, ranging from omissions to pronoun errors, magnifying the ambiguity and nuance in the clinical output of LLMs” |
| E69 | T1 | T1 vs C2 | O35 | full sample |  | other |  | Table 4 | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Reports of speaker attribution inaccuracies, for full sample. | p. 8 ✓ “When our physicians reported on inaccuracies, they highlighted multiple manifestations, ranging from omissions to pronoun errors, magnifying the ambiguity and nuance in the clinical output of LLMs” |
| E70 | T1 | T2 vs C2 | O35 | full sample |  | other |  | Table 4 | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Reports of speaker attribution inaccuracies, for full sample. | p. 8 ✓ “When our physicians reported on inaccuracies, they highlighted multiple manifestations, ranging from omissions to pronoun errors, magnifying the ambiguity and nuance in the clinical output of LLMs” |
| E71 | T1 | T1 vs C2 | O36 | full sample |  | other |  |  | In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Scribe usage rate at patient visits, for full sample. | p. 6 ✓ “DAX was used at 8271 of 24,696 (33.5%) of patient visits, whereas Nabla was used at 6981 of 23,653 (29.5%) visits.” |
| E72 | T1 | T2 vs C2 | O36 | full sample |  | other |  |  | In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Scribe usage rate at patient visits, for full sample. | p. 6 ✓ “DAX was used at 8271 of 24,696 (33.5%) of patient visits, whereas Nabla was used at 6981 of 23,653 (29.5%) visits.” |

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

### E1 — In Clinical Practice with Ambient AI Scribes, DAX versus Control on Time in notes per note, for full sample, at December (second intervention month).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time in notes per note† | Linear mixed-effects model evaluating relative proportional change |  |  |  |  |  |  |  | −0.02 | -0.02 | other | proportional change |  | [-0.09, 0.06] | 0.66 | 0.66 |  |  | p. 6 ✓ “Time in notes per note† \| −0.02 \| −0.09 to 0.06 \| −0.10 \| −0.17 to −0.02 \|” | p. 6 ✓ “while the reduction in the DAX group did not significantly differ from the control group (−1.7%; 95% CI, −9.4% to +5.9%; P=0.66) ( Table 2 ).” |

*Why est_1 is the main estimate:* Primary outcome evaluated and presented in the main text and table.

### E2 — In Clinical Practice with Ambient AI Scribes, Nabla versus Control on Time in notes per note, for full sample, at December (second intervention month).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time in notes per note† | Linear mixed-effects model evaluating relative proportional change |  |  |  |  |  |  |  | −0.10 | -0.1 | other | proportional change |  | [-0.17, -0.02] | 0.02 | 0.02 |  |  | p. 6 ✓ “Time in notes per note† \| −0.02 \| −0.09 to 0.06 \| −0.10 \| −0.17 to −0.02 \|” | p. 6 ✓ “The reduction in the Nabla group was significantly larger than in the control group (−9.5% [95% confidence interval (CI), −17.2% to −1.8%; P=0.02)” |

*Why est_2 is the main estimate:* Primary outcome evaluated and presented in the main text and table.

### E3 — In Clinical Practice with Ambient AI Scribes, DAX versus Control on Time in notes per note, for full sample, at November (first intervention month).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | text | Month-to-month comparison in November |  |  |  |  |  |  |  | −0.0% | 0.0 | percent_change | % |  | [-7.6, 7.7] |  |  |  |  | p. 6 ✓ “Although not statistically significant in a month-to-month comparison, reductions in November (Nabla=−5.0% [95% CI, −12.7% to +2.7%]; DAX=−0.0% [95% CI, −7.6% to +7.7%]) were smaller than in December.” |  |

*Why est_3 is the main estimate:* Reported in text as a month-to-month comparison supporting the main result.

### E4 — In Clinical Practice with Ambient AI Scribes, Nabla versus Control on Time in notes per note, for full sample, at November (first intervention month).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | text | Month-to-month comparison in November |  |  |  |  |  |  |  | −5.0% | -5.0 | percent_change | % |  | [-12.7, 2.7] |  |  |  |  | p. 6 ✓ “Although not statistically significant in a month-to-month comparison, reductions in November (Nabla=−5.0% [95% CI, −12.7% to +2.7%]; DAX=−0.0% [95% CI, −7.6% to +7.7%]) were smaller than in December.” |  |

*Why est_4 is the main estimate:* Reported in text as a month-to-month comparison supporting the main result.

### E5 — In Clinical Practice with Ambient AI Scribes, DAX versus Control on Time on unscheduled days, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time on unscheduled days | Linear mixed-effects model evaluating relative proportional change |  |  |  |  |  |  |  | 0.14 | 0.14 | other | proportional change |  | [-0.05, 0.33] |  |  |  |  | p. 6 ✓ “Time on unscheduled days \| 0.14 \| −0.05 to 0.33 \| 0.06 \| −0.13 to 0.26 \|” |  |

*Why est_5 is the main estimate:* Secondary outcomes presented in the main table.

### E6 — In Clinical Practice with Ambient AI Scribes, Nabla versus Control on Time on unscheduled days, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time on unscheduled days | Linear mixed-effects model evaluating relative proportional change |  |  |  |  |  |  |  | 0.06 | 0.06 | other | proportional change |  | [-0.13, 0.26] |  |  |  |  | p. 6 ✓ “Time on unscheduled days \| 0.14 \| −0.05 to 0.33 \| 0.06 \| −0.13 to 0.26 \|” |  |

*Why est_6 is the main estimate:* Secondary outcomes presented in the main table.

### E7 — In Clinical Practice with Ambient AI Scribes, DAX versus Control on Time outside scheduled hours, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time outside scheduled hours | Linear mixed-effects model evaluating relative proportional change |  |  |  |  |  |  |  | 0.09 | 0.09 | other | proportional change |  | [-0.14, 0.32] |  |  |  |  | p. 6 ✓ “Time outside scheduled hours \| 0.09 \| −0.14 to 0.32 \| 0.08 \| −0.15 to 0.31 \|” |  |

*Why est_7 is the main estimate:* Secondary outcomes presented in the main table.

### E8 — In Clinical Practice with Ambient AI Scribes, Nabla versus Control on Time outside scheduled hours, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time outside scheduled hours | Linear mixed-effects model evaluating relative proportional change |  |  |  |  |  |  |  | 0.08 | 0.08 | other | proportional change |  | [-0.15, 0.31] |  |  |  |  | p. 6 ✓ “Time outside scheduled hours \| 0.09 \| −0.14 to 0.32 \| 0.08 \| −0.15 to 0.31 \|” |  |

*Why est_8 is the main estimate:* Secondary outcomes presented in the main table.

### E9 — In Clinical Practice with Ambient AI Scribes, DAX versus Control on Mini-Z 2.0 Supportive work environment, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Supportive work environment | Unadjusted linear regression models of absolute change from baseline to postintervention |  |  |  |  |  |  |  | 1.51 | 1.51 | difference_in_differences | points |  | [0.55, 2.47] |  |  |  |  | p. 6 ✓ “Supportive work environment \| 1.51 \| 0.55 to 2.47 \| 1.55 \| 0.59 to 2.51 \|” |  |

*Why est_9 is the main estimate:* Secondary outcomes presented in the main table.

### E10 — In Clinical Practice with Ambient AI Scribes, Nabla versus Control on Mini-Z 2.0 Supportive work environment, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Supportive work environment | Unadjusted linear regression models of absolute change from baseline to postintervention |  |  |  |  |  |  |  | 1.55 | 1.55 | difference_in_differences | points |  | [0.59, 2.51] |  |  |  |  | p. 6 ✓ “Supportive work environment \| 1.51 \| 0.55 to 2.47 \| 1.55 \| 0.59 to 2.51 \|” |  |

*Why est_10 is the main estimate:* Secondary outcomes presented in the main table.

### E11 — In Clinical Practice with Ambient AI Scribes, DAX versus Control on Mini-Z 2.0 Work pace and EMR stress, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Work pace and EMR stress | Unadjusted linear regression models of absolute change from baseline to postintervention |  |  |  |  |  |  |  | 1.41 | 1.41 | difference_in_differences | points |  | [0.38, 2.43] |  |  |  |  | p. 6 ✓ “Work pace and EMR stress \| 1.41 \| 0.38 to 2.43 \| 1.20 \| 0.18 to 2.23 \|” |  |

*Why est_11 is the main estimate:* Secondary outcomes presented in the main table.

### E12 — In Clinical Practice with Ambient AI Scribes, Nabla versus Control on Mini-Z 2.0 Work pace and EMR stress, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Work pace and EMR stress | Unadjusted linear regression models of absolute change from baseline to postintervention |  |  |  |  |  |  |  | 1.20 | 1.2 | difference_in_differences | points |  | [0.18, 2.23] |  |  |  |  | p. 6 ✓ “Work pace and EMR stress \| 1.41 \| 0.38 to 2.43 \| 1.20 \| 0.18 to 2.23 \|” |  |

*Why est_12 is the main estimate:* Secondary outcomes presented in the main table.

### E13 — In Clinical Practice with Ambient AI Scribes, DAX versus Control on Mini-Z 2.0 Composite, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Composite | Unadjusted linear regression models of absolute change from baseline to postintervention |  |  |  |  |  |  |  | 2.83 | 2.83 | difference_in_differences | points |  | [1.28, 4.37] |  |  |  |  | p. 6 ✓ “Composite \| 2.83 \| 1.28 to 4.37 \| 2.69 \| 1.14 to 4.23 \|” |  |

*Why est_13 is the main estimate:* Secondary outcomes presented in the main table.

### E14 — In Clinical Practice with Ambient AI Scribes, Nabla versus Control on Mini-Z 2.0 Composite, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Composite | Unadjusted linear regression models of absolute change from baseline to postintervention |  |  |  |  |  |  |  | 2.69 | 2.69 | difference_in_differences | points |  | [1.14, 4.23] |  |  |  |  | p. 6 ✓ “Composite \| 2.83 \| 1.28 to 4.37 \| 2.69 \| 1.14 to 4.23 \|” |  |

*Why est_14 is the main estimate:* Secondary outcomes presented in the main table.

### E15 — In Clinical Practice with Ambient AI Scribes, DAX versus Control on PFI-WE (Work Exhaustion), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 2, col DAX vs. Control Difference, row PFI-WE | Unadjusted linear regression models of absolute change from baseline to postintervention |  |  |  |  |  |  |  | −0.32 | -0.32 | difference_in_differences | points |  | [-0.55, -0.08] |  |  |  |  | p. 6 ✓ “PFI-WE \| −0.32 \| −0.55 to −0.08 \| −0.23 \| −0.46 to 0.01 \|” |  |

*Why est_15 is the main estimate:* Secondary outcomes presented in the main table.

### E16 — In Clinical Practice with Ambient AI Scribes, Nabla versus Control on PFI-WE (Work Exhaustion), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table 2, col Nabla vs. Control Difference, row PFI-WE | Unadjusted linear regression models of absolute change from baseline to postintervention |  |  |  |  |  |  |  | −0.23 | -0.23 | difference_in_differences | points |  | [-0.46, 0.01] |  |  |  |  | p. 6 ✓ “PFI-WE \| −0.32 \| −0.55 to −0.08 \| −0.23 \| −0.46 to 0.01 \|” |  |

*Why est_16 is the main estimate:* Secondary outcomes presented in the main table.

### E17 — In Clinical Practice with Ambient AI Scribes, DAX versus Control on PTL (Physician Task Load), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 2, col DAX vs. Control Difference, row PTL | Unadjusted linear regression models of absolute change from baseline to postintervention |  |  |  |  |  |  |  | −39.89 | -39.89 | difference_in_differences | points |  | [-71.88, -7.9] |  |  |  |  | p. 6 ✓ “PTL \| −39.89 \| −71.88 to −7.90 \| −31.69 \| −63.79 to 0.42 \|” |  |

*Why est_17 is the main estimate:* Secondary outcomes presented in the main table.

### E18 — In Clinical Practice with Ambient AI Scribes, Nabla versus Control on PTL (Physician Task Load), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table 2, col Nabla vs. Control Difference, row PTL | Unadjusted linear regression models of absolute change from baseline to postintervention |  |  |  |  |  |  |  | −31.69 | -31.69 | difference_in_differences | points |  | [-63.79, 0.42] |  |  |  |  | p. 6 ✓ “PTL \| −39.89 \| −71.88 to −7.90 \| −31.69 \| −63.79 to 0.42 \|” |  |

*Why est_18 is the main estimate:* Secondary outcomes presented in the main table.

### E19 — In Clinical Practice with Ambient AI Scribes, DAX versus Control on Binary Mini-Z 2.0 Single-item burnout, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Single-item burnout | Logistic regression models of postintervention responses adjusting for baseline |  |  |  |  |  |  |  | 0.78 | 0.78 | ratio | Odds Ratio |  | [0.4, 1.54] |  |  |  |  | p. 6 ✓ “Single-item burnout \| 0.78 \| 0.40 to 1.54 \| 0.67 \| 0.34 to 1.34 \|” |  |

*Why est_19 is the main estimate:* Secondary outcomes presented in the main table.

### E20 — In Clinical Practice with Ambient AI Scribes, Nabla versus Control on Binary Mini-Z 2.0 Single-item burnout, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Single-item burnout | Logistic regression models of postintervention responses adjusting for baseline |  |  |  |  |  |  |  | 0.67 | 0.67 | ratio | Odds Ratio |  | [0.34, 1.34] |  |  |  |  | p. 6 ✓ “Single-item burnout \| 0.78 \| 0.40 to 1.54 \| 0.67 \| 0.34 to 1.34 \|” |  |

*Why est_20 is the main estimate:* Secondary outcomes presented in the main table.

### E21 — In Clinical Practice with Ambient AI Scribes, DAX versus Control on Binary Mini-Z 2.0 Supportive work environment, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Supportive work environment | Logistic regression models of postintervention responses adjusting for baseline |  |  |  |  |  |  |  | 1.87 | 1.87 | ratio | Odds Ratio |  | [0.83, 4.23] |  |  |  |  | p. 6 ✓ “Supportive work environment \| 1.87 \| 0.83 to 4.23 \| 1.84 \| 0.82 to 4.14 \|” |  |

*Why est_21 is the main estimate:* Secondary outcomes presented in the main table.

### E22 — In Clinical Practice with Ambient AI Scribes, Nabla versus Control on Binary Mini-Z 2.0 Supportive work environment, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Supportive work environment | Logistic regression models of postintervention responses adjusting for baseline |  |  |  |  |  |  |  | 1.84 | 1.84 | ratio | Odds Ratio |  | [0.82, 4.14] |  |  |  |  | p. 6 ✓ “Supportive work environment \| 1.87 \| 0.83 to 4.23 \| 1.84 \| 0.82 to 4.14 \|” |  |

*Why est_22 is the main estimate:* Secondary outcomes presented in the main table.

### E23 — In Clinical Practice with Ambient AI Scribes, DAX versus Control on Binary Mini-Z 2.0 Work pace and EMR stress, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Work pace and EMR stress | Logistic regression models of postintervention responses adjusting for baseline |  |  |  |  |  |  |  | 1.90 | 1.9 | ratio | Odds Ratio |  | [0.17, 21.54] |  |  |  |  | p. 6 ✓ “Work pace and EMR stress \| 1.90 \| 0.17 to 21.54 \| 1.87 \| 0.17 to 21.19 \|” |  |

*Why est_23 is the main estimate:* Secondary outcomes presented in the main table.

### E24 — In Clinical Practice with Ambient AI Scribes, Nabla versus Control on Binary Mini-Z 2.0 Work pace and EMR stress, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Work pace and EMR stress | Logistic regression models of postintervention responses adjusting for baseline |  |  |  |  |  |  |  | 1.87 | 1.87 | ratio | Odds Ratio |  | [0.17, 21.19] |  |  |  |  | p. 6 ✓ “Work pace and EMR stress \| 1.90 \| 0.17 to 21.54 \| 1.87 \| 0.17 to 21.19 \|” |  |

*Why est_24 is the main estimate:* Secondary outcomes presented in the main table.

### E25 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Clinically significant inaccuracy frequency, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | Table 3, panel Inaccuracies and bias†, col DAX (N=65) Mean (SD), row In the last 2 months, how often did an ambient scribe-generated note contain at least one clinically significant inaccuracy (e.g., hallucination, omission, or addition)? | Descriptive statistics from poststudy survey |  |  |  | 65 | 2.7 | 1.1 |  |  |  |  |  |  | [2.4, 3.0] |  |  |  |  | p. 7 ✓ “In the last 2 months, how often did an ambient scribe-generated note contain at least one clinically significant inaccuracy (e.g., hallucination, omission, or addition)? \| 2.7 (1.1) \| 2.8 (1.0) \|” | p. 6 ✓ “Inaccuracies were noted “occasionally” (DAX=2.7 [95% CI, 2.4 to 3.0]; Nabla=2.8 [95% CI, 2.6 to 3.0]) and bias “rarely” (DAX=1.6 [95% CI, 1.4 to 1.8]; Nabla=1.7 [95% CI, 1.5 to 1.9]) ( Table 3 ).” |

*Why est_25 is the main estimate:* Main table displaying survey assessments for inaccuracies.

### E26 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Clinically significant inaccuracy frequency, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table 3, panel Inaccuracies and bias†, col Nabla (N=65) Mean (SD), row In the last 2 months, how often did an ambient scribe-generated note contain at least one clinically significant inaccuracy (e.g., hallucination, omission, or addition)? | Descriptive statistics from poststudy survey |  |  |  | 65 | 2.8 | 1.0 |  |  |  |  |  |  | [2.6, 3.0] |  |  |  |  | p. 7 ✓ “In the last 2 months, how often did an ambient scribe-generated note contain at least one clinically significant inaccuracy (e.g., hallucination, omission, or addition)? \| 2.7 (1.1) \| 2.8 (1.0) \|” | p. 6 ✓ “Inaccuracies were noted “occasionally” (DAX=2.7 [95% CI, 2.4 to 3.0]; Nabla=2.8 [95% CI, 2.6 to 3.0]) and bias “rarely” (DAX=1.6 [95% CI, 1.4 to 1.8]; Nabla=1.7 [95% CI, 1.5 to 1.9]) ( Table 3 ).” |

*Why est_26 is the main estimate:* Main table displaying survey assessments for inaccuracies.

### E27 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Bias frequency, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | Table 3, panel Inaccuracies and bias†, col DAX (N=65) Mean (SD), row In the last 2 months, how often did an ambient scribe-generated note contain bias (e.g., unfair or skewed perspectives)? | Descriptive statistics from poststudy survey |  |  |  | 65 | 1.6 | 0.9 |  |  |  |  |  |  | [1.4, 1.8] |  |  |  |  | p. 7 ✓ “In the last 2 months, how often did an ambient scribe-generated note contain bias (e.g., unfair or skewed perspectives)? \| 1.6 (0.9) \| 1.7 (0.9) \|” | p. 6 ✓ “Inaccuracies were noted “occasionally” (DAX=2.7 [95% CI, 2.4 to 3.0]; Nabla=2.8 [95% CI, 2.6 to 3.0]) and bias “rarely” (DAX=1.6 [95% CI, 1.4 to 1.8]; Nabla=1.7 [95% CI, 1.5 to 1.9]) ( Table 3 ).” |

*Why est_27 is the main estimate:* Main table displaying survey assessments for bias.

### E28 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Bias frequency, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | Table 3, panel Inaccuracies and bias†, col Nabla (N=65) Mean (SD), row In the last 2 months, how often did an ambient scribe-generated note contain bias (e.g., unfair or skewed perspectives)? | Descriptive statistics from poststudy survey |  |  |  | 65 | 1.7 | 0.9 |  |  |  |  |  |  | [1.5, 1.9] |  |  |  |  | p. 7 ✓ “In the last 2 months, how often did an ambient scribe-generated note contain bias (e.g., unfair or skewed perspectives)? \| 1.6 (0.9) \| 1.7 (0.9) \|” | p. 6 ✓ “Inaccuracies were noted “occasionally” (DAX=2.7 [95% CI, 2.4 to 3.0]; Nabla=2.8 [95% CI, 2.6 to 3.0]) and bias “rarely” (DAX=1.6 [95% CI, 1.4 to 1.8]; Nabla=1.7 [95% CI, 1.5 to 1.9]) ( Table 3 ).” |

*Why est_28 is the main estimate:* Main table displaying survey assessments for bias.

### E29 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: I used the tool as often as I could, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row I used the tool as often as I could. | Descriptive statistics from poststudy survey |  |  |  | 65 | 3.8 | 1.4 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “I used the tool as often as I could. \| 3.8 (1.4) \| 3.6 (1.4) \|” |  |

*Why est_29 is the main estimate:* Main table displaying survey assessments for usability.

### E30 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: I used the tool as often as I could, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row I used the tool as often as I could. | Descriptive statistics from poststudy survey |  |  |  | 65 | 3.6 | 1.4 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “I used the tool as often as I could. \| 3.8 (1.4) \| 3.6 (1.4) \|” |  |

*Why est_30 is the main estimate:* Main table displaying survey assessments for usability.

### E31 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: The tool was easy to learn, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31 | main | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool was easy to learn. | Descriptive statistics from poststudy survey |  |  |  | 65 | 4.2 | 1.1 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool was easy to learn. \| 4.2 (1.1) \| 4.1 (0.9) \|” |  |

*Why est_31 is the main estimate:* Main table displaying survey assessments for usability.

### E32 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: The tool was easy to learn, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool was easy to learn. | Descriptive statistics from poststudy survey |  |  |  | 65 | 4.1 | 0.9 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool was easy to learn. \| 4.2 (1.1) \| 4.1 (0.9) \|” |  |

*Why est_32 is the main estimate:* Main table displaying survey assessments for usability.

### E33 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: The tool was easy to use, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_33 | main | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool was easy to use. | Descriptive statistics from poststudy survey |  |  |  | 65 | 4.2 | 1.1 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool was easy to use. \| 4.2 (1.1) \| 3.9 (1.0) \|” |  |

*Why est_33 is the main estimate:* Main table displaying survey assessments for usability.

### E34 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: The tool was easy to use, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool was easy to use. | Descriptive statistics from poststudy survey |  |  |  | 65 | 3.9 | 1.0 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool was easy to use. \| 4.2 (1.1) \| 3.9 (1.0) \|” |  |

*Why est_34 is the main estimate:* Main table displaying survey assessments for usability.

### E35 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: The tool decreased the time I typically spend working on notes, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35 | main | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool decreased the time I typically spend working on notes in the clinic. | Descriptive statistics from poststudy survey |  |  |  | 65 | 3.7 | 1.3 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool decreased the time I typically spend working on notes in the clinic. \| 3.7 (1.3) \| 3.5 (1.2) \|” |  |

*Why est_35 is the main estimate:* Main table displaying survey assessments for usability.

### E36 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: The tool decreased the time I typically spend working on notes, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool decreased the time I typically spend working on notes in the clinic. | Descriptive statistics from poststudy survey |  |  |  | 65 | 3.5 | 1.2 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool decreased the time I typically spend working on notes in the clinic. \| 3.7 (1.3) \| 3.5 (1.2) \|” |  |

*Why est_36 is the main estimate:* Main table displaying survey assessments for usability.

### E37 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: The tool decreased the time I typically spend in the EHR outside of work hours, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37 | main | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool decreased the time I typically spend in the EHR outside of work hours. | Descriptive statistics from poststudy survey |  |  |  | 65 | 3.6 | 1.4 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool decreased the time I typically spend in the EHR outside of work hours. \| 3.6 (1.4) \| 3.4 (1.2) \|” |  |

*Why est_37 is the main estimate:* Main table displaying survey assessments for usability.

### E38 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: The tool decreased the time I typically spend in the EHR outside of work hours, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool decreased the time I typically spend in the EHR outside of work hours. | Descriptive statistics from poststudy survey |  |  |  | 65 | 3.4 | 1.2 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool decreased the time I typically spend in the EHR outside of work hours. \| 3.6 (1.4) \| 3.4 (1.2) \|” |  |

*Why est_38 is the main estimate:* Main table displaying survey assessments for usability.

### E39 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: The tool decreased the time it typically takes me to close patient encounters, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_39 | main | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool decreased the time it typically takes me to close patient encounters. | Descriptive statistics from poststudy survey |  |  |  | 65 | 3.8 | 1.3 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool decreased the time it typically takes me to close patient encounters. \| 3.8 (1.3) \| 3.4 (1.3) \|” |  |

*Why est_39 is the main estimate:* Main table displaying survey assessments for usability.

### E40 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: The tool decreased the time it typically takes me to close patient encounters, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_40 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool decreased the time it typically takes me to close patient encounters. | Descriptive statistics from poststudy survey |  |  |  | 65 | 3.4 | 1.3 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool decreased the time it typically takes me to close patient encounters. \| 3.8 (1.3) \| 3.4 (1.3) \|” |  |

*Why est_40 is the main estimate:* Main table displaying survey assessments for usability.

### E41 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: The tool is suited for the documentation needs of my specialty, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41 | main | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool is suited for the documentation needs of my specialty. | Descriptive statistics from poststudy survey |  |  |  | 65 | 3.6 | 1.3 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool is suited for the documentation needs of my specialty. \| 3.6 (1.3) \| 3.2 (1.3) \|” |  |

*Why est_41 is the main estimate:* Main table displaying survey assessments for usability.

### E42 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: The tool is suited for the documentation needs of my specialty, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_42 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool is suited for the documentation needs of my specialty. | Descriptive statistics from poststudy survey |  |  |  | 65 | 3.2 | 1.3 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The tool is suited for the documentation needs of my specialty. \| 3.6 (1.3) \| 3.2 (1.3) \|” |  |

*Why est_42 is the main estimate:* Main table displaying survey assessments for usability.

### E43 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: I could see myself using the tool in the future, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_43 | main | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row I could see myself using the tool in the future. | Descriptive statistics from poststudy survey |  |  |  | 65 | 4.1 | 1.1 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “I could see myself using the tool in the future. \| 4.1 (1.1) \| 3.8 (1.3) \|” |  |

*Why est_43 is the main estimate:* Main table displaying survey assessments for usability.

### E44 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: I could see myself using the tool in the future, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_44 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row I could see myself using the tool in the future. | Descriptive statistics from poststudy survey |  |  |  | 65 | 3.8 | 1.3 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “I could see myself using the tool in the future. \| 4.1 (1.1) \| 3.8 (1.3) \|” |  |

*Why est_44 is the main estimate:* Main table displaying survey assessments for usability.

### E45 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: The tool generated notes at least as good as my own, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_45 | main | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool generated notes at least as good as my own. | Descriptive statistics from poststudy survey |  |  |  | 65 | 3.4 | 1.4 |  |  |  |  |  |  | [3.1, 3.7] |  |  |  |  | p. 7 ✓ “The tool generated notes at least as good as my own. \| 3.4 (1.4) \| 2.9 (1.3) \|” | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral” (DAX=3.4 [95% CI, 3.1 to 3.7]; Nabla=2.9 [95% CI, 2.6 to 3.2]).” |

*Why est_45 is the main estimate:* Main table displaying survey assessments for usability.

### E46 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: The tool generated notes at least as good as my own, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_46 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool generated notes at least as good as my own. | Descriptive statistics from poststudy survey |  |  |  | 65 | 2.9 | 1.3 |  |  |  |  |  |  | [2.6, 3.2] |  |  |  |  | p. 7 ✓ “The tool generated notes at least as good as my own. \| 3.4 (1.4) \| 2.9 (1.3) \|” | p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral” (DAX=3.4 [95% CI, 3.1 to 3.7]; Nabla=2.9 [95% CI, 2.6 to 3.2]).” |

*Why est_46 is the main estimate:* Main table displaying survey assessments for usability.

### E47 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: The tool allowed me to engage more with my patients, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_47 | main | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool allowed me to engage more with my patients. | Descriptive statistics from poststudy survey |  |  |  | 65 | 4.2 | 1.0 |  |  |  |  |  |  | [4.0, 4.4] |  |  |  |  | p. 7 ✓ “The tool allowed me to engage more with my patients. \| 4.2 (1.0) \| 3.8 (1.1) \|” | p. 8 ✓ “Users rated both scribes highly on improving physicians’ ability to engage with patients (DAX=4.2 [95% CI, 4.0 to 4.4]; Nabla=3.8 [95% CI, 3.5 to 4.1]) and patients’ receptiveness to their use (each scribe=4.4 [95% CI, 4.2–4.6]) ( Table 3 ).” |

*Why est_47 is the main estimate:* Main table displaying survey assessments for usability.

### E48 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: The tool allowed me to engage more with my patients, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_48 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool allowed me to engage more with my patients. | Descriptive statistics from poststudy survey |  |  |  | 65 | 3.8 | 1.1 |  |  |  |  |  |  | [3.5, 4.1] |  |  |  |  | p. 7 ✓ “The tool allowed me to engage more with my patients. \| 4.2 (1.0) \| 3.8 (1.1) \|” | p. 8 ✓ “Users rated both scribes highly on improving physicians’ ability to engage with patients (DAX=4.2 [95% CI, 4.0 to 4.4]; Nabla=3.8 [95% CI, 3.5 to 4.1]) and patients’ receptiveness to their use (each scribe=4.4 [95% CI, 4.2–4.6]) ( Table 3 ).” |

*Why est_48 is the main estimate:* Main table displaying survey assessments for usability.

### E49 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Usability: Patients were generally okay with the use of the tool, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_49 | main | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row Patients were generally okay with the use of the tool. | Descriptive statistics from poststudy survey |  |  |  | 65 | 4.4 | 0.9 |  |  |  |  |  |  | [4.2, 4.6] |  |  |  |  | p. 7 ✓ “Patients were generally okay with the use of the tool. \| 4.4 (0.9) \| 4.4 (0.9) \|” | p. 8 ✓ “Users rated both scribes highly on improving physicians’ ability to engage with patients (DAX=4.2 [95% CI, 4.0 to 4.4]; Nabla=3.8 [95% CI, 3.5 to 4.1]) and patients’ receptiveness to their use (each scribe=4.4 [95% CI, 4.2–4.6]) ( Table 3 ).” |

*Why est_49 is the main estimate:* Main table displaying survey assessments for usability.

### E50 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Usability: Patients were generally okay with the use of the tool, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_50 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row Patients were generally okay with the use of the tool. | Descriptive statistics from poststudy survey |  |  |  | 65 | 4.4 | 0.9 |  |  |  |  |  |  | [4.2, 4.6] |  |  |  |  | p. 7 ✓ “Patients were generally okay with the use of the tool. \| 4.4 (0.9) \| 4.4 (0.9) \|” | p. 8 ✓ “Users rated both scribes highly on improving physicians’ ability to engage with patients (DAX=4.2 [95% CI, 4.0 to 4.4]; Nabla=3.8 [95% CI, 3.5 to 4.1]) and patients’ receptiveness to their use (each scribe=4.4 [95% CI, 4.2–4.6]) ( Table 3 ).” |

*Why est_50 is the main estimate:* Main table displaying survey assessments for usability.

### E51 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Estimate the percentage of patients who declined use, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_51 | main | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row Estimate the percentage of patients who declined use of this tool.§ | Descriptive statistics from poststudy survey |  |  |  | 65 | 6.4 | 12.1 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Estimate the percentage of patients who declined use of this tool.§ \| 6.4% (12.1%) \| 7.2% (15.1%) \|” |  |

*Why est_51 is the main estimate:* Main table displaying survey assessments for usability.

### E52 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Estimate the percentage of patients who declined use, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_52 | main | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row Estimate the percentage of patients who declined use of this tool.§ | Descriptive statistics from poststudy survey |  |  |  | 65 | 7.2 | 15.1 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Estimate the percentage of patients who declined use of this tool.§ \| 6.4% (12.1%) \| 7.2% (15.1%) \|” |  |

*Why est_52 is the main estimate:* Main table displaying survey assessments for usability.

### E53 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Reports of omission inaccuracies, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_53 | main | Table 4, col Vendor (N) DAX (N=26), row Omission | Categorized free-text responses from poststudy survey |  |  |  | 26 | 4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Omission \| “... \| 4 \| 8 \|” |  |

*Why est_53 is the main estimate:* Main table displaying reports of specific inaccuracy frequencies.

### E54 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Reports of omission inaccuracies, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_54 | main | Table 4, col Vendor (N) Nabla (N=25), row Omission | Categorized free-text responses from poststudy survey |  |  |  | 25 | 8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Omission \| “... \| 4 \| 8 \|” |  |

*Why est_54 is the main estimate:* Main table displaying reports of specific inaccuracy frequencies.

### E55 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Reports of structure/content inaccuracies, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_55 | main | Table 4, col Vendor (N) DAX (N=26), row Structure/content | Categorized free-text responses from poststudy survey |  |  |  | 26 | 7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Structure/content \| “... \| 7 \| 4 \|” |  |

*Why est_55 is the main estimate:* Main table displaying reports of specific inaccuracy frequencies.

### E56 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Reports of structure/content inaccuracies, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_56 | main | Table 4, col Vendor (N) Nabla (N=25), row Structure/content | Categorized free-text responses from poststudy survey |  |  |  | 25 | 4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Structure/content \| “... \| 7 \| 4 \|” |  |

*Why est_56 is the main estimate:* Main table displaying reports of specific inaccuracy frequencies.

### E57 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Reports of pronoun resolution inaccuracies, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_57 | main | Table 4, col Vendor (N) DAX (N=26), row Pronoun resolution | Categorized free-text responses from poststudy survey |  |  |  | 26 | 8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Pronoun resolution \| “... \| 8 \| 0 \|” |  |

*Why est_57 is the main estimate:* Main table displaying reports of specific inaccuracy frequencies.

### E58 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Reports of pronoun resolution inaccuracies, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_58 | main | Table 4, col Vendor (N) Nabla (N=25), row Pronoun resolution | Categorized free-text responses from poststudy survey |  |  |  | 25 | 0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Pronoun resolution \| “... \| 8 \| 0 \|” |  |

*Why est_58 is the main estimate:* Main table displaying reports of specific inaccuracy frequencies.

### E59 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Reports of affirmation/negation detection inaccuracies, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_59 | main | Table 4, col Vendor (N) DAX (N=26), row Affirmation/negation detection | Categorized free-text responses from poststudy survey |  |  |  | 26 | 0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Affirmation/negation detection” |  |

*Why est_59 is the main estimate:* Main table displaying reports of specific inaccuracy frequencies.

### E60 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Reports of affirmation/negation detection inaccuracies, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_60 | main | Table 4, col Vendor (N) Nabla (N=25), row Affirmation/negation detection | Categorized free-text responses from poststudy survey |  |  |  | 25 | 4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Affirmation/negation detection” |  |

*Why est_60 is the main estimate:* Main table displaying reports of specific inaccuracy frequencies.

### E61 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Reports of speech recognition inaccuracies, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_61 | main | Table 4, col Vendor (N) DAX (N=26), row Speech recognition | Categorized free-text responses from poststudy survey |  |  |  | 26 | 1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Speech recognition \| “... \| 1 \| 2 \|” |  |

*Why est_61 is the main estimate:* Main table displaying reports of specific inaccuracy frequencies.

### E62 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Reports of speech recognition inaccuracies, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_62 | main | Table 4, col Vendor (N) Nabla (N=25), row Speech recognition | Categorized free-text responses from poststudy survey |  |  |  | 25 | 2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Speech recognition \| “... \| 1 \| 2 \|” |  |

*Why est_62 is the main estimate:* Main table displaying reports of specific inaccuracy frequencies.

### E63 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Reports of salience inaccuracies, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_63 | main | Table 4, col Vendor (N) DAX (N=26), row Salience | Categorized free-text responses from poststudy survey |  |  |  | 26 | 2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Salience \| “... \| 2 \| 1 \|” |  |

*Why est_63 is the main estimate:* Main table displaying reports of specific inaccuracy frequencies.

### E64 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Reports of salience inaccuracies, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_64 | main | Table 4, col Vendor (N) Nabla (N=25), row Salience | Categorized free-text responses from poststudy survey |  |  |  | 25 | 1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Salience \| “... \| 2 \| 1 \|” |  |

*Why est_64 is the main estimate:* Main table displaying reports of specific inaccuracy frequencies.

### E65 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Reports of clinical attribution inaccuracies, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_65 | main | Table 4, col Vendor (N) DAX (N=26), row Clinical attribution | Categorized free-text responses from poststudy survey |  |  |  | 26 | 0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Clinical attribution” |  |

*Why est_65 is the main estimate:* Main table displaying reports of specific inaccuracy frequencies.

### E66 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Reports of clinical attribution inaccuracies, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_66 | main | Table 4, col Vendor (N) Nabla (N=25), row Clinical attribution | Categorized free-text responses from poststudy survey |  |  |  | 25 | 2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Clinical attribution” |  |

*Why est_66 is the main estimate:* Main table displaying reports of specific inaccuracy frequencies.

### E67 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Reports of hallucination inaccuracies, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_67 | main | Table 4, col Vendor (N) DAX (N=26), row Hallucination | Categorized free-text responses from poststudy survey |  |  |  | 26 | 1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Hallucination \| “... \| 1 \| 1 \|” |  |

*Why est_67 is the main estimate:* Main table displaying reports of specific inaccuracy frequencies.

### E68 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Reports of hallucination inaccuracies, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_68 | main | Table 4, col Vendor (N) Nabla (N=25), row Hallucination | Categorized free-text responses from poststudy survey |  |  |  | 25 | 1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Hallucination \| “... \| 1 \| 1 \|” |  |

*Why est_68 is the main estimate:* Main table displaying reports of specific inaccuracy frequencies.

### E69 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Reports of speaker attribution inaccuracies, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_69 | main | Table 4, col Vendor (N) DAX (N=26), row Speaker attribution | Categorized free-text responses from poststudy survey |  |  |  | 26 | 0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Speaker attribution” |  |

*Why est_69 is the main estimate:* Main table displaying reports of specific inaccuracy frequencies.

### E70 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Reports of speaker attribution inaccuracies, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_70 | main | Table 4, col Vendor (N) Nabla (N=25), row Speaker attribution | Categorized free-text responses from poststudy survey |  |  |  | 25 | 2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Speaker attribution” |  |

*Why est_70 is the main estimate:* Main table displaying reports of specific inaccuracy frequencies.

### E71 — In Clinical Practice with Ambient AI Scribes, DAX versus No comparison (descriptive) on Scribe usage rate at patient visits, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_71 | main | text | Descriptive utilization statistics |  |  |  |  | 33.5 |  | 24696 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “DAX was used at 8271 of 24,696 (33.5%) of patient visits” |  |

*Why est_71 is the main estimate:* Key utilization metric provided directly in the text.

### E72 — In Clinical Practice with Ambient AI Scribes, Nabla versus No comparison (descriptive) on Scribe usage rate at patient visits, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_72 | main | text | Descriptive utilization statistics |  |  |  |  | 29.5 |  | 23653 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “whereas Nabla was used at 6981 of 23,653 (29.5%) visits.” |  |

*Why est_72 is the main estimate:* Key utilization metric provided directly in the text.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Binary Mini-Z 2.0 / Composite — joyful Workplace, DAX vs. Control Difference: Odds Ratio of Composite — joyful Workplace for DAX vs Control
- Table 2, Binary Mini-Z 2.0 / Composite — joyful Workplace, Nabla vs. Control Difference: Odds Ratio of Composite — joyful Workplace for Nabla vs Control

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | 2024 (p. 2 ✓) |
| period_start_month | 11 |
| period_end_year | 2025 (p. 2 ✓) |
| period_end_month | 1 |
| sample_size | 238 (p. 2 ✓) |
| preregistered | "yes" (p. 2 ✓) |
| incentivized | "not_stated" (p. 2 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["other"] [proposed: burnout and well-being] (p. 8 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study registered its protocol retroactively but refers to the NCT registry explicitly. Epic Signal metrics do not account for time spent editing within the platform directly." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Clinical Practice with Ambient AI Scribes" |
| task_label | "writing" (p. 3 ✓) |
| soc_major_group | "29" (p. 5 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "co_present" (p. 6 ✓) |
| task_notes | "Physicians used DAX or Nabla ambient AI scribes to listen to patient visits and generate draft clinical documentation, which they edited and finalized." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "Contemporaneous control group" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United States"] (p. 2 ✓) |
| n_arm | 80 (p. 2 ✓) |
| arm_description | "Contemporaneous control group using standard EHR without ambient AI scribes" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "No comparison (descriptive)" |
| is_baseline | true |
| control_type | "none" (p. 4 ✓) |
| sample_population | "Physicians evaluating the tool descriptively" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United States"] (p. 2 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "None (descriptive baseline for single arm estimates)" (p. 4 ✓) |
| arm_notes | "Used for baseline or survey outcomes where no comparison group is specifically applied per the prompt." |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "DAX" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "Physicians provisioned with DAX Copilot" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United States"] (p. 2 ✓) |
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
| sample_population | "Physicians provisioned with Nabla" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United States"] (p. 2 ✓) |
| n_arm | 79 (p. 2 ✓) |
| arm_description | "Nabla version 1.5" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "Nabla version 1.5" (p. 3 ✓) |
| ai_role | "human_review" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 108 result row(s) (36 reference-arm rows, 108 marked main). Quotes found: 244/244.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Time in notes per note | full sample | December (second intervention month) | reference | ✓ |  |  |  |  |  |  | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time in notes per note† |
| T1 | T1 | C | Time in notes per note | full sample | December (second intervention month) | main | ✓ |  |  |  | −0.02 |  | 0.66 | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time in notes per note† |
| T1 | T2 | C | Time in notes per note | full sample | December (second intervention month) | main | ✓ |  |  |  | −0.10 |  | 0.02 | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time in notes per note† |
| T1 | C |  | Time in notes per note | full sample | November (first intervention month) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Time in notes per note | full sample | November (first intervention month) | main | ✓ |  |  |  | −0.0% |  |  | text |
| T1 | T2 | C | Time in notes per note | full sample | November (first intervention month) | main | ✓ |  |  |  | −5.0% |  |  | text |
| T1 | C |  | Time on unscheduled days | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time on unscheduled days |
| T1 | T1 | C | Time on unscheduled days | full sample |  | main | ✓ |  |  |  | 0.14 |  |  | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time on unscheduled days |
| T1 | T2 | C | Time on unscheduled days | full sample |  | main | ✓ |  |  |  | 0.06 |  |  | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time on unscheduled days |
| T1 | C |  | Time outside scheduled hours | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time outside scheduled hours |
| T1 | T1 | C | Time outside scheduled hours | full sample |  | main | ✓ |  |  |  | 0.09 |  |  | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time outside scheduled hours |
| T1 | T2 | C | Time outside scheduled hours | full sample |  | main | ✓ |  |  |  | 0.08 |  |  | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time outside scheduled hours |
| T1 | C |  | Mini-Z 2.0 Supportive work environment | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Supportive work environment |
| T1 | T1 | C | Mini-Z 2.0 Supportive work environment | full sample |  | main | ✓ |  |  |  | 1.51 |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Supportive work environment |
| T1 | T2 | C | Mini-Z 2.0 Supportive work environment | full sample |  | main | ✓ |  |  |  | 1.55 |  |  | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Supportive work environment |
| T1 | C |  | Mini-Z 2.0 Work pace and EMR stress | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Work pace and EMR stress |
| T1 | T1 | C | Mini-Z 2.0 Work pace and EMR stress | full sample |  | main | ✓ |  |  |  | 1.41 |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Work pace and EMR stress |
| T1 | T2 | C | Mini-Z 2.0 Work pace and EMR stress | full sample |  | main | ✓ |  |  |  | 1.20 |  |  | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Work pace and EMR stress |
| T1 | C |  | Mini-Z 2.0 Composite | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Composite |
| T1 | T1 | C | Mini-Z 2.0 Composite | full sample |  | main | ✓ |  |  |  | 2.83 |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Composite |
| T1 | T2 | C | Mini-Z 2.0 Composite | full sample |  | main | ✓ |  |  |  | 2.69 |  |  | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Composite |
| T1 | C |  | PFI-WE (Work Exhaustion) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DAX vs. Control Difference, row PFI-WE |
| T1 | T1 | C | PFI-WE (Work Exhaustion) | full sample |  | main | ✓ |  |  |  | −0.32 |  |  | Table 2, col DAX vs. Control Difference, row PFI-WE |
| T1 | T2 | C | PFI-WE (Work Exhaustion) | full sample |  | main | ✓ |  |  |  | −0.23 |  |  | Table 2, col Nabla vs. Control Difference, row PFI-WE |
| T1 | C |  | PTL (Physician Task Load) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DAX vs. Control Difference, row PTL |
| T1 | T1 | C | PTL (Physician Task Load) | full sample |  | main | ✓ |  |  |  | −39.89 |  |  | Table 2, col DAX vs. Control Difference, row PTL |
| T1 | T2 | C | PTL (Physician Task Load) | full sample |  | main | ✓ |  |  |  | −31.69 |  |  | Table 2, col Nabla vs. Control Difference, row PTL |
| T1 | C |  | Binary Mini-Z 2.0 Single-item burnout | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Single-item burnout |
| T1 | T1 | C | Binary Mini-Z 2.0 Single-item burnout | full sample |  | main | ✓ |  |  |  | 0.78 |  |  | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Single-item burnout |
| T1 | T2 | C | Binary Mini-Z 2.0 Single-item burnout | full sample |  | main | ✓ |  |  |  | 0.67 |  |  | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Single-item burnout |
| T1 | C |  | Binary Mini-Z 2.0 Supportive work environment | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Supportive work environment |
| T1 | T1 | C | Binary Mini-Z 2.0 Supportive work environment | full sample |  | main | ✓ |  |  |  | 1.87 |  |  | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Supportive work environment |
| T1 | T2 | C | Binary Mini-Z 2.0 Supportive work environment | full sample |  | main | ✓ |  |  |  | 1.84 |  |  | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Supportive work environment |
| T1 | C |  | Binary Mini-Z 2.0 Work pace and EMR stress | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Work pace and EMR stress |
| T1 | T1 | C | Binary Mini-Z 2.0 Work pace and EMR stress | full sample |  | main | ✓ |  |  |  | 1.90 |  |  | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Work pace and EMR stress |
| T1 | T2 | C | Binary Mini-Z 2.0 Work pace and EMR stress | full sample |  | main | ✓ |  |  |  | 1.87 |  |  | Table 2, panel Binary Mini-Z 2.0, col Odds Ratio, row Work pace and EMR stress |
| T1 | C2 |  | Clinically significant inaccuracy frequency | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Inaccuracies and bias†, col DAX (N=65) Mean (SD), row In the last 2 months, how often did an ambient scribe-generated note contain at least one clinically significant inaccuracy (e.g., hallucination, omission, or addition)? |
| T1 | T1 | C2 | Clinically significant inaccuracy frequency | full sample |  | main | ✓ | 65 | 2.7 | 1.1 |  |  |  | Table 3, panel Inaccuracies and bias†, col DAX (N=65) Mean (SD), row In the last 2 months, how often did an ambient scribe-generated note contain at least one clinically significant inaccuracy (e.g., hallucination, omission, or addition)? |
| T1 | T2 | C2 | Clinically significant inaccuracy frequency | full sample |  | main | ✓ | 65 | 2.8 | 1.0 |  |  |  | Table 3, panel Inaccuracies and bias†, col Nabla (N=65) Mean (SD), row In the last 2 months, how often did an ambient scribe-generated note contain at least one clinically significant inaccuracy (e.g., hallucination, omission, or addition)? |
| T1 | C2 |  | Bias frequency | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Inaccuracies and bias†, col DAX (N=65) Mean (SD), row In the last 2 months, how often did an ambient scribe-generated note contain bias (e.g., unfair or skewed perspectives)? |
| T1 | T1 | C2 | Bias frequency | full sample |  | main | ✓ | 65 | 1.6 | 0.9 |  |  |  | Table 3, panel Inaccuracies and bias†, col DAX (N=65) Mean (SD), row In the last 2 months, how often did an ambient scribe-generated note contain bias (e.g., unfair or skewed perspectives)? |
| T1 | T2 | C2 | Bias frequency | full sample |  | main | ✓ | 65 | 1.7 | 0.9 |  |  |  | Table 3, panel Inaccuracies and bias†, col Nabla (N=65) Mean (SD), row In the last 2 months, how often did an ambient scribe-generated note contain bias (e.g., unfair or skewed perspectives)? |
| T1 | C2 |  | Usability: I used the tool as often as I could | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row I used the tool as often as I could. |
| T1 | T1 | C2 | Usability: I used the tool as often as I could | full sample |  | main | ✓ | 65 | 3.8 | 1.4 |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row I used the tool as often as I could. |
| T1 | T2 | C2 | Usability: I used the tool as often as I could | full sample |  | main | ✓ | 65 | 3.6 | 1.4 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row I used the tool as often as I could. |
| T1 | C2 |  | Usability: The tool was easy to learn | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool was easy to learn. |
| T1 | T1 | C2 | Usability: The tool was easy to learn | full sample |  | main | ✓ | 65 | 4.2 | 1.1 |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool was easy to learn. |
| T1 | T2 | C2 | Usability: The tool was easy to learn | full sample |  | main | ✓ | 65 | 4.1 | 0.9 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool was easy to learn. |
| T1 | C2 |  | Usability: The tool was easy to use | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool was easy to use. |
| T1 | T1 | C2 | Usability: The tool was easy to use | full sample |  | main | ✓ | 65 | 4.2 | 1.1 |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool was easy to use. |
| T1 | T2 | C2 | Usability: The tool was easy to use | full sample |  | main | ✓ | 65 | 3.9 | 1.0 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool was easy to use. |
| T1 | C2 |  | Usability: The tool decreased the time I typically spend working on notes | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool decreased the time I typically spend working on notes in the clinic. |
| T1 | T1 | C2 | Usability: The tool decreased the time I typically spend working on notes | full sample |  | main | ✓ | 65 | 3.7 | 1.3 |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool decreased the time I typically spend working on notes in the clinic. |
| T1 | T2 | C2 | Usability: The tool decreased the time I typically spend working on notes | full sample |  | main | ✓ | 65 | 3.5 | 1.2 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool decreased the time I typically spend working on notes in the clinic. |
| T1 | C2 |  | Usability: The tool decreased the time I typically spend in the EHR outside of work hours | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool decreased the time I typically spend in the EHR outside of work hours. |
| T1 | T1 | C2 | Usability: The tool decreased the time I typically spend in the EHR outside of work hours | full sample |  | main | ✓ | 65 | 3.6 | 1.4 |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool decreased the time I typically spend in the EHR outside of work hours. |
| T1 | T2 | C2 | Usability: The tool decreased the time I typically spend in the EHR outside of work hours | full sample |  | main | ✓ | 65 | 3.4 | 1.2 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool decreased the time I typically spend in the EHR outside of work hours. |
| T1 | C2 |  | Usability: The tool decreased the time it typically takes me to close patient encounters | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool decreased the time it typically takes me to close patient encounters. |
| T1 | T1 | C2 | Usability: The tool decreased the time it typically takes me to close patient encounters | full sample |  | main | ✓ | 65 | 3.8 | 1.3 |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool decreased the time it typically takes me to close patient encounters. |
| T1 | T2 | C2 | Usability: The tool decreased the time it typically takes me to close patient encounters | full sample |  | main | ✓ | 65 | 3.4 | 1.3 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool decreased the time it typically takes me to close patient encounters. |
| T1 | C2 |  | Usability: The tool is suited for the documentation needs of my specialty | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool is suited for the documentation needs of my specialty. |
| T1 | T1 | C2 | Usability: The tool is suited for the documentation needs of my specialty | full sample |  | main | ✓ | 65 | 3.6 | 1.3 |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool is suited for the documentation needs of my specialty. |
| T1 | T2 | C2 | Usability: The tool is suited for the documentation needs of my specialty | full sample |  | main | ✓ | 65 | 3.2 | 1.3 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool is suited for the documentation needs of my specialty. |
| T1 | C2 |  | Usability: I could see myself using the tool in the future | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row I could see myself using the tool in the future. |
| T1 | T1 | C2 | Usability: I could see myself using the tool in the future | full sample |  | main | ✓ | 65 | 4.1 | 1.1 |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row I could see myself using the tool in the future. |
| T1 | T2 | C2 | Usability: I could see myself using the tool in the future | full sample |  | main | ✓ | 65 | 3.8 | 1.3 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row I could see myself using the tool in the future. |
| T1 | C2 |  | Usability: The tool generated notes at least as good as my own | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool generated notes at least as good as my own. |
| T1 | T1 | C2 | Usability: The tool generated notes at least as good as my own | full sample |  | main | ✓ | 65 | 3.4 | 1.4 |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool generated notes at least as good as my own. |
| T1 | T2 | C2 | Usability: The tool generated notes at least as good as my own | full sample |  | main | ✓ | 65 | 2.9 | 1.3 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool generated notes at least as good as my own. |
| T1 | C2 |  | Usability: The tool allowed me to engage more with my patients | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool allowed me to engage more with my patients. |
| T1 | T1 | C2 | Usability: The tool allowed me to engage more with my patients | full sample |  | main | ✓ | 65 | 4.2 | 1.0 |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row The tool allowed me to engage more with my patients. |
| T1 | T2 | C2 | Usability: The tool allowed me to engage more with my patients | full sample |  | main | ✓ | 65 | 3.8 | 1.1 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row The tool allowed me to engage more with my patients. |
| T1 | C2 |  | Usability: Patients were generally okay with the use of the tool | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row Patients were generally okay with the use of the tool. |
| T1 | T1 | C2 | Usability: Patients were generally okay with the use of the tool | full sample |  | main | ✓ | 65 | 4.4 | 0.9 |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row Patients were generally okay with the use of the tool. |
| T1 | T2 | C2 | Usability: Patients were generally okay with the use of the tool | full sample |  | main | ✓ | 65 | 4.4 | 0.9 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row Patients were generally okay with the use of the tool. |
| T1 | C2 |  | Estimate the percentage of patients who declined use | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row Estimate the percentage of patients who declined use of this tool.§ |
| T1 | T1 | C2 | Estimate the percentage of patients who declined use | full sample |  | main | ✓ | 65 | 6.4 | 12.1 |  |  |  | Table 3, panel Usability‡, col DAX (N=65) Mean (SD), row Estimate the percentage of patients who declined use of this tool.§ |
| T1 | T2 | C2 | Estimate the percentage of patients who declined use | full sample |  | main | ✓ | 65 | 7.2 | 15.1 |  |  |  | Table 3, panel Usability‡, col Nabla (N=65) Mean (SD), row Estimate the percentage of patients who declined use of this tool.§ |
| T1 | C2 |  | Reports of omission inaccuracies | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Vendor (N) DAX (N=26), row Omission |
| T1 | T1 | C2 | Reports of omission inaccuracies | full sample |  | main | ✓ | 26 | 4 |  |  |  |  | Table 4, col Vendor (N) DAX (N=26), row Omission |
| T1 | T2 | C2 | Reports of omission inaccuracies | full sample |  | main | ✓ | 25 | 8 |  |  |  |  | Table 4, col Vendor (N) Nabla (N=25), row Omission |
| T1 | C2 |  | Reports of structure/content inaccuracies | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Vendor (N) DAX (N=26), row Structure/content |
| T1 | T1 | C2 | Reports of structure/content inaccuracies | full sample |  | main | ✓ | 26 | 7 |  |  |  |  | Table 4, col Vendor (N) DAX (N=26), row Structure/content |
| T1 | T2 | C2 | Reports of structure/content inaccuracies | full sample |  | main | ✓ | 25 | 4 |  |  |  |  | Table 4, col Vendor (N) Nabla (N=25), row Structure/content |
| T1 | C2 |  | Reports of pronoun resolution inaccuracies | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Vendor (N) DAX (N=26), row Pronoun resolution |
| T1 | T1 | C2 | Reports of pronoun resolution inaccuracies | full sample |  | main | ✓ | 26 | 8 |  |  |  |  | Table 4, col Vendor (N) DAX (N=26), row Pronoun resolution |
| T1 | T2 | C2 | Reports of pronoun resolution inaccuracies | full sample |  | main | ✓ | 25 | 0 |  |  |  |  | Table 4, col Vendor (N) Nabla (N=25), row Pronoun resolution |
| T1 | C2 |  | Reports of affirmation/negation detection inaccuracies | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Vendor (N) DAX (N=26), row Affirmation/negation detection |
| T1 | T1 | C2 | Reports of affirmation/negation detection inaccuracies | full sample |  | main | ✓ | 26 | 0 |  |  |  |  | Table 4, col Vendor (N) DAX (N=26), row Affirmation/negation detection |
| T1 | T2 | C2 | Reports of affirmation/negation detection inaccuracies | full sample |  | main | ✓ | 25 | 4 |  |  |  |  | Table 4, col Vendor (N) Nabla (N=25), row Affirmation/negation detection |
| T1 | C2 |  | Reports of speech recognition inaccuracies | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Vendor (N) DAX (N=26), row Speech recognition |
| T1 | T1 | C2 | Reports of speech recognition inaccuracies | full sample |  | main | ✓ | 26 | 1 |  |  |  |  | Table 4, col Vendor (N) DAX (N=26), row Speech recognition |
| T1 | T2 | C2 | Reports of speech recognition inaccuracies | full sample |  | main | ✓ | 25 | 2 |  |  |  |  | Table 4, col Vendor (N) Nabla (N=25), row Speech recognition |
| T1 | C2 |  | Reports of salience inaccuracies | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Vendor (N) DAX (N=26), row Salience |
| T1 | T1 | C2 | Reports of salience inaccuracies | full sample |  | main | ✓ | 26 | 2 |  |  |  |  | Table 4, col Vendor (N) DAX (N=26), row Salience |
| T1 | T2 | C2 | Reports of salience inaccuracies | full sample |  | main | ✓ | 25 | 1 |  |  |  |  | Table 4, col Vendor (N) Nabla (N=25), row Salience |
| T1 | C2 |  | Reports of clinical attribution inaccuracies | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Vendor (N) DAX (N=26), row Clinical attribution |
| T1 | T1 | C2 | Reports of clinical attribution inaccuracies | full sample |  | main | ✓ | 26 | 0 |  |  |  |  | Table 4, col Vendor (N) DAX (N=26), row Clinical attribution |
| T1 | T2 | C2 | Reports of clinical attribution inaccuracies | full sample |  | main | ✓ | 25 | 2 |  |  |  |  | Table 4, col Vendor (N) Nabla (N=25), row Clinical attribution |
| T1 | C2 |  | Reports of hallucination inaccuracies | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Vendor (N) DAX (N=26), row Hallucination |
| T1 | T1 | C2 | Reports of hallucination inaccuracies | full sample |  | main | ✓ | 26 | 1 |  |  |  |  | Table 4, col Vendor (N) DAX (N=26), row Hallucination |
| T1 | T2 | C2 | Reports of hallucination inaccuracies | full sample |  | main | ✓ | 25 | 1 |  |  |  |  | Table 4, col Vendor (N) Nabla (N=25), row Hallucination |
| T1 | C2 |  | Reports of speaker attribution inaccuracies | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Vendor (N) DAX (N=26), row Speaker attribution |
| T1 | T1 | C2 | Reports of speaker attribution inaccuracies | full sample |  | main | ✓ | 26 | 0 |  |  |  |  | Table 4, col Vendor (N) DAX (N=26), row Speaker attribution |
| T1 | T2 | C2 | Reports of speaker attribution inaccuracies | full sample |  | main | ✓ | 25 | 2 |  |  |  |  | Table 4, col Vendor (N) Nabla (N=25), row Speaker attribution |
| T1 | C2 |  | Scribe usage rate at patient visits | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Scribe usage rate at patient visits | full sample |  | main | ✓ |  | 33.5 |  |  |  |  | text |
| T1 | T2 | C2 | Scribe usage rate at patient visits | full sample |  | main | ✓ |  | 29.5 |  |  |  |  | text |

### Checks: 6 failing, 153 warnings

- **fail** `tasks[0].results[88].stats:mean` number_not_in_quote: mean = 0 does not appear in its quote
- **fail** `tasks[0].results[89].stats:mean` number_not_in_quote: mean = 4 does not appear in its quote
- **fail** `tasks[0].results[97].stats:mean` number_not_in_quote: mean = 0 does not appear in its quote
- **fail** `tasks[0].results[98].stats:mean` number_not_in_quote: mean = 2 does not appear in its quote
- **fail** `tasks[0].results[103].stats:mean` number_not_in_quote: mean = 0 does not appear in its quote
- **fail** `tasks[0].results[104].stats:mean` number_not_in_quote: mean = 2 does not appear in its quote
- **warn** `tasks[0].results[37].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[62].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[68].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[70].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[73].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[74].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[76].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[77].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[79].stats:n` number_on_page_not_in_quote: n = 26 is on the cited page but not in the quote
- **warn** `tasks[0].results[80].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[82].stats:n` number_on_page_not_in_quote: n = 26 is on the cited page but not in the quote
- **warn** `tasks[0].results[83].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[85].stats:n` number_on_page_not_in_quote: n = 26 is on the cited page but not in the quote
- **warn** `tasks[0].results[86].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[88].stats:n` number_on_page_not_in_quote: n = 26 is on the cited page but not in the quote
- **warn** `tasks[0].results[89].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[91].stats:n` number_on_page_not_in_quote: n = 26 is on the cited page but not in the quote
- **warn** `tasks[0].results[92].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[94].stats:n` number_on_page_not_in_quote: n = 26 is on the cited page but not in the quote
- **warn** `tasks[0].results[95].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[97].stats:n` number_on_page_not_in_quote: n = 26 is on the cited page but not in the quote
- **warn** `tasks[0].results[98].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[100].stats:n` number_on_page_not_in_quote: n = 26 is on the cited page but not in the quote
- **warn** `tasks[0].results[101].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[103].stats:n` number_on_page_not_in_quote: n = 26 is on the cited page but not in the quote
- **warn** `tasks[0].results[104].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `estimates[est_1]` number_not_in_source_row: p_value = 0.66 is not in the cited row “Time in notes per note†” nor its SE row
- **warn** `estimates[est_19]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'Binary Mini-Z 2.0', 'column': 'Odds Ratio', 'row': 'Single-item burnout', 'page': 6}
- **warn** `estimates[est_20]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'Binary Mini-Z 2.0', 'column': 'Odds Ratio', 'row': 'Single-item burnout', 'page': 6}
- **warn** `estimates[est_21]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'Binary Mini-Z 2.0', 'column': 'Odds Ratio', 'row': 'Supportive work environment', 'page': 6}
- **warn** `estimates[est_21]` number_not_in_source_row: ci_low = 0.83 is not in the cited row “Supportive work environment” nor its SE row
- **warn** `estimates[est_21]` number_not_in_source_row: ci_high = 4.23 is not in the cited row “Supportive work environment” nor its SE row
- **warn** `estimates[est_22]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'Binary Mini-Z 2.0', 'column': 'Odds Ratio', 'row': 'Supportive work environment', 'page': 6}
- **warn** `estimates[est_22]` number_not_in_source_row: ci_low = 0.82 is not in the cited row “Supportive work environment” nor its SE row
- **warn** `estimates[est_22]` number_not_in_source_row: ci_high = 4.14 is not in the cited row “Supportive work environment” nor its SE row
- **warn** `estimates[est_23]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'Binary Mini-Z 2.0', 'column': 'Odds Ratio', 'row': 'Work pace and EMR stress', 'page': 6}
- **warn** `estimates[est_23]` number_not_in_source_row: ci_low = 0.17 is not in the cited row “Work pace and EMR stress” nor its SE row
- **warn** `estimates[est_23]` number_not_in_source_row: ci_high = 21.54 is not in the cited row “Work pace and EMR stress” nor its SE row
- **warn** `estimates[est_24]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'Binary Mini-Z 2.0', 'column': 'Odds Ratio', 'row': 'Work pace and EMR stress', 'page': 6}
- **warn** `estimates[est_24]` number_not_in_source_row: ci_low = 0.17 is not in the cited row “Work pace and EMR stress” nor its SE row
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 4; outcomes 27 of 36
- estimands: 24 in both runs, 48 only here, 17 only in r2
- estimates: 22 stable, 16 with a differing field, 34 without a counterpart in r2, 0 extra in r2 (14 matched by their cell under another estimand)
- design cells equal: study 12/14, tasks 4/4, arms 24/24
- design cells over 0 runs and the primary: 48 agree, 1 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `tasks[0].results[4]`: estimate est_3: run r2 gives role=supporting
- `tasks[0].results[5]`: estimate est_4: run r2 gives role=supporting
- `tasks[0].results[38]`: estimate est_26: run r2 gives n_ref=65, mean_ref=2.7, sd_ref=1.1, ci_low=None, ci_high=None
- `tasks[0].results[41]`: estimate est_28: run r2 gives n_ref=65, mean_ref=1.6, sd_ref=0.9, ci_low=None, ci_high=None
- `tasks[0].results[44]`: estimate est_30: run r2 gives n_ref=65, mean_ref=3.8, sd_ref=1.4
- `tasks[0].results[47]`: estimate est_32: run r2 gives n_ref=65, mean_ref=4.2, sd_ref=1.1
- `tasks[0].results[50]`: estimate est_34: run r2 gives n_ref=65, mean_ref=4.2, sd_ref=1.1
- `tasks[0].results[53]`: estimate est_36: run r2 gives n_ref=65, mean_ref=3.7, sd_ref=1.3
- `tasks[0].results[56]`: estimate est_38: run r2 gives n_ref=65, mean_ref=3.6, sd_ref=1.4
- `tasks[0].results[59]`: estimate est_40: run r2 gives n_ref=65, mean_ref=3.8, sd_ref=1.3
- `tasks[0].results[62]`: estimate est_42: run r2 gives n_ref=65, mean_ref=3.6, sd_ref=1.3
- `tasks[0].results[65]`: estimate est_44: run r2 gives n_ref=65, mean_ref=4.1, sd_ref=1.1
- `tasks[0].results[68]`: estimate est_46: run r2 gives n_ref=65, mean_ref=3.4, sd_ref=1.4, ci_low=None, ci_high=None
- `tasks[0].results[71]`: estimate est_48: run r2 gives n_ref=65, mean_ref=4.2, sd_ref=1.0, ci_low=None, ci_high=None
- `tasks[0].results[74]`: estimate est_50: run r2 gives n_ref=65, mean_ref=4.4, sd_ref=0.9, ci_low=None, ci_high=None
- `tasks[0].results[77]`: estimate est_52: run r2 gives n_ref=65, mean_ref=6.4, sd_ref=12.1
- `study.data_source`: 3 readings, no majority: ('experimental_data',) (1), ('experimental_data', 'private_admin_data') (1), ('experimental_data', 'private_admin_data', 'worker_household_survey') (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('other',) (1)
