# Split extraction, a trial — Not Faster, but Better: Generative AI and Teacher Skill in Peru (eac6d9001211)

Four passes run 2026-11-30 23:28 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 39,714 input and 17,042 output tokens, about $0.28. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Teaching with AI | Self-directed instructional tasks evaluated via administrative data and a blind-graded endline survey. | 1,269 sixth-grade teachers in Peru | p. 4 ✓ “track all teachers for eight months through administrative platform data and a blind-graded endline survey” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | no intervention but retained access to publicly available AI tools | 609 teachers | 609 | p. 4 ✓ “Control schools (194 schools, 609 teachers)” | p. 4 ✓ “schools, 609 teachers) received no intervention but retained access to publicly available AI tools” |
| T1 | T1 |  |  | Treatment | one-day, in-person training, Copilot license, WhatsApp follow-up | 660 teachers | 660 | p. 4 ✓ “Treatment schools (196 schools, 660 teachers)” | p. 4 ✗ “Treatment schools received a one-day, in-person training... along with a Microsoft Copilot license” |
| T2 | T1 |  |  | Peer Networks | messages were sent by another teacher | teachers in peer arm |  |  | p. 8 ✓ “In the peer networks arm, messages were sent by a teacher” |
| T3 | T1 |  |  | Authority | messages were sent by an education specialist | teachers in authority arm |  |  | p. 8 ✓ “In the authority arm, messages were sent by an education specialist” |
| T4 | T1 |  |  | Non-TaRL | general messages with examples of prompts | teachers in non-TaRL arm |  |  | p. 8 ✓ “all teachers received general messages with examples of prompts” |
| T5 | T1 |  |  | TaRL | messages emphasized teaching at the right level | teachers in TaRL arm |  |  | p. 8 ✓ “emphasized teaching at the right level (TaRL) practices” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Attended training | share | up | behaviour |  | adoption_usage | worker | attendance records | p. 9 ✓ “attendance records from the March training sessions” |
| O2 | Active user | share | up | behaviour |  | adoption_usage | worker | weekly usage reports | p. 9 ✓ “administrative data provided by DRELM on the use of Microsoft Copilot” |
| O3 | Active weeks | weeks | up | behaviour |  | adoption_usage | worker | weekly usage reports | p. 9 ✓ “weekly usage reports allow us to track activation and engagement” |
| O4 | Responded endline | share | up | behaviour |  | adoption_usage | worker | endline survey | p. 9 ✓ “endline survey data collected near the end of the school year” |
| O5 | Copilot most used AI | share | up | behaviour |  | adoption_usage | worker | endline survey | p. 10 ✓ “teachers identify Copilot as their most frequently used AI tool” |
| O6 | Tasks Index | index | up | behaviour |  | adoption_usage | worker | endline survey | p. 10 ✓ “general index of AI use rises” |
| O7 | Personal >= Prof | share | down | behaviour |  | adoption_usage | worker | endline survey | p. 10 ✓ “using AI more for personal purposes than for teaching purposes” |
| O8 | Activity extensive margin (7 activities) | share | neutral | behaviour |  | task_shift | worker | endline survey | p. 11 ✓ “whether teachers indicate in the survey that they performed each activity” |
| O9 | Activity intensive margin (7 activities) | minutes | down | performance | duration | productivity_time | worker | endline survey | p. 11 ✓ “effects on the number of minutes spent on each activity” |
| O10 | Training-based prompt rubric (overall and 4 dimensions) | points | up | performance | rating | productivity_quality | output | blind-graded endline survey | p. 11 ✓ “prompt quality using a rubric derived from the program's training materials” |
| O11 | General prompt rubric (overall and 4 dimensions) | points | up | performance | rating | productivity_quality | output | blind-graded endline survey | p. 11 ✓ “more general rubric that is not directly tied to the training materials” |
| O12 | Prompt scenario evaluations (5 measures) | share | neutral | performance | rating | productivity_quality | worker | endline survey | p. 12 ✓ “evaluate and refine an AI-generated output in a realistic classroom scenario” |
| O13 | Equity and willingness to pay (6 measures) | share/currency | neutral | subjective |  | secondary_outcome | worker | endline survey | p. 12 ✓ “beliefs about equity, including which groups of teachers benefit most” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T versus C on O1. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E2 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, P versus C on O1. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E3 | T1 | T3 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, A versus C on O1. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E4 | T1 | T4 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, N versus C on O1. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E5 | T1 | T5 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, R versus C on O1. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E6 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T versus C on O2. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E7 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, P versus C on O2. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E8 | T1 | T3 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, A versus C on O2. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E9 | T1 | T4 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, N versus C on O2. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E10 | T1 | T5 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, R versus C on O2. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E11 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T versus C on O3. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E12 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, P versus C on O3. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E13 | T1 | T3 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, A versus C on O3. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E14 | T1 | T4 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, N versus C on O3. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E15 | T1 | T5 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, R versus C on O3. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E16 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T versus C on O4. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E17 | T1 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, P versus C on O4. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E18 | T1 | T3 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, A versus C on O4. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E19 | T1 | T4 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, N versus C on O4. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E20 | T1 | T5 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, R versus C on O4. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E21 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T versus C on O5. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E22 | T1 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, P versus C on O5. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E23 | T1 | T3 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, A versus C on O5. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E24 | T1 | T4 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, N versus C on O5. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E25 | T1 | T5 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, R versus C on O5. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E26 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T versus C on O6. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E27 | T1 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, P versus C on O6. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E28 | T1 | T3 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, A versus C on O6. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E29 | T1 | T4 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, N versus C on O6. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E30 | T1 | T5 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, R versus C on O6. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E31 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T versus C on O7. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E32 | T1 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, P versus C on O7. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E33 | T1 | T3 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, A versus C on O7. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E34 | T1 | T4 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, N versus C on O7. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E35 | T1 | T5 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, R versus C on O7. | p. 10 ✓ “Table 2 presents the effects on program take-up.” |
| E36 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 3 | In T1, T versus C on O8. | p. 11 ✓ “Table 3 reports treatment effects on whether teachers indicate in the survey that they performed each activity” |
| E37 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 3 | In T1, T versus C on O9. | p. 11 ✓ “Table 3 reports treatment effects on whether teachers indicate in the survey that they performed each activity” |
| E38 | T1 | T2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table A3 | In T1, P versus C on O8. | p. 11 ✓ “Appendix Table A3 reports time-use results by subtreatment arm” |
| E39 | T1 | T3 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table A3 | In T1, A versus C on O8. | p. 11 ✓ “Appendix Table A3 reports time-use results by subtreatment arm” |
| E40 | T1 | T4 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table A3 | In T1, N versus C on O8. | p. 11 ✓ “Appendix Table A3 reports time-use results by subtreatment arm” |
| E41 | T1 | T5 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table A3 | In T1, R versus C on O8. | p. 11 ✓ “Appendix Table A3 reports time-use results by subtreatment arm” |
| E42 | T1 | T2 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table A3 | In T1, P versus C on O9. | p. 11 ✓ “Appendix Table A3 reports time-use results by subtreatment arm” |
| E43 | T1 | T3 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table A3 | In T1, A versus C on O9. | p. 11 ✓ “Appendix Table A3 reports time-use results by subtreatment arm” |
| E44 | T1 | T4 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table A3 | In T1, N versus C on O9. | p. 11 ✓ “Appendix Table A3 reports time-use results by subtreatment arm” |
| E45 | T1 | T5 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table A3 | In T1, R versus C on O9. | p. 11 ✓ “Appendix Table A3 reports time-use results by subtreatment arm” |
| E46 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 4 | In T1, T versus C on O10. | p. 11 ✓ “Table 4 reports treatment effects on prompt quality based on survey responses.” |
| E47 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 4 | In T1, T versus C on O11. | p. 11 ✓ “Table 4 reports treatment effects on prompt quality based on survey responses.” |
| E48 | T1 | T2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table A4 | In T1, P versus C on O10. | p. 12 ✓ “Appendix Table A4 shows no statistically significant differences in prompt quality across subtreatments.” |
| E49 | T1 | T3 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table A4 | In T1, A versus C on O10. | p. 12 ✓ “Appendix Table A4 shows no statistically significant differences in prompt quality across subtreatments.” |
| E50 | T1 | T4 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table A4 | In T1, N versus C on O10. | p. 12 ✓ “Appendix Table A4 shows no statistically significant differences in prompt quality across subtreatments.” |
| E51 | T1 | T5 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table A4 | In T1, R versus C on O10. | p. 12 ✓ “Appendix Table A4 shows no statistically significant differences in prompt quality across subtreatments.” |
| E52 | T1 | T2 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table A4 | In T1, P versus C on O11. | p. 12 ✓ “Appendix Table A4 shows no statistically significant differences in prompt quality across subtreatments.” |
| E53 | T1 | T3 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table A4 | In T1, A versus C on O11. | p. 12 ✓ “Appendix Table A4 shows no statistically significant differences in prompt quality across subtreatments.” |
| E54 | T1 | T4 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table A4 | In T1, N versus C on O11. | p. 12 ✓ “Appendix Table A4 shows no statistically significant differences in prompt quality across subtreatments.” |
| E55 | T1 | T5 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table A4 | In T1, R versus C on O11. | p. 12 ✓ “Appendix Table A4 shows no statistically significant differences in prompt quality across subtreatments.” |
| E56 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, T versus C on O12. | p. 12 ✓ “Table 5 reports the results on these measures.” |
| E57 | T1 | T2 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table A5 | In T1, P versus C on O12. | p. 12 ✓ “Appendix Table A5 shows no statistically significant differences across subtreatments in teachers' identification of errors” |
| E58 | T1 | T3 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table A5 | In T1, A versus C on O12. | p. 12 ✓ “Appendix Table A5 shows no statistically significant differences across subtreatments in teachers' identification of errors” |
| E59 | T1 | T4 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table A5 | In T1, N versus C on O12. | p. 12 ✓ “Appendix Table A5 shows no statistically significant differences across subtreatments in teachers' identification of errors” |
| E60 | T1 | T5 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table A5 | In T1, R versus C on O12. | p. 12 ✓ “Appendix Table A5 shows no statistically significant differences across subtreatments in teachers' identification of errors” |
| E61 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table A6 | In T1, T versus C on O13. | p. 12 ✓ “Appendix Table A6 reports the ITT estimates on these beliefs.” |
| E62 | T1 | T2 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table A6 | In T1, P versus C on O13. | p. 12 ✓ “Appendix Table A6 reports the ITT estimates on these beliefs.” |
| E63 | T1 | T3 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table A6 | In T1, A versus C on O13. | p. 12 ✓ “Appendix Table A6 reports the ITT estimates on these beliefs.” |
| E64 | T1 | T4 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table A6 | In T1, N versus C on O13. | p. 12 ✓ “Appendix Table A6 reports the ITT estimates on these beliefs.” |
| E65 | T1 | T5 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table A6 | In T1, R versus C on O13. | p. 12 ✓ “Appendix Table A6 reports the ITT estimates on these beliefs.” |
| E66 | T1 | T1 vs C | O10 | age<=median |  | ai_vs_no_ai |  | Table A7 | In T1, T versus C on O10 for age<=median. | p. 13 ✓ “Appendix Table A7 shows that teachers above the median age of 54 experience significantly larger gains” |
| E67 | T1 | T1 vs C | O10 | age>median |  | ai_vs_no_ai |  | Table A7 | In T1, T versus C on O10 for age>median. | p. 13 ✓ “Appendix Table A7 shows that teachers above the median age of 54 experience significantly larger gains” |
| E68 | T1 | T1 vs C | O10 | age>median vs age<=median |  | interaction |  | Table A7 | In T1, T versus C on O10 for age>median vs age<=median. | p. 13 ✓ “Appendix Table A7 shows that teachers above the median age of 54 experience significantly larger gains” |
| E69 | T1 | T1 vs C | O11 | age<=median |  | ai_vs_no_ai |  | Table A7 | In T1, T versus C on O11 for age<=median. | p. 13 ✓ “Appendix Table A7 shows that teachers above the median age of 54 experience significantly larger gains” |
| E70 | T1 | T1 vs C | O11 | age>median |  | ai_vs_no_ai |  | Table A7 | In T1, T versus C on O11 for age>median. | p. 13 ✓ “Appendix Table A7 shows that teachers above the median age of 54 experience significantly larger gains” |
| E71 | T1 | T1 vs C | O11 | age>median vs age<=median |  | interaction |  | Table A7 | In T1, T versus C on O11 for age>median vs age<=median. | p. 13 ✓ “Appendix Table A7 shows that teachers above the median age of 54 experience significantly larger gains” |

## b. The exhibits as printed

### TABLE 1 (p. 18) — Descriptive Statistics and Balance

Cells found on the page: 60/60 (table_cells).

**Panel A. Teacher Characteristics**

**A. Teacher Characteristics**
|  | Control Mean (1) | Treatment Mean (2) | Difference (3) | Complier Mean (4) |
|---|---|---|---|---|
| Age | 52.227 | 52.327 | 0.053 | 52.143 |
| Age (SE) | [0.407] | [0.362] | (0.562) | (0.593) |
| Gender | 0.802 | 0.792 | -0.012 | 0.809 |
| Gender (SE) | [0.017] | [0.016] | (0.023) | (0.026) |
| Has university degree | 0.785 | 0.746 | -0.036 | 0.778 |
| Has university degree (SE) | [0.019] | [0.019] | (0.026) | (0.028) |
| Teaching experience (years) | 24.115 | 24.334 | 0.135 | 23.980 |
| Teaching experience (years) (SE) | [0.490] | [0.418] | (0.675) | (0.664) |
| Teach. exp. current school (years) | 12.930 | 12.896 | -0.036 | 11.873 |
| Teach. exp. current school (years) (SE) | [0.554] | [0.507] | (0.796) | (0.861) |
| 6th grade teach. exp. (years) | 6.198 | 6.395 | 0.183 | 6.241 |
| 6th grade teach. exp. (years) (SE) | [0.321] | [0.300] | (0.438) | (0.481) |
| No additional employment | 0.771 | 0.755 | -0.015 | 0.729 |
| No additional employment (SE) | [0.019] | [0.019] | (0.028) | (0.032) |
| Responded to endline | 0.470 | 0.486 | 0.021 | 0.502 |
| Responded to endline (SE) | [0.020] | [0.019] | (0.032) | (0.042) |

**Panel B. School Characteristics**

**B. School Characteristics**
|  | Control Mean (1) | Treatment Mean (2) | Difference (3) |
|---|---|---|---|
| Total students | 91.402 | 90.224 | -1.288 |
| Total students (SE) | [3.201] | [3.183] | (4.442) |
| Total classes | 3.082 | 3.092 | 0.011 |
| Total classes (SE) | [0.098] | [0.100] | (0.141) |
| Network size | 5.593 | 5.556 | -0.041 |
| Network size (SE) | [0.153] | [0.153] | (0.212) |
| Mean math score | 0.127 | 0.132 | 0.007 |
| Mean math score (SE) | [0.031] | [0.034] | (0.045) |
| Mean language score | 0.142 | 0.103 | -0.037 |
| Mean language score (SE) | [0.029] | [0.038] | (0.046) |
| Share of tech devices | 0.614 | 0.624 | 0.011 |
| Share of tech devices (SE) | [0.016] | [0.016] | (0.022) |

*Notes:* Notes: Difference column reports coefficients from regressions of each variable on treatment indicator with strata fixed effects, clustering at school level. Complier mean (Panel A only) from instrumental variable regression on the interaction of each covariate with compliance regressed on compliance, which in turn uses treatment as instrument.

### TABLE 2 (p. 19) — First Stage: Take-up of AI Training Program

Cells found on the page: 60/60 (table_cells).

**Panel A. Main treatment effect**

**A. Main treatment effect**
|  | Attended training (1) | Active user (2) | Active weeks (3) | Responded endline (4) | Copilot most used AI (5) | Tasks Index (6) | Personal ≥ Prof (7) |
|---|---|---|---|---|---|---|---|
| Treatment | 0.488*** | 0.204*** | 3.154*** | 0.019 | 0.293*** | 0.214** | -0.172*** |
| Treatment (SE) | (0.035) | (0.021) | (0.341) | (0.031) | (0.035) | (0.096) | (0.049) |
| Control mean | 0.128 | 0.028 | 0.337 | 0.470 | 0.096 | -0.000 | 0.619 |
| N | 1,269 | 1,269 | 1,269 | 1,269 | 531 | 531 | 448 |

**Panel B. Authority cross-randomization**

**B. Authority cross-randomization**
|  | Attended training (1) | Active user (2) | Active weeks (3) | Responded endline (4) | Copilot most used AI (5) | Tasks Index (6) | Personal ≥ Prof (7) |
|---|---|---|---|---|---|---|---|
| Peers effect | 0.497*** | 0.164*** | 2.427*** | -0.011 | 0.254*** | 0.267** | -0.116* |
| Peers effect (SE) | (0.047) | (0.027) | (0.424) | (0.040) | (0.047) | (0.128) | (0.062) |
| Authority effect | 0.514*** | 0.265*** | 4.234*** | -0.008 | 0.368*** | 0.205* | -0.173*** |
| Authority effect (SE) | (0.042) | (0.031) | (0.517) | (0.040) | (0.047) | (0.109) | (0.058) |
| p-value Auth−Peers | 0.759 | 0.011 | 0.005 | 0.954 | 0.049 | 0.623 | 0.397 |
| Control mean | 0.128 | 0.028 | 0.337 | 0.470 | 0.096 | -0.000 | 0.619 |
| N | 1,269 | 1,269 | 1,269 | 1,269 | 531 | 531 | 448 |

**Panel C. TaRL cross-randomization**

**C. TaRL cross-randomization**
|  | Attended training (1) | Active user (2) | Active weeks (3) | Responded endline (4) | Copilot most used AI (5) | Tasks Index (6) | Personal ≥ Prof (7) |
|---|---|---|---|---|---|---|---|
| Non-TaRL effect | 0.497*** | 0.209*** | 3.368*** | -0.032 | 0.349*** | 0.254** | -0.123* |
| Non-TaRL effect (SE) | (0.045) | (0.028) | (0.457) | (0.039) | (0.045) | (0.117) | (0.064) |
| TaRL effect | 0.513*** | 0.220*** | 3.303*** | 0.012 | 0.286*** | 0.217* | -0.164*** |
| TaRL effect (SE) | (0.045) | (0.030) | (0.507) | (0.040) | (0.049) | (0.119) | (0.057) |
| p-value TaRL−No-TaRL | 0.779 | 0.776 | 0.923 | 0.343 | 0.290 | 0.769 | 0.550 |
| Control mean | 0.128 | 0.028 | 0.337 | 0.470 | 0.096 | -0.000 | 0.619 |
| N | 1,269 | 1,269 | 1,269 | 1,269 | 531 | 531 | 448 |

*Notes:* Notes: All panels report treatment effects from double post-lasso regressions with baseline covariates, missingness indicators and strata fixed effects, clustering at school level. Columns (5)–(7) additionally control for whether teachers responded to the endline survey online. Panel A reports the main treatment effect. Panel B reports effects by authority cross-randomization arm: peers message (T1) and authority message (T2), each relative to control; the p-value row reports the p-value of the T2−T1 difference from a lincom test. Panel C reports effects by TaRL cross-randomization arm: non-TaRL (T1) and TaRL (T2), each relative to control; the p-value row reports the p-value of the T2−T1 difference. * p<0.10, ** p<0.05, *** p<0.01.

### TABLE 3 (p. 19) — Time Allocation

Cells found on the page: 56/56 (table_cells).

**Panel A. Reported last time activity was performed, endline**

**A. Reported last time activity was performed, endline**
|  | Lesson Plan (1) | Diff. Materials (2) | Design Evaluation (3) | Grading (4) | Collab Work (5) | Admin Work (6) | Comm w/ Parents (7) |
|---|---|---|---|---|---|---|---|
| Treatment | -0.004 | -0.069** | -0.024 | -0.017 | -0.023 | -0.046 | -0.018 |
| Treatment (SE) | ( 0.032) | ( 0.034) | ( 0.034) | ( 0.038) | ( 0.036) | ( 0.041) | ( 0.033) |
| Control mean | 0.853 | 0.829 | 0.843 | 0.794 | 0.797 | 0.675 | 0.822 |
| N | 607 | 607 | 607 | 607 | 607 | 607 | 607 |

**Panel B. Time it took to perform last time they did, in minutes**

**B. Time it took to perform last time they did, in minutes**
|  | Lesson Plan (1) | Diff. Materials (2) | Design Evaluation (3) | Grading (4) | Collab Work (5) | Admin Work (6) | Comm w/ Parents (7) |
|---|---|---|---|---|---|---|---|
| Treatment | 1.653 | -4.385 | -1.737 | 0.541 | 4.738 | -7.668 | 2.914 |
| Treatment (SE) | ( 6.237) | ( 5.211) | ( 5.371) | ( 7.593) | ( 7.166) | ( 6.641) | ( 4.466) |
| Control mean | 71.182 | 60.808 | 49.524 | 76.801 | 72.944 | 60.052 | 28.962 |
| N | 607 | 607 | 607 | 607 | 607 | 607 | 607 |

*Notes:* Notes: Both panels report effects from double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online, clustering at school level. Panel A reports effects for whether teachers who responded to endline reported a time in minutes for the activity. Panel B reports treatment effects for time reported, considering zero for teachers who did not report a time; * p<0.10, ** p<0.05, *** p<0.01.

### TABLE 4 (p. 20) — Prompt Quality

Cells found on the page: 40/40 (table_cells).

**Panel A. Training-based rubric**

**A. Training-based rubric**
|  | Overall (1) | Measure 1 (2) | Measure 2 (3) | Measure 3 (4) | Measure 4 (5) |
|---|---|---|---|---|---|
| Treatment | 0.293*** | 0.248*** | 0.253*** | 0.358*** | 0.314*** |
| Treatment (SE) | ( 0.071) | ( 0.073) | ( 0.063) | ( 0.078) | ( 0.083) |
| Control mean | 3.197 | 3.155 | 3.596 | 2.955 | 3.083 |
| N | 562 | 562 | 562 | 562 | 562 |

**Panel B. General rubric**

**B. General rubric**
|  | Overall (1) | Measure 1 (2) | Measure 2 (3) | Measure 3 (4) | Measure 4 (5) |
|---|---|---|---|---|---|
| Treatment | 0.375*** | 0.179** | 0.331*** | 0.502*** | 0.486*** |
| Treatment (SE) | ( 0.086) | ( 0.077) | ( 0.082) | ( 0.102) | ( 0.102) |
| Control mean | 3.374 | 3.891 | 3.528 | 2.970 | 3.106 |
| N | 562 | 562 | 562 | 562 | 562 |

*Notes:* Notes: Both panels report effects from double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online, clustering at school level. Panel A reports effects for a prompt rubric based on the program’s training materials, where the measures are: (1) how well teacher specifies a who, (2) how well teacher specifies a what, (3) how well teacher specifies a how, and (4) how well teacher connects to peruvian national curriculum components. Panel B reports effects for a general rubric, not designed based-off the training materials, where the measures are: (1) clarity, (2) specificity, (3) context, and (4) well-specified components; * p<0.10, ** p<0.05, *** p<0.01.

### TABLE 5 (p. 20) — Prompt Scenarios

Cells found on the page: 20/20 (table_cells).

|  | Uses AI for Lesson Plan (1) | Incorrect Prompt Assessment (2) | Considers Good AI Response (3) | Considers Bad AI Response Content (4) | Considers Bad AI Response Format (5) |
|---|---|---|---|---|---|
| Treatment | 0.094** | -0.099** | -0.067*** | 0.059 | 0.007 |
| Treatment (SE) | ( 0.039) | ( 0.047) | ( 0.025) | ( 0.044) | ( 0.046) |
| Control mean | 0.687 | 0.674 | 0.136 | 0.436 | 0.428 |
| N | 562 | 560 | 560 | 560 | 560 |

*Notes:* Notes: Table reports effects from double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online, clustering at school level; * p<0.10, ** p<0.05, *** p<0.01

### TABLE A1 (p. 21) — Balance: Authority Cross-Randomization

Cells found on the page: 60/60 (table_cells).

**Panel A. Teacher Characteristics**

**A. Teacher Characteristics**
|  | Control Mean (1) | T1: Peer Mean (2) | T2: Authority Mean (3) | C vs T1 (4) | C vs T2 (5) | T1 vs T2 (6) |
|---|---|---|---|---|---|---|
| Age | 52.227 | 52.476 | 52.174 | 0.193 | -0.175 | -0.358 |
| Age (SE) | [0.407] | [0.507] | [0.519] | (0.675) | (0.662) | (0.705) |
| Gender | 0.802 | 0.802 | 0.781 | 0.000 | -0.025 | -0.022 |
| Gender (SE) | [0.017] | [0.023] | [0.024] | (0.026) | (0.029) | (0.032) |
| Has university degree | 0.785 | 0.730 | 0.762 | -0.052 | -0.024 | 0.046 |
| Has university degree (SE) | [0.019] | [0.027] | [0.026] | (0.032) | (0.033) | (0.037) |
| Teaching experience (years) | 24.115 | 24.661 | 23.996 | 0.453 | -0.267 | -0.781 |
| Teaching experience (years) (SE) | [0.490] | [0.590] | [0.591] | (0.822) | (0.775) | (0.855) |
| Teach. exp. current school (years) | 12.930 | 13.438 | 12.336 | 0.352 | -0.481 | -0.963 |
| Teach. exp. current school (years) (SE) | [0.554] | [0.708] | [0.727] | (0.930) | (0.967) | (1.003) |
| 6th grade teach. exp. (years) | 6.198 | 6.263 | 6.532 | -0.059 | 0.396 | 0.326 |
| 6th grade teach. exp. (years) (SE) | [0.321] | [0.390] | [0.458] | (0.509) | (0.542) | (0.565) |
| No additional employment | 0.771 | 0.741 | 0.770 | -0.029 | 0.001 | 0.017 |
| No additional employment (SE) | [0.019] | [0.027] | [0.026] | (0.035) | (0.033) | (0.040) |
| Responded to endline | 0.495 | 0.451 | 0.473 | -0.033 | -0.016 | 0.016 |
| Responded to endline (SE) | [0.020] | [0.028] | [0.028] | (0.040) | (0.040) | (0.046) |

**Panel B. School Characteristics**

**B. School Characteristics**
|  | Control Mean (1) | T1: Peer Mean (2) | T2: Authority Mean (3) | C vs T1 (4) | C vs T2 (5) | T1 vs T2 (6) |
|---|---|---|---|---|---|---|
| Total students | 90.804 | 93.978 | 87.816 | 2.260 | -3.217 | -5.742 |
| Total students (SE) | [3.149] | [4.920] | [4.245] | (5.583) | (5.298) | (6.547) |
| Total classes | 3.070 | 3.194 | 3.020 | 0.111 | -0.056 | -0.176 |
| Total classes (SE) | [0.097] | [0.157] | [0.132] | (0.180) | (0.166) | (0.207) |
| Network size | 5.598 | 5.645 | 5.459 | 0.031 | -0.158 | -0.172 |
| Network size (SE) | [0.150] | [0.223] | [0.218] | (0.270) | (0.260) | (0.314) |
| Mean math score | 0.121 | 0.139 | 0.140 | 0.012 | 0.026 | 0.008 |
| Mean math score (SE) | [0.031] | [0.043] | [0.050] | (0.052) | (0.056) | (0.065) |
| Mean language score | 0.135 | 0.111 | 0.110 | -0.027 | -0.023 | 0.008 |
| Mean language score (SE) | [0.029] | [0.045] | [0.060] | (0.052) | (0.062) | (0.072) |
| Share of tech devices | 0.615 | 0.642 | 0.606 | 0.030 | -0.008 | -0.036 |
| Share of tech devices (SE) | [0.016] | [0.021] | [0.023] | (0.026) | (0.027) | (0.030) |

*Notes:* Notes: Columns (4)–(6) report coefficients from regressions of each variable on group indicators with strata fixed effects, clustering at school level. T1 refers to the peer message treatment and T2 refers to the authority message treatment.

### TABLE A2 (p. 22) — Balance: TaRL Cross-Randomization

Cells found on the page: 60/60 (table_cells).

**Panel A. Teacher Characteristics**

**A. Teacher Characteristics**
|  | Control Mean (1) | T1: Non-TaRL Mean (2) | T2: TaRL Mean (3) | C vs T1 (4) | C vs T2 (5) | T1 vs T2 (6) |
|---|---|---|---|---|---|---|
| Age | 52.227 | 52.182 | 52.461 | -0.205 | 0.288 | 0.367 |
| Age (SE) | [0.407] | [0.515] | [0.510] | (0.667) | (0.657) | (0.694) |
| Gender | 0.802 | 0.769 | 0.814 | -0.036 | 0.010 | 0.047 |
| Gender (SE) | [0.017] | [0.024] | [0.022] | (0.028) | (0.028) | (0.031) |
| Has university degree | 0.785 | 0.741 | 0.750 | -0.044 | -0.028 | 0.005 |
| Has university degree (SE) | [0.019] | [0.027] | [0.026] | (0.033) | (0.033) | (0.037) |
| Teaching experience (years) | 24.115 | 24.205 | 24.454 | -0.037 | 0.274 | 0.293 |
| Teaching experience (years) (SE) | [0.490] | [0.598] | [0.584] | (0.765) | (0.802) | (0.844) |
| Teach. exp. current school (years) | 12.930 | 13.131 | 12.679 | 0.221 | -0.349 | -0.551 |
| Teach. exp. current school (years) (SE) | [0.554] | [0.736] | [0.702] | (0.938) | (0.952) | (0.985) |
| 6th grade teach. exp. (years) | 6.198 | 6.201 | 6.575 | -0.117 | 0.420 | 0.516 |
| 6th grade teach. exp. (years) (SE) | [0.321] | [0.402] | [0.442] | (0.485) | (0.551) | (0.538) |
| No additional employment | 0.771 | 0.757 | 0.754 | -0.012 | -0.015 | 0.004 |
| No additional employment (SE) | [0.019] | [0.027] | [0.026] | (0.035) | (0.034) | (0.039) |
| Responded to endline | 0.495 | 0.440 | 0.483 | -0.047 | -0.007 | 0.047 |
| Responded to endline (SE) | [0.020] | [0.028] | [0.028] | (0.042) | (0.039) | (0.044) |

**Panel B. School Characteristics**

**B. School Characteristics**
|  | Control Mean (1) | T1: Non-TaRL Mean (2) | T2: TaRL Mean (3) | C vs T1 (4) | C vs T2 (5) | T1 vs T2 (6) |
|---|---|---|---|---|---|---|
| Total students | 90.804 | 88.404 | 93.155 | -2.795 | 1.845 | 5.075 |
| Total students (SE) | [3.149] | [4.460] | [4.695] | (5.466) | (5.590) | (6.702) |
| Total classes | 3.070 | 2.989 | 3.216 | -0.087 | 0.142 | 0.242 |
| Total classes (SE) | [0.097] | [0.135] | [0.152] | (0.170) | (0.180) | (0.212) |
| Network size | 5.598 | 5.383 | 5.711 | -0.229 | 0.081 | 0.315 |
| Network size (SE) | [0.150] | [0.225] | [0.215] | (0.269) | (0.256) | (0.317) |
| Mean math score | 0.121 | 0.121 | 0.157 | -0.005 | 0.039 | 0.052 |
| Mean math score (SE) | [0.031] | [0.048] | [0.047] | (0.054) | (0.055) | (0.065) |
| Mean language score | 0.135 | 0.096 | 0.125 | -0.044 | -0.008 | 0.047 |
| Mean language score (SE) | [0.029] | [0.044] | [0.062] | (0.050) | (0.065) | (0.073) |
| Share of tech devices | 0.615 | 0.616 | 0.631 | 0.003 | 0.018 | 0.016 |
| Share of tech devices (SE) | [0.016] | [0.023] | [0.022] | (0.028) | (0.027) | (0.030) |

*Notes:* Notes: Columns (4)–(6) report coefficients from regressions of each variable on group indicators with strata fixed effects, clustering at school level. T1 refers to the no-TaRL treatment arm and T2 refers to the TaRL treatment arm.

### TABLE A3 (p. 23) — Time Allocation by Cross-Randomized Treatment Arms

Cells found on the page: 60/60 (table_cells).

**Panel IA. Reported last time activity was performed – Authority cross-randomization**

**IA. Reported last time activity was performed – Authority cross-randomization**
|  | Lesson Plan (1) | Diff. Materials (2) | Design Evaluation (3) | Grading (4) | Collab Work (5) | Admin Work (6) | Comm w/ Parents (7) |
|---|---|---|---|---|---|---|---|
| Peers effect | -0.020 | -0.089** | -0.040 | -0.015 | -0.017 | -0.029 | -0.032 |
| Peers effect (SE) | (0.041) | (0.044) | (0.043) | (0.047) | (0.045) | (0.052) | (0.042) |
| Authority effect | -0.001 | -0.063 | -0.003 | -0.018 | -0.043 | -0.086 | -0.015 |
| Authority effect (SE) | (0.034) | (0.039) | (0.039) | (0.044) | (0.045) | (0.053) | (0.038) |
| Auth−Peers (p-value) | 0.622 | 0.562 | 0.382 | 0.945 | 0.602 | 0.326 | 0.687 |
| Control mean | 0.853 | 0.829 | 0.843 | 0.794 | 0.797 | 0.675 | 0.822 |
| N | 607 | 607 | 607 | 607 | 607 | 607 | 607 |

**Panel IB. Reported last time activity was performed – TaRL cross-randomization**

**IB. Reported last time activity was performed – TaRL cross-randomization**
|  | Lesson Plan (1) | Diff. Materials (2) | Design Evaluation (3) | Grading (4) | Collab Work (5) | Admin Work (6) | Comm w/ Parents (7) |
|---|---|---|---|---|---|---|---|
| Non-TaRL effect | -0.040 | -0.081* | -0.040 | -0.057 | -0.029 | -0.046 | -0.024 |
| Non-TaRL effect (SE) | (0.038) | (0.043) | (0.043) | (0.047) | (0.047) | (0.054) | (0.042) |
| TaRL effect | 0.015 | -0.071* | -0.005 | 0.019 | -0.032 | -0.068 | -0.024 |
| TaRL effect (SE) | (0.037) | (0.041) | (0.041) | (0.043) | (0.044) | (0.052) | (0.039) |
| TaRL−Non-TaRL (p-value) | 0.153 | 0.827 | 0.439 | 0.126 | 0.960 | 0.707 | 0.998 |
| Control mean | 0.853 | 0.829 | 0.843 | 0.794 | 0.797 | 0.675 | 0.822 |
| N | 607 | 607 | 607 | 607 | 607 | 607 | 607 |

**Panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization**

**IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization**
|  | Lesson Plan (1) | Diff. Materials (2) | Design Evaluation (3) | Grading (4) | Collab Work (5) | Admin Work (6) | Comm w/ Parents (7) |
|---|---|---|---|---|---|---|---|
| Peers effect | -3.265 | -6.315 | -6.200 | 0.329 | 6.002 | -3.122 | 7.366 |
| Peers effect (SE) | (7.524) | (7.024) | (7.607) | (9.665) | (9.082) | (8.962) | (6.979) |
| Authority effect | 2.890 | -8.083 | -1.346 | -0.089 | 3.718 | -11.143 | -0.256 |
| Authority effect (SE) | (8.140) | (6.786) | (7.382) | (10.122) | (9.710) | (9.096) | (5.201) |
| Auth−Peers (p-value) | 0.463 | 0.800 | 0.504 | 0.967 | 0.836 | 0.373 | 0.289 |
| Control mean | 71.182 | 60.808 | 49.524 | 76.801 | 72.944 | 60.052 | 28.962 |
| N | 607 | 607 | 607 | 607 | 607 | 607 | 607 |

**Panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization**

**IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization**
|  | Lesson Plan (1) | Diff. Materials (2) | Design Evaluation (3) | Grading (4) | Collab Work (5) | Admin Work (6) | Comm w/ Parents (7) |
|---|---|---|---|---|---|---|---|
| Non-TaRL effect | 3.699 | -6.027 | -4.570 | -5.179 | 8.459 | -3.565 | 2.633 |
| Non-TaRL effect (SE) | (9.067) | (7.392) | (7.625) | (10.386) | (10.157) | (9.618) | (5.358) |
| TaRL effect | -3.464 | -8.235 | -3.019 | 4.693 | 1.720 | -10.322 | 4.249 |
| TaRL effect (SE) | (7.139) | (6.516) | (7.499) | (9.426) | (9.145) | (8.701) | (6.711) |
| TaRL−Non-TaRL (p-value) | 0.441 | 0.757 | 0.837 | 0.332 | 0.566 | 0.470 | 0.819 |
| Control mean | 71.182 | 60.808 | 49.524 | 76.801 | 72.944 | 60.052 | 28.962 |
| N | 607 | 607 | 607 | 607 | 607 | 607 | 607 |

*Notes:* Notes: Both panels report treatment effects from double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online, clustering at school level. Panel A reports effects by authority cross-randomization arm: peers message (T1) and authority message (T2), each relative to control; the third row reports the difference between T2 and T1. Panel B reports effects by TaRL cross-randomization arm: non-TaRL (T1) and TaRL (T2), each relative to control; the third row reports the difference. * p<0.10, ** p<0.05, *** p<0.01.

### TABLE A4 (p. 24) — Prompt Quality by Cross-Randomized Treatment Arms

Cells found on the page: 60/60 (table_cells).

**Panel A. Training-based rubric – Authority cross-randomization**

**A. Training-based rubric – Authority cross-randomization**
|  | Overall (1) | Measure 1 (2) | Measure 2 (3) | Measure 3 (4) | Measure 4 (5) |
|---|---|---|---|---|---|
| Peers effect | 0.338*** | 0.292*** | 0.308*** | 0.387*** | 0.363*** |
| Peers effect (SE) | (0.082) | (0.086) | (0.074) | (0.092) | (0.097) |
| Authority effect | 0.313*** | 0.291*** | 0.222*** | 0.392*** | 0.349*** |
| Authority effect (SE) | (0.084) | (0.086) | (0.072) | (0.095) | (0.104) |
| Auth−Peers (p-value) | 0.767 | 0.993 | 0.211 | 0.958 | 0.889 |
| Control mean | 3.197 | 3.155 | 3.596 | 2.955 | 3.083 |
| N | 562 | 562 | 562 | 562 | 562 |

**Panel A. Training-based rubric – TaRL cross-randomization**

**A. Training-based rubric – TaRL cross-randomization**
|  | Overall (1) | Measure 1 (2) | Measure 2 (3) | Measure 3 (4) | Measure 4 (5) |
|---|---|---|---|---|---|
| No-TaRL effect | 0.363*** | 0.313*** | 0.296*** | 0.452*** | 0.392*** |
| No-TaRL effect (SE) | (0.087) | (0.090) | (0.072) | (0.098) | (0.107) |
| TaRL effect | 0.292*** | 0.273*** | 0.236*** | 0.336*** | 0.324*** |
| TaRL effect (SE) | (0.081) | (0.082) | (0.074) | (0.090) | (0.096) |
| TaRL−No-TaRL (p-value) | 0.389 | 0.621 | 0.380 | 0.238 | 0.521 |
| Control mean | 3.197 | 3.155 | 3.596 | 2.955 | 3.083 |
| N | 562 | 562 | 562 | 562 | 562 |

**Panel B. General rubric – Authority cross-randomization**

**B. General rubric – Authority cross-randomization**
|  | Overall (1) | Measure 1 (2) | Measure 2 (3) | Measure 3 (4) | Measure 4 (5) |
|---|---|---|---|---|---|
| Peers effect | 0.463*** | 0.234** | 0.418*** | 0.578*** | 0.624*** |
| Peers effect (SE) | (0.101) | (0.093) | (0.097) | (0.122) | (0.122) |
| Authority effect | 0.436*** | 0.197** | 0.374*** | 0.605*** | 0.569*** |
| Authority effect (SE) | (0.106) | (0.087) | (0.102) | (0.124) | (0.129) |
| Auth−Peers (p-value) | 0.793 | 0.690 | 0.661 | 0.827 | 0.668 |
| Control mean | 3.374 | 3.891 | 3.528 | 2.970 | 3.106 |
| N | 562 | 562 | 562 | 562 | 562 |

**Panel B. General rubric – TaRL cross-randomization**

**B. General rubric – TaRL cross-randomization**
|  | Overall (1) | Measure 1 (2) | Measure 2 (3) | Measure 3 (4) | Measure 4 (5) |
|---|---|---|---|---|---|
| Non-TaRL effect | 0.487*** | 0.250*** | 0.434*** | 0.597*** | 0.669*** |
| Non-TaRL effect (SE) | (0.111) | (0.096) | (0.105) | (0.130) | (0.136) |
| TaRL effect | 0.416*** | 0.184** | 0.362*** | 0.587*** | 0.532*** |
| TaRL effect (SE) | (0.098) | (0.085) | (0.095) | (0.119) | (0.119) |
| TaRL−Non-TaRL (p-value) | 0.507 | 0.471 | 0.487 | 0.941 | 0.302 |
| Control mean | 3.374 | 3.891 | 3.528 | 2.970 | 3.106 |
| N | 562 | 562 | 562 | 562 | 562 |

*Notes:* Notes: Both panels report treatment effects from double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online, clustering at school level. Panel A reports effects by authority cross-randomization arm: peers message (T1) and authority message (T2), each relative to control; the third row reports the difference between T2 and T1. Panel B reports effects by TaRL cross-randomization arm: non-TaRL (T1) and TaRL (T2), each relative to control; the third row reports the difference. * p<0.10, ** p<0.05, *** p<0.01.

### TABLE A5 (p. 25) — Prompt Scenarios by Cross-Randomized Treatment Arms

Cells found on the page: 60/60 (table_cells).

**Panel A. Authority cross-randomization**

**A. Authority cross-randomization**
|  | Uses AI for Lesson Plan (1) | Incorrect Prompt Assessment (2) | Considers Good AI Response (3) | Considers Bad AI Response Content (4) | Considers Bad AI Response Format (5) |
|---|---|---|---|---|---|
| Peers effect | 0.111** | -0.145** | -0.069** | 0.105* | -0.036 |
| Peers effect (SE) | (0.052) | (0.059) | (0.032) | (0.060) | (0.056) |
| Authority effect | 0.100** | -0.063 | -0.115*** | 0.044 | 0.071 |
| Authority effect (SE) | (0.049) | (0.057) | (0.028) | (0.053) | (0.056) |
| Auth−Peers (p-value) | 0.840 | 0.185 | 0.147 | 0.325 | 0.076 |
| Control mean | 0.687 | 0.674 | 0.136 | 0.436 | 0.428 |
| N | 562 | 560 | 560 | 560 | 560 |

**Panel B. TaRL cross-randomization**

**B. TaRL cross-randomization**
|  | Uses AI for Lesson Plan (1) | Incorrect Prompt Assessment (2) | Considers Good AI Response (3) | Considers Bad AI Response Content (4) | Considers Bad AI Response Format (5) |
|---|---|---|---|---|---|
| Non-TaRL effect | 0.059 | -0.137** | -0.095*** | 0.120** | -0.025 |
| Non-TaRL effect (SE) | (0.055) | (0.058) | (0.032) | (0.056) | (0.057) |
| TaRL effect | 0.145*** | -0.073 | -0.091*** | 0.033 | 0.058 |
| TaRL effect (SE) | (0.045) | (0.058) | (0.029) | (0.056) | (0.056) |
| TaRL−Non-TaRL (p-value) | 0.107 | 0.308 | 0.914 | 0.155 | 0.177 |
| Control mean | 0.687 | 0.674 | 0.136 | 0.436 | 0.428 |
| N | 562 | 560 | 560 | 560 | 560 |

*Notes:* Notes: Both panels report treatment effects from double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online, clustering at school level. Panel A reports effects by authority cross-randomization arm: peers message (T1) and authority message (T2), each relative to control; the third row reports the difference between T2 and T1. Panel B reports effects by TaRL cross-randomization arm: non-TaRL (T1) and TaRL (T2), each relative to control; the third row reports the difference. * p<0.10, ** p<0.05, *** p<0.01.

### TABLE A6 (p. 26) — Equity

Cells found on the page: 60/60 (table_cells).

**Panel A. Main treatment effect**

**A. Main treatment effect**
|  | Benefits Particular Group (1) | Benefits Everyone (2) | Reduce Disparities (3) | Would not Pay (4) | Would Pay Market Price Or More (5) | Price Bracket (6) |
|---|---|---|---|---|---|---|
| Treatment | 0.074* | -0.084* | 0.050 | -0.036 | -0.078*** | -5.558*** |
| Treatment (SE) | (0.039) | (0.046) | (0.040) | (0.045) | (0.022) | (1.862) |
| Control mean | 0.654 | 0.535 | 0.685 | 0.346 | 0.112 | 18.788 |
| N | 607 | 554 | 554 | 554 | 554 | 554 |

**Panel B. Authority cross-randomization**

**B. Authority cross-randomization**
|  | Benefits Particular Group (1) | Benefits Everyone (2) | Reduce Disparities (3) | Would not Pay (4) | Would Pay Market Price Or More (5) | Price Bracket (6) |
|---|---|---|---|---|---|---|
| Peers effect | 0.106** | -0.138** | 0.041 | -0.047 | -0.085*** | -7.082*** |
| Peers effect (SE) | (0.046) | (0.056) | (0.053) | (0.056) | (0.023) | (2.100) |
| Authority effect | 0.054 | -0.046 | 0.082* | -0.062 | -0.033 | -2.569 |
| Authority effect (SE) | (0.048) | (0.055) | (0.049) | (0.052) | (0.028) | (2.262) |
| Auth−Peers (p-value) | 0.282 | 0.130 | 0.442 | 0.810 | 0.051 | 0.044 |
| Control mean | 0.654 | 0.535 | 0.685 | 0.346 | 0.112 | 18.788 |
| N | 607 | 554 | 554 | 554 | 554 | 554 |

**Panel C. TaRL cross-randomization**

**C. TaRL cross-randomization**
|  | Benefits Particular Group (1) | Benefits Everyone (2) | Reduce Disparities (3) | Would not Pay (4) | Would Pay Market Price Or More (5) | Price Bracket (6) |
|---|---|---|---|---|---|---|
| Non-TaRL effect | 0.074 | -0.079 | 0.115** | -0.053 | -0.050* | -3.836* |
| Non-TaRL effect (SE) | (0.049) | (0.056) | (0.051) | (0.056) | (0.028) | (2.324) |
| TaRL effect | 0.084* | -0.100* | 0.017 | -0.056 | -0.064*** | -5.531*** |
| TaRL effect (SE) | (0.046) | (0.057) | (0.050) | (0.053) | (0.025) | (2.129) |
| TaRL−Non-TaRL (p-value) | 0.847 | 0.741 | 0.068 | 0.961 | 0.636 | 0.478 |
| Control mean | 0.654 | 0.535 | 0.685 | 0.346 | 0.112 | 18.788 |
| N | 607 | 554 | 554 | 554 | 554 | 554 |

*Notes:* Notes: All panels report treatment effects from double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online, clustering at school level. Panel A reports the main treatment effect. Panel B reports effects by authority cross-randomization arm: peers message (T1) and authority message (T2), each relative to control; the p-value row reports the p-value of the T2−T1 difference from a lincom test. Panel C reports effects by TaRL cross-randomization arm: non-TaRL (T1) and TaRL (T2), each relative to control; the p-value row reports the p-value of the T2−T1 difference. * p<0.10, ** p<0.05, *** p<0.01.

### TABLE A7 (p. 27) — Prompt Quality: Heterogeneity by Age

Cells found on the page: 60/60 (table_cells).

**Panel A. Training-based rubric**

**A. Training-based rubric**
|  | Overall (1) | Measure 1 (2) | Measure 2 (3) | Measure 3 (4) | Measure 4 (5) |
|---|---|---|---|---|---|
| Treatment (age≤median) | 0.192** | 0.138 | 0.135* | 0.292*** | 0.208** |
| Treatment (age≤median) (SE) | (0.086) | (0.092) | (0.074) | (0.098) | (0.104) |
| Age above median | -0.452*** | -0.500*** | -0.414*** | -0.386*** | -0.493*** |
| Age above median (SE) | (0.113) | (0.120) | (0.111) | (0.118) | (0.132) |
| Treatment×Age above median | 0.341** | 0.412*** | 0.283** | 0.259* | 0.391** |
| Treatment×Age above median (SE) | (0.144) | (0.148) | (0.141) | (0.155) | (0.171) |
| Treatment (age>median) | 0.533 | 0.550 | 0.419 | 0.551 | 0.599 |
| Treatment (age>median) (SE) | (0.126) | (0.128) | (0.127) | (0.133) | (0.146) |
| Control mean (age≤median) | 3.366 | 3.321 | 3.771 | 3.107 | 3.264 |
| Control mean (age>median) | 2.929 | 2.838 | 3.365 | 2.730 | 2.784 |
| N | 562 | 562 | 562 | 562 | 562 |

**Panel B. General rubric**

**B. General rubric**
|  | Overall (1) | Measure 1 (2) | Measure 2 (3) | Measure 3 (4) | Measure 4 (5) |
|---|---|---|---|---|---|
| Treatment (age≤median) | 0.249** | 0.090 | 0.164* | 0.400*** | 0.348*** |
| Treatment (age≤median) (SE) | (0.101) | (0.087) | (0.098) | (0.126) | (0.122) |
| Age above median | -0.514*** | -0.381*** | -0.477*** | -0.576*** | -0.603*** |
| Age above median (SE) | (0.150) | (0.141) | (0.152) | (0.175) | (0.169) |
| Treatment×Age above median | 0.405** | 0.247 | 0.453** | 0.404* | 0.492** |
| Treatment×Age above median (SE) | (0.181) | (0.168) | (0.180) | (0.212) | (0.212) |
| Treatment (age>median) | 0.655 | 0.337 | 0.617 | 0.804 | 0.840 |
| Treatment (age>median) (SE) | (0.158) | (0.147) | (0.155) | (0.183) | (0.187) |
| Control mean (age≤median) | 3.568 | 4.050 | 3.729 | 3.179 | 3.314 |
| Control mean (age>median) | 3.081 | 3.689 | 3.257 | 2.635 | 2.743 |
| N | 562 | 562 | 562 | 562 | 562 |

*Notes:* Notes: Both panels report treatment effects from double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online, clustering at school level. Age above median is a binary indicator equal to 1 if the teacher’s age is above the sample median. reports the main treatment effect for teachers at or below the median age. reports the sum of the treatment effect and the interaction term (i.e. the treatment effect for teachers above the median age), estimated via lincom. Panel A uses the training-based prompt rubric; Panel B uses the general rubric. * p<0.10, ** p<0.05, *** p<0.01.

### Numbers stated in the text

- p. 4 ✓ “A rapidly growing experimental literature documents large productivity gains from generative AI: 15 percent more calls resolved per hour by customer support agents (Brynjolfsson et al., 2025), 40 percent faster professional writing (Noy and Zhang, 2023), and 40 percent higher-quality consulting deliverables (Dell’Acqua et al., 2026).” — productivity gains in previous literature
- p. 4 ✓ “We study both in a school-level randomized controlled trial covering 1,269 sixth-grade teachers across the 390 public schools in Metropolitan Lima that operate at this grade level.” — sample size of teachers and schools
- p. 4 ✓ “Treatment schools (196 schools, 660 teachers) received a one-day, in-person training built around a general framework for using large language models in instruction, along with a Microsoft Copilot license and eight months of WhatsApp-based follow-up.” — treatment arm sample sizes and duration
- p. 4 ✓ “Control schools (194 schools, 609 teachers) received no intervention but retained access to publicly available AI tools.” — control arm sample sizes
- p. 4 ✓ “Activation of the Copilot license rose by 20.4 percentage points (p.p.) over a control mean of 2.8 percent, and the share of teachers naming Copilot their most-used AI tool rose by 29.3 p.p. over a control mean of 9.6 percent.” — effect on AI adoption
- p. 4 ✓ “Blind-graded prompts written by treated teachers scored 0.29 points higher on a 5-point rubric built from the training content, and 0.38 points higher on a rubric designed independently of the training.” — effect on prompt quality
- p. 4 ✓ “Treated teachers were also better at judging AI output: they were 9.9 p.p. less likely to misjudge the quality of a weak prompt and 6.7 p.p. less likely to accept an inadequate AI response as good.” — effect on judging AI output
- p. 4 ✓ “The intervention also shifted the composition of use toward professional work: treated teachers were 17 p.p. less likely than controls to report using AI more for personal than for professional purposes, indicating that the program built specifically professional human capital rather than general familiarity with the technology.” — effect on professional AI use
- p. 4 ✓ “The effect on prompt quality was largest for teachers above the median age of 54—those who scored lowest in the absence of training—so that the program narrowed, rather than widened, the age gap in AI skill.” — age threshold for heterogeneity in effect on prompt quality
- p. 6 ✓ “Evidence from Peru’s national teacher survey, the Encuesta Nacional a Docentes (ENDO), shows that in 2021 most public-school teachers reported access to basic digital devices and services: 99 percent had a cellphone, 81 percent had a laptop or tablet, 37 percent had a computer, 88 percent had a mobile data plan, and 63 percent had internet at home (MINEDU, 2021).” — baseline access to devices among teachers
- p. 6 ✓ “Further, recent evidence from the Ministry’s national assessment (ENLA) in 2025 indicates that teachers nationwide are already using AI, as roughly 70 percent of teachers in grades 4, 8 and 11 report using AI to create math teaching materials and 40 percent report using it for this purpose for half of their classes or more.” — national AI use among teachers
- p. 6 ✓ “Socioeconomically advantaged students outperformed disadvantaged students by 86 score points in mathematics, and socioeconomic status accounted for 17 percent of the variation in mathematics performance (OECD, 2023).” — student performance disparities in math
- p. 7 ✓ “The training materials were co-designed with 12 teachers who had won an innovation contest from DRELM in 2024.” — training materials design sample
- p. 8 ✓ “There are 143 school networks in total, with an average of six schools per network.” — school networks sample
- p. 8 ✓ “We randomly selected 84 of the 143 networks to be eligible for the intervention.” — eligible networks sample
- p. 8 ✓ “The final experimental sample consists of 390 schools, of which 196 were assigned to the treatment group and 194 to the control group.” — final experimental sample size
- p. 9 ✓ “After approximately 300 teachers attended these sessions, an online version of the survey was distributed to the remaining teachers to maximize response rates.” — survey distribution sample
- p. 10 ✓ “The results show that the treatment increases the probability of attending the in-person training session by 48.8 p.p. (s.e. 3.5 p.p.), relative to a control-group participation rate of 12.8%.” — effect on training attendance
- p. 10 ✓ “Column 2 of Table 2 shows that treatment increased the likelihood of activating a Copilot license by 20.4 p.p. (s.e. = 2.1 p.p.).” — effect on Copilot license activation
- p. 10 ✓ “This corresponds to an average increase of 3.15 active weeks on the platform (s.e. = 0.34) over the 28-week program period (column 3).” — effect on active weeks using AI
- p. 10 ✓ “Column 4 shows that treatment did not affect the likelihood of completing the endline survey: the estimated effect is 1.9 p.p. and it is not statistically significant (s.e. = 3.1 p.p.).” — effect on survey completion
- p. 10 ✓ “We find an increase of 29.3 p.p. (s.e. 3.5 p.p.), relative to a control-group usage rate of 9.6%.” — effect on Copilot being most frequently used tool
- p. 10 ✓ “Column 6 shows that the general index of AI use rises by 0.214σ relative to the control mean.” — effect on general index of AI use
- p. 10 ✓ “The treatment reduces this likelihood by 17.2 p.p. (s.e. 4.9 p.p.), from a control mean of 61.9%.” — effect on using AI for personal over professional purposes
- p. 12 ✓ “Across the different quality measures in Panels A and B, we find positive and statistically significant effects ranging from 0.18 to 0.50 points, corresponding to increases of 4.6% to 16.9% relative to the control mean.” — range of effects on prompt quality
- p. 12 ✓ “The aggregate indices in Column 1 show effects of 0.293 points in Panel A and 0.375 points in Panel B, which correspond to increases of 9.2% and 11.1% relative to the control mean, respectively.” — effect on aggregate indices of prompt quality
- p. 12 ✓ “Column 1 shows an increase of 9.4 p.p. (s.e. 3.9 p.p.) in the likelihood that teachers would use AI to improve the response, relative to a baseline of 68.7% in control schools.” — effect on using AI to improve responses
- p. 12 ✓ “Moreover, teachers in treated schools are 9.9 p.p. less likely (s.e. 4.7 p.p.) to incorrectly assess the quality of the prompt and 6.7 p.p. less likely (s.e. 2.5 p.p.) to consider the AI response to be good, as shown in Columns 2 and 3, respectively.” — effect on assessing prompt quality correctly
- p. 13 ✓ “Teachers in treated schools are 7.4 p.p. more likely (s.e. 3.9 p.p.) to report that AI benefits a particular group (Column 1) and 8.4 p.p. less likely (s.e. 4.6 p.p.) to report that it benefits everyone (Column 2).” — effect on beliefs regarding who benefits from AI

## c. The estimates mapped to the estimands

### E1 — In T1, T versus C on O1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Table 2, panel A. Main treatment effect, col Attended training (1), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.128 |  |  |  |  | 1269 | 0.488*** | 0.488 | regression_coefficient | proportion | 0.035 |  |  | *** |  | school level | p. 19 ✓ “Treatment 0.488*** (0.035) Control mean 0.128 N 1,269” | p. 10 ✓ “The results show that the treatment increases the probability of attending the in-person training session by 48.8 p.p. (s.e. 3.5 p.p.), relative to a control-group participation rate of 12.8%.” |

*Why E1_1 is the main estimate:* Main treatment effect reported in main text.

### E2 — In T1, P versus C on O1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table 2, panel B. Authority cross-randomization, col Attended training (1), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.128 |  |  |  |  | 1269 | 0.497*** | 0.497 | regression_coefficient | proportion | 0.047 |  |  | *** |  | school level | p. 19 ✓ “Peers effect 0.497*** (0.047) Control mean 0.128 N 1,269” |  |

*Why E2_1 is the main estimate:* Only estimate for this estimand.

### E3 — In T1, A versus C on O1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Table 2, panel B. Authority cross-randomization, col Attended training (1), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.128 |  |  |  |  | 1269 | 0.514*** | 0.514 | regression_coefficient | proportion | 0.042 |  |  | *** |  | school level | p. 19 ✓ “Authority effect 0.514*** (0.042) Control mean 0.128 N 1,269” |  |

*Why E3_1 is the main estimate:* Only estimate for this estimand.

### E4 — In T1, N versus C on O1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table 2, panel C. TaRL cross-randomization, col Attended training (1), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.128 |  |  |  |  | 1269 | 0.497*** | 0.497 | regression_coefficient | proportion | 0.045 |  |  | *** |  | school level | p. 19 ✓ “Non-TaRL effect 0.497*** (0.045) Control mean 0.128 N 1,269” |  |

*Why E4_1 is the main estimate:* Only estimate for this estimand.

### E5 — In T1, R versus C on O1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 2, panel C. TaRL cross-randomization, col Attended training (1), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.128 |  |  |  |  | 1269 | 0.513*** | 0.513 | regression_coefficient | proportion | 0.045 |  |  | *** |  | school level | p. 19 ✓ “TaRL effect 0.513*** (0.045) Control mean 0.128 N 1,269” |  |

*Why E5_1 is the main estimate:* Only estimate for this estimand.

### E6 — In T1, T versus C on O2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table 2, panel A. Main treatment effect, col Active user (2), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.028 |  |  |  |  | 1269 | 0.204*** | 0.204 | regression_coefficient | proportion | 0.021 |  |  | *** |  | school level | p. 19 ✓ “Treatment 0.204*** (0.021) Control mean 0.028 N 1,269” | p. 10 ✓ “Column 2 of Table 2 shows that treatment increased the likelihood of activating a Copilot license by 20.4 p.p. (s.e. = 2.1 p.p.).” |

*Why E6_1 is the main estimate:* Main treatment effect reported in main text.

### E7 — In T1, P versus C on O2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 2, panel B. Authority cross-randomization, col Active user (2), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.028 |  |  |  |  | 1269 | 0.164*** | 0.164 | regression_coefficient | proportion | 0.027 |  |  | *** |  | school level | p. 19 ✓ “Peers effect 0.164*** (0.027) Control mean 0.028 N 1,269” |  |

*Why E7_1 is the main estimate:* Only estimate for this estimand.

### E8 — In T1, A versus C on O2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table 2, panel B. Authority cross-randomization, col Active user (2), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.028 |  |  |  |  | 1269 | 0.265*** | 0.265 | regression_coefficient | proportion | 0.031 |  |  | *** |  | school level | p. 19 ✓ “Authority effect 0.265*** (0.031) Control mean 0.028 N 1,269” |  |

*Why E8_1 is the main estimate:* Only estimate for this estimand.

### E9 — In T1, N versus C on O2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table 2, panel C. TaRL cross-randomization, col Active user (2), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.028 |  |  |  |  | 1269 | 0.209*** | 0.209 | regression_coefficient | proportion | 0.028 |  |  | *** |  | school level | p. 19 ✓ “Non-TaRL effect 0.209*** (0.028) Control mean 0.028 N 1,269” |  |

*Why E9_1 is the main estimate:* Only estimate for this estimand.

### E10 — In T1, R versus C on O2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | Table 2, panel C. TaRL cross-randomization, col Active user (2), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.028 |  |  |  |  | 1269 | 0.220*** | 0.22 | regression_coefficient | proportion | 0.03 |  |  | *** |  | school level | p. 19 ✓ “TaRL effect 0.220*** (0.030) Control mean 0.028 N 1,269” |  |

*Why E10_1 is the main estimate:* Only estimate for this estimand.

### E11 — In T1, T versus C on O3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | Table 2, panel A. Main treatment effect, col Active weeks (3), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.337 |  |  |  |  | 1269 | 3.154*** | 3.154 | regression_coefficient | weeks | 0.341 |  |  | *** |  | school level | p. 19 ✓ “Treatment 3.154*** (0.341) Control mean 0.337 N 1,269” | p. 10 ✓ “This corresponds to an average increase of 3.15 active weeks on the platform (s.e. = 0.34) over the 28-week program period (column 3).” |

*Why E11_1 is the main estimate:* Main treatment effect reported in main text.

### E12 — In T1, P versus C on O3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | Table 2, panel B. Authority cross-randomization, col Active weeks (3), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.337 |  |  |  |  | 1269 | 2.427*** | 2.427 | regression_coefficient | weeks | 0.424 |  |  | *** |  | school level | p. 19 ✓ “Peers effect 2.427*** (0.424) Control mean 0.337 N 1,269” |  |

*Why E12_1 is the main estimate:* Only estimate for this estimand.

### E13 — In T1, A versus C on O3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | Table 2, panel B. Authority cross-randomization, col Active weeks (3), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.337 |  |  |  |  | 1269 | 4.234*** | 4.234 | regression_coefficient | weeks | 0.517 |  |  | *** |  | school level | p. 19 ✓ “Authority effect 4.234*** (0.517) Control mean 0.337 N 1,269” |  |

*Why E13_1 is the main estimate:* Only estimate for this estimand.

### E14 — In T1, N versus C on O3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | Table 2, panel C. TaRL cross-randomization, col Active weeks (3), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.337 |  |  |  |  | 1269 | 3.368*** | 3.368 | regression_coefficient | weeks | 0.457 |  |  | *** |  | school level | p. 19 ✓ “Non-TaRL effect 3.368*** (0.457) Control mean 0.337 N 1,269” |  |

*Why E14_1 is the main estimate:* Only estimate for this estimand.

### E15 — In T1, R versus C on O3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | Table 2, panel C. TaRL cross-randomization, col Active weeks (3), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.337 |  |  |  |  | 1269 | 3.303*** | 3.303 | regression_coefficient | weeks | 0.507 |  |  | *** |  | school level | p. 19 ✓ “TaRL effect 3.303*** (0.507) Control mean 0.337 N 1,269” |  |

*Why E15_1 is the main estimate:* Only estimate for this estimand.

### E16 — In T1, T versus C on O4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | Table 2, panel A. Main treatment effect, col Responded endline (4), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.47 |  |  |  |  | 1269 | 0.019 | 0.019 | regression_coefficient | proportion | 0.031 |  |  |  |  | school level | p. 19 ✓ “Treatment 0.019 (0.031) Control mean 0.470 N 1,269” | p. 10 ✓ “Column 4 shows that treatment did not affect the likelihood of completing the endline survey: the estimated effect is 1.9 p.p. and it is not statistically significant (s.e. = 3.1 p.p.).” |

*Why E16_1 is the main estimate:* Main treatment effect reported in main text.

### E17 — In T1, P versus C on O4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | Table 2, panel B. Authority cross-randomization, col Responded endline (4), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.47 |  |  |  |  | 1269 | -0.011 | -0.011 | regression_coefficient | proportion | 0.04 |  |  |  |  | school level | p. 19 ✓ “Peers effect -0.011 (0.040) Control mean 0.470 N 1,269” |  |

*Why E17_1 is the main estimate:* Only estimate for this estimand.

### E18 — In T1, A versus C on O4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | Table 2, panel B. Authority cross-randomization, col Responded endline (4), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.47 |  |  |  |  | 1269 | -0.008 | -0.008 | regression_coefficient | proportion | 0.04 |  |  |  |  | school level | p. 19 ✓ “Authority effect -0.008 (0.040) Control mean 0.470 N 1,269” |  |

*Why E18_1 is the main estimate:* Only estimate for this estimand.

### E19 — In T1, N versus C on O4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | Table 2, panel C. TaRL cross-randomization, col Responded endline (4), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.47 |  |  |  |  | 1269 | -0.032 | -0.032 | regression_coefficient | proportion | 0.039 |  |  |  |  | school level | p. 19 ✓ “Non-TaRL effect -0.032 (0.039) Control mean 0.470 N 1,269” |  |

*Why E19_1 is the main estimate:* Only estimate for this estimand.

### E20 — In T1, R versus C on O4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | Table 2, panel C. TaRL cross-randomization, col Responded endline (4), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.47 |  |  |  |  | 1269 | 0.012 | 0.012 | regression_coefficient | proportion | 0.04 |  |  |  |  | school level | p. 19 ✓ “TaRL effect 0.012 (0.040) Control mean 0.470 N 1,269” |  |

*Why E20_1 is the main estimate:* Only estimate for this estimand.

### E21 — In T1, T versus C on O5.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | Table 2, panel A. Main treatment effect, col Copilot most used AI (5), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and control for responding online |  | 0.096 |  |  |  |  | 531 | 0.293*** | 0.293 | regression_coefficient | proportion | 0.035 |  |  | *** |  | school level | p. 19 ✓ “Treatment 0.293*** (0.035) Control mean 0.096 N 531” | p. 10 ✓ “We find an increase of 29.3 p.p. (s.e. 3.5 p.p.), relative to a control-group usage rate of 9.6%.” |

*Why E21_1 is the main estimate:* Main treatment effect reported in main text.

### E22 — In T1, P versus C on O5.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | Table 2, panel B. Authority cross-randomization, col Copilot most used AI (5), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and control for responding online |  | 0.096 |  |  |  |  | 531 | 0.254*** | 0.254 | regression_coefficient | proportion | 0.047 |  |  | *** |  | school level | p. 19 ✓ “Peers effect 0.254*** (0.047) Control mean 0.096 N 531” |  |

*Why E22_1 is the main estimate:* Only estimate for this estimand.

### E23 — In T1, A versus C on O5.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | Table 2, panel B. Authority cross-randomization, col Copilot most used AI (5), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and control for responding online |  | 0.096 |  |  |  |  | 531 | 0.368*** | 0.368 | regression_coefficient | proportion | 0.047 |  |  | *** |  | school level | p. 19 ✓ “Authority effect 0.368*** (0.047) Control mean 0.096 N 531” |  |

*Why E23_1 is the main estimate:* Only estimate for this estimand.

### E24 — In T1, N versus C on O5.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | Table 2, panel C. TaRL cross-randomization, col Copilot most used AI (5), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and control for responding online |  | 0.096 |  |  |  |  | 531 | 0.349*** | 0.349 | regression_coefficient | proportion | 0.045 |  |  | *** |  | school level | p. 19 ✓ “Non-TaRL effect 0.349*** (0.045) Control mean 0.096 N 531” |  |

*Why E24_1 is the main estimate:* Only estimate for this estimand.

### E25 — In T1, R versus C on O5.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_1 | main | Table 2, panel C. TaRL cross-randomization, col Copilot most used AI (5), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and control for responding online |  | 0.096 |  |  |  |  | 531 | 0.286*** | 0.286 | regression_coefficient | proportion | 0.049 |  |  | *** |  | school level | p. 19 ✓ “TaRL effect 0.286*** (0.049) Control mean 0.096 N 531” |  |

*Why E25_1 is the main estimate:* Only estimate for this estimand.

### E26 — In T1, T versus C on O6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_1 | main | Table 2, panel A. Main treatment effect, col Tasks Index (6), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and control for responding online |  | -0.0 |  |  |  |  | 531 | 0.214** | 0.214 | regression_coefficient | SDs | 0.096 |  |  | ** |  | school level | p. 19 ✓ “Treatment 0.214** (0.096) Control mean -0.000 N 531” | p. 10 ✓ “Column 6 shows that the general index of AI use rises by 0.214σ relative to the control mean.” |

*Why E26_1 is the main estimate:* Main treatment effect reported in main text.

### E27 — In T1, P versus C on O6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_1 | main | Table 2, panel B. Authority cross-randomization, col Tasks Index (6), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and control for responding online |  | -0.0 |  |  |  |  | 531 | 0.267** | 0.267 | regression_coefficient | SDs | 0.128 |  |  | ** |  | school level | p. 19 ✓ “Peers effect 0.267** (0.128) Control mean -0.000 N 531” |  |

*Why E27_1 is the main estimate:* Only estimate for this estimand.

### E28 — In T1, A versus C on O6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_1 | main | Table 2, panel B. Authority cross-randomization, col Tasks Index (6), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and control for responding online |  | -0.0 |  |  |  |  | 531 | 0.205* | 0.205 | regression_coefficient | SDs | 0.109 |  |  | * |  | school level | p. 19 ✓ “Authority effect 0.205* (0.109) Control mean -0.000 N 531” |  |

*Why E28_1 is the main estimate:* Only estimate for this estimand.

### E29 — In T1, N versus C on O6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_1 | main | Table 2, panel C. TaRL cross-randomization, col Tasks Index (6), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and control for responding online |  | -0.0 |  |  |  |  | 531 | 0.254** | 0.254 | regression_coefficient | SDs | 0.117 |  |  | ** |  | school level | p. 19 ✓ “Non-TaRL effect 0.254** (0.117) Control mean -0.000 N 531” |  |

*Why E29_1 is the main estimate:* Only estimate for this estimand.

### E30 — In T1, R versus C on O6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_1 | main | Table 2, panel C. TaRL cross-randomization, col Tasks Index (6), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and control for responding online |  | -0.0 |  |  |  |  | 531 | 0.217* | 0.217 | regression_coefficient | SDs | 0.119 |  |  | * |  | school level | p. 19 ✓ “TaRL effect 0.217* (0.119) Control mean -0.000 N 531” |  |

*Why E30_1 is the main estimate:* Only estimate for this estimand.

### E31 — In T1, T versus C on O7.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_1 | main | Table 2, panel A. Main treatment effect, col Personal ≥ Prof (7), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and control for responding online |  | 0.619 |  |  |  |  | 448 | -0.172*** | -0.172 | regression_coefficient | proportion | 0.049 |  |  | *** |  | school level | p. 19 ✓ “Treatment -0.172*** (0.049) Control mean 0.619 N 448” | p. 10 ✓ “The treatment reduces this likelihood by 17.2 p.p. (s.e. 4.9 p.p.), from a control mean of 61.9%.” |

*Why E31_1 is the main estimate:* Main treatment effect reported in main text.

### E32 — In T1, P versus C on O7.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_1 | main | Table 2, panel B. Authority cross-randomization, col Personal ≥ Prof (7), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and control for responding online |  | 0.619 |  |  |  |  | 448 | -0.116* | -0.116 | regression_coefficient | proportion | 0.062 |  |  | * |  | school level | p. 19 ✓ “Peers effect -0.116* (0.062) Control mean 0.619 N 448” |  |

*Why E32_1 is the main estimate:* Only estimate for this estimand.

### E33 — In T1, A versus C on O7.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_1 | main | Table 2, panel B. Authority cross-randomization, col Personal ≥ Prof (7), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and control for responding online |  | 0.619 |  |  |  |  | 448 | -0.173*** | -0.173 | regression_coefficient | proportion | 0.058 |  |  | *** |  | school level | p. 19 ✓ “Authority effect -0.173*** (0.058) Control mean 0.619 N 448” |  |

*Why E33_1 is the main estimate:* Only estimate for this estimand.

### E34 — In T1, N versus C on O7.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_1 | main | Table 2, panel C. TaRL cross-randomization, col Personal ≥ Prof (7), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and control for responding online |  | 0.619 |  |  |  |  | 448 | -0.123* | -0.123 | regression_coefficient | proportion | 0.064 |  |  | * |  | school level | p. 19 ✓ “Non-TaRL effect -0.123* (0.064) Control mean 0.619 N 448” |  |

*Why E34_1 is the main estimate:* Only estimate for this estimand.

### E35 — In T1, R versus C on O7.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_1 | main | Table 2, panel C. TaRL cross-randomization, col Personal ≥ Prof (7), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and control for responding online |  | 0.619 |  |  |  |  | 448 | -0.164*** | -0.164 | regression_coefficient | proportion | 0.057 |  |  | *** |  | school level | p. 19 ✓ “TaRL effect -0.164*** (0.057) Control mean 0.619 N 448” |  |

*Why E35_1 is the main estimate:* Only estimate for this estimand.

### E36 — In T1, T versus C on O8.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_1 | main | Table 3, panel A. Reported last time activity was performed, endline, col Lesson Plan (1), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.853 |  |  |  |  | 607 | -0.004 | -0.004 | regression_coefficient | proportion | 0.032 |  |  |  |  | school level | p. 19 ✓ “Treatment -0.004 ( 0.032) Control mean 0.853 N 607” |  |
| E36_2 | main | Table 3, panel A. Reported last time activity was performed, endline, col Diff. Materials (2), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.829 |  |  |  |  | 607 | -0.069** | -0.069 | regression_coefficient | proportion | 0.034 |  |  | ** |  | school level | p. 19 ✓ “Treatment -0.069** ( 0.034) Control mean 0.829 N 607” |  |
| E36_3 | main | Table 3, panel A. Reported last time activity was performed, endline, col Design Evaluation (3), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.843 |  |  |  |  | 607 | -0.024 | -0.024 | regression_coefficient | proportion | 0.034 |  |  |  |  | school level | p. 19 ✓ “Treatment -0.024 ( 0.034) Control mean 0.843 N 607” |  |
| E36_4 | main | Table 3, panel A. Reported last time activity was performed, endline, col Grading (4), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.794 |  |  |  |  | 607 | -0.017 | -0.017 | regression_coefficient | proportion | 0.038 |  |  |  |  | school level | p. 19 ✓ “Treatment -0.017 ( 0.038) Control mean 0.794 N 607” |  |
| E36_5 | main | Table 3, panel A. Reported last time activity was performed, endline, col Collab Work (5), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.797 |  |  |  |  | 607 | -0.023 | -0.023 | regression_coefficient | proportion | 0.036 |  |  |  |  | school level | p. 19 ✓ “Treatment -0.023 ( 0.036) Control mean 0.797 N 607” |  |
| E36_6 | main | Table 3, panel A. Reported last time activity was performed, endline, col Admin Work (6), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.675 |  |  |  |  | 607 | -0.046 | -0.046 | regression_coefficient | proportion | 0.041 |  |  |  |  | school level | p. 19 ✓ “Treatment -0.046 ( 0.041) Control mean 0.675 N 607” |  |
| E36_7 | main | Table 3, panel A. Reported last time activity was performed, endline, col Comm w/ Parents (7), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.822 |  |  |  |  | 607 | -0.018 | -0.018 | regression_coefficient | proportion | 0.033 |  |  |  |  | school level | p. 19 ✓ “Treatment -0.018 ( 0.033) Control mean 0.822 N 607” |  |

*Why E36_1 is the main estimate:* Main treatment effect reported in main text.

### E37 — In T1, T versus C on O9.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_1 | main | Table 3, panel B. Time it took to perform last time they did, in minutes, col Lesson Plan (1), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 71.182 |  |  |  |  | 607 | 1.653 | 1.653 | regression_coefficient | minutes | 6.237 |  |  |  |  | school level | p. 19 ✓ “Treatment 1.653 ( 6.237) Control mean 71.182 N 607” |  |
| E37_2 | main | Table 3, panel B. Time it took to perform last time they did, in minutes, col Diff. Materials (2), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 60.808 |  |  |  |  | 607 | -4.385 | -4.385 | regression_coefficient | minutes | 5.211 |  |  |  |  | school level | p. 19 ✓ “Treatment -4.385 ( 5.211) Control mean 60.808 N 607” |  |
| E37_3 | main | Table 3, panel B. Time it took to perform last time they did, in minutes, col Design Evaluation (3), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 49.524 |  |  |  |  | 607 | -1.737 | -1.737 | regression_coefficient | minutes | 5.371 |  |  |  |  | school level | p. 19 ✓ “Treatment -1.737 ( 5.371) Control mean 49.524 N 607” |  |
| E37_4 | main | Table 3, panel B. Time it took to perform last time they did, in minutes, col Grading (4), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 76.801 |  |  |  |  | 607 | 0.541 | 0.541 | regression_coefficient | minutes | 7.593 |  |  |  |  | school level | p. 19 ✓ “Treatment 0.541 ( 7.593) Control mean 76.801 N 607” |  |
| E37_5 | main | Table 3, panel B. Time it took to perform last time they did, in minutes, col Collab Work (5), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 72.944 |  |  |  |  | 607 | 4.738 | 4.738 | regression_coefficient | minutes | 7.166 |  |  |  |  | school level | p. 19 ✓ “Treatment 4.738 ( 7.166) Control mean 72.944 N 607” |  |
| E37_6 | main | Table 3, panel B. Time it took to perform last time they did, in minutes, col Admin Work (6), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 60.052 |  |  |  |  | 607 | -7.668 | -7.668 | regression_coefficient | minutes | 6.641 |  |  |  |  | school level | p. 19 ✓ “Treatment -7.668 ( 6.641) Control mean 60.052 N 607” |  |
| E37_7 | main | Table 3, panel B. Time it took to perform last time they did, in minutes, col Comm w/ Parents (7), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 28.962 |  |  |  |  | 607 | 2.914 | 2.914 | regression_coefficient | minutes | 4.466 |  |  |  |  | school level | p. 19 ✓ “Treatment 2.914 ( 4.466) Control mean 28.962 N 607” |  |

*Why E37_1 is the main estimate:* Main treatment effect reported in main text.

### E38 — In T1, P versus C on O8.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_1 | main | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Lesson Plan (1), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.853 |  |  |  |  | 607 | -0.020 | -0.02 | regression_coefficient | proportion | 0.041 |  |  |  |  | school level | p. 23 ✓ “Peers effect -0.020 (0.041) Control mean 0.853 N 607” |  |
| E38_2 | main | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Diff. Materials (2), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.829 |  |  |  |  | 607 | -0.089** | -0.089 | regression_coefficient | proportion | 0.044 |  |  | ** |  | school level | p. 23 ✓ “Peers effect -0.089** (0.044) Control mean 0.829 N 607” |  |
| E38_3 | main | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Design Evaluation (3), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.843 |  |  |  |  | 607 | -0.040 | -0.04 | regression_coefficient | proportion | 0.043 |  |  |  |  | school level | p. 23 ✓ “Peers effect -0.040 (0.043) Control mean 0.843 N 607” |  |
| E38_4 | main | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Grading (4), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.794 |  |  |  |  | 607 | -0.015 | -0.015 | regression_coefficient | proportion | 0.047 |  |  |  |  | school level | p. 23 ✓ “Peers effect -0.015 (0.047) Control mean 0.794 N 607” |  |
| E38_5 | main | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Collab Work (5), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.797 |  |  |  |  | 607 | -0.017 | -0.017 | regression_coefficient | proportion | 0.045 |  |  |  |  | school level | p. 23 ✓ “Peers effect -0.017 (0.045) Control mean 0.797 N 607” |  |
| E38_6 | main | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Admin Work (6), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.675 |  |  |  |  | 607 | -0.029 | -0.029 | regression_coefficient | proportion | 0.052 |  |  |  |  | school level | p. 23 ✓ “Peers effect -0.029 (0.052) Control mean 0.675 N 607” |  |
| E38_7 | main | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Comm w/ Parents (7), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.822 |  |  |  |  | 607 | -0.032 | -0.032 | regression_coefficient | proportion | 0.042 |  |  |  |  | school level | p. 23 ✓ “Peers effect -0.032 (0.042) Control mean 0.822 N 607” |  |

*Why E38_1 is the main estimate:* Only estimate for this estimand.

### E39 — In T1, A versus C on O8.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_1 | main | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Lesson Plan (1), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.853 |  |  |  |  | 607 | -0.001 | -0.001 | regression_coefficient | proportion | 0.034 |  |  |  |  | school level | p. 23 ✓ “Authority effect -0.001 (0.034) Control mean 0.853 N 607” |  |
| E39_2 | main | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Diff. Materials (2), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.829 |  |  |  |  | 607 | -0.063 | -0.063 | regression_coefficient | proportion | 0.039 |  |  |  |  | school level | p. 23 ✓ “Authority effect -0.063 (0.039) Control mean 0.829 N 607” |  |
| E39_3 | main | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Design Evaluation (3), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.843 |  |  |  |  | 607 | -0.003 | -0.003 | regression_coefficient | proportion | 0.039 |  |  |  |  | school level | p. 23 ✓ “Authority effect -0.003 (0.039) Control mean 0.843 N 607” |  |
| E39_4 | main | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Grading (4), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.794 |  |  |  |  | 607 | -0.018 | -0.018 | regression_coefficient | proportion | 0.044 |  |  |  |  | school level | p. 23 ✓ “Authority effect -0.018 (0.044) Control mean 0.794 N 607” |  |
| E39_5 | main | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Collab Work (5), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.797 |  |  |  |  | 607 | -0.043 | -0.043 | regression_coefficient | proportion | 0.045 |  |  |  |  | school level | p. 23 ✓ “Authority effect -0.043 (0.045) Control mean 0.797 N 607” |  |
| E39_6 | main | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Admin Work (6), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.675 |  |  |  |  | 607 | -0.086 | -0.086 | regression_coefficient | proportion | 0.053 |  |  |  |  | school level | p. 23 ✓ “Authority effect -0.086 (0.053) Control mean 0.675 N 607” |  |
| E39_7 | main | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Comm w/ Parents (7), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.822 |  |  |  |  | 607 | -0.015 | -0.015 | regression_coefficient | proportion | 0.038 |  |  |  |  | school level | p. 23 ✓ “Authority effect -0.015 (0.038) Control mean 0.822 N 607” |  |

*Why E39_1 is the main estimate:* Only estimate for this estimand.

### E40 — In T1, N versus C on O8.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_1 | main | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Lesson Plan (1), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.853 |  |  |  |  | 607 | -0.040 | -0.04 | regression_coefficient | proportion | 0.038 |  |  |  |  | school level | p. 23 ✓ “Non-TaRL effect -0.040 (0.038) Control mean 0.853 N 607” |  |
| E40_2 | main | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Diff. Materials (2), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.829 |  |  |  |  | 607 | -0.081* | -0.081 | regression_coefficient | proportion | 0.043 |  |  | * |  | school level | p. 23 ✓ “Non-TaRL effect -0.081* (0.043) Control mean 0.829 N 607” |  |
| E40_3 | main | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Design Evaluation (3), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.843 |  |  |  |  | 607 | -0.040 | -0.04 | regression_coefficient | proportion | 0.043 |  |  |  |  | school level | p. 23 ✓ “Non-TaRL effect -0.040 (0.043) Control mean 0.843 N 607” |  |
| E40_4 | main | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Grading (4), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.794 |  |  |  |  | 607 | -0.057 | -0.057 | regression_coefficient | proportion | 0.047 |  |  |  |  | school level | p. 23 ✓ “Non-TaRL effect -0.057 (0.047) Control mean 0.794 N 607” |  |
| E40_5 | main | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Collab Work (5), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.797 |  |  |  |  | 607 | -0.029 | -0.029 | regression_coefficient | proportion | 0.047 |  |  |  |  | school level | p. 23 ✓ “Non-TaRL effect -0.029 (0.047) Control mean 0.797 N 607” |  |
| E40_6 | main | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Admin Work (6), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.675 |  |  |  |  | 607 | -0.046 | -0.046 | regression_coefficient | proportion | 0.054 |  |  |  |  | school level | p. 23 ✓ “Non-TaRL effect -0.046 (0.054) Control mean 0.675 N 607” |  |
| E40_7 | main | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Comm w/ Parents (7), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.822 |  |  |  |  | 607 | -0.024 | -0.024 | regression_coefficient | proportion | 0.042 |  |  |  |  | school level | p. 23 ✓ “Non-TaRL effect -0.024 (0.042) Control mean 0.822 N 607” |  |

*Why E40_1 is the main estimate:* Only estimate for this estimand.

### E41 — In T1, R versus C on O8.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_1 | main | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Lesson Plan (1), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 0.853 |  |  |  |  | 607 | 0.015 | 0.015 | regression_coefficient | share | 0.037 |  |  |  |  | school | p. 23 ✓ “TaRL effect 0.015 -0.071* -0.005 0.019 -0.032 -0.068 -0.024” |  |
| E41_2 | robustness | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Diff. Materials (2), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 0.829 |  |  |  |  | 607 | -0.071* | -0.071 | regression_coefficient | share | 0.041 |  |  | <0.10 |  | school | p. 23 ✓ “TaRL effect 0.015 -0.071* -0.005 0.019 -0.032 -0.068 -0.024” |  |
| E41_3 | robustness | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Design Evaluation (3), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 0.843 |  |  |  |  | 607 | -0.005 | -0.005 | regression_coefficient | share | 0.041 |  |  |  |  | school | p. 23 ✓ “TaRL effect 0.015 -0.071* -0.005 0.019 -0.032 -0.068 -0.024” |  |
| E41_4 | robustness | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Grading (4), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 0.794 |  |  |  |  | 607 | 0.019 | 0.019 | regression_coefficient | share | 0.043 |  |  |  |  | school | p. 23 ✓ “TaRL effect 0.015 -0.071* -0.005 0.019 -0.032 -0.068 -0.024” |  |
| E41_5 | robustness | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Collab Work (5), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 0.797 |  |  |  |  | 607 | -0.032 | -0.032 | regression_coefficient | share | 0.044 |  |  |  |  | school | p. 23 ✓ “TaRL effect 0.015 -0.071* -0.005 0.019 -0.032 -0.068 -0.024” |  |
| E41_6 | robustness | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Admin Work (6), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 0.675 |  |  |  |  | 607 | -0.068 | -0.068 | regression_coefficient | share | 0.052 |  |  |  |  | school | p. 23 ✓ “TaRL effect 0.015 -0.071* -0.005 0.019 -0.032 -0.068 -0.024” |  |
| E41_7 | robustness | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Comm w/ Parents (7), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 0.822 |  |  |  |  | 607 | -0.024 | -0.024 | regression_coefficient | share | 0.039 |  |  |  |  | school | p. 23 ✓ “TaRL effect 0.015 -0.071* -0.005 0.019 -0.032 -0.068 -0.024” |  |

*Why E41_1 is the main estimate:* First column reported for this estimand

### E42 — In T1, P versus C on O9.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_1 | main | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Lesson Plan (1), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 71.182 |  |  |  |  | 607 | -3.265 | -3.265 | regression_coefficient | minutes | 7.524 |  |  |  |  | school | p. 23 ✓ “Peers effect -3.265 -6.315 -6.200 0.329 6.002 -3.122 7.366” |  |
| E42_2 | robustness | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Diff. Materials (2), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 60.808 |  |  |  |  | 607 | -6.315 | -6.315 | regression_coefficient | minutes | 7.024 |  |  |  |  | school | p. 23 ✓ “Peers effect -3.265 -6.315 -6.200 0.329 6.002 -3.122 7.366” |  |
| E42_3 | robustness | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Design Evaluation (3), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 49.524 |  |  |  |  | 607 | -6.200 | -6.2 | regression_coefficient | minutes | 7.607 |  |  |  |  | school | p. 23 ✓ “Peers effect -3.265 -6.315 -6.200 0.329 6.002 -3.122 7.366” |  |
| E42_4 | robustness | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Grading (4), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 76.801 |  |  |  |  | 607 | 0.329 | 0.329 | regression_coefficient | minutes | 9.665 |  |  |  |  | school | p. 23 ✓ “Peers effect -3.265 -6.315 -6.200 0.329 6.002 -3.122 7.366” |  |
| E42_5 | robustness | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Collab Work (5), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 72.944 |  |  |  |  | 607 | 6.002 | 6.002 | regression_coefficient | minutes | 9.082 |  |  |  |  | school | p. 23 ✓ “Peers effect -3.265 -6.315 -6.200 0.329 6.002 -3.122 7.366” |  |
| E42_6 | robustness | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Admin Work (6), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 60.052 |  |  |  |  | 607 | -3.122 | -3.122 | regression_coefficient | minutes | 8.962 |  |  |  |  | school | p. 23 ✓ “Peers effect -3.265 -6.315 -6.200 0.329 6.002 -3.122 7.366” |  |
| E42_7 | robustness | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Comm w/ Parents (7), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 28.962 |  |  |  |  | 607 | 7.366 | 7.366 | regression_coefficient | minutes | 6.979 |  |  |  |  | school | p. 23 ✓ “Peers effect -3.265 -6.315 -6.200 0.329 6.002 -3.122 7.366” |  |

*Why E42_1 is the main estimate:* First column reported for this estimand

### E43 — In T1, A versus C on O9.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_1 | main | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Lesson Plan (1), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 71.182 |  |  |  |  | 607 | 2.890 | 2.89 | regression_coefficient | minutes | 8.14 |  |  |  |  | school | p. 23 ✓ “Authority effect 2.890 -8.083 -1.346 -0.089 3.718 -11.143 -0.256” |  |
| E43_2 | robustness | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Diff. Materials (2), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 60.808 |  |  |  |  | 607 | -8.083 | -8.083 | regression_coefficient | minutes | 6.786 |  |  |  |  | school | p. 23 ✓ “Authority effect 2.890 -8.083 -1.346 -0.089 3.718 -11.143 -0.256” |  |
| E43_3 | robustness | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Design Evaluation (3), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 49.524 |  |  |  |  | 607 | -1.346 | -1.346 | regression_coefficient | minutes | 7.382 |  |  |  |  | school | p. 23 ✓ “Authority effect 2.890 -8.083 -1.346 -0.089 3.718 -11.143 -0.256” |  |
| E43_4 | robustness | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Grading (4), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 76.801 |  |  |  |  | 607 | -0.089 | -0.089 | regression_coefficient | minutes | 10.122 |  |  |  |  | school | p. 23 ✓ “Authority effect 2.890 -8.083 -1.346 -0.089 3.718 -11.143 -0.256” |  |
| E43_5 | robustness | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Collab Work (5), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 72.944 |  |  |  |  | 607 | 3.718 | 3.718 | regression_coefficient | minutes | 9.71 |  |  |  |  | school | p. 23 ✓ “Authority effect 2.890 -8.083 -1.346 -0.089 3.718 -11.143 -0.256” |  |
| E43_6 | robustness | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Admin Work (6), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 60.052 |  |  |  |  | 607 | -11.143 | -11.143 | regression_coefficient | minutes | 9.096 |  |  |  |  | school | p. 23 ✓ “Authority effect 2.890 -8.083 -1.346 -0.089 3.718 -11.143 -0.256” |  |
| E43_7 | robustness | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Comm w/ Parents (7), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 28.962 |  |  |  |  | 607 | -0.256 | -0.256 | regression_coefficient | minutes | 5.201 |  |  |  |  | school | p. 23 ✓ “Authority effect 2.890 -8.083 -1.346 -0.089 3.718 -11.143 -0.256” |  |

*Why E43_1 is the main estimate:* First column reported for this estimand

### E44 — In T1, N versus C on O9.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_1 | main | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Lesson Plan (1), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 71.182 |  |  |  |  | 607 | 3.699 | 3.699 | regression_coefficient | minutes | 9.067 |  |  |  |  | school | p. 23 ✓ “Non-TaRL effect 3.699 -6.027 -4.570 -5.179 8.459 -3.565 2.633” |  |
| E44_2 | robustness | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Diff. Materials (2), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 60.808 |  |  |  |  | 607 | -6.027 | -6.027 | regression_coefficient | minutes | 7.392 |  |  |  |  | school | p. 23 ✓ “Non-TaRL effect 3.699 -6.027 -4.570 -5.179 8.459 -3.565 2.633” |  |
| E44_3 | robustness | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Design Evaluation (3), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 49.524 |  |  |  |  | 607 | -4.570 | -4.57 | regression_coefficient | minutes | 7.625 |  |  |  |  | school | p. 23 ✓ “Non-TaRL effect 3.699 -6.027 -4.570 -5.179 8.459 -3.565 2.633” |  |
| E44_4 | robustness | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Grading (4), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 76.801 |  |  |  |  | 607 | -5.179 | -5.179 | regression_coefficient | minutes | 10.386 |  |  |  |  | school | p. 23 ✓ “Non-TaRL effect 3.699 -6.027 -4.570 -5.179 8.459 -3.565 2.633” |  |
| E44_5 | robustness | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Collab Work (5), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 72.944 |  |  |  |  | 607 | 8.459 | 8.459 | regression_coefficient | minutes | 10.157 |  |  |  |  | school | p. 23 ✓ “Non-TaRL effect 3.699 -6.027 -4.570 -5.179 8.459 -3.565 2.633” |  |
| E44_6 | robustness | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Admin Work (6), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 60.052 |  |  |  |  | 607 | -3.565 | -3.565 | regression_coefficient | minutes | 9.618 |  |  |  |  | school | p. 23 ✓ “Non-TaRL effect 3.699 -6.027 -4.570 -5.179 8.459 -3.565 2.633” |  |
| E44_7 | robustness | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Comm w/ Parents (7), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 28.962 |  |  |  |  | 607 | 2.633 | 2.633 | regression_coefficient | minutes | 5.358 |  |  |  |  | school | p. 23 ✓ “Non-TaRL effect 3.699 -6.027 -4.570 -5.179 8.459 -3.565 2.633” |  |

*Why E44_1 is the main estimate:* First column reported for this estimand

### E45 — In T1, R versus C on O9.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_1 | main | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Lesson Plan (1), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 71.182 |  |  |  |  | 607 | -3.464 | -3.464 | regression_coefficient | minutes | 7.139 |  |  |  |  | school | p. 23 ✓ “TaRL effect -3.464 -8.235 -3.019 4.693 1.720 -10.322 4.249” |  |
| E45_2 | robustness | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Diff. Materials (2), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 60.808 |  |  |  |  | 607 | -8.235 | -8.235 | regression_coefficient | minutes | 6.516 |  |  |  |  | school | p. 23 ✓ “TaRL effect -3.464 -8.235 -3.019 4.693 1.720 -10.322 4.249” |  |
| E45_3 | robustness | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Design Evaluation (3), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 49.524 |  |  |  |  | 607 | -3.019 | -3.019 | regression_coefficient | minutes | 7.499 |  |  |  |  | school | p. 23 ✓ “TaRL effect -3.464 -8.235 -3.019 4.693 1.720 -10.322 4.249” |  |
| E45_4 | robustness | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Grading (4), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 76.801 |  |  |  |  | 607 | 4.693 | 4.693 | regression_coefficient | minutes | 9.426 |  |  |  |  | school | p. 23 ✓ “TaRL effect -3.464 -8.235 -3.019 4.693 1.720 -10.322 4.249” |  |
| E45_5 | robustness | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Collab Work (5), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 72.944 |  |  |  |  | 607 | 1.720 | 1.72 | regression_coefficient | minutes | 9.145 |  |  |  |  | school | p. 23 ✓ “TaRL effect -3.464 -8.235 -3.019 4.693 1.720 -10.322 4.249” |  |
| E45_6 | robustness | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Admin Work (6), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 60.052 |  |  |  |  | 607 | -10.322 | -10.322 | regression_coefficient | minutes | 8.701 |  |  |  |  | school | p. 23 ✓ “TaRL effect -3.464 -8.235 -3.019 4.693 1.720 -10.322 4.249” |  |
| E45_7 | robustness | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Comm w/ Parents (7), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 28.962 |  |  |  |  | 607 | 4.249 | 4.249 | regression_coefficient | minutes | 6.711 |  |  |  |  | school | p. 23 ✓ “TaRL effect -3.464 -8.235 -3.019 4.693 1.720 -10.322 4.249” |  |

*Why E45_1 is the main estimate:* First column reported for this estimand

### E46 — In T1, T versus C on O10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_1 | main | Table 4, panel A. Training-based rubric, col Overall (1), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 3.197 |  |  |  |  | 562 | 0.293*** | 0.293 | regression_coefficient | points | 0.071 |  |  | <0.01 |  | school | p. 20 ✓ “Treatment 0.293*** 0.248*** 0.253*** 0.358*** 0.314***” | p. 12 ✓ “The aggregate indices in Column 1 show effects of 0.293 points in Panel A and 0.375 points in Panel B, which correspond to increases of 9.2% and 11.1% relative to the control mean, respectively.” |
| E46_2 | supporting | Table 4, panel A. Training-based rubric, col Measure 1 (2), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 3.155 |  |  |  |  | 562 | 0.248*** | 0.248 | regression_coefficient | points | 0.073 |  |  | <0.01 |  | school | p. 20 ✓ “Treatment 0.293*** 0.248*** 0.253*** 0.358*** 0.314***” |  |
| E46_3 | supporting | Table 4, panel A. Training-based rubric, col Measure 2 (3), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 3.596 |  |  |  |  | 562 | 0.253*** | 0.253 | regression_coefficient | points | 0.063 |  |  | <0.01 |  | school | p. 20 ✓ “Treatment 0.293*** 0.248*** 0.253*** 0.358*** 0.314***” |  |
| E46_4 | supporting | Table 4, panel A. Training-based rubric, col Measure 3 (4), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 2.955 |  |  |  |  | 562 | 0.358*** | 0.358 | regression_coefficient | points | 0.078 |  |  | <0.01 |  | school | p. 20 ✓ “Treatment 0.293*** 0.248*** 0.253*** 0.358*** 0.314***” |  |
| E46_5 | supporting | Table 4, panel A. Training-based rubric, col Measure 4 (5), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 3.083 |  |  |  |  | 562 | 0.314*** | 0.314 | regression_coefficient | points | 0.083 |  |  | <0.01 |  | school | p. 20 ✓ “Treatment 0.293*** 0.248*** 0.253*** 0.358*** 0.314***” |  |

*Why E46_1 is the main estimate:* The text highlights the overall index.

### E47 — In T1, T versus C on O11.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_1 | main | Table 4, panel B. General rubric, col Overall (1), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 3.374 |  |  |  |  | 562 | 0.375*** | 0.375 | regression_coefficient | points | 0.086 |  |  | <0.01 |  | school | p. 20 ✓ “Treatment 0.375*** 0.179** 0.331*** 0.502*** 0.486***” | p. 12 ✓ “The aggregate indices in Column 1 show effects of 0.293 points in Panel A and 0.375 points in Panel B, which correspond to increases of 9.2% and 11.1% relative to the control mean, respectively.” |
| E47_2 | supporting | Table 4, panel B. General rubric, col Measure 1 (2), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 3.891 |  |  |  |  | 562 | 0.179** | 0.179 | regression_coefficient | points | 0.077 |  |  | <0.05 |  | school | p. 20 ✓ “Treatment 0.375*** 0.179** 0.331*** 0.502*** 0.486***” |  |
| E47_3 | supporting | Table 4, panel B. General rubric, col Measure 2 (3), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 3.528 |  |  |  |  | 562 | 0.331*** | 0.331 | regression_coefficient | points | 0.082 |  |  | <0.01 |  | school | p. 20 ✓ “Treatment 0.375*** 0.179** 0.331*** 0.502*** 0.486***” |  |
| E47_4 | supporting | Table 4, panel B. General rubric, col Measure 3 (4), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 2.97 |  |  |  |  | 562 | 0.502*** | 0.502 | regression_coefficient | points | 0.102 |  |  | <0.01 |  | school | p. 20 ✓ “Treatment 0.375*** 0.179** 0.331*** 0.502*** 0.486***” |  |
| E47_5 | supporting | Table 4, panel B. General rubric, col Measure 4 (5), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline mode control |  | 3.106 |  |  |  |  | 562 | 0.486*** | 0.486 | regression_coefficient | points | 0.102 |  |  | <0.01 |  | school | p. 20 ✓ “Treatment 0.375*** 0.179** 0.331*** 0.502*** 0.486***” |  |

*Why E47_1 is the main estimate:* The text highlights the overall index.

### E48 — In T1, P versus C on O10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_1 | main | Table A4, panel A. Training-based rubric – Authority cross-randomization, col Overall (1), row Peers effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.197 |  |  |  |  | 562 | 0.338*** | 0.338 | regression_coefficient | points | 0.082 |  |  | *** |  | school level | p. 24 ✓ “Peers effect 0.338*** 0.292*** 0.308*** 0.387*** 0.363*** (0.082) (0.086) (0.074) (0.092) (0.097” |  |
| E48_2 | robustness | Table A4, panel A. Training-based rubric – Authority cross-randomization, col Measure 1 (2), row Peers effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.155 |  |  |  |  | 562 | 0.292*** | 0.292 | regression_coefficient | points | 0.086 |  |  | *** |  | school level | p. 24 ✓ “Peers effect 0.338*** 0.292*** 0.308*** 0.387*** 0.363*** (0.082) (0.086) (0.074) (0.092) (0.097” |  |
| E48_3 | robustness | Table A4, panel A. Training-based rubric – Authority cross-randomization, col Measure 2 (3), row Peers effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.596 |  |  |  |  | 562 | 0.308*** | 0.308 | regression_coefficient | points | 0.074 |  |  | *** |  | school level | p. 24 ✓ “Peers effect 0.338*** 0.292*** 0.308*** 0.387*** 0.363*** (0.082) (0.086) (0.074) (0.092) (0.097” |  |
| E48_4 | robustness | Table A4, panel A. Training-based rubric – Authority cross-randomization, col Measure 3 (4), row Peers effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 2.955 |  |  |  |  | 562 | 0.387*** | 0.387 | regression_coefficient | points | 0.092 |  |  | *** |  | school level | p. 24 ✓ “Peers effect 0.338*** 0.292*** 0.308*** 0.387*** 0.363*** (0.082) (0.086) (0.074) (0.092) (0.097” |  |
| E48_5 | robustness | Table A4, panel A. Training-based rubric – Authority cross-randomization, col Measure 4 (5), row Peers effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.083 |  |  |  |  | 562 | 0.363*** | 0.363 | regression_coefficient | points | 0.097 |  |  | *** |  | school level | p. 24 ✓ “Peers effect 0.338*** 0.292*** 0.308*** 0.387*** 0.363*** (0.082) (0.086) (0.074) (0.092) (0.097” |  |

*Why E48_1 is the main estimate:* First column reporting the overall index is the main estimate for this outcome.

### E49 — In T1, A versus C on O10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_1 | main | Table A4, panel A. Training-based rubric – Authority cross-randomization, col Overall (1), row Authority effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.197 |  |  |  |  | 562 | 0.313*** | 0.313 | regression_coefficient | points | 0.084 |  |  | *** |  | school level | p. 24 ✓ “Authority effect 0.313*** 0.291*** 0.222*** 0.392*** 0.349*** (0.084) (0.086) (0.072) (0.095) (0.104” |  |
| E49_2 | robustness | Table A4, panel A. Training-based rubric – Authority cross-randomization, col Measure 1 (2), row Authority effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.155 |  |  |  |  | 562 | 0.291*** | 0.291 | regression_coefficient | points | 0.086 |  |  | *** |  | school level | p. 24 ✓ “Authority effect 0.313*** 0.291*** 0.222*** 0.392*** 0.349*** (0.084) (0.086) (0.072) (0.095) (0.104” |  |
| E49_3 | robustness | Table A4, panel A. Training-based rubric – Authority cross-randomization, col Measure 2 (3), row Authority effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.596 |  |  |  |  | 562 | 0.222*** | 0.222 | regression_coefficient | points | 0.072 |  |  | *** |  | school level | p. 24 ✓ “Authority effect 0.313*** 0.291*** 0.222*** 0.392*** 0.349*** (0.084) (0.086) (0.072) (0.095) (0.104” |  |
| E49_4 | robustness | Table A4, panel A. Training-based rubric – Authority cross-randomization, col Measure 3 (4), row Authority effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 2.955 |  |  |  |  | 562 | 0.392*** | 0.392 | regression_coefficient | points | 0.095 |  |  | *** |  | school level | p. 24 ✓ “Authority effect 0.313*** 0.291*** 0.222*** 0.392*** 0.349*** (0.084) (0.086) (0.072) (0.095) (0.104” |  |
| E49_5 | robustness | Table A4, panel A. Training-based rubric – Authority cross-randomization, col Measure 4 (5), row Authority effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.083 |  |  |  |  | 562 | 0.349*** | 0.349 | regression_coefficient | points | 0.104 |  |  | *** |  | school level | p. 24 ✓ “Authority effect 0.313*** 0.291*** 0.222*** 0.392*** 0.349*** (0.084) (0.086) (0.072) (0.095) (0.104” |  |

*Why E49_1 is the main estimate:* First column reporting the overall index is the main estimate for this outcome.

### E50 — In T1, N versus C on O10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_1 | main | Table A4, panel A. Training-based rubric – TaRL cross-randomization, col Overall (1), row No-TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.197 |  |  |  |  | 562 | 0.363*** | 0.363 | regression_coefficient | points | 0.087 |  |  | *** |  | school level | p. 24 ✓ “No-TaRL effect 0.363*** 0.313*** 0.296*** 0.452*** 0.392*** (0.087) (0.090) (0.072) (0.098) (0.107” |  |
| E50_2 | robustness | Table A4, panel A. Training-based rubric – TaRL cross-randomization, col Measure 1 (2), row No-TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.155 |  |  |  |  | 562 | 0.313*** | 0.313 | regression_coefficient | points | 0.09 |  |  | *** |  | school level | p. 24 ✓ “No-TaRL effect 0.363*** 0.313*** 0.296*** 0.452*** 0.392*** (0.087) (0.090) (0.072) (0.098) (0.107” |  |
| E50_3 | robustness | Table A4, panel A. Training-based rubric – TaRL cross-randomization, col Measure 2 (3), row No-TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.596 |  |  |  |  | 562 | 0.296*** | 0.296 | regression_coefficient | points | 0.072 |  |  | *** |  | school level | p. 24 ✓ “No-TaRL effect 0.363*** 0.313*** 0.296*** 0.452*** 0.392*** (0.087) (0.090) (0.072) (0.098) (0.107” |  |
| E50_4 | robustness | Table A4, panel A. Training-based rubric – TaRL cross-randomization, col Measure 3 (4), row No-TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 2.955 |  |  |  |  | 562 | 0.452*** | 0.452 | regression_coefficient | points | 0.098 |  |  | *** |  | school level | p. 24 ✓ “No-TaRL effect 0.363*** 0.313*** 0.296*** 0.452*** 0.392*** (0.087) (0.090) (0.072) (0.098) (0.107” |  |
| E50_5 | robustness | Table A4, panel A. Training-based rubric – TaRL cross-randomization, col Measure 4 (5), row No-TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.083 |  |  |  |  | 562 | 0.392*** | 0.392 | regression_coefficient | points | 0.107 |  |  | *** |  | school level | p. 24 ✓ “No-TaRL effect 0.363*** 0.313*** 0.296*** 0.452*** 0.392*** (0.087) (0.090) (0.072) (0.098) (0.107” |  |

*Why E50_1 is the main estimate:* First column reporting the overall index is the main estimate for this outcome.

### E51 — In T1, R versus C on O10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_1 | main | Table A4, panel A. Training-based rubric – TaRL cross-randomization, col Overall (1), row TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.197 |  |  |  |  | 562 | 0.292*** | 0.292 | regression_coefficient | points | 0.081 |  |  | *** |  | school level | p. 24 ✓ “TaRL effect \| 0.292*** \| 0.273*** \| 0.236*** \| 0.336*** \| 0.324*** TaRL effect (SE) \| (0.081) \| (0.082) \| (0.074) \| (0.090) \| (0.096)” |  |
| E51_2 | robustness | Table A4, panel A. Training-based rubric – TaRL cross-randomization, col Measure 1 (2), row TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.155 |  |  |  |  | 562 | 0.273*** | 0.273 | regression_coefficient | points | 0.082 |  |  | *** |  | school level | p. 24 ✓ “TaRL effect \| 0.292*** \| 0.273*** \| 0.236*** \| 0.336*** \| 0.324*** TaRL effect (SE) \| (0.081) \| (0.082) \| (0.074) \| (0.090) \| (0.096)” |  |
| E51_3 | robustness | Table A4, panel A. Training-based rubric – TaRL cross-randomization, col Measure 2 (3), row TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.596 |  |  |  |  | 562 | 0.236*** | 0.236 | regression_coefficient | points | 0.074 |  |  | *** |  | school level | p. 24 ✓ “TaRL effect \| 0.292*** \| 0.273*** \| 0.236*** \| 0.336*** \| 0.324*** TaRL effect (SE) \| (0.081) \| (0.082) \| (0.074) \| (0.090) \| (0.096)” |  |
| E51_4 | robustness | Table A4, panel A. Training-based rubric – TaRL cross-randomization, col Measure 3 (4), row TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 2.955 |  |  |  |  | 562 | 0.336*** | 0.336 | regression_coefficient | points | 0.09 |  |  | *** |  | school level | p. 24 ✓ “TaRL effect \| 0.292*** \| 0.273*** \| 0.236*** \| 0.336*** \| 0.324*** TaRL effect (SE) \| (0.081) \| (0.082) \| (0.074) \| (0.090) \| (0.096)” |  |
| E51_5 | robustness | Table A4, panel A. Training-based rubric – TaRL cross-randomization, col Measure 4 (5), row TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.083 |  |  |  |  | 562 | 0.324*** | 0.324 | regression_coefficient | points | 0.096 |  |  | *** |  | school level | p. 24 ✓ “TaRL effect \| 0.292*** \| 0.273*** \| 0.236*** \| 0.336*** \| 0.324*** TaRL effect (SE) \| (0.081) \| (0.082) \| (0.074) \| (0.090) \| (0.096)” |  |

*Why E51_1 is the main estimate:* First column reporting the overall index is the main estimate for this outcome.

### E52 — In T1, P versus C on O11.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_1 | main | Table A4, panel B. General rubric – Authority cross-randomization, col Overall (1), row Peers effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.374 |  |  |  |  | 562 | 0.463*** | 0.463 | regression_coefficient | points | 0.101 |  |  | *** |  | school level | p. 24 ✓ “Peers effect 0.463*** 0.234** 0.418*** 0.578*** 0.624*** (0.101) (0.093) (0.097) (0.122) (0.122” |  |
| E52_2 | robustness | Table A4, panel B. General rubric – Authority cross-randomization, col Measure 1 (2), row Peers effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.891 |  |  |  |  | 562 | 0.234** | 0.234 | regression_coefficient | points | 0.093 |  |  | ** |  | school level | p. 24 ✓ “Peers effect 0.463*** 0.234** 0.418*** 0.578*** 0.624*** (0.101) (0.093) (0.097) (0.122) (0.122” |  |
| E52_3 | robustness | Table A4, panel B. General rubric – Authority cross-randomization, col Measure 2 (3), row Peers effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.528 |  |  |  |  | 562 | 0.418*** | 0.418 | regression_coefficient | points | 0.097 |  |  | *** |  | school level | p. 24 ✓ “Peers effect 0.463*** 0.234** 0.418*** 0.578*** 0.624*** (0.101) (0.093) (0.097) (0.122) (0.122” |  |
| E52_4 | robustness | Table A4, panel B. General rubric – Authority cross-randomization, col Measure 3 (4), row Peers effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 2.97 |  |  |  |  | 562 | 0.578*** | 0.578 | regression_coefficient | points | 0.122 |  |  | *** |  | school level | p. 24 ✓ “Peers effect 0.463*** 0.234** 0.418*** 0.578*** 0.624*** (0.101) (0.093) (0.097) (0.122) (0.122” |  |
| E52_5 | robustness | Table A4, panel B. General rubric – Authority cross-randomization, col Measure 4 (5), row Peers effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.106 |  |  |  |  | 562 | 0.624*** | 0.624 | regression_coefficient | points | 0.122 |  |  | *** |  | school level | p. 24 ✓ “Peers effect 0.463*** 0.234** 0.418*** 0.578*** 0.624*** (0.101) (0.093) (0.097) (0.122) (0.122” |  |

*Why E52_1 is the main estimate:* First column reporting the overall index is the main estimate for this outcome.

### E53 — In T1, A versus C on O11.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_1 | main | Table A4, panel B. General rubric – Authority cross-randomization, col Overall (1), row Authority effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.374 |  |  |  |  | 562 | 0.436*** | 0.436 | regression_coefficient | points | 0.106 |  |  | *** |  | school level | p. 24 ✓ “Authority effect 0.436*** 0.197** 0.374*** 0.605*** 0.569*** (0.106) (0.087) (0.102) (0.124) (0.129” |  |
| E53_2 | robustness | Table A4, panel B. General rubric – Authority cross-randomization, col Measure 1 (2), row Authority effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.891 |  |  |  |  | 562 | 0.197** | 0.197 | regression_coefficient | points | 0.087 |  |  | ** |  | school level | p. 24 ✓ “Authority effect 0.436*** 0.197** 0.374*** 0.605*** 0.569*** (0.106) (0.087) (0.102) (0.124) (0.129” |  |
| E53_3 | robustness | Table A4, panel B. General rubric – Authority cross-randomization, col Measure 2 (3), row Authority effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.528 |  |  |  |  | 562 | 0.374*** | 0.374 | regression_coefficient | points | 0.102 |  |  | *** |  | school level | p. 24 ✓ “Authority effect 0.436*** 0.197** 0.374*** 0.605*** 0.569*** (0.106) (0.087) (0.102) (0.124) (0.129” |  |
| E53_4 | robustness | Table A4, panel B. General rubric – Authority cross-randomization, col Measure 3 (4), row Authority effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 2.97 |  |  |  |  | 562 | 0.605*** | 0.605 | regression_coefficient | points | 0.124 |  |  | *** |  | school level | p. 24 ✓ “Authority effect 0.436*** 0.197** 0.374*** 0.605*** 0.569*** (0.106) (0.087) (0.102) (0.124) (0.129” |  |
| E53_5 | robustness | Table A4, panel B. General rubric – Authority cross-randomization, col Measure 4 (5), row Authority effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.106 |  |  |  |  | 562 | 0.569*** | 0.569 | regression_coefficient | points | 0.129 |  |  | *** |  | school level | p. 24 ✓ “Authority effect 0.436*** 0.197** 0.374*** 0.605*** 0.569*** (0.106) (0.087) (0.102) (0.124) (0.129” |  |

*Why E53_1 is the main estimate:* First column reporting the overall index is the main estimate for this outcome.

### E54 — In T1, N versus C on O11.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_1 | main | Table A4, panel B. General rubric – TaRL cross-randomization, col Overall (1), row Non-TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.374 |  |  |  |  | 562 | 0.487*** | 0.487 | regression_coefficient | points | 0.111 |  |  | *** |  | school level | p. 24 ✓ “Non-TaRL effect 0.487*** 0.250*** 0.434*** 0.597*** 0.669*** (0.111) (0.096) (0.105) (0.130) (0.136” |  |
| E54_2 | robustness | Table A4, panel B. General rubric – TaRL cross-randomization, col Measure 1 (2), row Non-TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.891 |  |  |  |  | 562 | 0.250*** | 0.25 | regression_coefficient | points | 0.096 |  |  | *** |  | school level | p. 24 ✓ “Non-TaRL effect 0.487*** 0.250*** 0.434*** 0.597*** 0.669*** (0.111) (0.096) (0.105) (0.130) (0.136” |  |
| E54_3 | robustness | Table A4, panel B. General rubric – TaRL cross-randomization, col Measure 2 (3), row Non-TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.528 |  |  |  |  | 562 | 0.434*** | 0.434 | regression_coefficient | points | 0.105 |  |  | *** |  | school level | p. 24 ✓ “Non-TaRL effect 0.487*** 0.250*** 0.434*** 0.597*** 0.669*** (0.111) (0.096) (0.105) (0.130) (0.136” |  |
| E54_4 | robustness | Table A4, panel B. General rubric – TaRL cross-randomization, col Measure 3 (4), row Non-TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 2.97 |  |  |  |  | 562 | 0.597*** | 0.597 | regression_coefficient | points | 0.13 |  |  | *** |  | school level | p. 24 ✓ “Non-TaRL effect 0.487*** 0.250*** 0.434*** 0.597*** 0.669*** (0.111) (0.096) (0.105) (0.130) (0.136” |  |
| E54_5 | robustness | Table A4, panel B. General rubric – TaRL cross-randomization, col Measure 4 (5), row Non-TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.106 |  |  |  |  | 562 | 0.669*** | 0.669 | regression_coefficient | points | 0.136 |  |  | *** |  | school level | p. 24 ✓ “Non-TaRL effect 0.487*** 0.250*** 0.434*** 0.597*** 0.669*** (0.111) (0.096) (0.105) (0.130) (0.136” |  |

*Why E54_1 is the main estimate:* First column reporting the overall index is the main estimate for this outcome.

### E55 — In T1, R versus C on O11.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_1 | main | Table A4, panel B. General rubric – TaRL cross-randomization, col Overall (1), row TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.374 |  |  |  |  | 562 | 0.416*** | 0.416 | regression_coefficient | points | 0.098 |  |  | *** |  | school level | p. 24 ✓ “TaRL effect \| 0.416*** \| 0.184** \| 0.362*** \| 0.587*** \| 0.532*** TaRL effect (SE) \| (0.098) \| (0.085) \| (0.095) \| (0.119) \| (0.119)” |  |
| E55_2 | robustness | Table A4, panel B. General rubric – TaRL cross-randomization, col Measure 1 (2), row TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.891 |  |  |  |  | 562 | 0.184** | 0.184 | regression_coefficient | points | 0.085 |  |  | ** |  | school level | p. 24 ✓ “TaRL effect \| 0.416*** \| 0.184** \| 0.362*** \| 0.587*** \| 0.532*** TaRL effect (SE) \| (0.098) \| (0.085) \| (0.095) \| (0.119) \| (0.119)” |  |
| E55_3 | robustness | Table A4, panel B. General rubric – TaRL cross-randomization, col Measure 2 (3), row TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.528 |  |  |  |  | 562 | 0.362*** | 0.362 | regression_coefficient | points | 0.095 |  |  | *** |  | school level | p. 24 ✓ “TaRL effect \| 0.416*** \| 0.184** \| 0.362*** \| 0.587*** \| 0.532*** TaRL effect (SE) \| (0.098) \| (0.085) \| (0.095) \| (0.119) \| (0.119)” |  |
| E55_4 | robustness | Table A4, panel B. General rubric – TaRL cross-randomization, col Measure 3 (4), row TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 2.97 |  |  |  |  | 562 | 0.587*** | 0.587 | regression_coefficient | points | 0.119 |  |  | *** |  | school level | p. 24 ✓ “TaRL effect \| 0.416*** \| 0.184** \| 0.362*** \| 0.587*** \| 0.532*** TaRL effect (SE) \| (0.098) \| (0.085) \| (0.095) \| (0.119) \| (0.119)” |  |
| E55_5 | robustness | Table A4, panel B. General rubric – TaRL cross-randomization, col Measure 4 (5), row TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 3.106 |  |  |  |  | 562 | 0.532*** | 0.532 | regression_coefficient | points | 0.119 |  |  | *** |  | school level | p. 24 ✓ “TaRL effect \| 0.416*** \| 0.184** \| 0.362*** \| 0.587*** \| 0.532*** TaRL effect (SE) \| (0.098) \| (0.085) \| (0.095) \| (0.119) \| (0.119)” |  |

*Why E55_1 is the main estimate:* First column reporting the overall index is the main estimate for this outcome.

### E56 — In T1, T versus C on O12.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56_1 | main | Table 5, col Uses AI for Lesson Plan (1), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.687 |  |  |  |  | 562 | 0.094** | 0.094 | regression_coefficient | percentage points | 0.039 |  |  |  |  | school level | p. 20 ✓ “Treatment \| 0.094** \| -0.099** \| -0.067*** \| 0.059 \| 0.007 \|” | p. 12 ✓ “Column 1 shows an increase of 9.4 p.p. (s.e. 3.9 p.p.) in the likelihood that teachers would use AI to improve the response, relative to a baseline of 68.7% in control schools.” |
| E56_2 | supporting | Table 5, col Incorrect Prompt Assessment (2), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.674 |  |  |  |  | 560 | -0.099** | -0.099 | regression_coefficient | percentage points | 0.047 |  |  |  |  | school level | p. 20 ✓ “Treatment \| 0.094** \| -0.099** \| -0.067*** \| 0.059 \| 0.007 \|” | p. 12 ✓ “Moreover, teachers in treated schools are 9.9 p.p. less likely (s.e. 4.7 p.p.) to incorrectly assess the quality of the prompt...” |
| E56_3 | supporting | Table 5, col Considers Good AI Response (3), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.136 |  |  |  |  | 560 | -0.067*** | -0.067 | regression_coefficient | percentage points | 0.025 |  |  |  |  | school level | p. 20 ✓ “Treatment \| 0.094** \| -0.099** \| -0.067*** \| 0.059 \| 0.007 \|” | p. 12 ✓ “...and 6.7 p.p. less likely (s.e. 2.5 p.p.) to consider the AI response to be good, as shown in Columns 2 and 3, respectively.” |
| E56_4 | supporting | Table 5, col Considers Bad AI Response Content (4), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.436 |  |  |  |  | 560 | 0.059 | 0.059 | regression_coefficient | percentage points | 0.044 |  |  |  |  | school level | p. 20 ✓ “Treatment \| 0.094** \| -0.099** \| -0.067*** \| 0.059 \| 0.007 \|” |  |
| E56_5 | supporting | Table 5, col Considers Bad AI Response Format (5), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.428 |  |  |  |  | 560 | 0.007 | 0.007 | regression_coefficient | percentage points | 0.046 |  |  |  |  | school level | p. 20 ✓ “Treatment \| 0.094** \| -0.099** \| -0.067*** \| 0.059 \| 0.007 \|” |  |

*Why E56_1 is the main estimate:* First column in the main-text table for this estimand, referenced directly in the text.

### E57 — In T1, P versus C on O12.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57_1 | main | Table A5, panel A. Authority cross-randomization, col Uses AI for Lesson Plan (1), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.687 |  |  |  |  | 562 | 0.111** | 0.111 | regression_coefficient | percentage points | 0.052 |  |  |  |  | school level | p. 25 ✓ “Peers effect \| 0.111** \| -0.145** \| -0.069** \| 0.105* \| -0.036 \|” |  |
| E57_2 | supporting | Table A5, panel A. Authority cross-randomization, col Incorrect Prompt Assessment (2), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.674 |  |  |  |  | 560 | -0.145** | -0.145 | regression_coefficient | percentage points | 0.059 |  |  |  |  | school level | p. 25 ✓ “Peers effect \| 0.111** \| -0.145** \| -0.069** \| 0.105* \| -0.036 \|” |  |
| E57_3 | supporting | Table A5, panel A. Authority cross-randomization, col Considers Good AI Response (3), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.136 |  |  |  |  | 560 | -0.069** | -0.069 | regression_coefficient | percentage points | 0.032 |  |  |  |  | school level | p. 25 ✓ “Peers effect \| 0.111** \| -0.145** \| -0.069** \| 0.105* \| -0.036 \|” |  |
| E57_4 | supporting | Table A5, panel A. Authority cross-randomization, col Considers Bad AI Response Content (4), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.436 |  |  |  |  | 560 | 0.105* | 0.105 | regression_coefficient | percentage points | 0.06 |  |  |  |  | school level | p. 25 ✓ “Peers effect \| 0.111** \| -0.145** \| -0.069** \| 0.105* \| -0.036 \|” |  |
| E57_5 | supporting | Table A5, panel A. Authority cross-randomization, col Considers Bad AI Response Format (5), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.428 |  |  |  |  | 560 | -0.036 | -0.036 | regression_coefficient | percentage points | 0.056 |  |  |  |  | school level | p. 25 ✓ “Peers effect \| 0.111** \| -0.145** \| -0.069** \| 0.105* \| -0.036 \|” |  |

*Why E57_1 is the main estimate:* First column of the primary table for this estimand.

### E58 — In T1, A versus C on O12.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E58_1 | main | Table A5, panel A. Authority cross-randomization, col Uses AI for Lesson Plan (1), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.687 |  |  |  |  | 562 | 0.100** | 0.1 | regression_coefficient | percentage points | 0.049 |  |  |  |  | school level | p. 25 ✓ “Authority effect \| 0.100** \| -0.063 \| -0.115*** \| 0.044 \| 0.071 \|” |  |
| E58_2 | supporting | Table A5, panel A. Authority cross-randomization, col Incorrect Prompt Assessment (2), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.674 |  |  |  |  | 560 | -0.063 | -0.063 | regression_coefficient | percentage points | 0.057 |  |  |  |  | school level | p. 25 ✓ “Authority effect \| 0.100** \| -0.063 \| -0.115*** \| 0.044 \| 0.071 \|” |  |
| E58_3 | supporting | Table A5, panel A. Authority cross-randomization, col Considers Good AI Response (3), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.136 |  |  |  |  | 560 | -0.115*** | -0.115 | regression_coefficient | percentage points | 0.028 |  |  |  |  | school level | p. 25 ✓ “Authority effect \| 0.100** \| -0.063 \| -0.115*** \| 0.044 \| 0.071 \|” |  |
| E58_4 | supporting | Table A5, panel A. Authority cross-randomization, col Considers Bad AI Response Content (4), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.436 |  |  |  |  | 560 | 0.044 | 0.044 | regression_coefficient | percentage points | 0.053 |  |  |  |  | school level | p. 25 ✓ “Authority effect \| 0.100** \| -0.063 \| -0.115*** \| 0.044 \| 0.071 \|” |  |
| E58_5 | supporting | Table A5, panel A. Authority cross-randomization, col Considers Bad AI Response Format (5), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.428 |  |  |  |  | 560 | 0.071 | 0.071 | regression_coefficient | percentage points | 0.056 |  |  |  |  | school level | p. 25 ✓ “Authority effect \| 0.100** \| -0.063 \| -0.115*** \| 0.044 \| 0.071 \|” |  |

*Why E58_1 is the main estimate:* First column of the primary table for this estimand.

### E59 — In T1, N versus C on O12.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E59_1 | main | Table A5, panel B. TaRL cross-randomization, col Uses AI for Lesson Plan (1), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.687 |  |  |  |  | 562 | 0.059 | 0.059 | regression_coefficient | percentage points | 0.055 |  |  |  |  | school level | p. 25 ✓ “Non-TaRL effect \| 0.059 \| -0.137** \| -0.095*** \| 0.120** \| -0.025 \|” |  |
| E59_2 | supporting | Table A5, panel B. TaRL cross-randomization, col Incorrect Prompt Assessment (2), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.674 |  |  |  |  | 560 | -0.137** | -0.137 | regression_coefficient | percentage points | 0.058 |  |  |  |  | school level | p. 25 ✓ “Non-TaRL effect \| 0.059 \| -0.137** \| -0.095*** \| 0.120** \| -0.025 \|” |  |
| E59_3 | supporting | Table A5, panel B. TaRL cross-randomization, col Considers Good AI Response (3), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.136 |  |  |  |  | 560 | -0.095*** | -0.095 | regression_coefficient | percentage points | 0.032 |  |  |  |  | school level | p. 25 ✓ “Non-TaRL effect \| 0.059 \| -0.137** \| -0.095*** \| 0.120** \| -0.025 \|” |  |
| E59_4 | supporting | Table A5, panel B. TaRL cross-randomization, col Considers Bad AI Response Content (4), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.436 |  |  |  |  | 560 | 0.120** | 0.12 | regression_coefficient | percentage points | 0.056 |  |  |  |  | school level | p. 25 ✓ “Non-TaRL effect \| 0.059 \| -0.137** \| -0.095*** \| 0.120** \| -0.025 \|” |  |
| E59_5 | supporting | Table A5, panel B. TaRL cross-randomization, col Considers Bad AI Response Format (5), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.428 |  |  |  |  | 560 | -0.025 | -0.025 | regression_coefficient | percentage points | 0.057 |  |  |  |  | school level | p. 25 ✓ “Non-TaRL effect \| 0.059 \| -0.137** \| -0.095*** \| 0.120** \| -0.025 \|” |  |

*Why E59_1 is the main estimate:* First column of the primary table for this estimand.

### E60 — In T1, R versus C on O12.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E60_1 | main | Table A5, panel B. TaRL cross-randomization, col Uses AI for Lesson Plan (1), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.687 |  |  |  |  | 562 | 0.145*** | 0.145 | regression_coefficient | percentage points | 0.045 |  |  |  |  | school level | p. 25 ✓ “TaRL effect \| 0.145*** \| -0.073 \| -0.091*** \| 0.033 \| 0.058 \|” |  |
| E60_2 | supporting | Table A5, panel B. TaRL cross-randomization, col Incorrect Prompt Assessment (2), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.674 |  |  |  |  | 560 | -0.073 | -0.073 | regression_coefficient | percentage points | 0.058 |  |  |  |  | school level | p. 25 ✓ “TaRL effect \| 0.145*** \| -0.073 \| -0.091*** \| 0.033 \| 0.058 \|” |  |
| E60_3 | supporting | Table A5, panel B. TaRL cross-randomization, col Considers Good AI Response (3), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.136 |  |  |  |  | 560 | -0.091*** | -0.091 | regression_coefficient | percentage points | 0.029 |  |  |  |  | school level | p. 25 ✓ “TaRL effect \| 0.145*** \| -0.073 \| -0.091*** \| 0.033 \| 0.058 \|” |  |
| E60_4 | supporting | Table A5, panel B. TaRL cross-randomization, col Considers Bad AI Response Content (4), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.436 |  |  |  |  | 560 | 0.033 | 0.033 | regression_coefficient | percentage points | 0.056 |  |  |  |  | school level | p. 25 ✓ “TaRL effect \| 0.145*** \| -0.073 \| -0.091*** \| 0.033 \| 0.058 \|” |  |
| E60_5 | supporting | Table A5, panel B. TaRL cross-randomization, col Considers Bad AI Response Format (5), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.428 |  |  |  |  | 560 | 0.058 | 0.058 | regression_coefficient | percentage points | 0.056 |  |  |  |  | school level | p. 25 ✓ “TaRL effect \| 0.145*** \| -0.073 \| -0.091*** \| 0.033 \| 0.058 \|” |  |

*Why E60_1 is the main estimate:* First column of the primary table for this estimand.

### E61 — In T1, T versus C on O13.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E61_1 | main | Table A6, panel A. Main treatment effect, col Benefits Particular Group (1), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.654 |  |  |  |  | 607 | 0.074* | 0.074 | regression_coefficient | percentage points | 0.039 |  |  |  |  | school level | p. 26 ✓ “Treatment \| 0.074* \| -0.084* \| 0.050 \| -0.036 \| -0.078*** \| -5.558*** \|” | p. 13 ✓ “Teachers in treated schools are 7.4 p.p. more likely (s.e. 3.9 p.p.) to report that AI benefits a particular group (Column 1)...” |
| E61_2 | supporting | Table A6, panel A. Main treatment effect, col Benefits Everyone (2), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.535 |  |  |  |  | 554 | -0.084* | -0.084 | regression_coefficient | percentage points | 0.046 |  |  |  |  | school level | p. 26 ✓ “Treatment \| 0.074* \| -0.084* \| 0.050 \| -0.036 \| -0.078*** \| -5.558*** \|” | p. 13 ✓ “...and 8.4 p.p. less likely (s.e. 4.6 p.p.) to report that it benefits everyone (Column 2).” |
| E61_3 | supporting | Table A6, panel A. Main treatment effect, col Reduce Disparities (3), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.685 |  |  |  |  | 554 | 0.050 | 0.05 | regression_coefficient | percentage points | 0.04 |  |  |  |  | school level | p. 26 ✓ “Treatment \| 0.074* \| -0.084* \| 0.050 \| -0.036 \| -0.078*** \| -5.558*** \|” |  |
| E61_4 | supporting | Table A6, panel A. Main treatment effect, col Would not Pay (4), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.346 |  |  |  |  | 554 | -0.036 | -0.036 | regression_coefficient | percentage points | 0.045 |  |  |  |  | school level | p. 26 ✓ “Treatment \| 0.074* \| -0.084* \| 0.050 \| -0.036 \| -0.078*** \| -5.558*** \|” |  |
| E61_5 | supporting | Table A6, panel A. Main treatment effect, col Would Pay Market Price Or More (5), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.112 |  |  |  |  | 554 | -0.078*** | -0.078 | regression_coefficient | percentage points | 0.022 |  |  |  |  | school level | p. 26 ✓ “Treatment \| 0.074* \| -0.084* \| 0.050 \| -0.036 \| -0.078*** \| -5.558*** \|” |  |
| E61_6 | supporting | Table A6, panel A. Main treatment effect, col Price Bracket (6), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 18.788 |  |  |  |  | 554 | -5.558*** | -5.558 | regression_coefficient | currency | 1.862 |  |  |  |  | school level | p. 26 ✓ “Treatment \| 0.074* \| -0.084* \| 0.050 \| -0.036 \| -0.078*** \| -5.558*** \|” |  |

*Why E61_1 is the main estimate:* First column of the primary table for this estimand, referenced in text.

### E62 — In T1, P versus C on O13.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E62_1 | main | Table A6, panel B. Authority cross-randomization, col Benefits Particular Group (1), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.654 |  |  |  |  | 607 | 0.106** | 0.106 | regression_coefficient | percentage points | 0.046 |  |  |  |  | school level | p. 26 ✓ “Peers effect \| 0.106** \| -0.138** \| 0.041 \| -0.047 \| -0.085*** \| -7.082*** \|” |  |
| E62_2 | supporting | Table A6, panel B. Authority cross-randomization, col Benefits Everyone (2), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.535 |  |  |  |  | 554 | -0.138** | -0.138 | regression_coefficient | percentage points | 0.056 |  |  |  |  | school level | p. 26 ✓ “Peers effect \| 0.106** \| -0.138** \| 0.041 \| -0.047 \| -0.085*** \| -7.082*** \|” |  |
| E62_3 | supporting | Table A6, panel B. Authority cross-randomization, col Reduce Disparities (3), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.685 |  |  |  |  | 554 | 0.041 | 0.041 | regression_coefficient | percentage points | 0.053 |  |  |  |  | school level | p. 26 ✓ “Peers effect \| 0.106** \| -0.138** \| 0.041 \| -0.047 \| -0.085*** \| -7.082*** \|” |  |
| E62_4 | supporting | Table A6, panel B. Authority cross-randomization, col Would not Pay (4), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.346 |  |  |  |  | 554 | -0.047 | -0.047 | regression_coefficient | percentage points | 0.056 |  |  |  |  | school level | p. 26 ✓ “Peers effect \| 0.106** \| -0.138** \| 0.041 \| -0.047 \| -0.085*** \| -7.082*** \|” |  |
| E62_5 | supporting | Table A6, panel B. Authority cross-randomization, col Would Pay Market Price Or More (5), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.112 |  |  |  |  | 554 | -0.085*** | -0.085 | regression_coefficient | percentage points | 0.023 |  |  |  |  | school level | p. 26 ✓ “Peers effect \| 0.106** \| -0.138** \| 0.041 \| -0.047 \| -0.085*** \| -7.082*** \|” |  |
| E62_6 | supporting | Table A6, panel B. Authority cross-randomization, col Price Bracket (6), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 18.788 |  |  |  |  | 554 | -7.082*** | -7.082 | regression_coefficient | currency | 2.1 |  |  |  |  | school level | p. 26 ✓ “Peers effect \| 0.106** \| -0.138** \| 0.041 \| -0.047 \| -0.085*** \| -7.082*** \|” |  |

*Why E62_1 is the main estimate:* First column of the primary table for this estimand.

### E63 — In T1, A versus C on O13.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E63_1 | main | Table A6, panel B. Authority cross-randomization, col Benefits Particular Group (1), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.654 |  |  |  |  | 607 | 0.054 | 0.054 | regression_coefficient | percentage points | 0.048 |  |  |  |  | school level | p. 26 ✓ “Authority effect \| 0.054 \| -0.046 \| 0.082* \| -0.062 \| -0.033 \| -2.569 \|” |  |
| E63_2 | supporting | Table A6, panel B. Authority cross-randomization, col Benefits Everyone (2), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.535 |  |  |  |  | 554 | -0.046 | -0.046 | regression_coefficient | percentage points | 0.055 |  |  |  |  | school level | p. 26 ✓ “Authority effect \| 0.054 \| -0.046 \| 0.082* \| -0.062 \| -0.033 \| -2.569 \|” |  |
| E63_3 | supporting | Table A6, panel B. Authority cross-randomization, col Reduce Disparities (3), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.685 |  |  |  |  | 554 | 0.082* | 0.082 | regression_coefficient | percentage points | 0.049 |  |  |  |  | school level | p. 26 ✓ “Authority effect \| 0.054 \| -0.046 \| 0.082* \| -0.062 \| -0.033 \| -2.569 \|” |  |
| E63_4 | supporting | Table A6, panel B. Authority cross-randomization, col Would not Pay (4), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.346 |  |  |  |  | 554 | -0.062 | -0.062 | regression_coefficient | percentage points | 0.052 |  |  |  |  | school level | p. 26 ✓ “Authority effect \| 0.054 \| -0.046 \| 0.082* \| -0.062 \| -0.033 \| -2.569 \|” |  |
| E63_5 | supporting | Table A6, panel B. Authority cross-randomization, col Would Pay Market Price Or More (5), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.112 |  |  |  |  | 554 | -0.033 | -0.033 | regression_coefficient | percentage points | 0.028 |  |  |  |  | school level | p. 26 ✓ “Authority effect \| 0.054 \| -0.046 \| 0.082* \| -0.062 \| -0.033 \| -2.569 \|” |  |
| E63_6 | supporting | Table A6, panel B. Authority cross-randomization, col Price Bracket (6), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 18.788 |  |  |  |  | 554 | -2.569 | -2.569 | regression_coefficient | currency | 2.262 |  |  |  |  | school level | p. 26 ✓ “Authority effect \| 0.054 \| -0.046 \| 0.082* \| -0.062 \| -0.033 \| -2.569 \|” |  |

*Why E63_1 is the main estimate:* First column of the primary table for this estimand.

### E64 — In T1, N versus C on O13.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E64_1 | main | Table A6, panel C. TaRL cross-randomization, col Benefits Particular Group (1), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.654 |  |  |  |  | 607 | 0.074 | 0.074 | regression_coefficient | percentage points | 0.049 |  |  |  |  | school level | p. 26 ✓ “Non-TaRL effect \| 0.074 \| -0.079 \| 0.115** \| -0.053 \| -0.050* \| -3.836* \|” |  |
| E64_2 | supporting | Table A6, panel C. TaRL cross-randomization, col Benefits Everyone (2), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.535 |  |  |  |  | 554 | -0.079 | -0.079 | regression_coefficient | percentage points | 0.056 |  |  |  |  | school level | p. 26 ✓ “Non-TaRL effect \| 0.074 \| -0.079 \| 0.115** \| -0.053 \| -0.050* \| -3.836* \|” |  |
| E64_3 | supporting | Table A6, panel C. TaRL cross-randomization, col Reduce Disparities (3), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.685 |  |  |  |  | 554 | 0.115** | 0.115 | regression_coefficient | percentage points | 0.051 |  |  |  |  | school level | p. 26 ✓ “Non-TaRL effect \| 0.074 \| -0.079 \| 0.115** \| -0.053 \| -0.050* \| -3.836* \|” |  |
| E64_4 | supporting | Table A6, panel C. TaRL cross-randomization, col Would not Pay (4), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.346 |  |  |  |  | 554 | -0.053 | -0.053 | regression_coefficient | percentage points | 0.056 |  |  |  |  | school level | p. 26 ✓ “Non-TaRL effect \| 0.074 \| -0.079 \| 0.115** \| -0.053 \| -0.050* \| -3.836* \|” |  |
| E64_5 | supporting | Table A6, panel C. TaRL cross-randomization, col Would Pay Market Price Or More (5), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.112 |  |  |  |  | 554 | -0.050* | -0.05 | regression_coefficient | percentage points | 0.028 |  |  |  |  | school level | p. 26 ✓ “Non-TaRL effect \| 0.074 \| -0.079 \| 0.115** \| -0.053 \| -0.050* \| -3.836* \|” |  |
| E64_6 | supporting | Table A6, panel C. TaRL cross-randomization, col Price Bracket (6), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 18.788 |  |  |  |  | 554 | -3.836* | -3.836 | regression_coefficient | currency | 2.324 |  |  |  |  | school level | p. 26 ✓ “Non-TaRL effect \| 0.074 \| -0.079 \| 0.115** \| -0.053 \| -0.050* \| -3.836* \|” |  |

*Why E64_1 is the main estimate:* First column of the primary table for this estimand.

### E65 — In T1, R versus C on O13.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E65_1 | main | Table A6, panel C. TaRL cross-randomization, col Benefits Particular Group (1), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.654 |  |  |  |  | 607 | 0.084* | 0.084 | regression_coefficient | percentage points | 0.046 |  |  |  |  | school level | p. 26 ✓ “TaRL effect \| 0.084* \| -0.100* \| 0.017 \| -0.056 \| -0.064*** \| -5.531*** \|” |  |
| E65_2 | supporting | Table A6, panel C. TaRL cross-randomization, col Benefits Everyone (2), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.535 |  |  |  |  | 554 | -0.100* | -0.1 | regression_coefficient | percentage points | 0.057 |  |  |  |  | school level | p. 26 ✓ “TaRL effect \| 0.084* \| -0.100* \| 0.017 \| -0.056 \| -0.064*** \| -5.531*** \|” |  |
| E65_3 | supporting | Table A6, panel C. TaRL cross-randomization, col Reduce Disparities (3), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.685 |  |  |  |  | 554 | 0.017 | 0.017 | regression_coefficient | percentage points | 0.05 |  |  |  |  | school level | p. 26 ✓ “TaRL effect \| 0.084* \| -0.100* \| 0.017 \| -0.056 \| -0.064*** \| -5.531*** \|” |  |
| E65_4 | supporting | Table A6, panel C. TaRL cross-randomization, col Would not Pay (4), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.346 |  |  |  |  | 554 | -0.056 | -0.056 | regression_coefficient | percentage points | 0.053 |  |  |  |  | school level | p. 26 ✓ “TaRL effect \| 0.084* \| -0.100* \| 0.017 \| -0.056 \| -0.064*** \| -5.531*** \|” |  |
| E65_5 | supporting | Table A6, panel C. TaRL cross-randomization, col Would Pay Market Price Or More (5), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 0.112 |  |  |  |  | 554 | -0.064*** | -0.064 | regression_coefficient | percentage points | 0.025 |  |  |  |  | school level | p. 26 ✓ “TaRL effect \| 0.084* \| -0.100* \| 0.017 \| -0.056 \| -0.064*** \| -5.531*** \|” |  |
| E65_6 | supporting | Table A6, panel C. TaRL cross-randomization, col Price Bracket (6), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 18.788 |  |  |  |  | 554 | -5.531*** | -5.531 | regression_coefficient | currency | 2.129 |  |  |  |  | school level | p. 26 ✓ “TaRL effect \| 0.084* \| -0.100* \| 0.017 \| -0.056 \| -0.064*** \| -5.531*** \|” |  |

*Why E65_1 is the main estimate:* First column of the primary table for this estimand.

### E66 — In T1, T versus C on O10 for age<=median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E66_1 | main | Table A7, panel A. Training-based rubric, col Overall (1), row Treatment (age≤median) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 3.366 |  |  |  |  | 562 | 0.192** | 0.192 | regression_coefficient | points | 0.086 |  |  |  |  | school level | p. 27 ✓ “Treatment (age≤median) \| 0.192** \| 0.138 \| 0.135* \| 0.292*** \| 0.208** \|” |  |
| E66_2 | supporting | Table A7, panel A. Training-based rubric, col Measure 1 (2), row Treatment (age≤median) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 3.321 |  |  |  |  | 562 | 0.138 | 0.138 | regression_coefficient | points | 0.092 |  |  |  |  | school level | p. 27 ✓ “Treatment (age≤median) \| 0.192** \| 0.138 \| 0.135* \| 0.292*** \| 0.208** \|” |  |
| E66_3 | supporting | Table A7, panel A. Training-based rubric, col Measure 2 (3), row Treatment (age≤median) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 3.771 |  |  |  |  | 562 | 0.135* | 0.135 | regression_coefficient | points | 0.074 |  |  |  |  | school level | p. 27 ✓ “Treatment (age≤median) \| 0.192** \| 0.138 \| 0.135* \| 0.292*** \| 0.208** \|” |  |
| E66_4 | supporting | Table A7, panel A. Training-based rubric, col Measure 3 (4), row Treatment (age≤median) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 3.107 |  |  |  |  | 562 | 0.292*** | 0.292 | regression_coefficient | points | 0.098 |  |  |  |  | school level | p. 27 ✓ “Treatment (age≤median) \| 0.192** \| 0.138 \| 0.135* \| 0.292*** \| 0.208** \|” |  |
| E66_5 | supporting | Table A7, panel A. Training-based rubric, col Measure 4 (5), row Treatment (age≤median) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 3.264 |  |  |  |  | 562 | 0.208** | 0.208 | regression_coefficient | points | 0.104 |  |  |  |  | school level | p. 27 ✓ “Treatment (age≤median) \| 0.192** \| 0.138 \| 0.135* \| 0.292*** \| 0.208** \|” |  |

*Why E66_1 is the main estimate:* First column of the primary table for this estimand.

### E67 — In T1, T versus C on O10 for age>median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E67_1 | main | Table A7, panel A. Training-based rubric, col Overall (1), row Treatment (age>median) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 2.929 |  |  |  |  | 562 | 0.533 | 0.533 | regression_coefficient | points | 0.126 |  |  |  |  | school level | p. 27 ✓ “Treatment (age>median) \| 0.533 \| 0.550 \| 0.419 \| 0.551 \| 0.599 \|” |  |
| E67_2 | supporting | Table A7, panel A. Training-based rubric, col Measure 1 (2), row Treatment (age>median) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 2.838 |  |  |  |  | 562 | 0.550 | 0.55 | regression_coefficient | points | 0.128 |  |  |  |  | school level | p. 27 ✓ “Treatment (age>median) \| 0.533 \| 0.550 \| 0.419 \| 0.551 \| 0.599 \|” |  |
| E67_3 | supporting | Table A7, panel A. Training-based rubric, col Measure 2 (3), row Treatment (age>median) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 3.365 |  |  |  |  | 562 | 0.419 | 0.419 | regression_coefficient | points | 0.127 |  |  |  |  | school level | p. 27 ✓ “Treatment (age>median) \| 0.533 \| 0.550 \| 0.419 \| 0.551 \| 0.599 \|” |  |
| E67_4 | supporting | Table A7, panel A. Training-based rubric, col Measure 3 (4), row Treatment (age>median) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 2.73 |  |  |  |  | 562 | 0.551 | 0.551 | regression_coefficient | points | 0.133 |  |  |  |  | school level | p. 27 ✓ “Treatment (age>median) \| 0.533 \| 0.550 \| 0.419 \| 0.551 \| 0.599 \|” |  |
| E67_5 | supporting | Table A7, panel A. Training-based rubric, col Measure 4 (5), row Treatment (age>median) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 2.784 |  |  |  |  | 562 | 0.599 | 0.599 | regression_coefficient | points | 0.146 |  |  |  |  | school level | p. 27 ✓ “Treatment (age>median) \| 0.533 \| 0.550 \| 0.419 \| 0.551 \| 0.599 \|” |  |

*Why E67_1 is the main estimate:* First column of the primary table for this estimand.

### E68 — In T1, T versus C on O10 for age>median vs age<=median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E68_1 | main | Table A7, panel A. Training-based rubric, col Overall (1), row Treatment×Age above median | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  |  |  |  |  |  | 562 | 0.341** | 0.341 | interaction | points | 0.144 |  |  |  |  | school level | p. 27 ✓ “Treatment×Age above median \| 0.341** \| 0.412*** \| 0.283** \| 0.259* \| 0.391** \|” |  |
| E68_2 | supporting | Table A7, panel A. Training-based rubric, col Measure 1 (2), row Treatment×Age above median | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  |  |  |  |  |  | 562 | 0.412*** | 0.412 | interaction | points | 0.148 |  |  |  |  | school level | p. 27 ✓ “Treatment×Age above median \| 0.341** \| 0.412*** \| 0.283** \| 0.259* \| 0.391** \|” |  |
| E68_3 | supporting | Table A7, panel A. Training-based rubric, col Measure 2 (3), row Treatment×Age above median | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  |  |  |  |  |  | 562 | 0.283** | 0.283 | interaction | points | 0.141 |  |  |  |  | school level | p. 27 ✓ “Treatment×Age above median \| 0.341** \| 0.412*** \| 0.283** \| 0.259* \| 0.391** \|” |  |
| E68_4 | supporting | Table A7, panel A. Training-based rubric, col Measure 3 (4), row Treatment×Age above median | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  |  |  |  |  |  | 562 | 0.259* | 0.259 | interaction | points | 0.155 |  |  |  |  | school level | p. 27 ✓ “Treatment×Age above median \| 0.341** \| 0.412*** \| 0.283** \| 0.259* \| 0.391** \|” |  |
| E68_5 | supporting | Table A7, panel A. Training-based rubric, col Measure 4 (5), row Treatment×Age above median | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  |  |  |  |  |  | 562 | 0.391** | 0.391 | interaction | points | 0.171 |  |  |  |  | school level | p. 27 ✓ “Treatment×Age above median \| 0.341** \| 0.412*** \| 0.283** \| 0.259* \| 0.391** \|” |  |

*Why E68_1 is the main estimate:* First column of the primary table for this estimand.

### E69 — In T1, T versus C on O11 for age<=median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E69_1 | main | Table A7, panel B. General rubric, col Overall (1), row Treatment (age≤median) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 3.568 |  |  |  |  | 562 | 0.249** | 0.249 | regression_coefficient | points | 0.101 |  |  |  |  | school level | p. 27 ✓ “Treatment (age≤median) \| 0.249** \| 0.090 \| 0.164* \| 0.400*** \| 0.348*** \|” |  |
| E69_2 | supporting | Table A7, panel B. General rubric, col Measure 1 (2), row Treatment (age≤median) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 4.05 |  |  |  |  | 562 | 0.090 | 0.09 | regression_coefficient | points | 0.087 |  |  |  |  | school level | p. 27 ✓ “Treatment (age≤median) \| 0.249** \| 0.090 \| 0.164* \| 0.400*** \| 0.348*** \|” |  |
| E69_3 | supporting | Table A7, panel B. General rubric, col Measure 2 (3), row Treatment (age≤median) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 3.729 |  |  |  |  | 562 | 0.164* | 0.164 | regression_coefficient | points | 0.098 |  |  |  |  | school level | p. 27 ✓ “Treatment (age≤median) \| 0.249** \| 0.090 \| 0.164* \| 0.400*** \| 0.348*** \|” |  |
| E69_4 | supporting | Table A7, panel B. General rubric, col Measure 3 (4), row Treatment (age≤median) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 3.179 |  |  |  |  | 562 | 0.400*** | 0.4 | regression_coefficient | points | 0.126 |  |  |  |  | school level | p. 27 ✓ “Treatment (age≤median) \| 0.249** \| 0.090 \| 0.164* \| 0.400*** \| 0.348*** \|” |  |
| E69_5 | supporting | Table A7, panel B. General rubric, col Measure 4 (5), row Treatment (age≤median) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 3.314 |  |  |  |  | 562 | 0.348*** | 0.348 | regression_coefficient | points | 0.122 |  |  |  |  | school level | p. 27 ✓ “Treatment (age≤median) \| 0.249** \| 0.090 \| 0.164* \| 0.400*** \| 0.348*** \|” |  |

*Why E69_1 is the main estimate:* First column of the primary table for this estimand.

### E70 — In T1, T versus C on O11 for age>median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E70_1 | main | Table A7, panel B. General rubric, col Overall (1), row Treatment (age>median) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 3.081 |  |  |  |  | 562 | 0.655 | 0.655 | regression_coefficient | points | 0.158 |  |  |  |  | school level | p. 27 ✓ “Treatment (age>median) \| 0.655 \| 0.337 \| 0.617 \| 0.804 \| 0.840 \|” |  |
| E70_2 | supporting | Table A7, panel B. General rubric, col Measure 1 (2), row Treatment (age>median) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 3.689 |  |  |  |  | 562 | 0.337 | 0.337 | regression_coefficient | points | 0.147 |  |  |  |  | school level | p. 27 ✓ “Treatment (age>median) \| 0.655 \| 0.337 \| 0.617 \| 0.804 \| 0.840 \|” |  |
| E70_3 | supporting | Table A7, panel B. General rubric, col Measure 2 (3), row Treatment (age>median) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 3.257 |  |  |  |  | 562 | 0.617 | 0.617 | regression_coefficient | points | 0.155 |  |  |  |  | school level | p. 27 ✓ “Treatment (age>median) \| 0.655 \| 0.337 \| 0.617 \| 0.804 \| 0.840 \|” |  |
| E70_4 | supporting | Table A7, panel B. General rubric, col Measure 3 (4), row Treatment (age>median) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 2.635 |  |  |  |  | 562 | 0.804 | 0.804 | regression_coefficient | points | 0.183 |  |  |  |  | school level | p. 27 ✓ “Treatment (age>median) \| 0.655 \| 0.337 \| 0.617 \| 0.804 \| 0.840 \|” |  |
| E70_5 | supporting | Table A7, panel B. General rubric, col Measure 4 (5), row Treatment (age>median) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  | 2.743 |  |  |  |  | 562 | 0.840 | 0.84 | regression_coefficient | points | 0.187 |  |  |  |  | school level | p. 27 ✓ “Treatment (age>median) \| 0.655 \| 0.337 \| 0.617 \| 0.804 \| 0.840 \|” |  |

*Why E70_1 is the main estimate:* First column of the primary table for this estimand.

### E71 — In T1, T versus C on O11 for age>median vs age<=median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E71_1 | main | Table A7, panel B. General rubric, col Overall (1), row Treatment×Age above median | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  |  |  |  |  |  | 562 | 0.405** | 0.405 | interaction | points | 0.181 |  |  |  |  | school level | p. 27 ✓ “Treatment×Age above median \| 0.405** \| 0.247 \| 0.453** \| 0.404* \| 0.492** \|” |  |
| E71_2 | supporting | Table A7, panel B. General rubric, col Measure 1 (2), row Treatment×Age above median | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  |  |  |  |  |  | 562 | 0.247 | 0.247 | interaction | points | 0.168 |  |  |  |  | school level | p. 27 ✓ “Treatment×Age above median \| 0.405** \| 0.247 \| 0.453** \| 0.404* \| 0.492** \|” |  |
| E71_3 | supporting | Table A7, panel B. General rubric, col Measure 2 (3), row Treatment×Age above median | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  |  |  |  |  |  | 562 | 0.453** | 0.453 | interaction | points | 0.18 |  |  |  |  | school level | p. 27 ✓ “Treatment×Age above median \| 0.405** \| 0.247 \| 0.453** \| 0.404* \| 0.492** \|” |  |
| E71_4 | supporting | Table A7, panel B. General rubric, col Measure 3 (4), row Treatment×Age above median | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  |  |  |  |  |  | 562 | 0.404* | 0.404 | interaction | points | 0.212 |  |  |  |  | school level | p. 27 ✓ “Treatment×Age above median \| 0.405** \| 0.247 \| 0.453** \| 0.404* \| 0.492** \|” |  |
| E71_5 | supporting | Table A7, panel B. General rubric, col Measure 4 (5), row Treatment×Age above median | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and survey modality control |  |  |  |  |  |  | 562 | 0.492** | 0.492 | interaction | points | 0.212 |  |  |  |  | school level | p. 27 ✓ “Treatment×Age above median \| 0.405** \| 0.247 \| 0.453** \| 0.404* \| 0.492** \|” |  |

*Why E71_1 is the main estimate:* First column of the primary table for this estimand.

*Pass c was asked in 4 request(s) of 40, 7, 8, 16 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "field_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 8 ✓) |
| experimental_design | "across_person" (p. 9 ✓) |
| unit_of_analysis | "individual" (p. 9 ✓) |
| data_source | ["experimental_data", "public_admin_data", "ai_usage_data", "worker_household_survey"] (p. 9 ✓) |
| period_start_year | 2025 (p. 7 ✓) |
| period_start_month | 3 |
| period_end_year | 2025 (p. 9 ✓) |
| period_end_month | 12 |
| sample_size | 1269 (p. 4 ✓) |
| preregistered | "yes" (p. 3 ✓) |
| preregistration_id | "AEARCTR-0016336" (p. 14 ✓) |
| also_reported_in | null |
| incentivized | "not_stated" (p. 9 ✓) |
| focus_topic | "productivity" (p. 4 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Self-directed instructional tasks" |
| task_label | null (p. 4 ✓) |
| soc_major_group | "25" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "The task involves both actual time use across core professional tasks measured in a survey, and a specific scenario where they wrote prompts to generate a lesson on improper fractions evaluated against a rubric." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "sixth-grade teachers in Peru" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "population_wide" (p. 8 ✓) |
| countries | ["Peru"] (p. 6 ✓) |
| n_arm | 609 (p. 4 ✓) |
| arm_description | "no intervention but retained access to publicly available AI tools" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 7 ✓) |
| ai_role | "none" (p. 7 ✓) |
| ai_use_required | null (p. 7 ✓) |
| is_agentic | null (p. 7 ✓) |
| ai_measure | null (p. 7 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 4 ✗) |
| sample_population | "sixth-grade teachers in Peru" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "population_wide" (p. 8 ✓) |
| countries | ["Peru"] (p. 6 ✓) |
| n_arm | 660 (p. 4 ✓) |
| arm_description | "one-day, in-person training, Copilot license, WhatsApp follow-up" (p. 4 ✗) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 5 ✗) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Peer Networks" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "sixth-grade teachers in Peru" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "population_wide" (p. 8 ✓) |
| countries | ["Peru"] (p. 6 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "messages were sent by another teacher" (p. 8 ✓) |
| arm_notes | "Subtreatment arm cross-randomized among treated schools." |
| ai_model | "Microsoft Copilot" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 5 ✗) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Authority" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "sixth-grade teachers in Peru" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "population_wide" (p. 8 ✓) |
| countries | ["Peru"] (p. 6 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "messages were sent by an education specialist" (p. 8 ✓) |
| arm_notes | "Subtreatment arm cross-randomized among treated schools." |
| ai_model | "Microsoft Copilot" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 5 ✗) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Non-TaRL" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "sixth-grade teachers in Peru" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "population_wide" (p. 8 ✓) |
| countries | ["Peru"] (p. 6 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "general messages with examples of prompts" (p. 8 ✓) |
| arm_notes | "Subtreatment arm cross-randomized among treated schools." |
| ai_model | "Microsoft Copilot" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 5 ✗) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "TaRL" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "sixth-grade teachers in Peru" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "population_wide" (p. 8 ✓) |
| countries | ["Peru"] (p. 6 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "messages emphasized teaching at the right level" (p. 8 ✓) |
| arm_notes | "Subtreatment arm cross-randomized among treated schools." |
| ai_model | "Microsoft Copilot" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 5 ✗) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 6 arm(s), 259 result row(s) (19 reference-arm rows, 120 marked main). Quotes found: 592/599.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Attended training | full sample |  | reference | ✓ |  | 0.128 |  |  |  |  | Table 2, panel A. Main treatment effect, col Attended training (1), row Treatment |
| T1 | T1 | C | Attended training | full sample |  | main | ✓ |  |  |  | 0.488*** | 0.035 | *** | Table 2, panel A. Main treatment effect, col Attended training (1), row Treatment |
| T1 | C |  | Active user | full sample |  | reference | ✓ |  | 0.028 |  |  |  |  | Table 2, panel A. Main treatment effect, col Active user (2), row Treatment |
| T1 | T1 | C | Active user | full sample |  | main | ✓ |  |  |  | 0.204*** | 0.021 | *** | Table 2, panel A. Main treatment effect, col Active user (2), row Treatment |
| T1 | C |  | Active weeks | full sample |  | reference | ✓ |  | 0.337 |  |  |  |  | Table 2, panel A. Main treatment effect, col Active weeks (3), row Treatment |
| T1 | T1 | C | Active weeks | full sample |  | main | ✓ |  |  |  | 3.154*** | 0.341 | *** | Table 2, panel A. Main treatment effect, col Active weeks (3), row Treatment |
| T1 | C |  | Responded endline | full sample |  | reference | ✓ |  | 0.47 |  |  |  |  | Table 2, panel A. Main treatment effect, col Responded endline (4), row Treatment |
| T1 | T1 | C | Responded endline | full sample |  | main | ✓ |  |  |  | 0.019 | 0.031 |  | Table 2, panel A. Main treatment effect, col Responded endline (4), row Treatment |
| T1 | C |  | Copilot most used AI | full sample |  | reference | ✓ |  | 0.096 |  |  |  |  | Table 2, panel A. Main treatment effect, col Copilot most used AI (5), row Treatment |
| T1 | T1 | C | Copilot most used AI | full sample |  | main | ✓ |  |  |  | 0.293*** | 0.035 | *** | Table 2, panel A. Main treatment effect, col Copilot most used AI (5), row Treatment |
| T1 | C |  | Tasks Index | full sample |  | reference | ✓ |  | -0.0 |  |  |  |  | Table 2, panel A. Main treatment effect, col Tasks Index (6), row Treatment |
| T1 | T1 | C | Tasks Index | full sample |  | main | ✓ |  |  |  | 0.214** | 0.096 | ** | Table 2, panel A. Main treatment effect, col Tasks Index (6), row Treatment |
| T1 | C |  | Personal >= Prof | full sample |  | reference | ✓ |  | 0.619 |  |  |  |  | Table 2, panel A. Main treatment effect, col Personal ≥ Prof (7), row Treatment |
| T1 | T1 | C | Personal >= Prof | full sample |  | main | ✓ |  |  |  | -0.172*** | 0.049 | *** | Table 2, panel A. Main treatment effect, col Personal ≥ Prof (7), row Treatment |
| T1 | T2 | C | Attended training | full sample |  | main | ✓ |  |  |  | 0.497*** | 0.047 | *** | Table 2, panel B. Authority cross-randomization, col Attended training (1), row Peers effect |
| T1 | T2 | C | Active user | full sample |  | main | ✓ |  |  |  | 0.164*** | 0.027 | *** | Table 2, panel B. Authority cross-randomization, col Active user (2), row Peers effect |
| T1 | T2 | C | Active weeks | full sample |  | main | ✓ |  |  |  | 2.427*** | 0.424 | *** | Table 2, panel B. Authority cross-randomization, col Active weeks (3), row Peers effect |
| T1 | T2 | C | Responded endline | full sample |  | main | ✓ |  |  |  | -0.011 | 0.04 |  | Table 2, panel B. Authority cross-randomization, col Responded endline (4), row Peers effect |
| T1 | T2 | C | Copilot most used AI | full sample |  | main | ✓ |  |  |  | 0.254*** | 0.047 | *** | Table 2, panel B. Authority cross-randomization, col Copilot most used AI (5), row Peers effect |
| T1 | T2 | C | Tasks Index | full sample |  | main | ✓ |  |  |  | 0.267** | 0.128 | ** | Table 2, panel B. Authority cross-randomization, col Tasks Index (6), row Peers effect |
| T1 | T2 | C | Personal >= Prof | full sample |  | main | ✓ |  |  |  | -0.116* | 0.062 | * | Table 2, panel B. Authority cross-randomization, col Personal ≥ Prof (7), row Peers effect |
| T1 | T3 | C | Attended training | full sample |  | main | ✓ |  |  |  | 0.514*** | 0.042 | *** | Table 2, panel B. Authority cross-randomization, col Attended training (1), row Authority effect |
| T1 | T3 | C | Active user | full sample |  | main | ✓ |  |  |  | 0.265*** | 0.031 | *** | Table 2, panel B. Authority cross-randomization, col Active user (2), row Authority effect |
| T1 | T3 | C | Active weeks | full sample |  | main | ✓ |  |  |  | 4.234*** | 0.517 | *** | Table 2, panel B. Authority cross-randomization, col Active weeks (3), row Authority effect |
| T1 | T3 | C | Responded endline | full sample |  | main | ✓ |  |  |  | -0.008 | 0.04 |  | Table 2, panel B. Authority cross-randomization, col Responded endline (4), row Authority effect |
| T1 | T3 | C | Copilot most used AI | full sample |  | main | ✓ |  |  |  | 0.368*** | 0.047 | *** | Table 2, panel B. Authority cross-randomization, col Copilot most used AI (5), row Authority effect |
| T1 | T3 | C | Tasks Index | full sample |  | main | ✓ |  |  |  | 0.205* | 0.109 | * | Table 2, panel B. Authority cross-randomization, col Tasks Index (6), row Authority effect |
| T1 | T3 | C | Personal >= Prof | full sample |  | main | ✓ |  |  |  | -0.173*** | 0.058 | *** | Table 2, panel B. Authority cross-randomization, col Personal ≥ Prof (7), row Authority effect |
| T1 | T4 | C | Attended training | full sample |  | main | ✓ |  |  |  | 0.497*** | 0.045 | *** | Table 2, panel C. TaRL cross-randomization, col Attended training (1), row Non-TaRL effect |
| T1 | T4 | C | Active user | full sample |  | main | ✓ |  |  |  | 0.209*** | 0.028 | *** | Table 2, panel C. TaRL cross-randomization, col Active user (2), row Non-TaRL effect |
| T1 | T4 | C | Active weeks | full sample |  | main | ✓ |  |  |  | 3.368*** | 0.457 | *** | Table 2, panel C. TaRL cross-randomization, col Active weeks (3), row Non-TaRL effect |
| T1 | T4 | C | Responded endline | full sample |  | main | ✓ |  |  |  | -0.032 | 0.039 |  | Table 2, panel C. TaRL cross-randomization, col Responded endline (4), row Non-TaRL effect |
| T1 | T4 | C | Copilot most used AI | full sample |  | main | ✓ |  |  |  | 0.349*** | 0.045 | *** | Table 2, panel C. TaRL cross-randomization, col Copilot most used AI (5), row Non-TaRL effect |
| T1 | T4 | C | Tasks Index | full sample |  | main | ✓ |  |  |  | 0.254** | 0.117 | ** | Table 2, panel C. TaRL cross-randomization, col Tasks Index (6), row Non-TaRL effect |
| T1 | T4 | C | Personal >= Prof | full sample |  | main | ✓ |  |  |  | -0.123* | 0.064 | * | Table 2, panel C. TaRL cross-randomization, col Personal ≥ Prof (7), row Non-TaRL effect |
| T1 | T5 | C | Attended training | full sample |  | main | ✓ |  |  |  | 0.513*** | 0.045 | *** | Table 2, panel C. TaRL cross-randomization, col Attended training (1), row TaRL effect |
| T1 | T5 | C | Active user | full sample |  | main | ✓ |  |  |  | 0.220*** | 0.03 | *** | Table 2, panel C. TaRL cross-randomization, col Active user (2), row TaRL effect |
| T1 | T5 | C | Active weeks | full sample |  | main | ✓ |  |  |  | 3.303*** | 0.507 | *** | Table 2, panel C. TaRL cross-randomization, col Active weeks (3), row TaRL effect |
| T1 | T5 | C | Responded endline | full sample |  | main | ✓ |  |  |  | 0.012 | 0.04 |  | Table 2, panel C. TaRL cross-randomization, col Responded endline (4), row TaRL effect |
| T1 | T5 | C | Copilot most used AI | full sample |  | main | ✓ |  |  |  | 0.286*** | 0.049 | *** | Table 2, panel C. TaRL cross-randomization, col Copilot most used AI (5), row TaRL effect |
| T1 | T5 | C | Tasks Index | full sample |  | main | ✓ |  |  |  | 0.217* | 0.119 | * | Table 2, panel C. TaRL cross-randomization, col Tasks Index (6), row TaRL effect |
| T1 | T5 | C | Personal >= Prof | full sample |  | main | ✓ |  |  |  | -0.164*** | 0.057 | *** | Table 2, panel C. TaRL cross-randomization, col Personal ≥ Prof (7), row TaRL effect |
| T1 | C |  | Activity extensive margin (7 activities) | full sample |  | reference | ✓ |  | 0.853 |  |  |  |  | Table 3, panel A. Reported last time activity was performed, endline, col Lesson Plan (1), row Treatment |
| T1 | T1 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.004 | 0.032 |  | Table 3, panel A. Reported last time activity was performed, endline, col Lesson Plan (1), row Treatment |
| T1 | T1 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.069** | 0.034 | ** | Table 3, panel A. Reported last time activity was performed, endline, col Diff. Materials (2), row Treatment |
| T1 | T1 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.024 | 0.034 |  | Table 3, panel A. Reported last time activity was performed, endline, col Design Evaluation (3), row Treatment |
| T1 | T1 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.017 | 0.038 |  | Table 3, panel A. Reported last time activity was performed, endline, col Grading (4), row Treatment |
| T1 | T1 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.023 | 0.036 |  | Table 3, panel A. Reported last time activity was performed, endline, col Collab Work (5), row Treatment |
| T1 | T1 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.046 | 0.041 |  | Table 3, panel A. Reported last time activity was performed, endline, col Admin Work (6), row Treatment |
| T1 | T1 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.018 | 0.033 |  | Table 3, panel A. Reported last time activity was performed, endline, col Comm w/ Parents (7), row Treatment |
| T1 | C |  | Activity intensive margin (7 activities) | full sample |  | reference | ✓ |  | 71.182 |  |  |  |  | Table 3, panel B. Time it took to perform last time they did, in minutes, col Lesson Plan (1), row Treatment |
| T1 | T1 | C | Activity intensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | 1.653 | 6.237 |  | Table 3, panel B. Time it took to perform last time they did, in minutes, col Lesson Plan (1), row Treatment |
| T1 | T1 | C | Activity intensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -4.385 | 5.211 |  | Table 3, panel B. Time it took to perform last time they did, in minutes, col Diff. Materials (2), row Treatment |
| T1 | T1 | C | Activity intensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -1.737 | 5.371 |  | Table 3, panel B. Time it took to perform last time they did, in minutes, col Design Evaluation (3), row Treatment |
| T1 | T1 | C | Activity intensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | 0.541 | 7.593 |  | Table 3, panel B. Time it took to perform last time they did, in minutes, col Grading (4), row Treatment |
| T1 | T1 | C | Activity intensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | 4.738 | 7.166 |  | Table 3, panel B. Time it took to perform last time they did, in minutes, col Collab Work (5), row Treatment |
| T1 | T1 | C | Activity intensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -7.668 | 6.641 |  | Table 3, panel B. Time it took to perform last time they did, in minutes, col Admin Work (6), row Treatment |
| T1 | T1 | C | Activity intensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | 2.914 | 4.466 |  | Table 3, panel B. Time it took to perform last time they did, in minutes, col Comm w/ Parents (7), row Treatment |
| T1 | T2 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.020 | 0.041 |  | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Lesson Plan (1), row Peers effect |
| T1 | T2 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.089** | 0.044 | ** | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Diff. Materials (2), row Peers effect |
| T1 | T2 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.040 | 0.043 |  | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Design Evaluation (3), row Peers effect |
| T1 | T2 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.015 | 0.047 |  | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Grading (4), row Peers effect |
| T1 | T2 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.017 | 0.045 |  | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Collab Work (5), row Peers effect |
| T1 | T2 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.029 | 0.052 |  | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Admin Work (6), row Peers effect |
| T1 | T2 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.032 | 0.042 |  | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Comm w/ Parents (7), row Peers effect |
| T1 | T3 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.001 | 0.034 |  | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Lesson Plan (1), row Authority effect |
| T1 | T3 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.063 | 0.039 |  | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Diff. Materials (2), row Authority effect |
| T1 | T3 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.003 | 0.039 |  | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Design Evaluation (3), row Authority effect |
| T1 | T3 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.018 | 0.044 |  | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Grading (4), row Authority effect |
| T1 | T3 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.043 | 0.045 |  | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Collab Work (5), row Authority effect |
| T1 | T3 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.086 | 0.053 |  | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Admin Work (6), row Authority effect |
| T1 | T3 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.015 | 0.038 |  | Table A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Comm w/ Parents (7), row Authority effect |
| T1 | T4 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.040 | 0.038 |  | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Lesson Plan (1), row Non-TaRL effect |
| T1 | T4 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.081* | 0.043 | * | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Diff. Materials (2), row Non-TaRL effect |
| T1 | T4 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.040 | 0.043 |  | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Design Evaluation (3), row Non-TaRL effect |
| T1 | T4 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.057 | 0.047 |  | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Grading (4), row Non-TaRL effect |
| T1 | T4 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.029 | 0.047 |  | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Collab Work (5), row Non-TaRL effect |
| T1 | T4 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.046 | 0.054 |  | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Admin Work (6), row Non-TaRL effect |
| T1 | T4 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -0.024 | 0.042 |  | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Comm w/ Parents (7), row Non-TaRL effect |
| T1 | T5 | C | Activity extensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | 0.015 | 0.037 |  | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Lesson Plan (1), row TaRL effect |
| T1 | T5 | C | Activity extensive margin (7 activities) | full sample |  | robustness |  |  |  |  | -0.071* | 0.041 | <0.10 | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Diff. Materials (2), row TaRL effect |
| T1 | T5 | C | Activity extensive margin (7 activities) | full sample |  | robustness |  |  |  |  | -0.005 | 0.041 |  | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Design Evaluation (3), row TaRL effect |
| T1 | T5 | C | Activity extensive margin (7 activities) | full sample |  | robustness |  |  |  |  | 0.019 | 0.043 |  | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Grading (4), row TaRL effect |
| T1 | T5 | C | Activity extensive margin (7 activities) | full sample |  | robustness |  |  |  |  | -0.032 | 0.044 |  | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Collab Work (5), row TaRL effect |
| T1 | T5 | C | Activity extensive margin (7 activities) | full sample |  | robustness |  |  |  |  | -0.068 | 0.052 |  | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Admin Work (6), row TaRL effect |
| T1 | T5 | C | Activity extensive margin (7 activities) | full sample |  | robustness |  |  |  |  | -0.024 | 0.039 |  | Table A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Comm w/ Parents (7), row TaRL effect |
| T1 | T2 | C | Activity intensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -3.265 | 7.524 |  | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Lesson Plan (1), row Peers effect |
| T1 | T2 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | -6.315 | 7.024 |  | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Diff. Materials (2), row Peers effect |
| T1 | T2 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | -6.200 | 7.607 |  | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Design Evaluation (3), row Peers effect |
| T1 | T2 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | 0.329 | 9.665 |  | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Grading (4), row Peers effect |
| T1 | T2 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | 6.002 | 9.082 |  | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Collab Work (5), row Peers effect |
| T1 | T2 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | -3.122 | 8.962 |  | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Admin Work (6), row Peers effect |
| T1 | T2 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | 7.366 | 6.979 |  | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Comm w/ Parents (7), row Peers effect |
| T1 | T3 | C | Activity intensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | 2.890 | 8.14 |  | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Lesson Plan (1), row Authority effect |
| T1 | T3 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | -8.083 | 6.786 |  | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Diff. Materials (2), row Authority effect |
| T1 | T3 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | -1.346 | 7.382 |  | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Design Evaluation (3), row Authority effect |
| T1 | T3 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | -0.089 | 10.122 |  | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Grading (4), row Authority effect |
| T1 | T3 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | 3.718 | 9.71 |  | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Collab Work (5), row Authority effect |
| T1 | T3 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | -11.143 | 9.096 |  | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Admin Work (6), row Authority effect |
| T1 | T3 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | -0.256 | 5.201 |  | Table A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Comm w/ Parents (7), row Authority effect |
| T1 | T4 | C | Activity intensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | 3.699 | 9.067 |  | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Lesson Plan (1), row Non-TaRL effect |
| T1 | T4 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | -6.027 | 7.392 |  | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Diff. Materials (2), row Non-TaRL effect |
| T1 | T4 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | -4.570 | 7.625 |  | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Design Evaluation (3), row Non-TaRL effect |
| T1 | T4 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | -5.179 | 10.386 |  | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Grading (4), row Non-TaRL effect |
| T1 | T4 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | 8.459 | 10.157 |  | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Collab Work (5), row Non-TaRL effect |
| T1 | T4 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | -3.565 | 9.618 |  | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Admin Work (6), row Non-TaRL effect |
| T1 | T4 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | 2.633 | 5.358 |  | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Comm w/ Parents (7), row Non-TaRL effect |
| T1 | T5 | C | Activity intensive margin (7 activities) | full sample |  | main | ✓ |  |  |  | -3.464 | 7.139 |  | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Lesson Plan (1), row TaRL effect |
| T1 | T5 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | -8.235 | 6.516 |  | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Diff. Materials (2), row TaRL effect |
| T1 | T5 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | -3.019 | 7.499 |  | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Design Evaluation (3), row TaRL effect |
| T1 | T5 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | 4.693 | 9.426 |  | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Grading (4), row TaRL effect |
| T1 | T5 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | 1.720 | 9.145 |  | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Collab Work (5), row TaRL effect |
| T1 | T5 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | -10.322 | 8.701 |  | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Admin Work (6), row TaRL effect |
| T1 | T5 | C | Activity intensive margin (7 activities) | full sample |  | robustness |  |  |  |  | 4.249 | 6.711 |  | Table A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Comm w/ Parents (7), row TaRL effect |
| T1 | C |  | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | reference | ✓ |  | 3.197 |  |  |  |  | Table 4, panel A. Training-based rubric, col Overall (1), row Treatment |
| T1 | T1 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | main | ✓ |  |  |  | 0.293*** | 0.071 | <0.01 | Table 4, panel A. Training-based rubric, col Overall (1), row Treatment |
| T1 | T1 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | supporting |  |  |  |  | 0.248*** | 0.073 | <0.01 | Table 4, panel A. Training-based rubric, col Measure 1 (2), row Treatment |
| T1 | T1 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | supporting |  |  |  |  | 0.253*** | 0.063 | <0.01 | Table 4, panel A. Training-based rubric, col Measure 2 (3), row Treatment |
| T1 | T1 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | supporting |  |  |  |  | 0.358*** | 0.078 | <0.01 | Table 4, panel A. Training-based rubric, col Measure 3 (4), row Treatment |
| T1 | T1 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | supporting |  |  |  |  | 0.314*** | 0.083 | <0.01 | Table 4, panel A. Training-based rubric, col Measure 4 (5), row Treatment |
| T1 | C |  | General prompt rubric (overall and 4 dimensions) | full sample |  | reference | ✓ |  | 3.374 |  |  |  |  | Table 4, panel B. General rubric, col Overall (1), row Treatment |
| T1 | T1 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | main | ✓ |  |  |  | 0.375*** | 0.086 | <0.01 | Table 4, panel B. General rubric, col Overall (1), row Treatment |
| T1 | T1 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | supporting |  |  |  |  | 0.179** | 0.077 | <0.05 | Table 4, panel B. General rubric, col Measure 1 (2), row Treatment |
| T1 | T1 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | supporting |  |  |  |  | 0.331*** | 0.082 | <0.01 | Table 4, panel B. General rubric, col Measure 2 (3), row Treatment |
| T1 | T1 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | supporting |  |  |  |  | 0.502*** | 0.102 | <0.01 | Table 4, panel B. General rubric, col Measure 3 (4), row Treatment |
| T1 | T1 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | supporting |  |  |  |  | 0.486*** | 0.102 | <0.01 | Table 4, panel B. General rubric, col Measure 4 (5), row Treatment |
| T1 | T2 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | main | ✓ |  |  |  | 0.338*** | 0.082 | *** | Table A4, panel A. Training-based rubric – Authority cross-randomization, col Overall (1), row Peers effect |
| T1 | T2 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.292*** | 0.086 | *** | Table A4, panel A. Training-based rubric – Authority cross-randomization, col Measure 1 (2), row Peers effect |
| T1 | T2 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.308*** | 0.074 | *** | Table A4, panel A. Training-based rubric – Authority cross-randomization, col Measure 2 (3), row Peers effect |
| T1 | T2 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.387*** | 0.092 | *** | Table A4, panel A. Training-based rubric – Authority cross-randomization, col Measure 3 (4), row Peers effect |
| T1 | T2 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.363*** | 0.097 | *** | Table A4, panel A. Training-based rubric – Authority cross-randomization, col Measure 4 (5), row Peers effect |
| T1 | T3 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | main | ✓ |  |  |  | 0.313*** | 0.084 | *** | Table A4, panel A. Training-based rubric – Authority cross-randomization, col Overall (1), row Authority effect |
| T1 | T3 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.291*** | 0.086 | *** | Table A4, panel A. Training-based rubric – Authority cross-randomization, col Measure 1 (2), row Authority effect |
| T1 | T3 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.222*** | 0.072 | *** | Table A4, panel A. Training-based rubric – Authority cross-randomization, col Measure 2 (3), row Authority effect |
| T1 | T3 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.392*** | 0.095 | *** | Table A4, panel A. Training-based rubric – Authority cross-randomization, col Measure 3 (4), row Authority effect |
| T1 | T3 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.349*** | 0.104 | *** | Table A4, panel A. Training-based rubric – Authority cross-randomization, col Measure 4 (5), row Authority effect |
| T1 | T4 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | main | ✓ |  |  |  | 0.363*** | 0.087 | *** | Table A4, panel A. Training-based rubric – TaRL cross-randomization, col Overall (1), row No-TaRL effect |
| T1 | T4 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.313*** | 0.09 | *** | Table A4, panel A. Training-based rubric – TaRL cross-randomization, col Measure 1 (2), row No-TaRL effect |
| T1 | T4 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.296*** | 0.072 | *** | Table A4, panel A. Training-based rubric – TaRL cross-randomization, col Measure 2 (3), row No-TaRL effect |
| T1 | T4 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.452*** | 0.098 | *** | Table A4, panel A. Training-based rubric – TaRL cross-randomization, col Measure 3 (4), row No-TaRL effect |
| T1 | T4 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.392*** | 0.107 | *** | Table A4, panel A. Training-based rubric – TaRL cross-randomization, col Measure 4 (5), row No-TaRL effect |
| T1 | T5 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | main | ✓ |  |  |  | 0.292*** | 0.081 | *** | Table A4, panel A. Training-based rubric – TaRL cross-randomization, col Overall (1), row TaRL effect |
| T1 | T5 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.273*** | 0.082 | *** | Table A4, panel A. Training-based rubric – TaRL cross-randomization, col Measure 1 (2), row TaRL effect |
| T1 | T5 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.236*** | 0.074 | *** | Table A4, panel A. Training-based rubric – TaRL cross-randomization, col Measure 2 (3), row TaRL effect |
| T1 | T5 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.336*** | 0.09 | *** | Table A4, panel A. Training-based rubric – TaRL cross-randomization, col Measure 3 (4), row TaRL effect |
| T1 | T5 | C | Training-based prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.324*** | 0.096 | *** | Table A4, panel A. Training-based rubric – TaRL cross-randomization, col Measure 4 (5), row TaRL effect |
| T1 | T2 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | main | ✓ |  |  |  | 0.463*** | 0.101 | *** | Table A4, panel B. General rubric – Authority cross-randomization, col Overall (1), row Peers effect |
| T1 | T2 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.234** | 0.093 | ** | Table A4, panel B. General rubric – Authority cross-randomization, col Measure 1 (2), row Peers effect |
| T1 | T2 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.418*** | 0.097 | *** | Table A4, panel B. General rubric – Authority cross-randomization, col Measure 2 (3), row Peers effect |
| T1 | T2 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.578*** | 0.122 | *** | Table A4, panel B. General rubric – Authority cross-randomization, col Measure 3 (4), row Peers effect |
| T1 | T2 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.624*** | 0.122 | *** | Table A4, panel B. General rubric – Authority cross-randomization, col Measure 4 (5), row Peers effect |
| T1 | T3 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | main | ✓ |  |  |  | 0.436*** | 0.106 | *** | Table A4, panel B. General rubric – Authority cross-randomization, col Overall (1), row Authority effect |
| T1 | T3 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.197** | 0.087 | ** | Table A4, panel B. General rubric – Authority cross-randomization, col Measure 1 (2), row Authority effect |
| T1 | T3 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.374*** | 0.102 | *** | Table A4, panel B. General rubric – Authority cross-randomization, col Measure 2 (3), row Authority effect |
| T1 | T3 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.605*** | 0.124 | *** | Table A4, panel B. General rubric – Authority cross-randomization, col Measure 3 (4), row Authority effect |
| T1 | T3 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.569*** | 0.129 | *** | Table A4, panel B. General rubric – Authority cross-randomization, col Measure 4 (5), row Authority effect |
| T1 | T4 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | main | ✓ |  |  |  | 0.487*** | 0.111 | *** | Table A4, panel B. General rubric – TaRL cross-randomization, col Overall (1), row Non-TaRL effect |
| T1 | T4 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.250*** | 0.096 | *** | Table A4, panel B. General rubric – TaRL cross-randomization, col Measure 1 (2), row Non-TaRL effect |
| T1 | T4 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.434*** | 0.105 | *** | Table A4, panel B. General rubric – TaRL cross-randomization, col Measure 2 (3), row Non-TaRL effect |
| T1 | T4 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.597*** | 0.13 | *** | Table A4, panel B. General rubric – TaRL cross-randomization, col Measure 3 (4), row Non-TaRL effect |
| T1 | T4 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.669*** | 0.136 | *** | Table A4, panel B. General rubric – TaRL cross-randomization, col Measure 4 (5), row Non-TaRL effect |
| T1 | T5 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | main | ✓ |  |  |  | 0.416*** | 0.098 | *** | Table A4, panel B. General rubric – TaRL cross-randomization, col Overall (1), row TaRL effect |
| T1 | T5 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.184** | 0.085 | ** | Table A4, panel B. General rubric – TaRL cross-randomization, col Measure 1 (2), row TaRL effect |
| T1 | T5 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.362*** | 0.095 | *** | Table A4, panel B. General rubric – TaRL cross-randomization, col Measure 2 (3), row TaRL effect |
| T1 | T5 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.587*** | 0.119 | *** | Table A4, panel B. General rubric – TaRL cross-randomization, col Measure 3 (4), row TaRL effect |
| T1 | T5 | C | General prompt rubric (overall and 4 dimensions) | full sample |  | robustness |  |  |  |  | 0.532*** | 0.119 | *** | Table A4, panel B. General rubric – TaRL cross-randomization, col Measure 4 (5), row TaRL effect |
| T1 | C |  | Prompt scenario evaluations (5 measures) | full sample |  | reference | ✓ |  | 0.687 |  |  |  |  | Table 5, col Uses AI for Lesson Plan (1), row Treatment |
| T1 | T1 | C | Prompt scenario evaluations (5 measures) | full sample |  | main | ✓ |  |  |  | 0.094** | 0.039 |  | Table 5, col Uses AI for Lesson Plan (1), row Treatment |
| T1 | T1 | C | Prompt scenario evaluations (5 measures) | full sample |  | supporting |  |  |  |  | -0.099** | 0.047 |  | Table 5, col Incorrect Prompt Assessment (2), row Treatment |
| T1 | T1 | C | Prompt scenario evaluations (5 measures) | full sample |  | supporting |  |  |  |  | -0.067*** | 0.025 |  | Table 5, col Considers Good AI Response (3), row Treatment |
| T1 | T1 | C | Prompt scenario evaluations (5 measures) | full sample |  | supporting |  |  |  |  | 0.059 | 0.044 |  | Table 5, col Considers Bad AI Response Content (4), row Treatment |
| T1 | T1 | C | Prompt scenario evaluations (5 measures) | full sample |  | supporting |  |  |  |  | 0.007 | 0.046 |  | Table 5, col Considers Bad AI Response Format (5), row Treatment |
| T1 | T2 | C | Prompt scenario evaluations (5 measures) | full sample |  | main | ✓ |  |  |  | 0.111** | 0.052 |  | Table A5, panel A. Authority cross-randomization, col Uses AI for Lesson Plan (1), row Peers effect |
| T1 | T2 | C | Prompt scenario evaluations (5 measures) | full sample |  | supporting |  |  |  |  | -0.145** | 0.059 |  | Table A5, panel A. Authority cross-randomization, col Incorrect Prompt Assessment (2), row Peers effect |
| T1 | T2 | C | Prompt scenario evaluations (5 measures) | full sample |  | supporting |  |  |  |  | -0.069** | 0.032 |  | Table A5, panel A. Authority cross-randomization, col Considers Good AI Response (3), row Peers effect |
| T1 | T2 | C | Prompt scenario evaluations (5 measures) | full sample |  | supporting |  |  |  |  | 0.105* | 0.06 |  | Table A5, panel A. Authority cross-randomization, col Considers Bad AI Response Content (4), row Peers effect |
| T1 | T2 | C | Prompt scenario evaluations (5 measures) | full sample |  | supporting |  |  |  |  | -0.036 | 0.056 |  | Table A5, panel A. Authority cross-randomization, col Considers Bad AI Response Format (5), row Peers effect |
| T1 | T3 | C | Prompt scenario evaluations (5 measures) | full sample |  | main | ✓ |  |  |  | 0.100** | 0.049 |  | Table A5, panel A. Authority cross-randomization, col Uses AI for Lesson Plan (1), row Authority effect |
| T1 | T3 | C | Prompt scenario evaluations (5 measures) | full sample |  | supporting |  |  |  |  | -0.063 | 0.057 |  | Table A5, panel A. Authority cross-randomization, col Incorrect Prompt Assessment (2), row Authority effect |
| T1 | T3 | C | Prompt scenario evaluations (5 measures) | full sample |  | supporting |  |  |  |  | -0.115*** | 0.028 |  | Table A5, panel A. Authority cross-randomization, col Considers Good AI Response (3), row Authority effect |
| T1 | T3 | C | Prompt scenario evaluations (5 measures) | full sample |  | supporting |  |  |  |  | 0.044 | 0.053 |  | Table A5, panel A. Authority cross-randomization, col Considers Bad AI Response Content (4), row Authority effect |
| T1 | T3 | C | Prompt scenario evaluations (5 measures) | full sample |  | supporting |  |  |  |  | 0.071 | 0.056 |  | Table A5, panel A. Authority cross-randomization, col Considers Bad AI Response Format (5), row Authority effect |
| T1 | T4 | C | Prompt scenario evaluations (5 measures) | full sample |  | main | ✓ |  |  |  | 0.059 | 0.055 |  | Table A5, panel B. TaRL cross-randomization, col Uses AI for Lesson Plan (1), row Non-TaRL effect |
| T1 | T4 | C | Prompt scenario evaluations (5 measures) | full sample |  | supporting |  |  |  |  | -0.137** | 0.058 |  | Table A5, panel B. TaRL cross-randomization, col Incorrect Prompt Assessment (2), row Non-TaRL effect |
| T1 | T4 | C | Prompt scenario evaluations (5 measures) | full sample |  | supporting |  |  |  |  | -0.095*** | 0.032 |  | Table A5, panel B. TaRL cross-randomization, col Considers Good AI Response (3), row Non-TaRL effect |
| T1 | T4 | C | Prompt scenario evaluations (5 measures) | full sample |  | supporting |  |  |  |  | 0.120** | 0.056 |  | Table A5, panel B. TaRL cross-randomization, col Considers Bad AI Response Content (4), row Non-TaRL effect |
| T1 | T4 | C | Prompt scenario evaluations (5 measures) | full sample |  | supporting |  |  |  |  | -0.025 | 0.057 |  | Table A5, panel B. TaRL cross-randomization, col Considers Bad AI Response Format (5), row Non-TaRL effect |
| T1 | T5 | C | Prompt scenario evaluations (5 measures) | full sample |  | main | ✓ |  |  |  | 0.145*** | 0.045 |  | Table A5, panel B. TaRL cross-randomization, col Uses AI for Lesson Plan (1), row TaRL effect |
| T1 | T5 | C | Prompt scenario evaluations (5 measures) | full sample |  | supporting |  |  |  |  | -0.073 | 0.058 |  | Table A5, panel B. TaRL cross-randomization, col Incorrect Prompt Assessment (2), row TaRL effect |
| T1 | T5 | C | Prompt scenario evaluations (5 measures) | full sample |  | supporting |  |  |  |  | -0.091*** | 0.029 |  | Table A5, panel B. TaRL cross-randomization, col Considers Good AI Response (3), row TaRL effect |
| T1 | T5 | C | Prompt scenario evaluations (5 measures) | full sample |  | supporting |  |  |  |  | 0.033 | 0.056 |  | Table A5, panel B. TaRL cross-randomization, col Considers Bad AI Response Content (4), row TaRL effect |
| T1 | T5 | C | Prompt scenario evaluations (5 measures) | full sample |  | supporting |  |  |  |  | 0.058 | 0.056 |  | Table A5, panel B. TaRL cross-randomization, col Considers Bad AI Response Format (5), row TaRL effect |
| T1 | C |  | Equity and willingness to pay (6 measures) | full sample |  | reference | ✓ |  | 0.654 |  |  |  |  | Table A6, panel A. Main treatment effect, col Benefits Particular Group (1), row Treatment |
| T1 | T1 | C | Equity and willingness to pay (6 measures) | full sample |  | main | ✓ |  |  |  | 0.074* | 0.039 |  | Table A6, panel A. Main treatment effect, col Benefits Particular Group (1), row Treatment |
| T1 | T1 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | -0.084* | 0.046 |  | Table A6, panel A. Main treatment effect, col Benefits Everyone (2), row Treatment |
| T1 | T1 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | 0.050 | 0.04 |  | Table A6, panel A. Main treatment effect, col Reduce Disparities (3), row Treatment |
| T1 | T1 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | -0.036 | 0.045 |  | Table A6, panel A. Main treatment effect, col Would not Pay (4), row Treatment |
| T1 | T1 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | -0.078*** | 0.022 |  | Table A6, panel A. Main treatment effect, col Would Pay Market Price Or More (5), row Treatment |
| T1 | T1 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | -5.558*** | 1.862 |  | Table A6, panel A. Main treatment effect, col Price Bracket (6), row Treatment |
| T1 | T2 | C | Equity and willingness to pay (6 measures) | full sample |  | main | ✓ |  |  |  | 0.106** | 0.046 |  | Table A6, panel B. Authority cross-randomization, col Benefits Particular Group (1), row Peers effect |
| T1 | T2 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | -0.138** | 0.056 |  | Table A6, panel B. Authority cross-randomization, col Benefits Everyone (2), row Peers effect |
| T1 | T2 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | 0.041 | 0.053 |  | Table A6, panel B. Authority cross-randomization, col Reduce Disparities (3), row Peers effect |
| T1 | T2 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | -0.047 | 0.056 |  | Table A6, panel B. Authority cross-randomization, col Would not Pay (4), row Peers effect |
| T1 | T2 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | -0.085*** | 0.023 |  | Table A6, panel B. Authority cross-randomization, col Would Pay Market Price Or More (5), row Peers effect |
| T1 | T2 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | -7.082*** | 2.1 |  | Table A6, panel B. Authority cross-randomization, col Price Bracket (6), row Peers effect |
| T1 | T3 | C | Equity and willingness to pay (6 measures) | full sample |  | main | ✓ |  |  |  | 0.054 | 0.048 |  | Table A6, panel B. Authority cross-randomization, col Benefits Particular Group (1), row Authority effect |
| T1 | T3 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | -0.046 | 0.055 |  | Table A6, panel B. Authority cross-randomization, col Benefits Everyone (2), row Authority effect |
| T1 | T3 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | 0.082* | 0.049 |  | Table A6, panel B. Authority cross-randomization, col Reduce Disparities (3), row Authority effect |
| T1 | T3 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | -0.062 | 0.052 |  | Table A6, panel B. Authority cross-randomization, col Would not Pay (4), row Authority effect |
| T1 | T3 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | -0.033 | 0.028 |  | Table A6, panel B. Authority cross-randomization, col Would Pay Market Price Or More (5), row Authority effect |
| T1 | T3 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | -2.569 | 2.262 |  | Table A6, panel B. Authority cross-randomization, col Price Bracket (6), row Authority effect |
| T1 | T4 | C | Equity and willingness to pay (6 measures) | full sample |  | main | ✓ |  |  |  | 0.074 | 0.049 |  | Table A6, panel C. TaRL cross-randomization, col Benefits Particular Group (1), row Non-TaRL effect |
| T1 | T4 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | -0.079 | 0.056 |  | Table A6, panel C. TaRL cross-randomization, col Benefits Everyone (2), row Non-TaRL effect |
| T1 | T4 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | 0.115** | 0.051 |  | Table A6, panel C. TaRL cross-randomization, col Reduce Disparities (3), row Non-TaRL effect |
| T1 | T4 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | -0.053 | 0.056 |  | Table A6, panel C. TaRL cross-randomization, col Would not Pay (4), row Non-TaRL effect |
| T1 | T4 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | -0.050* | 0.028 |  | Table A6, panel C. TaRL cross-randomization, col Would Pay Market Price Or More (5), row Non-TaRL effect |
| T1 | T4 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | -3.836* | 2.324 |  | Table A6, panel C. TaRL cross-randomization, col Price Bracket (6), row Non-TaRL effect |
| T1 | T5 | C | Equity and willingness to pay (6 measures) | full sample |  | main | ✓ |  |  |  | 0.084* | 0.046 |  | Table A6, panel C. TaRL cross-randomization, col Benefits Particular Group (1), row TaRL effect |
| T1 | T5 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | -0.100* | 0.057 |  | Table A6, panel C. TaRL cross-randomization, col Benefits Everyone (2), row TaRL effect |
| T1 | T5 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | 0.017 | 0.05 |  | Table A6, panel C. TaRL cross-randomization, col Reduce Disparities (3), row TaRL effect |
| T1 | T5 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | -0.056 | 0.053 |  | Table A6, panel C. TaRL cross-randomization, col Would not Pay (4), row TaRL effect |
| T1 | T5 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | -0.064*** | 0.025 |  | Table A6, panel C. TaRL cross-randomization, col Would Pay Market Price Or More (5), row TaRL effect |
| T1 | T5 | C | Equity and willingness to pay (6 measures) | full sample |  | supporting |  |  |  |  | -5.531*** | 2.129 |  | Table A6, panel C. TaRL cross-randomization, col Price Bracket (6), row TaRL effect |
| T1 | C |  | Training-based prompt rubric (overall and 4 dimensions) | age<=median |  | reference | ✓ |  | 3.366 |  |  |  |  | Table A7, panel A. Training-based rubric, col Overall (1), row Treatment (age≤median) |
| T1 | T1 | C | Training-based prompt rubric (overall and 4 dimensions) | age<=median |  | main | ✓ |  |  |  | 0.192** | 0.086 |  | Table A7, panel A. Training-based rubric, col Overall (1), row Treatment (age≤median) |
| T1 | T1 | C | Training-based prompt rubric (overall and 4 dimensions) | age<=median |  | supporting |  |  |  |  | 0.138 | 0.092 |  | Table A7, panel A. Training-based rubric, col Measure 1 (2), row Treatment (age≤median) |
| T1 | T1 | C | Training-based prompt rubric (overall and 4 dimensions) | age<=median |  | supporting |  |  |  |  | 0.135* | 0.074 |  | Table A7, panel A. Training-based rubric, col Measure 2 (3), row Treatment (age≤median) |
| T1 | T1 | C | Training-based prompt rubric (overall and 4 dimensions) | age<=median |  | supporting |  |  |  |  | 0.292*** | 0.098 |  | Table A7, panel A. Training-based rubric, col Measure 3 (4), row Treatment (age≤median) |
| T1 | T1 | C | Training-based prompt rubric (overall and 4 dimensions) | age<=median |  | supporting |  |  |  |  | 0.208** | 0.104 |  | Table A7, panel A. Training-based rubric, col Measure 4 (5), row Treatment (age≤median) |
| T1 | C |  | Training-based prompt rubric (overall and 4 dimensions) | age>median |  | reference | ✓ |  | 2.929 |  |  |  |  | Table A7, panel A. Training-based rubric, col Overall (1), row Treatment (age>median) |
| T1 | T1 | C | Training-based prompt rubric (overall and 4 dimensions) | age>median |  | main | ✓ |  |  |  | 0.533 | 0.126 |  | Table A7, panel A. Training-based rubric, col Overall (1), row Treatment (age>median) |
| T1 | T1 | C | Training-based prompt rubric (overall and 4 dimensions) | age>median |  | supporting |  |  |  |  | 0.550 | 0.128 |  | Table A7, panel A. Training-based rubric, col Measure 1 (2), row Treatment (age>median) |
| T1 | T1 | C | Training-based prompt rubric (overall and 4 dimensions) | age>median |  | supporting |  |  |  |  | 0.419 | 0.127 |  | Table A7, panel A. Training-based rubric, col Measure 2 (3), row Treatment (age>median) |
| T1 | T1 | C | Training-based prompt rubric (overall and 4 dimensions) | age>median |  | supporting |  |  |  |  | 0.551 | 0.133 |  | Table A7, panel A. Training-based rubric, col Measure 3 (4), row Treatment (age>median) |
| T1 | T1 | C | Training-based prompt rubric (overall and 4 dimensions) | age>median |  | supporting |  |  |  |  | 0.599 | 0.146 |  | Table A7, panel A. Training-based rubric, col Measure 4 (5), row Treatment (age>median) |
| T1 | C |  | Training-based prompt rubric (overall and 4 dimensions) | age>median vs age<=median |  | reference | ✓ |  |  |  |  |  |  | Table A7, panel A. Training-based rubric, col Overall (1), row Treatment×Age above median |
| T1 | T1 | C | Training-based prompt rubric (overall and 4 dimensions) | age>median vs age<=median |  | main | ✓ |  |  |  | 0.341** | 0.144 |  | Table A7, panel A. Training-based rubric, col Overall (1), row Treatment×Age above median |
| T1 | T1 | C | Training-based prompt rubric (overall and 4 dimensions) | age>median vs age<=median |  | supporting |  |  |  |  | 0.412*** | 0.148 |  | Table A7, panel A. Training-based rubric, col Measure 1 (2), row Treatment×Age above median |
| T1 | T1 | C | Training-based prompt rubric (overall and 4 dimensions) | age>median vs age<=median |  | supporting |  |  |  |  | 0.283** | 0.141 |  | Table A7, panel A. Training-based rubric, col Measure 2 (3), row Treatment×Age above median |
| T1 | T1 | C | Training-based prompt rubric (overall and 4 dimensions) | age>median vs age<=median |  | supporting |  |  |  |  | 0.259* | 0.155 |  | Table A7, panel A. Training-based rubric, col Measure 3 (4), row Treatment×Age above median |
| T1 | T1 | C | Training-based prompt rubric (overall and 4 dimensions) | age>median vs age<=median |  | supporting |  |  |  |  | 0.391** | 0.171 |  | Table A7, panel A. Training-based rubric, col Measure 4 (5), row Treatment×Age above median |
| T1 | C |  | General prompt rubric (overall and 4 dimensions) | age<=median |  | reference | ✓ |  | 3.568 |  |  |  |  | Table A7, panel B. General rubric, col Overall (1), row Treatment (age≤median) |
| T1 | T1 | C | General prompt rubric (overall and 4 dimensions) | age<=median |  | main | ✓ |  |  |  | 0.249** | 0.101 |  | Table A7, panel B. General rubric, col Overall (1), row Treatment (age≤median) |
| T1 | T1 | C | General prompt rubric (overall and 4 dimensions) | age<=median |  | supporting |  |  |  |  | 0.090 | 0.087 |  | Table A7, panel B. General rubric, col Measure 1 (2), row Treatment (age≤median) |
| T1 | T1 | C | General prompt rubric (overall and 4 dimensions) | age<=median |  | supporting |  |  |  |  | 0.164* | 0.098 |  | Table A7, panel B. General rubric, col Measure 2 (3), row Treatment (age≤median) |
| T1 | T1 | C | General prompt rubric (overall and 4 dimensions) | age<=median |  | supporting |  |  |  |  | 0.400*** | 0.126 |  | Table A7, panel B. General rubric, col Measure 3 (4), row Treatment (age≤median) |
| T1 | T1 | C | General prompt rubric (overall and 4 dimensions) | age<=median |  | supporting |  |  |  |  | 0.348*** | 0.122 |  | Table A7, panel B. General rubric, col Measure 4 (5), row Treatment (age≤median) |
| T1 | C |  | General prompt rubric (overall and 4 dimensions) | age>median |  | reference | ✓ |  | 3.081 |  |  |  |  | Table A7, panel B. General rubric, col Overall (1), row Treatment (age>median) |
| T1 | T1 | C | General prompt rubric (overall and 4 dimensions) | age>median |  | main | ✓ |  |  |  | 0.655 | 0.158 |  | Table A7, panel B. General rubric, col Overall (1), row Treatment (age>median) |
| T1 | T1 | C | General prompt rubric (overall and 4 dimensions) | age>median |  | supporting |  |  |  |  | 0.337 | 0.147 |  | Table A7, panel B. General rubric, col Measure 1 (2), row Treatment (age>median) |
| T1 | T1 | C | General prompt rubric (overall and 4 dimensions) | age>median |  | supporting |  |  |  |  | 0.617 | 0.155 |  | Table A7, panel B. General rubric, col Measure 2 (3), row Treatment (age>median) |
| T1 | T1 | C | General prompt rubric (overall and 4 dimensions) | age>median |  | supporting |  |  |  |  | 0.804 | 0.183 |  | Table A7, panel B. General rubric, col Measure 3 (4), row Treatment (age>median) |
| T1 | T1 | C | General prompt rubric (overall and 4 dimensions) | age>median |  | supporting |  |  |  |  | 0.840 | 0.187 |  | Table A7, panel B. General rubric, col Measure 4 (5), row Treatment (age>median) |
| T1 | C |  | General prompt rubric (overall and 4 dimensions) | age>median vs age<=median |  | reference | ✓ |  |  |  |  |  |  | Table A7, panel B. General rubric, col Overall (1), row Treatment×Age above median |
| T1 | T1 | C | General prompt rubric (overall and 4 dimensions) | age>median vs age<=median |  | main | ✓ |  |  |  | 0.405** | 0.181 |  | Table A7, panel B. General rubric, col Overall (1), row Treatment×Age above median |
| T1 | T1 | C | General prompt rubric (overall and 4 dimensions) | age>median vs age<=median |  | supporting |  |  |  |  | 0.247 | 0.168 |  | Table A7, panel B. General rubric, col Measure 1 (2), row Treatment×Age above median |
| T1 | T1 | C | General prompt rubric (overall and 4 dimensions) | age>median vs age<=median |  | supporting |  |  |  |  | 0.453** | 0.18 |  | Table A7, panel B. General rubric, col Measure 2 (3), row Treatment×Age above median |
| T1 | T1 | C | General prompt rubric (overall and 4 dimensions) | age>median vs age<=median |  | supporting |  |  |  |  | 0.404* | 0.212 |  | Table A7, panel B. General rubric, col Measure 3 (4), row Treatment×Age above median |
| T1 | T1 | C | General prompt rubric (overall and 4 dimensions) | age>median vs age<=median |  | supporting |  |  |  |  | 0.492** | 0.212 |  | Table A7, panel B. General rubric, col Measure 4 (5), row Treatment×Age above median |

### Checks: 47 failing, 562 warnings

- **fail** `tasks[0].arms[1].control_type` quote_not_found: quote not found in the PDF text (p. 4): "Treatment schools received a one-day, in-person training... along with a Microsoft Copilot license"
- **fail** `tasks[0].arms[1].arm_description` quote_not_found: quote not found in the PDF text (p. 4): "Treatment schools received a one-day, in-person training... along with a Microsoft Copilot license"
- **fail** `tasks[0].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 5): "a general-purpose AI tool does not provide a fixed instructional sequence. Its output depends on the quality of the inst"
- **fail** `tasks[0].arms[2].is_agentic` quote_not_found: quote not found in the PDF text (p. 5): "a general-purpose AI tool does not provide a fixed instructional sequence. Its output depends on the quality of the inst"
- **fail** `tasks[0].arms[3].is_agentic` quote_not_found: quote not found in the PDF text (p. 5): "a general-purpose AI tool does not provide a fixed instructional sequence. Its output depends on the quality of the inst"
- **fail** `tasks[0].arms[4].is_agentic` quote_not_found: quote not found in the PDF text (p. 5): "a general-purpose AI tool does not provide a fixed instructional sequence. Its output depends on the quality of the inst"
- **fail** `tasks[0].arms[5].is_agentic` quote_not_found: quote not found in the PDF text (p. 5): "a general-purpose AI tool does not provide a fixed instructional sequence. Its output depends on the quality of the inst"
- **fail** `study.period_end_year` number_not_in_quote: period_end_year = 2025 does not appear in its quote
- **fail** `tasks[0].results[114].stats:mean` number_not_in_quote: mean = 3.197 does not appear in its quote
- **fail** `tasks[0].results[115].effect:se` number_not_in_quote: se = 0.071 does not appear in its quote
- **fail** `tasks[0].results[120].stats:mean` number_not_in_quote: mean = 3.374 does not appear in its quote
- **fail** `tasks[0].results[121].effect:se` number_not_in_quote: se = 0.086 does not appear in its quote
- **fail** `tasks[0].results[192].stats:mean` number_not_in_quote: mean = 0.654 does not appear in its quote
- **fail** `tasks[0].results[223].stats:mean` number_not_in_quote: mean = 3.366 does not appear in its quote
- **fail** `tasks[0].results[229].stats:mean` number_not_in_quote: mean = 2.929 does not appear in its quote
- **fail** `tasks[0].results[241].stats:mean` number_not_in_quote: mean = 3.568 does not appear in its quote
- **fail** `tasks[0].results[247].stats:mean` number_not_in_quote: mean = 3.081 does not appear in its quote
- **fail** `tasks[0].results[44]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[45]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[46]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[47]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[48]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[49]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[52]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[53]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[54]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[55]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[56]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[57]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[59]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[60]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[61]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[62]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[63]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[64]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[66]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[67]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[68]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[69]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[70]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[71]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[73]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[74]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[75]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[76]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[77]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[78]` duplicate_main: a second main row for the same estimand
- **warn** `tasks[0].results[79].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[79].effect:se` number_on_page_not_in_quote: se = 0.037 is on the cited page but not in the quote
- **warn** `tasks[0].results[80].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[80].effect:se` number_on_page_not_in_quote: se = 0.041 is on the cited page but not in the quote
- **warn** `tasks[0].results[81].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[81].effect:se` number_on_page_not_in_quote: se = 0.041 is on the cited page but not in the quote
- **warn** `tasks[0].results[82].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[82].effect:se` number_on_page_not_in_quote: se = 0.043 is on the cited page but not in the quote
- **warn** `tasks[0].results[83].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[83].effect:se` number_on_page_not_in_quote: se = 0.044 is on the cited page but not in the quote
- **warn** `tasks[0].results[84].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[84].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[0].results[85].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[85].effect:se` number_on_page_not_in_quote: se = 0.039 is on the cited page but not in the quote
- **warn** `tasks[0].results[86].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[86].effect:se` number_on_page_not_in_quote: se = 7.524 is on the cited page but not in the quote
- **warn** `tasks[0].results[87].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[87].effect:se` number_on_page_not_in_quote: se = 7.024 is on the cited page but not in the quote
- **warn** `tasks[0].results[88].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[88].effect:se` number_on_page_not_in_quote: se = 7.607 is on the cited page but not in the quote
- **warn** `tasks[0].results[89].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[89].effect:se` number_on_page_not_in_quote: se = 9.665 is on the cited page but not in the quote
- **warn** `tasks[0].results[90].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[90].effect:se` number_on_page_not_in_quote: se = 9.082 is on the cited page but not in the quote
- **warn** `tasks[0].results[91].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[91].effect:se` number_on_page_not_in_quote: se = 8.962 is on the cited page but not in the quote
- **warn** `tasks[0].results[92].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[92].effect:se` number_on_page_not_in_quote: se = 6.979 is on the cited page but not in the quote
- **warn** `tasks[0].results[93].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[93].effect:se` number_on_page_not_in_quote: se = 8.14 is on the cited page but not in the quote
- **warn** `tasks[0].results[94].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[94].effect:se` number_on_page_not_in_quote: se = 6.786 is on the cited page but not in the quote
- **warn** `tasks[0].results[95].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[95].effect:se` number_on_page_not_in_quote: se = 7.382 is on the cited page but not in the quote
- **warn** `tasks[0].results[96].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[96].effect:se` number_on_page_not_in_quote: se = 10.122 is on the cited page but not in the quote
- **warn** `tasks[0].results[97].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[97].effect:se` number_on_page_not_in_quote: se = 9.71 is on the cited page but not in the quote
- **warn** `tasks[0].results[98].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[98].effect:se` number_on_page_not_in_quote: se = 9.096 is on the cited page but not in the quote
- **warn** `tasks[0].results[99].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[99].effect:se` number_on_page_not_in_quote: se = 5.201 is on the cited page but not in the quote
- **warn** `tasks[0].results[100].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[100].effect:se` number_on_page_not_in_quote: se = 9.067 is on the cited page but not in the quote
- **warn** `tasks[0].results[101].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[101].effect:se` number_on_page_not_in_quote: se = 7.392 is on the cited page but not in the quote
- **warn** `tasks[0].results[102].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[102].effect:se` number_on_page_not_in_quote: se = 7.625 is on the cited page but not in the quote
- **warn** `tasks[0].results[103].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[103].effect:se` number_on_page_not_in_quote: se = 10.386 is on the cited page but not in the quote
- **warn** `tasks[0].results[104].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[104].effect:se` number_on_page_not_in_quote: se = 10.157 is on the cited page but not in the quote
- **warn** `tasks[0].results[105].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[105].effect:se` number_on_page_not_in_quote: se = 9.618 is on the cited page but not in the quote
- **warn** `tasks[0].results[106].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[106].effect:se` number_on_page_not_in_quote: se = 5.358 is on the cited page but not in the quote
- **warn** `tasks[0].results[107].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[107].effect:se` number_on_page_not_in_quote: se = 7.139 is on the cited page but not in the quote
- **warn** `tasks[0].results[108].effect:n_obs` number_on_page_not_in_quote: n_obs = 607 is on the cited page but not in the quote
- **warn** `tasks[0].results[108].effect:se` number_on_page_not_in_quote: se = 6.516 is on the cited page but not in the quote
- …
