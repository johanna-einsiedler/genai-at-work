# Split extraction, a trial — Task Expansion with Generative AI: Experimental Evidence on Middle-Skilled, Early-Career Workers (d1205a48b31d)

Four passes run 2026-12-01 00:21 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 1,568,387 input and 548,842 output tokens, about $9.72. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Application Development tasks | Apprentices complete a baseline task, one within-curriculum task, and two beyond-curriculum tasks related to software engineering. | Application Development final-year IT apprentices | p. 10 ✓ “The Application Development subsample completed tasks covering algorithmic problem-solving, software architecture, and machine learning” |
| T2 | System Integration tasks | Apprentices complete a baseline task, one within-curriculum task, and two beyond-curriculum tasks related to network engineering. | System Integration final-year IT apprentices | p. 10 ✓ “the System Integration subsample completed tasks covering subnet planning, IT security architecture, and hybrid cloud migration” |
| T3 | Pooled IT tasks | pooled over T1, T2. Apprentices complete occupation-specific tasks within and beyond their curriculum. | Final-year IT apprentices | p. 1 ✓ “After completing a common pre-treatment baseline task, apprentices solve three occupation-specific tasks: one within the apprenticeship curriculum and two deliberately beyond it” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3 | yes | no_ai_concurrent | Control (No internet) | Assigned to complete tasks without internet access (and without AI). | Control-group apprentices | 326 | p. 7 ✓ “Observations 673 347 326 673” | p. 8 ✓ “control-group apprentices were assigned to complete the same tasks without internet access.” |
| T1 | T1, T2, T3 |  |  | Treatment (ChatGPT access) | Given unrestricted access to individual ChatGPT Pro accounts and the broader internet. | Treatment-group apprentices | 347 | p. 7 ✓ “Observations 673 347 326 673” | p. 8 ✓ “Treatment-group apprentices were given unrestricted access to individual ChatGPT Pro accounts and the broader internet” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Share of points achieved | share | up | performance | rating | productivity_quality | output | Evaluated using task-specific scoring rubrics and reference solutions, graded criterion-by-criterion. | p. 12 ✓ “task productivity, measured as (i) the share of points achieved on a task” |
| O2 | Points per minute | points per minute | up | performance | throughput | productivity_time | worker | Calculated by dividing task scores by task completion time recorded by the survey tool. | p. 13 ✓ “Points per minute were calculated by dividing task scores by task completion time” |
| O3 | Extensive margin: Gave an answer | indicator | up | performance | completion_share | productivity_time | worker | An indicator equal to one if the participant gave a substantive answer. | p. 17 ✓ “Outcome is an indicator equal to one if the participant gave an answer on the respective task.” |
| O4 | Intensive margin: Share of points (if answer given) | share | up | performance | rating | productivity_quality | output | Share of points achieved evaluated on the restricted sample of participants who submitted an answer. | p. 2 ✓ “Among apprentices who submit an answer, those with AI access also achieve higher scores across all post-treatment tasks.” |
| O5 | Comprehension questions answered correctly | share | up | performance | pass_rate | productivity_quality | worker | Multiple-choice comprehension questions covering the core concepts of the task, scored against an answer key. | p. 19 ✓ “comprehension, measured as the share of comprehension questions answered correctly after each task.” |
| O6 | Task enjoyment | standardized score | up | subjective |  | secondary_outcome | worker | Reported subjective task experience on a five-point Likert scale, standardized using the control-group mean. | p. 14 ✓ “we focus on two measures: task enjoyment (“I enjoyed working on this task”)” |
| O7 | Task frustration | standardized score | down | subjective |  | secondary_outcome | worker | Reported subjective task experience on a five-point Likert scale, standardized using the control-group mean. | p. 14 ✓ “and frustration (“The task was frustrating”).” |
| O8 | Task boredom | standardized score | down | subjective |  | secondary_outcome | worker | Reported subjective task experience on a five-point Likert scale, standardized using the control-group mean. | p. 83 ✓ “Outcome is apprentices’ agreement with the statement “I found the task boring”” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | Within | ai_vs_no_ai |  | Figure 1, Table A.4 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, at Within. | p. 16 ✓ “Outcome is the share of points achieved on each task.” |
| E2 | T1 | T1 vs C | O1 | full sample | Beyond 1 | ai_vs_no_ai |  | Figure 1, Table A.4 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, at Beyond 1. | p. 16 ✓ “Outcome is the share of points achieved on each task.” |
| E3 | T1 | T1 vs C | O1 | full sample | Beyond 2 | ai_vs_no_ai |  | Figure 1, Table A.4 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, at Beyond 2. | p. 16 ✓ “Outcome is the share of points achieved on each task.” |
| E4 | T1 | T1 vs C | O2 | full sample | Within | ai_vs_no_ai |  | Figure 2, Table A.7 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, at Within. | p. 18 ✓ “Outcome is the number of points achieved per minute spent on the task.” |
| E5 | T1 | T1 vs C | O2 | full sample | Beyond 1 | ai_vs_no_ai |  | Figure 2, Table A.7 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, at Beyond 1. | p. 18 ✓ “Outcome is the number of points achieved per minute spent on the task.” |
| E6 | T1 | T1 vs C | O2 | full sample | Beyond 2 | ai_vs_no_ai |  | Figure 2, Table A.7 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, at Beyond 2. | p. 18 ✓ “Outcome is the number of points achieved per minute spent on the task.” |
| E7 | T1 | T1 vs C | O3 | full sample | Within | ai_vs_no_ai |  | Figure A.6, Table A.5 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Extensive margin: Gave an answer, at Within. | p. 17 ✓ “Outcome is an indicator equal to one if the participant gave an answer on the respective task.” |
| E8 | T1 | T1 vs C | O3 | full sample | Beyond 1 | ai_vs_no_ai |  | Figure A.6, Table A.5 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Extensive margin: Gave an answer, at Beyond 1. | p. 17 ✓ “Outcome is an indicator equal to one if the participant gave an answer on the respective task.” |
| E9 | T1 | T1 vs C | O3 | full sample | Beyond 2 | ai_vs_no_ai |  | Figure A.6, Table A.5 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Extensive margin: Gave an answer, at Beyond 2. | p. 17 ✓ “Outcome is an indicator equal to one if the participant gave an answer on the respective task.” |
| E10 | T1 | T1 vs C | O4 | full sample | Within | ai_vs_no_ai |  | Table A.6 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Intensive margin: Share of points (if answer given), at Within. | p. 41 ✓ “Treatment coefficients are from OLS regressions of the outcome on the treatment indicator” |
| E11 | T1 | T1 vs C | O4 | full sample | Beyond 1 | ai_vs_no_ai |  | Table A.6 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Intensive margin: Share of points (if answer given), at Beyond 1. | p. 41 ✓ “Treatment coefficients are from OLS regressions of the outcome on the treatment indicator” |
| E12 | T1 | T1 vs C | O4 | full sample | Beyond 2 | ai_vs_no_ai |  | Table A.6 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Intensive margin: Share of points (if answer given), at Beyond 2. | p. 41 ✓ “Treatment coefficients are from OLS regressions of the outcome on the treatment indicator” |
| E13 | T1 | T1 vs C | O5 | full sample | Within | ai_vs_no_ai |  | Figure 3, Table A.9 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, at Within. | p. 19 ✓ “Outcome is the share of comprehension questions answered correctly after each task.” |
| E14 | T1 | T1 vs C | O5 | full sample | Beyond 1 | ai_vs_no_ai |  | Figure 3, Table A.9 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, at Beyond 1. | p. 19 ✓ “Outcome is the share of comprehension questions answered correctly after each task.” |
| E15 | T1 | T1 vs C | O5 | full sample | Beyond 2 | ai_vs_no_ai |  | Figure 3, Table A.9 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, at Beyond 2. | p. 19 ✓ “Outcome is the share of comprehension questions answered correctly after each task.” |
| E16 | T1 | T1 vs C | O6 | full sample | Within | ai_vs_no_ai |  | Table A.12 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Task enjoyment, at Within. | p. 48 ✓ “Outcome is apprentices’ agreement with the statement “Working on the task was fun” (Likert scale)” |
| E17 | T1 | T1 vs C | O6 | full sample | Beyond 1 | ai_vs_no_ai |  | Table A.12 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Task enjoyment, at Beyond 1. | p. 48 ✓ “Outcome is apprentices’ agreement with the statement “Working on the task was fun” (Likert scale)” |
| E18 | T1 | T1 vs C | O6 | full sample | Beyond 2 | ai_vs_no_ai |  | Table A.12 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Task enjoyment, at Beyond 2. | p. 48 ✓ “Outcome is apprentices’ agreement with the statement “Working on the task was fun” (Likert scale)” |
| E19 | T1 | T1 vs C | O7 | full sample | Within | ai_vs_no_ai |  | Table A.13 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Task frustration, at Within. | p. 49 ✓ “Outcome is apprentices’ agreement with the statement “The task was frustrating” (Likert scale)” |
| E20 | T1 | T1 vs C | O7 | full sample | Beyond 1 | ai_vs_no_ai |  | Table A.13 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Task frustration, at Beyond 1. | p. 49 ✓ “Outcome is apprentices’ agreement with the statement “The task was frustrating” (Likert scale)” |
| E21 | T1 | T1 vs C | O7 | full sample | Beyond 2 | ai_vs_no_ai |  | Table A.13 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Task frustration, at Beyond 2. | p. 49 ✓ “Outcome is apprentices’ agreement with the statement “The task was frustrating” (Likert scale)” |
| E22 | T1 | T1 vs C | O8 | full sample | Within | ai_vs_no_ai |  | Table E.1 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Task boredom, at Within. | p. 83 ✓ “Outcome is apprentices’ agreement with the statement “I found the task boring” (Likert scale)” |
| E23 | T1 | T1 vs C | O8 | full sample | Beyond 1 | ai_vs_no_ai |  | Table E.1 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Task boredom, at Beyond 1. | p. 83 ✓ “Outcome is apprentices’ agreement with the statement “I found the task boring” (Likert scale)” |
| E24 | T1 | T1 vs C | O8 | full sample | Beyond 2 | ai_vs_no_ai |  | Table E.1 | In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Task boredom, at Beyond 2. | p. 83 ✓ “Outcome is apprentices’ agreement with the statement “I found the task boring” (Likert scale)” |
| E25 | T2 | T1 vs C | O1 | full sample | Within | ai_vs_no_ai |  | Figure 1, Table A.4 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, at Within. | p. 16 ✓ “Outcome is the share of points achieved on each task.” |
| E26 | T2 | T1 vs C | O1 | full sample | Beyond 1 | ai_vs_no_ai |  | Figure 1, Table A.4 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, at Beyond 1. | p. 16 ✓ “Outcome is the share of points achieved on each task.” |
| E27 | T2 | T1 vs C | O1 | full sample | Beyond 2 | ai_vs_no_ai |  | Figure 1, Table A.4 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, at Beyond 2. | p. 16 ✓ “Outcome is the share of points achieved on each task.” |
| E28 | T2 | T1 vs C | O2 | full sample | Within | ai_vs_no_ai |  | Figure 2, Table A.7 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, at Within. | p. 18 ✓ “Outcome is the number of points achieved per minute spent on the task.” |
| E29 | T2 | T1 vs C | O2 | full sample | Beyond 1 | ai_vs_no_ai |  | Figure 2, Table A.7 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, at Beyond 1. | p. 18 ✓ “Outcome is the number of points achieved per minute spent on the task.” |
| E30 | T2 | T1 vs C | O2 | full sample | Beyond 2 | ai_vs_no_ai |  | Figure 2, Table A.7 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, at Beyond 2. | p. 18 ✓ “Outcome is the number of points achieved per minute spent on the task.” |
| E31 | T2 | T1 vs C | O3 | full sample | Within | ai_vs_no_ai |  | Figure A.6, Table A.5 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Extensive margin: Gave an answer, at Within. | p. 17 ✓ “Outcome is an indicator equal to one if the participant gave an answer on the respective task.” |
| E32 | T2 | T1 vs C | O3 | full sample | Beyond 1 | ai_vs_no_ai |  | Figure A.6, Table A.5 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Extensive margin: Gave an answer, at Beyond 1. | p. 17 ✓ “Outcome is an indicator equal to one if the participant gave an answer on the respective task.” |
| E33 | T2 | T1 vs C | O3 | full sample | Beyond 2 | ai_vs_no_ai |  | Figure A.6, Table A.5 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Extensive margin: Gave an answer, at Beyond 2. | p. 17 ✓ “Outcome is an indicator equal to one if the participant gave an answer on the respective task.” |
| E34 | T2 | T1 vs C | O4 | full sample | Within | ai_vs_no_ai |  | Table A.6 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Intensive margin: Share of points (if answer given), at Within. | p. 41 ✓ “Treatment coefficients are from OLS regressions of the outcome on the treatment indicator” |
| E35 | T2 | T1 vs C | O4 | full sample | Beyond 1 | ai_vs_no_ai |  | Table A.6 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Intensive margin: Share of points (if answer given), at Beyond 1. | p. 41 ✓ “Treatment coefficients are from OLS regressions of the outcome on the treatment indicator” |
| E36 | T2 | T1 vs C | O4 | full sample | Beyond 2 | ai_vs_no_ai |  | Table A.6 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Intensive margin: Share of points (if answer given), at Beyond 2. | p. 41 ✓ “Treatment coefficients are from OLS regressions of the outcome on the treatment indicator” |
| E37 | T2 | T1 vs C | O5 | full sample | Within | ai_vs_no_ai |  | Figure 3, Table A.9 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, at Within. | p. 19 ✓ “Outcome is the share of comprehension questions answered correctly after each task.” |
| E38 | T2 | T1 vs C | O5 | full sample | Beyond 1 | ai_vs_no_ai |  | Figure 3, Table A.9 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, at Beyond 1. | p. 19 ✓ “Outcome is the share of comprehension questions answered correctly after each task.” |
| E39 | T2 | T1 vs C | O5 | full sample | Beyond 2 | ai_vs_no_ai |  | Figure 3, Table A.9 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, at Beyond 2. | p. 19 ✓ “Outcome is the share of comprehension questions answered correctly after each task.” |
| E40 | T2 | T1 vs C | O6 | full sample | Within | ai_vs_no_ai |  | Table A.12 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Task enjoyment, at Within. | p. 48 ✓ “Outcome is apprentices’ agreement with the statement “Working on the task was fun” (Likert scale)” |
| E41 | T2 | T1 vs C | O6 | full sample | Beyond 1 | ai_vs_no_ai |  | Table A.12 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Task enjoyment, at Beyond 1. | p. 48 ✓ “Outcome is apprentices’ agreement with the statement “Working on the task was fun” (Likert scale)” |
| E42 | T2 | T1 vs C | O6 | full sample | Beyond 2 | ai_vs_no_ai |  | Table A.12 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Task enjoyment, at Beyond 2. | p. 48 ✓ “Outcome is apprentices’ agreement with the statement “Working on the task was fun” (Likert scale)” |
| E43 | T2 | T1 vs C | O7 | full sample | Within | ai_vs_no_ai |  | Table A.13 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Task frustration, at Within. | p. 49 ✓ “Outcome is apprentices’ agreement with the statement “The task was frustrating” (Likert scale)” |
| E44 | T2 | T1 vs C | O7 | full sample | Beyond 1 | ai_vs_no_ai |  | Table A.13 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Task frustration, at Beyond 1. | p. 49 ✓ “Outcome is apprentices’ agreement with the statement “The task was frustrating” (Likert scale)” |
| E45 | T2 | T1 vs C | O7 | full sample | Beyond 2 | ai_vs_no_ai |  | Table A.13 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Task frustration, at Beyond 2. | p. 49 ✓ “Outcome is apprentices’ agreement with the statement “The task was frustrating” (Likert scale)” |
| E46 | T2 | T1 vs C | O8 | full sample | Within | ai_vs_no_ai |  | Table E.1 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Task boredom, at Within. | p. 83 ✓ “Outcome is apprentices’ agreement with the statement “I found the task boring” (Likert scale)” |
| E47 | T2 | T1 vs C | O8 | full sample | Beyond 1 | ai_vs_no_ai |  | Table E.1 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Task boredom, at Beyond 1. | p. 83 ✓ “Outcome is apprentices’ agreement with the statement “I found the task boring” (Likert scale)” |
| E48 | T2 | T1 vs C | O8 | full sample | Beyond 2 | ai_vs_no_ai |  | Table E.1 | In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Task boredom, at Beyond 2. | p. 83 ✓ “Outcome is apprentices’ agreement with the statement “I found the task boring” (Likert scale)” |
| E49 | T3 | T1 vs C | O1 | full sample | Within | ai_vs_no_ai |  | Figure 1, Table A.4 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, at Within. | p. 16 ✓ “Outcome is the share of points achieved on each task.” |
| E50 | T3 | T1 vs C | O1 | full sample | Beyond 1 | ai_vs_no_ai |  | Figure 1, Table A.4 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, at Beyond 1. | p. 16 ✓ “Outcome is the share of points achieved on each task.” |
| E51 | T3 | T1 vs C | O1 | full sample | Beyond 2 | ai_vs_no_ai |  | Figure 1, Table A.4 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, at Beyond 2. | p. 16 ✓ “Outcome is the share of points achieved on each task.” |
| E52 | T3 | T1 vs C | O2 | full sample | Within | ai_vs_no_ai |  | Figure 2, Table A.7 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, at Within. | p. 18 ✓ “Outcome is the number of points achieved per minute spent on the task.” |
| E53 | T3 | T1 vs C | O2 | full sample | Beyond 1 | ai_vs_no_ai |  | Figure 2, Table A.7 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, at Beyond 1. | p. 18 ✓ “Outcome is the number of points achieved per minute spent on the task.” |
| E54 | T3 | T1 vs C | O2 | full sample | Beyond 2 | ai_vs_no_ai |  | Figure 2, Table A.7 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, at Beyond 2. | p. 18 ✓ “Outcome is the number of points achieved per minute spent on the task.” |
| E55 | T3 | T1 vs C | O3 | full sample | Within | ai_vs_no_ai |  | Figure A.6, Table A.5 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Extensive margin: Gave an answer, at Within. | p. 17 ✓ “Outcome is an indicator equal to one if the participant gave an answer on the respective task.” |
| E56 | T3 | T1 vs C | O3 | full sample | Beyond 1 | ai_vs_no_ai |  | Figure A.6, Table A.5 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Extensive margin: Gave an answer, at Beyond 1. | p. 17 ✓ “Outcome is an indicator equal to one if the participant gave an answer on the respective task.” |
| E57 | T3 | T1 vs C | O3 | full sample | Beyond 2 | ai_vs_no_ai |  | Figure A.6, Table A.5 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Extensive margin: Gave an answer, at Beyond 2. | p. 17 ✓ “Outcome is an indicator equal to one if the participant gave an answer on the respective task.” |
| E58 | T3 | T1 vs C | O4 | full sample | Within | ai_vs_no_ai |  | Table A.6 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Intensive margin: Share of points (if answer given), at Within. | p. 41 ✓ “Treatment coefficients are from OLS regressions of the outcome on the treatment indicator” |
| E59 | T3 | T1 vs C | O4 | full sample | Beyond 1 | ai_vs_no_ai |  | Table A.6 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Intensive margin: Share of points (if answer given), at Beyond 1. | p. 41 ✓ “Treatment coefficients are from OLS regressions of the outcome on the treatment indicator” |
| E60 | T3 | T1 vs C | O4 | full sample | Beyond 2 | ai_vs_no_ai |  | Table A.6 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Intensive margin: Share of points (if answer given), at Beyond 2. | p. 41 ✓ “Treatment coefficients are from OLS regressions of the outcome on the treatment indicator” |
| E61 | T3 | T1 vs C | O5 | full sample | Within | ai_vs_no_ai |  | Figure 3, Table A.9 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, at Within. | p. 19 ✓ “Outcome is the share of comprehension questions answered correctly after each task.” |
| E62 | T3 | T1 vs C | O5 | full sample | Beyond 1 | ai_vs_no_ai |  | Figure 3, Table A.9 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, at Beyond 1. | p. 19 ✓ “Outcome is the share of comprehension questions answered correctly after each task.” |
| E63 | T3 | T1 vs C | O5 | full sample | Beyond 2 | ai_vs_no_ai |  | Figure 3, Table A.9 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, at Beyond 2. | p. 19 ✓ “Outcome is the share of comprehension questions answered correctly after each task.” |
| E64 | T3 | T1 vs C | O6 | full sample | Within | ai_vs_no_ai |  | Table A.12 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Task enjoyment, at Within. | p. 48 ✓ “Outcome is apprentices’ agreement with the statement “Working on the task was fun” (Likert scale)” |
| E65 | T3 | T1 vs C | O6 | full sample | Beyond 1 | ai_vs_no_ai |  | Table A.12 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Task enjoyment, at Beyond 1. | p. 48 ✓ “Outcome is apprentices’ agreement with the statement “Working on the task was fun” (Likert scale)” |
| E66 | T3 | T1 vs C | O6 | full sample | Beyond 2 | ai_vs_no_ai |  | Table A.12 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Task enjoyment, at Beyond 2. | p. 48 ✓ “Outcome is apprentices’ agreement with the statement “Working on the task was fun” (Likert scale)” |
| E67 | T3 | T1 vs C | O7 | full sample | Within | ai_vs_no_ai |  | Table A.13 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Task frustration, at Within. | p. 49 ✓ “Outcome is apprentices’ agreement with the statement “The task was frustrating” (Likert scale)” |
| E68 | T3 | T1 vs C | O7 | full sample | Beyond 1 | ai_vs_no_ai |  | Table A.13 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Task frustration, at Beyond 1. | p. 49 ✓ “Outcome is apprentices’ agreement with the statement “The task was frustrating” (Likert scale)” |
| E69 | T3 | T1 vs C | O7 | full sample | Beyond 2 | ai_vs_no_ai |  | Table A.13 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Task frustration, at Beyond 2. | p. 49 ✓ “Outcome is apprentices’ agreement with the statement “The task was frustrating” (Likert scale)” |
| E70 | T3 | T1 vs C | O8 | full sample | Within | ai_vs_no_ai |  | Table E.1 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Task boredom, at Within. | p. 83 ✓ “Outcome is apprentices’ agreement with the statement “I found the task boring” (Likert scale)” |
| E71 | T3 | T1 vs C | O8 | full sample | Beyond 1 | ai_vs_no_ai |  | Table E.1 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Task boredom, at Beyond 1. | p. 83 ✓ “Outcome is apprentices’ agreement with the statement “I found the task boring” (Likert scale)” |
| E72 | T3 | T1 vs C | O8 | full sample | Beyond 2 | ai_vs_no_ai |  | Table E.1 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Task boredom, at Beyond 2. | p. 83 ✓ “Outcome is apprentices’ agreement with the statement “I found the task boring” (Likert scale)” |
| E73 | T3 | T1 vs C | O1 | Below-median AI literacy | Within | ai_vs_no_ai |  | Table 3 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median AI literacy, at Within. | p. 21 ✓ “Table 3 reports treatment effects separately for apprentices with below- and above-median AI literacy.” |
| E74 | T3 | T1 vs C | O1 | Below-median AI literacy | Beyond 1 | ai_vs_no_ai |  | Table 3 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median AI literacy, at Beyond 1. | p. 21 ✓ “Table 3 reports treatment effects separately for apprentices with below- and above-median AI literacy.” |
| E75 | T3 | T1 vs C | O1 | Below-median AI literacy | Beyond 2 | ai_vs_no_ai |  | Table 3 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median AI literacy, at Beyond 2. | p. 21 ✓ “Table 3 reports treatment effects separately for apprentices with below- and above-median AI literacy.” |
| E76 | T3 | T1 vs C | O1 | Above-median AI literacy | Within | ai_vs_no_ai |  | Table 3 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median AI literacy, at Within. | p. 21 ✓ “Table 3 reports treatment effects separately for apprentices with below- and above-median AI literacy.” |
| E77 | T3 | T1 vs C | O1 | Above-median AI literacy | Beyond 1 | ai_vs_no_ai |  | Table 3 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median AI literacy, at Beyond 1. | p. 21 ✓ “Table 3 reports treatment effects separately for apprentices with below- and above-median AI literacy.” |
| E78 | T3 | T1 vs C | O1 | Above-median AI literacy | Beyond 2 | ai_vs_no_ai |  | Table 3 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median AI literacy, at Beyond 2. | p. 21 ✓ “Table 3 reports treatment effects separately for apprentices with below- and above-median AI literacy.” |
| E79 | T3 | T1 vs C | O1 | Above-median vs below-median AI literacy | Within | interaction |  | Table 3 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median vs below-median AI literacy, at Within. | p. 21 ✓ “However, the gains are larger for apprentices with above-median AI literacy. This difference is most pronounced on the Within task” |
| E80 | T3 | T1 vs C | O1 | Above-median vs below-median AI literacy | Beyond 1 | interaction |  | Table 3 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median vs below-median AI literacy, at Beyond 1. | p. 21 ✓ “However, the gains are larger for apprentices with above-median AI literacy. This difference is most pronounced on the Within task” |
| E81 | T3 | T1 vs C | O1 | Above-median vs below-median AI literacy | Beyond 2 | interaction |  | Table 3 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median vs below-median AI literacy, at Beyond 2. | p. 21 ✓ “However, the gains are larger for apprentices with above-median AI literacy. This difference is most pronounced on the Within task” |
| E82 | T3 | T1 vs C | O1 | Lower pre-apprenticeship education | Within | ai_vs_no_ai |  | Table A.17 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Lower pre-apprenticeship education, at Within. | p. 22 ✓ “the treatment effect is 32 percentage points for apprentices without a university-of-applied-sciences entrance qualification” |
| E83 | T3 | T1 vs C | O1 | Lower pre-apprenticeship education | Beyond 1 | ai_vs_no_ai |  | Table A.17 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Lower pre-apprenticeship education, at Beyond 1. | p. 22 ✓ “the treatment effect is 32 percentage points for apprentices without a university-of-applied-sciences entrance qualification” |
| E84 | T3 | T1 vs C | O1 | Lower pre-apprenticeship education | Beyond 2 | ai_vs_no_ai |  | Table A.17 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Lower pre-apprenticeship education, at Beyond 2. | p. 22 ✓ “the treatment effect is 32 percentage points for apprentices without a university-of-applied-sciences entrance qualification” |
| E85 | T3 | T1 vs C | O1 | Higher pre-apprenticeship education | Within | ai_vs_no_ai |  | Table A.17 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Higher pre-apprenticeship education, at Within. | p. 22 ✓ “compared with 24 percentage points for those with this qualification, a difference of 8 percentage points that is statistically significant” |
| E86 | T3 | T1 vs C | O1 | Higher pre-apprenticeship education | Beyond 1 | ai_vs_no_ai |  | Table A.17 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Higher pre-apprenticeship education, at Beyond 1. | p. 22 ✓ “compared with 24 percentage points for those with this qualification, a difference of 8 percentage points that is statistically significant” |
| E87 | T3 | T1 vs C | O1 | Higher pre-apprenticeship education | Beyond 2 | ai_vs_no_ai |  | Table A.17 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Higher pre-apprenticeship education, at Beyond 2. | p. 22 ✓ “compared with 24 percentage points for those with this qualification, a difference of 8 percentage points that is statistically significant” |
| E88 | T3 | T1 vs C | O1 | Higher vs lower pre-apprenticeship education | Within | interaction |  | Table A.17 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Higher vs lower pre-apprenticeship education, at Within. | p. 15 ✓ “we examine heterogeneity by pre-apprenticeship education by interacting treatment assignment with an indicator for whether the apprentice holds at least a university-of-applied-sciences entrance qualification.” |
| E89 | T3 | T1 vs C | O1 | Higher vs lower pre-apprenticeship education | Beyond 1 | interaction |  | Table A.17 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Higher vs lower pre-apprenticeship education, at Beyond 1. | p. 15 ✓ “we examine heterogeneity by pre-apprenticeship education by interacting treatment assignment with an indicator for whether the apprentice holds at least a university-of-applied-sciences entrance qualification.” |
| E90 | T3 | T1 vs C | O1 | Higher vs lower pre-apprenticeship education | Beyond 2 | interaction |  | Table A.17 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Higher vs lower pre-apprenticeship education, at Beyond 2. | p. 15 ✓ “we examine heterogeneity by pre-apprenticeship education by interacting treatment assignment with an indicator for whether the apprentice holds at least a university-of-applied-sciences entrance qualification.” |
| E91 | T3 | T1 vs C | O2 | Below-median AI literacy | Within | ai_vs_no_ai |  | Table A.15 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Below-median AI literacy, at Within. | p. 21 ✓ “Table 3 reports treatment effects separately for apprentices with below- and above-median AI literacy.” |
| E92 | T3 | T1 vs C | O2 | Below-median AI literacy | Beyond 1 | ai_vs_no_ai |  | Table A.15 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Below-median AI literacy, at Beyond 1. | p. 21 ✓ “Table 3 reports treatment effects separately for apprentices with below- and above-median AI literacy.” |
| E93 | T3 | T1 vs C | O2 | Below-median AI literacy | Beyond 2 | ai_vs_no_ai |  | Table A.15 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Below-median AI literacy, at Beyond 2. | p. 21 ✓ “Table 3 reports treatment effects separately for apprentices with below- and above-median AI literacy.” |
| E94 | T3 | T1 vs C | O2 | Above-median AI literacy | Within | ai_vs_no_ai |  | Table A.15 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Above-median AI literacy, at Within. | p. 21 ✓ “Table 3 reports treatment effects separately for apprentices with below- and above-median AI literacy.” |
| E95 | T3 | T1 vs C | O2 | Above-median AI literacy | Beyond 1 | ai_vs_no_ai |  | Table A.15 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Above-median AI literacy, at Beyond 1. | p. 21 ✓ “Table 3 reports treatment effects separately for apprentices with below- and above-median AI literacy.” |
| E96 | T3 | T1 vs C | O2 | Above-median AI literacy | Beyond 2 | ai_vs_no_ai |  | Table A.15 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Above-median AI literacy, at Beyond 2. | p. 21 ✓ “Table 3 reports treatment effects separately for apprentices with below- and above-median AI literacy.” |
| E97 | T3 | T1 vs C | O2 | Above-median vs below-median AI literacy | Within | interaction |  | Table A.15 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Above-median vs below-median AI literacy, at Within. | p. 21 ✓ “However, the gains are larger for apprentices with above-median AI literacy. This difference is most pronounced on the Within task” |
| E98 | T3 | T1 vs C | O2 | Above-median vs below-median AI literacy | Beyond 1 | interaction |  | Table A.15 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Above-median vs below-median AI literacy, at Beyond 1. | p. 21 ✓ “However, the gains are larger for apprentices with above-median AI literacy. This difference is most pronounced on the Within task” |
| E99 | T3 | T1 vs C | O2 | Above-median vs below-median AI literacy | Beyond 2 | interaction |  | Table A.15 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Above-median vs below-median AI literacy, at Beyond 2. | p. 21 ✓ “However, the gains are larger for apprentices with above-median AI literacy. This difference is most pronounced on the Within task” |
| E100 | T3 | T1 vs C | O5 | Below-median AI literacy | Within | ai_vs_no_ai |  | Table A.16 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Below-median AI literacy, at Within. | p. 21 ✓ “Table 3 reports treatment effects separately for apprentices with below- and above-median AI literacy.” |
| E101 | T3 | T1 vs C | O5 | Below-median AI literacy | Beyond 1 | ai_vs_no_ai |  | Table A.16 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Below-median AI literacy, at Beyond 1. | p. 21 ✓ “Table 3 reports treatment effects separately for apprentices with below- and above-median AI literacy.” |
| E102 | T3 | T1 vs C | O5 | Below-median AI literacy | Beyond 2 | ai_vs_no_ai |  | Table A.16 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Below-median AI literacy, at Beyond 2. | p. 21 ✓ “Table 3 reports treatment effects separately for apprentices with below- and above-median AI literacy.” |
| E103 | T3 | T1 vs C | O5 | Above-median AI literacy | Within | ai_vs_no_ai |  | Table A.16 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Above-median AI literacy, at Within. | p. 21 ✓ “Table 3 reports treatment effects separately for apprentices with below- and above-median AI literacy.” |
| E104 | T3 | T1 vs C | O5 | Above-median AI literacy | Beyond 1 | ai_vs_no_ai |  | Table A.16 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Above-median AI literacy, at Beyond 1. | p. 21 ✓ “Table 3 reports treatment effects separately for apprentices with below- and above-median AI literacy.” |
| E105 | T3 | T1 vs C | O5 | Above-median AI literacy | Beyond 2 | ai_vs_no_ai |  | Table A.16 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Above-median AI literacy, at Beyond 2. | p. 21 ✓ “Table 3 reports treatment effects separately for apprentices with below- and above-median AI literacy.” |
| E106 | T3 | T1 vs C | O5 | Above-median vs below-median AI literacy | Within | interaction |  | Table A.16 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Above-median vs below-median AI literacy, at Within. | p. 21 ✓ “However, the gains are larger for apprentices with above-median AI literacy. This difference is most pronounced on the Within task” |
| E107 | T3 | T1 vs C | O5 | Above-median vs below-median AI literacy | Beyond 1 | interaction |  | Table A.16 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Above-median vs below-median AI literacy, at Beyond 1. | p. 21 ✓ “However, the gains are larger for apprentices with above-median AI literacy. This difference is most pronounced on the Within task” |
| E108 | T3 | T1 vs C | O5 | Above-median vs below-median AI literacy | Beyond 2 | interaction |  | Table A.16 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Above-median vs below-median AI literacy, at Beyond 2. | p. 21 ✓ “However, the gains are larger for apprentices with above-median AI literacy. This difference is most pronounced on the Within task” |
| E109 | T3 | T1 vs C | O2 | Lower pre-apprenticeship education | Within | ai_vs_no_ai |  | Table A.19 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Lower pre-apprenticeship education, at Within. | p. 22 ✓ “the treatment effect is 32 percentage points for apprentices without a university-of-applied-sciences entrance qualification” |
| E110 | T3 | T1 vs C | O2 | Lower pre-apprenticeship education | Beyond 1 | ai_vs_no_ai |  | Table A.19 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Lower pre-apprenticeship education, at Beyond 1. | p. 22 ✓ “the treatment effect is 32 percentage points for apprentices without a university-of-applied-sciences entrance qualification” |
| E111 | T3 | T1 vs C | O2 | Lower pre-apprenticeship education | Beyond 2 | ai_vs_no_ai |  | Table A.19 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Lower pre-apprenticeship education, at Beyond 2. | p. 22 ✓ “the treatment effect is 32 percentage points for apprentices without a university-of-applied-sciences entrance qualification” |
| E112 | T3 | T1 vs C | O2 | Higher pre-apprenticeship education | Within | ai_vs_no_ai |  | Table A.19 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Higher pre-apprenticeship education, at Within. | p. 22 ✓ “compared with 24 percentage points for those with this qualification, a difference of 8 percentage points that is statistically significant” |
| E113 | T3 | T1 vs C | O2 | Higher pre-apprenticeship education | Beyond 1 | ai_vs_no_ai |  | Table A.19 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Higher pre-apprenticeship education, at Beyond 1. | p. 22 ✓ “compared with 24 percentage points for those with this qualification, a difference of 8 percentage points that is statistically significant” |
| E114 | T3 | T1 vs C | O2 | Higher pre-apprenticeship education | Beyond 2 | ai_vs_no_ai |  | Table A.19 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Higher pre-apprenticeship education, at Beyond 2. | p. 22 ✓ “compared with 24 percentage points for those with this qualification, a difference of 8 percentage points that is statistically significant” |
| E115 | T3 | T1 vs C | O2 | Higher vs lower pre-apprenticeship education | Within | interaction |  | Table A.19 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Higher vs lower pre-apprenticeship education, at Within. | p. 15 ✓ “we examine heterogeneity by pre-apprenticeship education by interacting treatment assignment with an indicator for whether the apprentice holds at least a university-of-applied-sciences entrance qualification.” |
| E116 | T3 | T1 vs C | O2 | Higher vs lower pre-apprenticeship education | Beyond 1 | interaction |  | Table A.19 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Higher vs lower pre-apprenticeship education, at Beyond 1. | p. 15 ✓ “we examine heterogeneity by pre-apprenticeship education by interacting treatment assignment with an indicator for whether the apprentice holds at least a university-of-applied-sciences entrance qualification.” |
| E117 | T3 | T1 vs C | O2 | Higher vs lower pre-apprenticeship education | Beyond 2 | interaction |  | Table A.19 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Higher vs lower pre-apprenticeship education, at Beyond 2. | p. 15 ✓ “we examine heterogeneity by pre-apprenticeship education by interacting treatment assignment with an indicator for whether the apprentice holds at least a university-of-applied-sciences entrance qualification.” |
| E118 | T3 | T1 vs C | O5 | Lower pre-apprenticeship education | Within | ai_vs_no_ai |  | Table A.20 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Lower pre-apprenticeship education, at Within. | p. 22 ✓ “the treatment effect is 32 percentage points for apprentices without a university-of-applied-sciences entrance qualification” |
| E119 | T3 | T1 vs C | O5 | Lower pre-apprenticeship education | Beyond 1 | ai_vs_no_ai |  | Table A.20 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Lower pre-apprenticeship education, at Beyond 1. | p. 22 ✓ “the treatment effect is 32 percentage points for apprentices without a university-of-applied-sciences entrance qualification” |
| E120 | T3 | T1 vs C | O5 | Lower pre-apprenticeship education | Beyond 2 | ai_vs_no_ai |  | Table A.20 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Lower pre-apprenticeship education, at Beyond 2. | p. 22 ✓ “the treatment effect is 32 percentage points for apprentices without a university-of-applied-sciences entrance qualification” |
| E121 | T3 | T1 vs C | O5 | Higher pre-apprenticeship education | Within | ai_vs_no_ai |  | Table A.20 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Higher pre-apprenticeship education, at Within. | p. 22 ✓ “compared with 24 percentage points for those with this qualification, a difference of 8 percentage points that is statistically significant” |
| E122 | T3 | T1 vs C | O5 | Higher pre-apprenticeship education | Beyond 1 | ai_vs_no_ai |  | Table A.20 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Higher pre-apprenticeship education, at Beyond 1. | p. 22 ✓ “compared with 24 percentage points for those with this qualification, a difference of 8 percentage points that is statistically significant” |
| E123 | T3 | T1 vs C | O5 | Higher pre-apprenticeship education | Beyond 2 | ai_vs_no_ai |  | Table A.20 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Higher pre-apprenticeship education, at Beyond 2. | p. 22 ✓ “compared with 24 percentage points for those with this qualification, a difference of 8 percentage points that is statistically significant” |
| E124 | T3 | T1 vs C | O5 | Higher vs lower pre-apprenticeship education | Within | interaction |  | Table A.20 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Higher vs lower pre-apprenticeship education, at Within. | p. 15 ✓ “we examine heterogeneity by pre-apprenticeship education by interacting treatment assignment with an indicator for whether the apprentice holds at least a university-of-applied-sciences entrance qualification.” |
| E125 | T3 | T1 vs C | O5 | Higher vs lower pre-apprenticeship education | Beyond 1 | interaction |  | Table A.20 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Higher vs lower pre-apprenticeship education, at Beyond 1. | p. 15 ✓ “we examine heterogeneity by pre-apprenticeship education by interacting treatment assignment with an indicator for whether the apprentice holds at least a university-of-applied-sciences entrance qualification.” |
| E126 | T3 | T1 vs C | O5 | Higher vs lower pre-apprenticeship education | Beyond 2 | interaction |  | Table A.20 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Higher vs lower pre-apprenticeship education, at Beyond 2. | p. 15 ✓ “we examine heterogeneity by pre-apprenticeship education by interacting treatment assignment with an indicator for whether the apprentice holds at least a university-of-applied-sciences entrance qualification.” |
| E127 | T3 | T1 vs C | O1 | Below-median: I understand how ChatGPT generates answers | Within | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I understand how ChatGPT generates answers, at Within. | p. 53 ✓ “I understand how ChatGPT generates answers.: columns: \| Baseline (1) \| Baseline (2) \| Within (3) \| Within (4)” |
| E128 | T3 | T1 vs C | O1 | Below-median: I understand how ChatGPT generates answers | Beyond 1 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I understand how ChatGPT generates answers, at Beyond 1. | p. 53 ✓ “I understand how ChatGPT generates answers.: columns: \| Baseline (1) \| Baseline (2) \| Within (3) \| Within (4)” |
| E129 | T3 | T1 vs C | O1 | Below-median: I understand how ChatGPT generates answers | Beyond 2 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I understand how ChatGPT generates answers, at Beyond 2. | p. 53 ✓ “I understand how ChatGPT generates answers.: columns: \| Baseline (1) \| Baseline (2) \| Within (3) \| Within (4)” |
| E130 | T3 | T1 vs C | O1 | Above-median: I understand how ChatGPT generates answers | Within | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I understand how ChatGPT generates answers, at Within. | p. 53 ✓ “I understand how ChatGPT generates answers.: columns: \| Baseline (1) \| Baseline (2) \| Within (3) \| Within (4)” |
| E131 | T3 | T1 vs C | O1 | Above-median: I understand how ChatGPT generates answers | Beyond 1 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I understand how ChatGPT generates answers, at Beyond 1. | p. 53 ✓ “I understand how ChatGPT generates answers.: columns: \| Baseline (1) \| Baseline (2) \| Within (3) \| Within (4)” |
| E132 | T3 | T1 vs C | O1 | Above-median: I understand how ChatGPT generates answers | Beyond 2 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I understand how ChatGPT generates answers, at Beyond 2. | p. 53 ✓ “I understand how ChatGPT generates answers.: columns: \| Baseline (1) \| Baseline (2) \| Within (3) \| Within (4)” |
| E133 | T3 | T1 vs C | O1 | Above vs below median: I understand how ChatGPT generates answers | Within | interaction |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I understand how ChatGPT generates answers, at Within. | p. 3 ✓ “The heterogeneity by AI literacy is concentrated in items capturing apprentices’ ability to use AI effectively rather than their understanding of how the technology works.” |
| E134 | T3 | T1 vs C | O1 | Above vs below median: I understand how ChatGPT generates answers | Beyond 1 | interaction |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I understand how ChatGPT generates answers, at Beyond 1. | p. 3 ✓ “The heterogeneity by AI literacy is concentrated in items capturing apprentices’ ability to use AI effectively rather than their understanding of how the technology works.” |
| E135 | T3 | T1 vs C | O1 | Above vs below median: I understand how ChatGPT generates answers | Beyond 2 | interaction |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I understand how ChatGPT generates answers, at Beyond 2. | p. 3 ✓ “The heterogeneity by AI literacy is concentrated in items capturing apprentices’ ability to use AI effectively rather than their understanding of how the technology works.” |
| E136 | T3 | T1 vs C | O1 | Below-median: I can identify errors in ChatGPT’s responses | Within | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can identify errors in ChatGPT’s responses, at Within. | p. 53 ✓ “I can identify errors in ChatGPT’s responses.: columns: \| Baseline (1) \| Baseline (2) \| Within (3)” |
| E137 | T3 | T1 vs C | O1 | Below-median: I can identify errors in ChatGPT’s responses | Beyond 1 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can identify errors in ChatGPT’s responses, at Beyond 1. | p. 53 ✓ “I can identify errors in ChatGPT’s responses.: columns: \| Baseline (1) \| Baseline (2) \| Within (3)” |
| E138 | T3 | T1 vs C | O1 | Below-median: I can identify errors in ChatGPT’s responses | Beyond 2 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can identify errors in ChatGPT’s responses, at Beyond 2. | p. 53 ✓ “I can identify errors in ChatGPT’s responses.: columns: \| Baseline (1) \| Baseline (2) \| Within (3)” |
| E139 | T3 | T1 vs C | O1 | Above-median: I can identify errors in ChatGPT’s responses | Within | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can identify errors in ChatGPT’s responses, at Within. | p. 53 ✓ “I can identify errors in ChatGPT’s responses.: columns: \| Baseline (1) \| Baseline (2) \| Within (3)” |
| E140 | T3 | T1 vs C | O1 | Above-median: I can identify errors in ChatGPT’s responses | Beyond 1 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can identify errors in ChatGPT’s responses, at Beyond 1. | p. 53 ✓ “I can identify errors in ChatGPT’s responses.: columns: \| Baseline (1) \| Baseline (2) \| Within (3)” |
| E141 | T3 | T1 vs C | O1 | Above-median: I can identify errors in ChatGPT’s responses | Beyond 2 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can identify errors in ChatGPT’s responses, at Beyond 2. | p. 53 ✓ “I can identify errors in ChatGPT’s responses.: columns: \| Baseline (1) \| Baseline (2) \| Within (3)” |
| E142 | T3 | T1 vs C | O1 | Above vs below median: I can identify errors in ChatGPT’s responses | Within | interaction |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can identify errors in ChatGPT’s responses, at Within. | p. 22 ✓ “Notably, self-reporting above-median ability to identify errors in ChatGPT responses is associated with a negative interaction effect” |
| E143 | T3 | T1 vs C | O1 | Above vs below median: I can identify errors in ChatGPT’s responses | Beyond 1 | interaction |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can identify errors in ChatGPT’s responses, at Beyond 1. | p. 22 ✓ “Notably, self-reporting above-median ability to identify errors in ChatGPT responses is associated with a negative interaction effect” |
| E144 | T3 | T1 vs C | O1 | Above vs below median: I can identify errors in ChatGPT’s responses | Beyond 2 | interaction |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can identify errors in ChatGPT’s responses, at Beyond 2. | p. 22 ✓ “Notably, self-reporting above-median ability to identify errors in ChatGPT responses is associated with a negative interaction effect” |
| E145 | T3 | T1 vs C | O1 | Below-median: I can formulate appropriate and effective questions | Within | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can formulate appropriate and effective questions, at Within. | p. 53 ✓ “I can formulate appropriate and effective questions for ChatGPT.Treatment (Below Median” |
| E146 | T3 | T1 vs C | O1 | Below-median: I can formulate appropriate and effective questions | Beyond 1 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can formulate appropriate and effective questions, at Beyond 1. | p. 53 ✓ “I can formulate appropriate and effective questions for ChatGPT.Treatment (Below Median” |
| E147 | T3 | T1 vs C | O1 | Below-median: I can formulate appropriate and effective questions | Beyond 2 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can formulate appropriate and effective questions, at Beyond 2. | p. 53 ✓ “I can formulate appropriate and effective questions for ChatGPT.Treatment (Below Median” |
| E148 | T3 | T1 vs C | O1 | Above-median: I can formulate appropriate and effective questions | Within | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can formulate appropriate and effective questions, at Within. | p. 53 ✓ “I can formulate appropriate and effective questions for ChatGPT.Treatment (Below Median” |
| E149 | T3 | T1 vs C | O1 | Above-median: I can formulate appropriate and effective questions | Beyond 1 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can formulate appropriate and effective questions, at Beyond 1. | p. 53 ✓ “I can formulate appropriate and effective questions for ChatGPT.Treatment (Below Median” |
| E150 | T3 | T1 vs C | O1 | Above-median: I can formulate appropriate and effective questions | Beyond 2 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can formulate appropriate and effective questions, at Beyond 2. | p. 53 ✓ “I can formulate appropriate and effective questions for ChatGPT.Treatment (Below Median” |
| E151 | T3 | T1 vs C | O1 | Above vs below median: I can formulate appropriate and effective questions | Within | interaction |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can formulate appropriate and effective questions, at Within. | p. 22 ✓ “as well as "I can formulate appropriate and effective questions for ChatGPT" for the Within task only.” |
| E152 | T3 | T1 vs C | O1 | Above vs below median: I can formulate appropriate and effective questions | Beyond 1 | interaction |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can formulate appropriate and effective questions, at Beyond 1. | p. 22 ✓ “as well as "I can formulate appropriate and effective questions for ChatGPT" for the Within task only.” |
| E153 | T3 | T1 vs C | O1 | Above vs below median: I can formulate appropriate and effective questions | Beyond 2 | interaction |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can formulate appropriate and effective questions, at Beyond 2. | p. 22 ✓ “as well as "I can formulate appropriate and effective questions for ChatGPT" for the Within task only.” |
| E154 | T3 | T1 vs C | O1 | Below-median: I can use ChatGPT to support my decision-making process | Within | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can use ChatGPT to support my decision-making process, at Within. | p. 53 ✓ “I can use ChatGPT to support my decision-making process.Treatment (Below Median” |
| E155 | T3 | T1 vs C | O1 | Below-median: I can use ChatGPT to support my decision-making process | Beyond 1 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can use ChatGPT to support my decision-making process, at Beyond 1. | p. 53 ✓ “I can use ChatGPT to support my decision-making process.Treatment (Below Median” |
| E156 | T3 | T1 vs C | O1 | Below-median: I can use ChatGPT to support my decision-making process | Beyond 2 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can use ChatGPT to support my decision-making process, at Beyond 2. | p. 53 ✓ “I can use ChatGPT to support my decision-making process.Treatment (Below Median” |
| E157 | T3 | T1 vs C | O1 | Above-median: I can use ChatGPT to support my decision-making process | Within | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can use ChatGPT to support my decision-making process, at Within. | p. 53 ✓ “I can use ChatGPT to support my decision-making process.Treatment (Below Median” |
| E158 | T3 | T1 vs C | O1 | Above-median: I can use ChatGPT to support my decision-making process | Beyond 1 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can use ChatGPT to support my decision-making process, at Beyond 1. | p. 53 ✓ “I can use ChatGPT to support my decision-making process.Treatment (Below Median” |
| E159 | T3 | T1 vs C | O1 | Above-median: I can use ChatGPT to support my decision-making process | Beyond 2 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can use ChatGPT to support my decision-making process, at Beyond 2. | p. 53 ✓ “I can use ChatGPT to support my decision-making process.Treatment (Below Median” |
| E160 | T3 | T1 vs C | O1 | Above vs below median: I can use ChatGPT to support my decision-making process | Within | interaction |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can use ChatGPT to support my decision-making process, at Within. | p. 22 ✓ “The interaction effect observed for the AI-literacy index is concentrated in the following three items: "I can use ChatGPT to support my decision-making process."” |
| E161 | T3 | T1 vs C | O1 | Above vs below median: I can use ChatGPT to support my decision-making process | Beyond 1 | interaction |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can use ChatGPT to support my decision-making process, at Beyond 1. | p. 22 ✓ “The interaction effect observed for the AI-literacy index is concentrated in the following three items: "I can use ChatGPT to support my decision-making process."” |
| E162 | T3 | T1 vs C | O1 | Above vs below median: I can use ChatGPT to support my decision-making process | Beyond 2 | interaction |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can use ChatGPT to support my decision-making process, at Beyond 2. | p. 22 ✓ “The interaction effect observed for the AI-literacy index is concentrated in the following three items: "I can use ChatGPT to support my decision-making process."” |
| E163 | T3 | T1 vs C | O1 | Below-median: I can use ChatGPT to work more efficiently and productively | Within | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can use ChatGPT to work more efficiently and productively, at Within. | p. 53 ✓ “I can use ChatGPT to work more efficiently and productively.Treatment (Below Median” |
| E164 | T3 | T1 vs C | O1 | Below-median: I can use ChatGPT to work more efficiently and productively | Beyond 1 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can use ChatGPT to work more efficiently and productively, at Beyond 1. | p. 53 ✓ “I can use ChatGPT to work more efficiently and productively.Treatment (Below Median” |
| E165 | T3 | T1 vs C | O1 | Below-median: I can use ChatGPT to work more efficiently and productively | Beyond 2 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can use ChatGPT to work more efficiently and productively, at Beyond 2. | p. 53 ✓ “I can use ChatGPT to work more efficiently and productively.Treatment (Below Median” |
| E166 | T3 | T1 vs C | O1 | Above-median: I can use ChatGPT to work more efficiently and productively | Within | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can use ChatGPT to work more efficiently and productively, at Within. | p. 53 ✓ “I can use ChatGPT to work more efficiently and productively.Treatment (Below Median” |
| E167 | T3 | T1 vs C | O1 | Above-median: I can use ChatGPT to work more efficiently and productively | Beyond 1 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can use ChatGPT to work more efficiently and productively, at Beyond 1. | p. 53 ✓ “I can use ChatGPT to work more efficiently and productively.Treatment (Below Median” |
| E168 | T3 | T1 vs C | O1 | Above-median: I can use ChatGPT to work more efficiently and productively | Beyond 2 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can use ChatGPT to work more efficiently and productively, at Beyond 2. | p. 53 ✓ “I can use ChatGPT to work more efficiently and productively.Treatment (Below Median” |
| E169 | T3 | T1 vs C | O1 | Above vs below median: I can use ChatGPT to work more efficiently and productively | Within | interaction |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can use ChatGPT to work more efficiently and productively, at Within. | p. 22 ✓ “"I can use ChatGPT to work more efficiently and productively." and "I can use ChatGPT to achieve my learning and education goals."” |
| E170 | T3 | T1 vs C | O1 | Above vs below median: I can use ChatGPT to work more efficiently and productively | Beyond 1 | interaction |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can use ChatGPT to work more efficiently and productively, at Beyond 1. | p. 22 ✓ “"I can use ChatGPT to work more efficiently and productively." and "I can use ChatGPT to achieve my learning and education goals."” |
| E171 | T3 | T1 vs C | O1 | Above vs below median: I can use ChatGPT to work more efficiently and productively | Beyond 2 | interaction |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can use ChatGPT to work more efficiently and productively, at Beyond 2. | p. 22 ✓ “"I can use ChatGPT to work more efficiently and productively." and "I can use ChatGPT to achieve my learning and education goals."” |
| E172 | T3 | T1 vs C | O1 | Below-median: I can use ChatGPT to achieve my learning and educational goals | Within | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can use ChatGPT to achieve my learning and educational goals, at Within. | p. 53 ✓ “I can use ChatGPT to achieve my learning and educational goals.Treatment (Below Median” |
| E173 | T3 | T1 vs C | O1 | Below-median: I can use ChatGPT to achieve my learning and educational goals | Beyond 1 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can use ChatGPT to achieve my learning and educational goals, at Beyond 1. | p. 53 ✓ “I can use ChatGPT to achieve my learning and educational goals.Treatment (Below Median” |
| E174 | T3 | T1 vs C | O1 | Below-median: I can use ChatGPT to achieve my learning and educational goals | Beyond 2 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can use ChatGPT to achieve my learning and educational goals, at Beyond 2. | p. 53 ✓ “I can use ChatGPT to achieve my learning and educational goals.Treatment (Below Median” |
| E175 | T3 | T1 vs C | O1 | Above-median: I can use ChatGPT to achieve my learning and educational goals | Within | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can use ChatGPT to achieve my learning and educational goals, at Within. | p. 53 ✓ “I can use ChatGPT to achieve my learning and educational goals.Treatment (Below Median” |
| E176 | T3 | T1 vs C | O1 | Above-median: I can use ChatGPT to achieve my learning and educational goals | Beyond 1 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can use ChatGPT to achieve my learning and educational goals, at Beyond 1. | p. 53 ✓ “I can use ChatGPT to achieve my learning and educational goals.Treatment (Below Median” |
| E177 | T3 | T1 vs C | O1 | Above-median: I can use ChatGPT to achieve my learning and educational goals | Beyond 2 | ai_vs_no_ai |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can use ChatGPT to achieve my learning and educational goals, at Beyond 2. | p. 53 ✓ “I can use ChatGPT to achieve my learning and educational goals.Treatment (Below Median” |
| E178 | T3 | T1 vs C | O1 | Above vs below median: I can use ChatGPT to achieve my learning and educational goals | Within | interaction |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can use ChatGPT to achieve my learning and educational goals, at Within. | p. 22 ✓ “"I can use ChatGPT to work more efficiently and productively." and "I can use ChatGPT to achieve my learning and education goals."” |
| E179 | T3 | T1 vs C | O1 | Above vs below median: I can use ChatGPT to achieve my learning and educational goals | Beyond 1 | interaction |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can use ChatGPT to achieve my learning and educational goals, at Beyond 1. | p. 22 ✓ “"I can use ChatGPT to work more efficiently and productively." and "I can use ChatGPT to achieve my learning and education goals."” |
| E180 | T3 | T1 vs C | O1 | Above vs below median: I can use ChatGPT to achieve my learning and educational goals | Beyond 2 | interaction |  | Table A.14 | In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can use ChatGPT to achieve my learning and educational goals, at Beyond 2. | p. 22 ✓ “"I can use ChatGPT to work more efficiently and productively." and "I can use ChatGPT to achieve my learning and education goals."” |

## b. The exhibits as printed

### Table 1 (p. 10) — Sample Characteristics and Balancing

Cells found on the page: 60/60 (table_cells).

|  | All (1) | Treatment (2) | Control (3) | p-value (4) |
|---|---|---|---|---|
| Experimental variables |  |  |  |  |
| Task order (within, then beyond) | 0.53 | 0.54 | 0.52 | 0.496 |
| Descriptives |  |  |  |  |
| Age | 23.47 | 23.27 | 23.67 | 0.230 |
| Female | 0.09 | 0.10 | 0.07 | 0.128 |
| University entrance qualification | 0.59 | 0.59 | 0.59 | 0.901 |
| Apprenticeship |  |  |  |  |
| Apprenticeship length in years | 2.80 | 2.79 | 2.80 | 0.478 |
| Specialization |  |  |  |  |
| Application Development | 0.30 | 0.31 | 0.28 | 0.458 |
| System Integration | 0.70 | 0.69 | 0.72 | 0.458 |
| Average grade (interim exam) | 2.80 | 2.78 | 2.82 | 0.619 |
| Writes final exam during field phase | 0.14 | 0.16 | 0.12 | 0.152 |
| Outcomes in baseline tasks |  |  |  |  |
| Share of received points | 0.41 | 0.42 | 0.40 | 0.342 |
| Points achieved per minute | 1.89 | 1.94 | 1.85 | 0.318 |
| Comprehension: Share correct | 0.87 | 0.87 | 0.86 | 0.625 |
| Frustrating task experience | 0.01 | 0.02 | 0.00 | 0.821 |
| Fun task experience | -0.05 | -0.09 | -0.00 | 0.265 |
| Observations | 673 | 347 | 326 | 673 |

*Notes:* Notes: This table shows group means for the whole sample (column 1), the treatment group (column 2) and control group (column 3). Column 4 shows the p-value of a t-test.

### Table 2 (p. 15) — Task Structure and Perceived Task Characteristics (Control Group Only)

Cells found on the page: 21/21 (table_cells).

|  | Baseline | Within | Beyond 1 | Beyond 2 |
|---|---|---|---|---|
| Time | 10 min | 20 min | 20 min | 20 min |
| Application Development |  |  |  |  |
| Task content | ER model analysis | Algorithmic problem-solving | Software architecture & resilience | Machine learning |
| Curricular alignment |  |  |  |  |
| Task relevance (share) | 0.63 | 0.40 | 0.11 | 0.03 |
| Task difficulty |  |  |  |  |
| Share of points achieved | 0.47 | 0.20 | 0.28 | 0.04 |
| System Integration |  |  |  |  |
| Task content | ER model analysis | IPv4 subnet planning | Zero-Trust security concept | Hybrid cloud concept |
| Curricular alignment |  |  |  |  |
| Task relevance (share) | 0.46 | 0.72 | 0.38 | 0.35 |
| Task difficulty |  |  |  |  |
| Share of points achieved | 0.38 | 0.23 | 0.44 | 0.58 |

*Notes:* Notes: The table summarizes the structure and perceived characteristics of the experimental tasks by subsample. The Baseline task was completed before treatment access was activated for the treatment group; the remaining tasks were completed thereafter. "Task relevance" refers to the share of apprentices who rated the task as relevant or very relevant for activities performed in vocational school. "Share of points achieved" reports the average share of achievable points obtained in the respective task. Both measures are reported as control-group means.

### Table 3 (p. 24) — Heterogeneous Treatment Effects on Productivity (Share of Points Achieved), by AI Literacy

Cells found on the page: 60/60 (table_cells).

|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment (Low AI literacy) | -0.003 | -0.008 | 0.368*** | 0.375*** | 0.238*** | 0.254*** | 0.253*** | 0.275*** |
| Treatment (Low AI literacy) (SE) | (0.025) | (0.024) | (0.032) | (0.032) | (0.031) | (0.029) | (0.034) | (0.028) |
| Treatment (High AI literacy) | 0.028 | 0.022 | 0.515*** | 0.517*** | 0.294*** | 0.290*** | 0.351*** | 0.344*** |
| Treatment (High AI literacy) (SE) | (0.024) | (0.023) | (0.029) | (0.029) | (0.030) | (0.029) | (0.035) | (0.029) |
| Difference | 0.031 | 0.030 | 0.147*** | 0.142*** | 0.055 | 0.036 | 0.098** | 0.069* |
| Difference (SE) | (0.034) | (0.033) | (0.043) | (0.043) | (0.043) | (0.041) | (0.048) | (0.041) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean (Low AI literacy) | 0.418 | 0.418 | 0.223 | 0.223 | 0.395 | 0.395 | 0.436 | 0.436 |
| Control mean (High AI literacy) | 0.393 | 0.393 | 0.213 | 0.213 | 0.394 | 0.394 | 0.417 | 0.417 |
| Observations | 653 | 653 | 653 | 653 | 653 | 653 | 653 | 653 |

*Notes:* Notes: Outcome is the share of points achieved on each task. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). For each task, two specifications are reported: without and with controls. Treatment effects are from OLS regressions of the outcome on the treatment indicator, an indicator for above-median AI literacy, and their interaction; the interaction term identifies the differential treatment effect for apprentices with above-median AI literacy. Heteroscedasticity-robust standard errors in parentheses. Control means refer to the control-group average of the outcome within the corresponding AI-literacy subgroup. The full sample pools the Application Development and System Integration subsamples. *** p< 0.01, ** p< 0.05, * p< 0.1.

### Table 4 (p. 28) — Association Between AI Usage and Productivity (Among AI Users), by Task

Cells found on the page: 60/60 (table_cells).

|  | Within Bivar. (1) | Within Multivar. (2) | Beyond 1 Bivar. (3) | Beyond 1 Multivar. (4) | Beyond 2 Bivar. (5) | Beyond 2 Multivar. (6) |
|---|---|---|---|---|---|---|
| Prompt input |  |  |  |  |  |  |
| No. of prompts | 0.017 | 0.005 | 0.086*** | 0.034** | 0.064*** | 0.019 |
| No. of prompts (SE) | (0.013) | (0.012) | (0.010) | (0.016) | (0.012) | (0.014) |
| Copy task text | 0.152*** | 0.182*** | 0.233*** | 0.116*** | 0.236*** | 0.142*** |
| Copy task text (SE) | (0.042) | (0.047) | (0.041) | (0.044) | (0.034) | (0.049) |
| Instruction + copy task | 0.104** | 0.163*** | 0.122*** | 0.053 | 0.051 | 0.020 |
| Instruction + copy task (SE) | (0.045) | (0.046) | (0.043) | (0.039) | (0.044) | (0.040) |
| Transform response | 0.034 | -0.040 | 0.223*** | 0.005 | 0.154*** | 0.015 |
| Transform response (SE) | (0.073) | (0.084) | (0.037) | (0.044) | (0.041) | (0.051) |
| Explain | -0.116* | -0.126* | -0.041 | 0.018 | -0.031 | -0.020 |
| Explain (SE) | (0.064) | (0.066) | (0.047) | (0.042) | (0.063) | (0.050) |
| Usage of AI output |  |  |  |  |  |  |
| Answer exact copy | 0.261*** | 0.177** | 0.320*** | 0.204*** | 0.226*** | 0.127*** |
| Answer exact copy (SE) | (0.078) | (0.079) | (0.033) | (0.038) | (0.032) | (0.037) |
| Observations | 225 | 225 | 225 | 225 | 225 | 225 |

*Notes:* Notes: Outcome is the share of points achieved (Productivity). Column pairs correspond to three tasks ordered by required skill level: Within (within curriculum), Beyond 1 and Beyond 2 (beyond curriculum). Odd-numbered columns (Bivar.) report coefficients from separate OLS regressions, each including one AI usage measure at a time. Even-numbered columns (Multivar.) report coefficients from a single OLS regression including all AI usage measures jointly. All regressions control for age, gender, education, whether the final exam took place during the field period, and session fixed effects. The usage measures are: number of prompts submitted to ChatGPT during the task (count variable); and four indicator variables equal to one if at least one prompt was classified as copy, explain, instructed copy, or transform, respectively; and an indicator for whether the apprentice’s answer was copied from ChatGPT (LCS score = 1). Heteroscedasticity-robust standard errors are reported in parentheses. ***p <0.01, **p <0.05, * p< 0.1.

### Table A.3 (p. 36) — Overview of Average Treatment Effects, When Graded With Different AI Models

Cells found on the page: 60/60 (table_cells).

| Model | Full Sample Within | Full Sample Beyond 1 | Full Sample Beyond 2 | Application Development Within | Application Development Beyond 1 | Application Development Beyond 2 | System Integration Within | System Integration Beyond 1 | System Integration Beyond 2 |
|---|---|---|---|---|---|---|---|---|---|
| GPT-5.4 mini | 0.443*** | 0.265*** | 0.306*** | 0.508*** | 0.249*** | 0.544*** | 0.402*** | 0.269*** | 0.203*** |
| GPT-5.4 mini (SE) | (0.021) | (0.020) | (0.020) | (0.044) | (0.040) | (0.039) | (0.025) | (0.024) | (0.022) |
| GPT-5.4 nano | 0.448*** | 0.282*** | 0.333*** | 0.525*** | 0.261*** | 0.537*** | 0.402*** | 0.287*** | 0.245*** |
| GPT-5.4 nano (SE) | (0.021) | (0.020) | (0.019) | (0.042) | (0.037) | (0.038) | (0.025) | (0.024) | (0.021) |
| Gemini 3.5 flash | 0.452*** | 0.290*** | 0.332*** | 0.540*** | 0.274*** | 0.582*** | 0.402*** | 0.296*** | 0.225*** |
| Gemini 3.5 flash (SE) | (0.022) | (0.021) | (0.021) | (0.045) | (0.040) | (0.041) | (0.025) | (0.025) | (0.023) |
| Gemini 3.5 flash lite | 0.454*** | 0.292*** | 0.341*** | 0.548*** | 0.254*** | 0.587*** | 0.402*** | 0.307*** | 0.235*** |
| Gemini 3.5 flash lite (SE) | (0.021) | (0.021) | (0.021) | (0.044) | (0.039) | (0.041) | (0.025) | (0.025) | (0.023) |
| Aggregated (mean) | 0.448*** | 0.282*** | 0.326*** | 0.525*** | 0.266*** | 0.551*** | 0.402*** | 0.288*** | 0.228*** |
| Aggregated (mean) (SE) | (0.021) | (0.020) | (0.020) | (0.042) | (0.038) | (0.039) | (0.025) | (0.024) | (0.022) |
| Aggregated (median) | 0.453*** | 0.287*** | 0.332*** | 0.543*** | 0.272*** | 0.560*** | 0.402*** | 0.291*** | 0.234*** |
| Aggregated (median) (SE) | (0.021) | (0.020) | (0.020) | (0.044) | (0.039) | (0.039) | (0.025) | (0.024) | (0.022) |

*Notes:* Notes: Each cell reports the average treatment effect for share of points achieved on the corresponding task, when graded with the corresponding model, separately for the full sample, Application Development subsample, and System Integration subsample. AI grading models include ChatGPT-5.4 mini, ChatGPT-5.4 nano, Gemini 3.5 flash, Gemini 3.5 flash lite, as well as aggregated versions of all models, using the mean and the median grading score across models, respectively. Heteroscedasticity-robust standard errors in parentheses. * p < 0.10, ** p < 0.05, *** p < 0.01.

### Table A.4 (p. 37) — Average Treatment Effects on Productivity (Share of Points Achieved), by Task

Cells found on the page: 60/60 (table_cells).

**Panel Full sample**

**Full sample**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.016 | 0.009 | 0.442*** | 0.443*** | 0.259*** | 0.265*** | 0.298*** | 0.306*** |
| Treatment (SE) | (0.017) | (0.016) | (0.021) | (0.021) | (0.022) | (0.020) | (0.024) | (0.020) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.404 | 0.404 | 0.219 | 0.219 | 0.394 | 0.394 | 0.423 | 0.423 |
| Observations | 673 | 673 | 673 | 673 | 673 | 673 | 673 | 673 |

**Panel Application Development**

**Application Development**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.024 | 0.021 | 0.528*** | 0.508*** | 0.244*** | 0.249*** | 0.552*** | 0.544*** |
| Treatment (SE) | (0.031) | (0.032) | (0.041) | (0.044) | (0.038) | (0.040) | (0.037) | (0.039) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.473 | 0.473 | 0.204 | 0.204 | 0.275 | 0.275 | 0.036 | 0.036 |
| Observations | 199 | 199 | 199 | 199 | 199 | 199 | 199 | 199 |

**Panel System Integration**

**System Integration**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.009 | 0.009 | 0.404*** | 0.402*** | 0.271*** | 0.269*** | 0.206*** | 0.203*** |
| Treatment (SE) | (0.019) | (0.019) | (0.024) | (0.025) | (0.025) | (0.024) | (0.022) | (0.022) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.376 | 0.376 | 0.225 | 0.225 | 0.440 | 0.440 | 0.575 | 0.575 |
| Observations | 474 | 474 | 474 | 474 | 474 | 474 | 474 | 474 |

*Notes:* Notes: Outcome is the share of points achieved on each task. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). For each task, two specifications are reported: without and with controls. Treatment coefficients are from OLS regressions of the outcome on the treatment indicator; heteroscedasticity-robust standard errors in parentheses. Control means refer to the control-group average of the outcome. The full sample pools the Application Development and System Integration subsamples. ***p< 0.01, **p< 0.05, *p< 0.1.

### Table A.5 (p. 43) — Average Treatment Effects on Extensive Margin: Gives an Answer, by Task

Cells found on the page: 60/60 (table_cells).

**Panel Full sample**

**Full sample**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | -0.019 | -0.020 | 0.107*** | 0.113*** | 0.009 | 0.013 | 0.058*** | 0.060*** |
| Treatment (SE) | (0.014) | (0.014) | (0.022) | (0.022) | (0.018) | (0.018) | (0.020) | (0.020) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.975 | 0.975 | 0.853 | 0.853 | 0.939 | 0.939 | 0.896 | 0.896 |
| Observations | 673 | 673 | 673 | 673 | 673 | 673 | 673 | 673 |

**Panel Application Development**

**Application Development**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | -0.017 | -0.011 | 0.107** | 0.109** | 0.046 | 0.058 | 0.169*** | 0.163*** |
| Treatment (SE) | (0.019) | (0.019) | (0.045) | (0.053) | (0.044) | (0.046) | (0.055) | (0.059) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.989 | 0.989 | 0.837 | 0.837 | 0.870 | 0.870 | 0.728 | 0.728 |
| Observations | 199 | 199 | 199 | 199 | 199 | 199 | 199 | 199 |

**Panel System Integration**

**System Integration**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | -0.020 | -0.020 | 0.108*** | 0.110*** | -0.003 | -0.002 | 0.018 | 0.019 |
| Treatment (SE) | (0.018) | (0.018) | (0.026) | (0.025) | (0.017) | (0.017) | (0.016) | (0.015) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.970 | 0.970 | 0.859 | 0.859 | 0.966 | 0.966 | 0.962 | 0.962 |
| Observations | 474 | 474 | 474 | 474 | 474 | 474 | 474 | 474 |

*Notes:* Notes: Outcome is an indicator equal to one if the participant gave an answer on the respective task. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). For each task, two specifications are reported: without and with controls. Treatment coefficients are obtained from OLS regressions of the outcome on the treatment indicator; heteroscedasticity-robust standard errors are reported in parentheses. Control means refer to the average outcome in the control group. The full sample pools the Application Development and System Integration subsamples. ***p< 0.01, **p< 0.05, * p< 0.1.

### Table A.6 (p. 44) — Average Treatment Effects on Intensive Margin: Share of Points Achieved (if Answer Given), by Task

Cells found on the page: 60/60 (table_cells).

**Panel Full sample**

**Full sample**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.025 | 0.019 | 0.432*** | 0.432*** | 0.268*** | 0.274*** | 0.284*** | 0.302*** |
| Treatment (SE) | (0.016) | (0.016) | (0.021) | (0.021) | (0.020) | (0.019) | (0.023) | (0.019) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.414 | 0.414 | 0.257 | 0.257 | 0.420 | 0.420 | 0.472 | 0.472 |
| Observations | 650 | 650 | 611 | 611 | 635 | 635 | 623 | 623 |

**Panel Application Development**

**Application Development**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.034 | 0.030 | 0.532*** | 0.504*** | 0.250*** | 0.251*** | 0.606*** | 0.602*** |
| Treatment (SE) | (0.030) | (0.031) | (0.040) | (0.045) | (0.037) | (0.039) | (0.036) | (0.040) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.478 | 0.478 | 0.244 | 0.244 | 0.316 | 0.316 | 0.049 | 0.049 |
| Observations | 195 | 195 | 178 | 178 | 178 | 178 | 163 | 163 |

**Panel System Integration**

**System Integration**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.017 | 0.018 | 0.389*** | 0.390*** | 0.283*** | 0.277*** | 0.199*** | 0.196*** |
| Treatment (SE) | (0.019) | (0.019) | (0.024) | (0.025) | (0.023) | (0.023) | (0.020) | (0.020) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.388 | 0.388 | 0.262 | 0.262 | 0.456 | 0.456 | 0.598 | 0.598 |
| Observations | 455 | 455 | 433 | 433 | 457 | 457 | 460 | 460 |

*Notes:* Notes: Outcome is the share of points achieved on each task. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). For each task, two specifications are reported: without and with controls. Treatment coefficients are from OLS regressions of the outcome on the treatment indicator; heteroscedasticity-robust standard errors in parentheses. Control means refer to the control-group average of the outcome. The full sample pools the Application Development and System Integration subsamples. ***p< 0.01, **p< 0.05, *p< 0.1.

### Table A.7 (p. 46) — Average Treatment Effects on Productivity per Minute, by Task

Cells found on the page: 60/60 (table_cells).

**Panel Full sample**

**Full sample**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.089 | 0.043 | 2.824*** | 2.742*** | 2.308*** | 2.311*** | 3.439*** | 3.467*** |
| Treatment (SE) | (0.089) | (0.086) | (0.207) | (0.195) | (0.221) | (0.212) | (0.283) | (0.271) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 1.848 | 1.848 | 0.704 | 0.704 | 1.671 | 1.671 | 2.127 | 2.127 |
| Observations | 673 | 673 | 673 | 673 | 673 | 673 | 673 | 673 |

**Panel Application Development**

**Application Development**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.096 | 0.135 | 5.395*** | 5.206*** | 1.742*** | 1.709*** | 4.284*** | 4.248*** |
| Treatment (SE) | (0.174) | (0.176) | (0.561) | (0.585) | (0.303) | (0.317) | (0.421) | (0.466) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 2.096 | 2.096 | 0.547 | 0.547 | 0.955 | 0.955 | 0.199 | 0.199 |
| Observations | 199 | 199 | 199 | 199 | 199 | 199 | 199 | 199 |

**Panel System Integration**

**System Integration**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.073 | 0.043 | 1.686*** | 1.645*** | 2.599*** | 2.519*** | 3.164*** | 3.134*** |
| Treatment (SE) | (0.102) | (0.101) | (0.109) | (0.106) | (0.279) | (0.265) | (0.346) | (0.343) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 1.750 | 1.750 | 0.765 | 0.765 | 1.952 | 1.952 | 2.885 | 2.885 |
| Observations | 474 | 474 | 474 | 474 | 474 | 474 | 474 | 474 |

*Notes:* Notes: Outcome is productivity per minute, measured as points achieved per minute spent on each task. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1 /Beyond 2 (beyond curriculum). For each task, two specifications are reported: without and with controls. Treatment coefficients are obtained from OLS regressions of the outcome on the treatment indicator; heteroscedasticity-robust standard errors are reported in parentheses. Control means refer to the average outcome in the control group. The full sample pools the Application Development and System Integration subsamples. ***p< 0.01, **p< 0.05, * p< 0.1.

### Table A.8 (p. 47) — Average Treatment Effects on Productivity per Minute (Winsorized), by Task

Cells found on the page: 60/60 (table_cells).

**Panel Full sample**

**Full sample**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.090 | 0.042 | 2.824*** | 2.742*** | 2.301*** | 2.305*** | 3.381*** | 3.425*** |
| Treatment (SE) | (0.087) | (0.085) | (0.207) | (0.195) | (0.219) | (0.211) | (0.268) | (0.263) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 1.839 | 1.839 | 0.704 | 0.704 | 1.671 | 1.671 | 2.127 | 2.127 |
| Observations | 673 | 673 | 673 | 673 | 673 | 673 | 673 | 673 |

**Panel Application Development**

**Application Development**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.118 | 0.135 | 5.395*** | 5.206*** | 1.742*** | 1.709*** | 4.284*** | 4.248*** |
| Treatment (SE) | (0.164) | (0.174) | (0.561) | (0.585) | (0.303) | (0.317) | (0.421) | (0.466) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 2.067 | 2.067 | 0.547 | 0.547 | 0.955 | 0.955 | 0.199 | 0.199 |
| Observations | 199 | 199 | 199 | 199 | 199 | 199 | 199 | 199 |

**Panel System Integration**

**System Integration**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.066 | 0.037 | 1.686*** | 1.645*** | 2.588*** | 2.511*** | 3.080*** | 3.064*** |
| Treatment (SE) | (0.101) | (0.100) | (0.109) | (0.106) | (0.277) | (0.263) | (0.321) | (0.326) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 1.750 | 1.750 | 0.765 | 0.765 | 1.952 | 1.952 | 2.885 | 2.885 |
| Observations | 474 | 474 | 474 | 474 | 474 | 474 | 474 | 474 |

*Notes:* Notes: Outcome is productivity per minute, measured as points achieved per minute spent on each task, winsorized at the 1st and 99th percentiles. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). For each task, two specifications are reported: without and with controls. Treatment coefficients are obtained from OLS regressions of the outcome on the treatment indicator; heteroscedasticity-robust standard errors are reported in parentheses. Control means refer to the average outcome in the control group. The full sample pools the Application Development and System Integration subsamples. ***p< 0.01, **p< 0.05, *p< 0.1.

### Table A.9 (p. 48) — Average Treatment Effects on Comprehension (Share of Comprehension Questions Answered Correctly), by Task

Cells found on the page: 60/60 (table_cells).

**Panel Full sample**

**Full sample**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.008 | 0.007 | 0.061*** | 0.067*** | 0.086*** | 0.097*** | 0.028 | 0.044** |
| Treatment (SE) | (0.017) | (0.017) | (0.022) | (0.022) | (0.021) | (0.020) | (0.026) | (0.021) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.862 | 0.862 | 0.655 | 0.655 | 0.646 | 0.646 | 0.698 | 0.698 |
| Observations | 673 | 673 | 673 | 673 | 673 | 673 | 673 | 673 |

**Panel Application Development**

**Application Development**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | -0.023 | -0.014 | 0.005 | -0.006 | 0.053 | 0.069 | 0.174*** | 0.179*** |
| Treatment (SE) | (0.029) | (0.029) | (0.041) | (0.040) | (0.040) | (0.043) | (0.049) | (0.055) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.917 | 0.917 | 0.647 | 0.647 | 0.486 | 0.486 | 0.307 | 0.307 |
| Observations | 199 | 199 | 199 | 199 | 199 | 199 | 199 | 199 |

**Panel System Integration**

**System Integration**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.019 | 0.023 | 0.087*** | 0.091*** | 0.109*** | 0.110*** | -0.016 | -0.009 |
| Treatment (SE) | (0.021) | (0.021) | (0.027) | (0.026) | (0.022) | (0.023) | (0.021) | (0.021) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.840 | 0.840 | 0.658 | 0.658 | 0.709 | 0.709 | 0.851 | 0.851 |
| Observations | 474 | 474 | 474 | 474 | 474 | 474 | 474 | 474 |

*Notes:* Notes: Outcome is the share of comprehension questions answered correctly for each task. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). For each task, two specifications are reported: without and with controls. Treatment coefficients are from OLS regressions of the outcome on the treatment indicator; heteroscedasticity-robust standard errors in parentheses. Control means refer to the control-group average of the outcome. The full sample pools the Application Development and System Integration subsamples. ***p< 0.01, **p< 0.05, *p< 0.1.

### Table A.10 (p. 49) — Average Treatment Effects on Comprehension, Excluding Treatment-Group Apprentices Who Accessed AI During the Comprehension Blocks

Cells found on the page: 60/60 (table_cells).

**Panel Full sample**

**Full sample**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.015 | 0.014 | 0.069*** | 0.070*** | 0.080*** | 0.087*** | 0.027 | 0.033 |
| Treatment (SE) | (0.017) | (0.017) | (0.023) | (0.022) | (0.022) | (0.020) | (0.027) | (0.021) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.862 | 0.862 | 0.655 | 0.655 | 0.646 | 0.646 | 0.698 | 0.698 |
| Observations | 629 | 629 | 629 | 629 | 629 | 629 | 629 | 629 |

**Panel Application Development**

**Application Development**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | -0.011 | -0.008 | 0.012 | 0.011 | 0.036 | 0.053 | 0.130** | 0.133** |
| Treatment (SE) | (0.029) | (0.027) | (0.042) | (0.041) | (0.040) | (0.043) | (0.050) | (0.057) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.917 | 0.917 | 0.647 | 0.647 | 0.486 | 0.486 | 0.307 | 0.307 |
| Observations | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 |

**Panel System Integration**

**System Integration**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.025 | 0.027 | 0.092*** | 0.089*** | 0.100*** | 0.101*** | -0.010 | -0.001 |
| Treatment (SE) | (0.021) | (0.022) | (0.027) | (0.027) | (0.023) | (0.023) | (0.021) | (0.021) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.840 | 0.840 | 0.658 | 0.658 | 0.709 | 0.709 | 0.851 | 0.851 |
| Observations | 449 | 449 | 449 | 449 | 449 | 449 | 449 | 449 |

*Notes:* Notes: Robustness check for the comprehension results in Table A.9. The sample excludes treatment-group apprentices who either self-reported having used AI during a comprehension block or were observed submitting a prompt to the AI tracker during a comprehension block. Outcome, specifications, and column structure are identical to Table A.9. Treatment coefficients are from OLS regressions of the outcome on the treatment indicator; heteroscedasticity-robust standard errors in parentheses. Control means refer to the control-group average of the outcome. The full sample pools the Application Development and System Integration subsamples. ***p< 0.01, **p< 0.05, *p< 0.1.

### Table A.11 (p. 50) — Average Treatment Effects on Comprehension, Excluding Apprentices Who Have Not Given an Answer in the Specific Task, by Task

Cells found on the page: 60/60 (table_cells).

**Panel Full sample**

**Full sample**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.017 | 0.015 | 0.041* | 0.055** | 0.090*** | 0.102*** | 0.001 | 0.031 |
| Treatment (SE) | (0.017) | (0.017) | (0.023) | (0.022) | (0.021) | (0.020) | (0.025) | (0.021) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.861 | 0.861 | 0.686 | 0.686 | 0.659 | 0.659 | 0.745 | 0.745 |
| Observations | 650 | 650 | 611 | 611 | 635 | 635 | 623 | 623 |

**Panel Application Development**

**Application Development**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | -0.012 | -0.006 | -0.001 | -0.012 | 0.054 | 0.074* | 0.165*** | 0.173*** |
| Treatment (SE) | (0.028) | (0.028) | (0.041) | (0.042) | (0.040) | (0.041) | (0.055) | (0.063) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.916 | 0.916 | 0.669 | 0.669 | 0.509 | 0.509 | 0.343 | 0.343 |
| Observations | 195 | 195 | 178 | 178 | 178 | 178 | 163 | 163 |

**Panel System Integration**

**System Integration**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.027 | 0.028 | 0.060** | 0.072*** | 0.116*** | 0.116*** | -0.022 | -0.014 |
| Treatment (SE) | (0.021) | (0.021) | (0.027) | (0.026) | (0.022) | (0.023) | (0.020) | (0.020) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.838 | 0.838 | 0.693 | 0.693 | 0.712 | 0.712 | 0.864 | 0.864 |
| Observations | 455 | 455 | 433 | 433 | 457 | 457 | 460 | 460 |

*Notes:* Notes: Outcome is the share of comprehension questions answered correctly for each task. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). For each task, two specifications are reported: without and with controls. Treatment coefficients are from OLS regressions of the outcome on the treatment indicator; heteroscedasticity-robust standard errors in parentheses. Control means refer to the control-group average of the outcome. The full sample pools the Application Development and System Integration subsamples. ***p< 0.01, **p< 0.05, *p< 0.1.

### Table A.12 (p. 51) — Average Treatment Effects on Task Enjoyment (“Working on the task was fun”), by Task

Cells found on the page: 60/60 (table_cells).

**Panel Full sample**

**Full sample**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | -0.083 | -0.079 | 0.194*** | 0.209*** | -0.061 | -0.044 | 0.157** | 0.172*** |
| Treatment (SE) | (0.075) | (0.075) | (0.074) | (0.075) | (0.076) | (0.073) | (0.076) | (0.066) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | -0.003 | -0.003 | -0.003 | -0.003 | -0.003 | -0.003 | -0.003 | -0.003 |
| Observations | 673 | 673 | 673 | 673 | 673 | 673 | 673 | 673 |

**Panel Application Development**

**Application Development**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | -0.067 | -0.103 | -0.056 | -0.087 | 0.081 | 0.099 | 0.546*** | 0.470*** |
| Treatment (SE) | (0.136) | (0.138) | (0.140) | (0.150) | (0.141) | (0.155) | (0.164) | (0.172) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | -0.000 | -0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| Observations | 199 | 199 | 199 | 199 | 199 | 199 | 199 | 199 |

**Panel System Integration**

**System Integration**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | -0.101 | -0.069 | 0.289*** | 0.312*** | -0.109 | -0.121 | 0.112 | 0.073 |
| Treatment (SE) | (0.090) | (0.091) | (0.088) | (0.088) | (0.091) | (0.088) | (0.089) | (0.087) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | -0.004 | -0.004 | -0.004 | -0.004 | -0.003 | -0.003 | -0.003 | -0.003 |
| Observations | 474 | 474 | 474 | 474 | 474 | 474 | 474 | 474 |

*Notes:* Notes: Outcome is apprentices’ agreement with the statement “Working on the task was fun” (Likert scale), standardized by the control-group mean and standard deviation within each sample. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). For each task, two specifications are reported: without and with controls. Treatment coefficients are from OLS regressions of the outcome on the treatment indicator; heteroscedasticity-robust standard errors in parentheses. Control means refer to the control-group average of the outcome. The full sample pools the Application Development and System Integration subsamples. ***p< 0.01, **p< 0.05, *p< 0.1.

### Table A.13 (p. 52) — Average Treatment Effects on Frustration (“The task was frustrating”), by Task

Cells found on the page: 60/60 (table_cells).

**Panel Full sample**

**Full sample**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.018 | -0.013 | -0.536*** | -0.550*** | -0.141* | -0.151** | -0.206*** | -0.218*** |
| Treatment (SE) | (0.078) | (0.077) | (0.077) | (0.076) | (0.079) | (0.075) | (0.076) | (0.066) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.004 | 0.004 | 0.001 | 0.001 | 0.005 | 0.005 | 0.005 | 0.005 |
| Observations | 673 | 673 | 673 | 673 | 673 | 673 | 673 | 673 |

**Panel Application Development**

**Application Development**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.006 | -0.001 | -0.454*** | -0.505*** | -0.254* | -0.290* | -0.484*** | -0.491*** |
| Treatment (SE) | (0.143) | (0.145) | (0.151) | (0.160) | (0.142) | (0.147) | (0.149) | (0.150) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.000 | 0.000 | 0.000 | 0.000 | -0.000 | -0.000 | -0.000 | -0.000 |
| Observations | 199 | 199 | 199 | 199 | 199 | 199 | 199 | 199 |

**Panel System Integration**

**System Integration**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.032 | -0.017 | -0.567*** | -0.568*** | -0.121 | -0.098 | -0.170* | -0.160* |
| Treatment (SE) | (0.092) | (0.094) | (0.089) | (0.090) | (0.098) | (0.098) | (0.092) | (0.094) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.005 | 0.005 | 0.001 | 0.001 | 0.007 | 0.007 | 0.007 | 0.007 |
| Observations | 474 | 474 | 474 | 474 | 474 | 474 | 474 | 474 |

*Notes:* Notes: Outcome is apprentices’ agreement with the statement “The task was frustrating” (Likert scale), standardized by the control-group mean and standard deviation within each sample. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). For each task, two specifications are reported: without and with controls. Treatment coefficients are from OLS regressions of the outcome on the treatment indicator; heteroscedasticity-robust standard errors in parentheses. Control means refer to the control-group average of the outcome. The full sample pools the Application Development and System Integration subsamples. ***p< 0.01, **p< 0.05, *p< 0.1.

### Table A.14 (p. 53) — Heterogeneous Treatment Effects on Productivity (Share of Points Achieved), by AI Literacy

Cells found on the page: 60/60 (table_cells).

**Panel I understand how ChatGPT generates answers.**

**I understand how ChatGPT generates answers.**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment (Below Median) | 0.012 | 0.009 | 0.439*** | 0.442*** | 0.263*** | 0.269*** | 0.300*** | 0.307*** |
| Treatment (Below Median) (SE) | (0.017) | (0.017) | (0.022) | (0.022) | (0.022) | (0.020) | (0.024) | (0.020) |
| Treatment (Above Median) | 0.023 | 0.019 | 0.474*** | 0.473*** | 0.278*** | 0.284*** | 0.313*** | 0.310*** |
| Treatment (Above Median) (SE) | (0.024) | (0.025) | (0.030) | (0.029) | (0.031) | (0.029) | (0.035) | (0.029) |
| Difference | 0.010 | 0.009 | 0.035 | 0.030 | 0.014 | 0.015 | 0.013 | 0.003 |
| Difference (SE) | (0.018) | (0.018) | (0.022) | (0.022) | (0.023) | (0.021) | (0.023) | (0.021) |

**Panel I can identify errors in ChatGPT’s responses.**

**I can identify errors in ChatGPT’s responses.**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment (Below Median) | 0.013 | 0.010 | 0.440*** | 0.443*** | 0.265*** | 0.273*** | 0.301*** | 0.309*** |
| Treatment (Below Median) (SE) | (0.017) | (0.017) | (0.022) | (0.022) | (0.022) | (0.020) | (0.024) | (0.020) |
| Treatment (Above Median) | 0.005 | 0.003 | 0.459*** | 0.455*** | 0.205*** | 0.200*** | 0.316*** | 0.305*** |
| Treatment (Above Median) (SE) | (0.024) | (0.024) | (0.031) | (0.031) | (0.030) | (0.029) | (0.036) | (0.030) |
| Difference | -0.008 | -0.006 | 0.020 | 0.012 | -0.060*** | -0.073*** | 0.014 | -0.004 |
| Difference (SE) | (0.018) | (0.018) | (0.024) | (0.025) | (0.021) | (0.020) | (0.025) | (0.021) |

**Panel I can formulate appropriate and effective questions for ChatGPT.**

**I can formulate appropriate and effective questions for ChatGPT.**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment (Below Median) | 0.013 | 0.010 | 0.439*** | 0.443*** | 0.264*** | 0.271*** | 0.301*** | 0.308*** |
| Treatment (Below Median) (SE) | (0.017) | (0.017) | (0.022) | (0.021) | (0.022) | (0.020) | (0.024) | (0.020) |
| Treatment (Above Median) | -0.005 | -0.001 | 0.500*** | 0.498*** | 0.291*** | 0.279*** | 0.350*** | 0.335*** |
| Treatment (Above Median) (SE) | (0.024) | (0.024) | (0.030) | (0.030) | (0.030) | (0.029) | (0.035) | (0.030) |
| Difference | -0.018 | -0.011 | 0.061*** | 0.055** | 0.027 | 0.008 | 0.050* | 0.026 |
| Difference (SE) | (0.017) | (0.017) | (0.023) | (0.023) | (0.022) | (0.020) | (0.025) | (0.022) |

**Panel I can use ChatGPT to support my decision-making process.**

**I can use ChatGPT to support my decision-making process.**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment (Below Median) | 0.013 | 0.010 | 0.436*** | 0.439*** | 0.262*** | 0.267*** | 0.298*** | 0.304*** |
| Treatment (Below Median) (SE) | (0.017) | (0.017) | (0.022) | (0.022) | (0.021) | (0.020) | (0.024) | (0.020) |
| Treatment (Above Median) | 0.013 | 0.014 | 0.508*** | 0.509*** | 0.314*** | 0.307*** | 0.368*** | 0.361*** |
| Treatment (Above Median) (SE) | (0.024) | (0.023) | (0.029) | (0.030) | (0.030) | (0.029) | (0.035) | (0.029) |
| Difference | 0.000 | 0.004 | 0.072*** | 0.070*** | 0.051** | 0.039* | 0.071*** | 0.057*** |
| Difference (SE) | (0.017) | (0.017) | (0.023) | (0.023) | (0.022) | (0.022) | (0.025) | (0.022) |

**Panel I can use ChatGPT to work more efficiently and productively.**

**I can use ChatGPT to work more efficiently and productively.**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment (Below Median) | 0.013 | 0.010 | 0.440*** | 0.443*** | 0.265*** | 0.271*** | 0.301*** | 0.309*** |
| Treatment (Below Median) (SE) | (0.017) | (0.017) | (0.022) | (0.022) | (0.021) | (0.020) | (0.024) | (0.020) |
| Treatment (Above Median) | 0.024 | 0.023 | 0.506*** | 0.510*** | 0.338*** | 0.332*** | 0.360*** | 0.342*** |
| Treatment (Above Median) (SE) | (0.024) | (0.024) | (0.030) | (0.030) | (0.030) | (0.029) | (0.034) | (0.029) |
| Difference | 0.011 | 0.013 | 0.066*** | 0.067*** | 0.072*** | 0.060*** | 0.059** | 0.034 |
| Difference (SE) | (0.017) | (0.017) | (0.024) | (0.024) | (0.023) | (0.022) | (0.025) | (0.021) |

**Panel I can use ChatGPT to achieve my learning and educational goals.**

**I can use ChatGPT to achieve my learning and educational goals.**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment (Below Median) | 0.012 | 0.010 | 0.440*** | 0.442*** | 0.266*** | 0.271*** | 0.302*** | 0.309*** |
| Treatment (Below Median) (SE) | (0.017) | (0.017) | (0.022) | (0.022) | (0.022) | (0.020) | (0.024) | (0.020) |
| Treatment (Above Median) | 0.006 | 0.005 | 0.504*** | 0.505*** | 0.314*** | 0.311*** | 0.344*** | 0.340*** |
| Treatment (Above Median) (SE) | (0.024) | (0.024) | (0.030) | (0.029) | (0.030) | (0.029) | (0.034) | (0.028) |
| Difference | -0.007 | -0.005 | 0.064*** | 0.062*** | 0.048** | 0.039* | 0.042* | 0.032 |
| Difference (SE) | (0.017) | (0.018) | (0.023) | (0.023) | (0.023) | (0.021) | (0.025) | (0.020) |

*Notes:* Notes: Outcome is the share of points achieved on each task. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). Each row reports heterogeneity by a different AI literacy item (self-assessed on a 5-point scale, median-split into below and above median). Treatment effects are from OLS regressions of the outcome on the treatment indicator, the binary moderator, and their interaction; the interaction term (“Difference”) identifies the differential treatment effect for apprentices above the median. Heteroscedasticity-robust standard errors in parentheses. ***p< 0.01, **p< 0.05, * p< 0.1.

### Table A.15 (p. 54) — Heterogeneous Treatment Effects on Points per Minute, by AI Literacy

Cells found on the page: 60/60 (table_cells).

|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment (Low AI literacy) | -0.100 | -0.149 | 2.268*** | 2.120*** | 1.889*** | 1.909*** | 2.797*** | 2.913*** |
| Treatment (Low AI literacy) (SE) | (0.125) | (0.121) | (0.269) | (0.265) | (0.277) | (0.267) | (0.378) | (0.382) |
| Treatment (High AI literacy) | 0.306** | 0.263** | 3.436*** | 3.454*** | 2.937*** | 2.891*** | 4.299*** | 4.206*** |
| Treatment (High AI literacy) (SE) | (0.130) | (0.128) | (0.328) | (0.318) | (0.355) | (0.344) | (0.437) | (0.408) |
| Difference | 0.406** | 0.412** | 1.168*** | 1.335*** | 1.048** | 0.982** | 1.502*** | 1.293** |
| Difference (SE) | (0.181) | (0.176) | (0.424) | (0.435) | (0.451) | (0.437) | (0.578) | (0.563) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean (Low AI literacy) | 1.921 | 1.921 | 0.710 | 0.710 | 1.615 | 1.615 | 2.213 | 2.213 |
| Control mean (High AI literacy) | 1.771 | 1.771 | 0.704 | 0.704 | 1.743 | 1.743 | 2.077 | 2.077 |
| Observations | 653 | 653 | 653 | 653 | 653 | 653 | 653 | 653 |

*Notes:* Notes: Outcome is points achieved per minute on each task. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). For each task, two specifications are reported: without and with controls. Treatment effects are from OLS regressions of the outcome on the treatment indicator, an indicator for above-median AI literacy, and their interaction; the interaction term identifies the differential treatment effect for apprentices with above-median AI literacy. Heteroscedasticity-robust standard errors in parentheses. Control means refer to the control-group average of the outcome within the corresponding AI-literacy subgroup. The full sample pools the Application Development and System Integration subsamples. ***p< 0.01, **p< 0.05, *p< 0.1.

### Table A.16 (p. 55) — Heterogeneous Treatment Effects on Comprehension, by AI Literacy

Cells found on the page: 60/60 (table_cells).

|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment (Low AI literacy) | -0.005 | -0.008 | 0.051 | 0.074** | 0.057* | 0.072** | -0.003 | 0.044 |
| Treatment (Low AI literacy) (SE) | (0.023) | (0.023) | (0.033) | (0.031) | (0.030) | (0.028) | (0.037) | (0.030) |
| Treatment (High AI literacy) | 0.015 | 0.016 | 0.069** | 0.064** | 0.111*** | 0.111*** | 0.064* | 0.045 |
| Treatment (High AI literacy) (SE) | (0.026) | (0.027) | (0.032) | (0.032) | (0.032) | (0.029) | (0.037) | (0.029) |
| Difference | 0.020 | 0.024 | 0.018 | -0.010 | 0.054 | 0.039 | 0.067 | 0.001 |
| Difference (SE) | (0.035) | (0.036) | (0.046) | (0.044) | (0.044) | (0.040) | (0.053) | (0.041) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean (Low AI literacy) | 0.873 | 0.873 | 0.655 | 0.655 | 0.671 | 0.671 | 0.718 | 0.718 |
| Control mean (High AI literacy) | 0.850 | 0.850 | 0.652 | 0.652 | 0.626 | 0.626 | 0.684 | 0.684 |
| Observations | 653 | 653 | 653 | 653 | 653 | 653 | 653 | 653 |

*Notes:* Notes: Outcome is the share of comprehension questions answered correctly for each task. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). For each task, two specifications are reported: without and with controls. Treatment effects are from OLS regressions of the outcome on the treatment indicator, an indicator for above-median AI literacy, and their interaction; the interaction term identifies the differential treatment effect for apprentices with above-median AI literacy. Heteroscedasticity-robust standard errors in parentheses. Control means refer to the control-group average of the outcome within the corresponding AI-literacy subgroup. The full sample pools the Application Development and System Integration subsamples. ***p< 0.01, **p< 0.05, *p< 0.1.

### Table A.17 (p. 56) — Heterogeneous Treatment Effects on Productivity (Share of Points Achieved), by Education

Cells found on the page: 60/60 (table_cells).

|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment (No university entrance qualification) | 0.011 | 0.003 | 0.457*** | 0.463*** | 0.320*** | 0.322*** | 0.340*** | 0.343*** |
| Treatment (No university entrance qualification) (SE) | (0.027) | (0.027) | (0.037) | (0.038) | (0.037) | (0.036) | (0.040) | (0.036) |
| Treatment (University entrance qualification) | -0.002 | -0.005 | 0.434*** | 0.429*** | 0.235*** | 0.243*** | 0.280*** | 0.288*** |
| Treatment (University entrance qualification) (SE) | (0.022) | (0.021) | (0.028) | (0.028) | (0.028) | (0.027) | (0.032) | (0.026) |
| Difference | -0.013 | -0.008 | -0.023 | -0.034 | -0.085* | -0.079* | -0.060 | -0.055 |
| Difference (SE) | (0.035) | (0.034) | (0.047) | (0.048) | (0.047) | (0.045) | (0.051) | (0.045) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean (No university entrance qualification) | 0.341 | 0.341 | 0.188 | 0.188 | 0.363 | 0.363 | 0.406 | 0.406 |
| Control mean (University entrance qualification) | 0.451 | 0.451 | 0.233 | 0.233 | 0.414 | 0.414 | 0.448 | 0.448 |
| Observations | 616 | 616 | 616 | 616 | 616 | 616 | 616 | 616 |

*Notes:* Notes: Outcome is the share of points achieved on each task. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). For each task, two specifications are reported: without and with controls. Education control variables are not included this time. Treatment effects are from OLS regressions of the outcome on the treatment indicator, an indicator for holding a university-of-applied-sciences entrance qualification or a higher degree, and their interaction; the interaction term identifies the differential treatment effect for apprentices with higher pre-apprenticeship education. Heteroscedasticity-robust standard errors in parentheses. Control means refer to the control-group average of the outcome within the corresponding educational subgroup. The full sample pools the Application Development and System Integration subsamples. ***p< 0.01, **p< 0.05, *p< 0.1.

### Table A.18 (p. 57) — Robustness: Heterogeneous Treatment Effects on Productivity (Share of Points Achieved), by Education (Dummy = 1 if General University Entrance Qualification or Higher)

Cells found on the page: 60/60 (table_cells).

|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment (No university entrance qualification) | 0.041 | 0.032 | 0.453*** | 0.459*** | 0.292*** | 0.297*** | 0.325*** | 0.332*** |
| Treatment (No university entrance qualification) (SE) | (0.025) | (0.025) | (0.033) | (0.033) | (0.033) | (0.032) | (0.036) | (0.032) |
| Treatment (University entrance qualification) | -0.002 | -0.004 | 0.434*** | 0.431*** | 0.235*** | 0.242*** | 0.280*** | 0.288*** |
| Treatment (University entrance qualification) (SE) | (0.022) | (0.021) | (0.028) | (0.028) | (0.028) | (0.027) | (0.032) | (0.026) |
| Difference | -0.043 | -0.037 | -0.019 | -0.028 | -0.057 | -0.055 | -0.045 | -0.044 |
| Difference (SE) | (0.033) | (0.033) | (0.043) | (0.044) | (0.044) | (0.042) | (0.048) | (0.042) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean (No university entrance qualification) | 0.337 | 0.337 | 0.198 | 0.198 | 0.365 | 0.365 | 0.387 | 0.387 |
| Control mean (University entrance qualification) | 0.451 | 0.451 | 0.233 | 0.233 | 0.414 | 0.414 | 0.448 | 0.448 |
| Observations | 673 | 673 | 673 | 673 | 673 | 673 | 673 | 673 |

*Notes:* Notes: Outcome is the share of points achieved on each task. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). For each task, two specifications are reported: without and with controls. Education control variables are not included this time. Treatment effects are from OLS regressions of the outcome on the treatment indicator, an indicator for holding a general university entrance qualification or a higher degree, and their interaction; the interaction term identifies the differential treatment effect for apprentices with higher pre-apprenticeship education. Heteroscedasticity-robust standard errors in parentheses. Control means refer to the control-group average of the outcome within the corresponding educational subgroup. The full sample pools the Application Development and System Integration subsamples. ***p< 0.01, **p< 0.05, *p< 0.1.

### Table A.19 (p. 58) — Heterogeneous Treatment Effects on Points per Minute, by Education.

Cells found on the page: 60/60 (table_cells).

|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment (No university entrance qualification) | 0.116 | 0.015 | 2.933*** | 2.815*** | 2.750*** | 2.656*** | 4.161*** | 4.127*** |
| Treatment (No university entrance qualification) (SE) | (0.153) | (0.154) | (0.373) | (0.366) | (0.371) | (0.369) | (0.510) | (0.525) |
| Treatment (University entrance qualification) | 0.037 | 0.005 | 2.839*** | 2.734*** | 2.325*** | 2.377*** | 3.295*** | 3.367*** |
| Treatment (University entrance qualification) (SE) | (0.116) | (0.116) | (0.275) | (0.261) | (0.306) | (0.305) | (0.376) | (0.376) |
| Difference | -0.078 | -0.010 | -0.094 | -0.081 | -0.426 | -0.279 | -0.866 | -0.761 |
| Difference (SE) | (0.192) | (0.195) | (0.463) | (0.470) | (0.481) | (0.490) | (0.634) | (0.673) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean (No university entrance qualification) | 1.626 | 1.626 | 0.651 | 0.651 | 1.666 | 1.666 | 2.249 | 2.249 |
| Control mean (University entrance qualification) | 2.021 | 2.021 | 0.731 | 0.731 | 1.703 | 1.703 | 2.146 | 2.146 |
| Observations | 616 | 616 | 616 | 616 | 616 | 616 | 616 | 616 |

*Notes:* Notes: Outcome is the points achieved per minute on each task. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). For each task, two specifications are reported: without and with controls. Education control variables are not included this time. Treatment effects are from OLS regressions of the outcome on the treatment indicator, an indicator for holding a university-of-applied-sciences entrance qualification or a higher degree, and their interaction; the interaction term identifies the differential treatment effect for apprentices with higher pre-apprenticeship education. Heteroscedasticity-robust standard errors in parentheses. Control means refer to the control-group average of the outcome within the corresponding educational subgroup. The full sample pools the Application Development and System Integration subsamples. ***p< 0.01, **p< 0.05, *p< 0.1.

### Table A.20 (p. 59) — Heterogeneous Treatment Effects on Comprehension, by Education

Cells found on the page: 60/60 (table_cells).

|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment (No university entrance qualification) | 0.034 | 0.039 | 0.069 | 0.111*** | 0.093** | 0.103*** | 0.005 | 0.014 |
| Treatment (No university entrance qualification) (SE) | (0.033) | (0.033) | (0.042) | (0.042) | (0.037) | (0.035) | (0.043) | (0.037) |
| Treatment (University entrance qualification) | -0.016 | -0.019 | 0.063** | 0.060** | 0.074*** | 0.084*** | 0.036 | 0.055** |
| Treatment (University entrance qualification) (SE) | (0.021) | (0.021) | (0.028) | (0.028) | (0.028) | (0.027) | (0.035) | (0.027) |
| Difference | -0.049 | -0.058 | -0.006 | -0.051 | -0.019 | -0.019 | 0.032 | 0.041 |
| Difference (SE) | (0.039) | (0.040) | (0.051) | (0.051) | (0.046) | (0.044) | (0.055) | (0.046) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean (No university entrance qualification) | 0.804 | 0.804 | 0.601 | 0.601 | 0.649 | 0.649 | 0.716 | 0.716 |
| Control mean (University entrance qualification) | 0.898 | 0.898 | 0.668 | 0.668 | 0.654 | 0.654 | 0.697 | 0.697 |
| Observations | 616 | 616 | 616 | 616 | 616 | 616 | 616 | 616 |

*Notes:* Notes: Outcome is the share of comprehension questions answered correctly for each task. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). For each task, two specifications are reported: without and with controls. Education control variables are not included this time. Treatment effects are from OLS regressions of the outcome on the treatment indicator, an indicator for holding a university-of-applied-sciences entrance qualification or a higher degree, and their interaction; the interaction term identifies the differential treatment effect for apprentices with higher pre-apprenticeship education. Heteroscedasticity-robust standard errors in parentheses. Control means refer to the control-group average of the outcome within the corresponding educational subgroup. The full sample pools the Application Development and System Integration subsamples. ***p< 0.01, **p< 0.05, *p< 0.1.

### Table D.1 (p. 73) — Corrections for Multiple Hypothesis Testing, Average Treatment Effects

Cells found on the page: 60/60 (table_cells).

**Panel Treatment effects on productivity (System Integration)**

**Treatment effects on productivity (System Integration)**
|  | Coefficient (1) | Rand. Inference (2) | List-Shaikh-Xu (3) | Bonferroni (4) | Romano-Wolf (5) |
|---|---|---|---|---|---|
| Within | 0.402*** | <0.001 | <0.001 | 0.010 | 0.006 |
| Beyond 1 | 0.269*** | <0.001 | <0.001 | 0.010 | 0.009 |
| Beyond 2 | 0.203*** | <0.001 | <0.001 | 0.010 | 0.008 |

**Panel Treatment effects on productivity (Application Development)**

**Treatment effects on productivity (Application Development)**
|  | Coefficient (1) | Rand. Inference (2) | List-Shaikh-Xu (3) | Bonferroni (4) | Romano-Wolf (5) |
|---|---|---|---|---|---|
| Within | 0.508*** | <0.001 | <0.001 | 0.010 | 0.009 |
| Beyond 1 | 0.249*** | <0.001 | <0.001 | 0.010 | 0.006 |
| Beyond 2 | 0.544*** | <0.001 | <0.001 | 0.010 | 0.005 |

**Panel Treatment effects on productivity per minute (System Integration)**

**Treatment effects on productivity per minute (System Integration)**
|  | Coefficient (1) | Rand. Inference (2) | List-Shaikh-Xu (3) | Bonferroni (4) | Romano-Wolf (5) |
|---|---|---|---|---|---|
| Within | 1.645*** | <0.001 | <0.001 | 0.010 | 0.007 |
| Beyond 1 | 2.519*** | <0.001 | <0.001 | 0.010 | 0.010 |
| Beyond 2 | 3.134*** | <0.001 | <0.001 | 0.010 | 0.006 |

**Panel Treatment effects on productivity per minute (Application Development)**

**Treatment effects on productivity per minute (Application Development)**
|  | Coefficient (1) | Rand. Inference (2) | List-Shaikh-Xu (3) | Bonferroni (4) | Romano-Wolf (5) |
|---|---|---|---|---|---|
| Within | 5.206*** | <0.001 | <0.001 | 0.010 | 0.007 |
| Beyond 1 | 1.709*** | <0.001 | <0.001 | 0.010 | 0.005 |
| Beyond 2 | 4.248*** | <0.001 | <0.001 | 0.010 | 0.008 |

**Panel Treatment effects on comprehension (System Integration)**

**Treatment effects on comprehension (System Integration)**
|  | Coefficient (1) | Rand. Inference (2) | List-Shaikh-Xu (3) | Bonferroni (4) | Romano-Wolf (5) |
|---|---|---|---|---|---|
| Within | 0.091*** | <0.001 | <0.001 | 0.010 | 0.007 |
| Beyond 1 | 0.110*** | <0.001 | <0.001 | 0.010 | 0.008 |
| Beyond 2 | -0.009 | 0.662 | 0.892 | 1.000 | 1.000 |

**Panel Treatment effects on comprehension (Application Development)**

**Treatment effects on comprehension (Application Development)**
|  | Coefficient (1) | Rand. Inference (2) | List-Shaikh-Xu (3) | Bonferroni (4) | Romano-Wolf (5) |
|---|---|---|---|---|---|
| Within | -0.006 | 0.884 | 0.884 | 1.000 | 0.884 |
| Beyond 1 | 0.069 | 0.105 | 0.571 | 1.000 | 0.837 |
| Beyond 2 | 0.179*** | 0.002 | 0.017 | 0.050 | 0.022 |

**Panel Treatment effects on task enjoyment (System Integration)**

**Treatment effects on task enjoyment (System Integration)**
|  | Coefficient (1) | Rand. Inference (2) | List-Shaikh-Xu (3) | Bonferroni (4) | Romano-Wolf (5) |
|---|---|---|---|---|---|
| Within | 0.312*** | <0.001 | <0.001 | 0.010 | 0.009 |
| Beyond 1 | -0.121 | 0.158 | 0.680 | 1.000 | 1.000 |
| Beyond 2 | 0.073 | 0.401 | 0.923 | 1.000 | 1.000 |

**Panel Treatment effects on task enjoyment (Application Development)**

**Treatment effects on task enjoyment (Application Development)**
|  | Coefficient (1) | Rand. Inference (2) | List-Shaikh-Xu (3) | Bonferroni (4) | Romano-Wolf (5) |
|---|---|---|---|---|---|
| Within | -0.087 | 0.554 | 0.907 | 1.000 | 1.000 |
| Beyond 1 | 0.099 | 0.515 | 0.942 | 1.000 | 1.000 |
| Beyond 2 | 0.470*** | 0.011 | 0.107 | 0.330 | 0.121 |

**Panel Treatment effects on frustration (System Integration)**

**Treatment effects on frustration (System Integration)**
|  | Coefficient (1) | Rand. Inference (2) | List-Shaikh-Xu (3) | Bonferroni (4) | Romano-Wolf (5) |
|---|---|---|---|---|---|
| Within | -0.568*** | <0.001 | <0.001 | 0.010 | 0.010 |
| Beyond 1 | -0.098 | 0.326 | 0.904 | 1.000 | 1.000 |
| Beyond 2 | -0.160* | 0.087 | 0.534 | 1.000 | 0.780 |

**Panel Treatment effects on frustration (Application Development)**

**Treatment effects on frustration (Application Development)**
|  | Coefficient (1) | Rand. Inference (2) | List-Shaikh-Xu (3) | Bonferroni (4) | Romano-Wolf (5) |
|---|---|---|---|---|---|
| Within | -0.505*** | <0.001 | 0.009 | 0.030 | 0.014 |
| Beyond 1 | -0.290*** | 0.049 | 0.381 | 1.000 | 0.493 |
| Beyond 2 | -0.491*** | 0.002 | 0.019 | 0.060 | 0.024 |

*Notes:* Notes: This table reports treatment effects estimated via multiple hypothesis testing regression with 3,000 bootstrap replications. P-values < 0.10 are highlighted in bold. The sample is split into two subgroups: Application Development and System Integration. For comparison, Column (1) reports OLS coefficients along with significance stars based on robust standard errors (***p< 0.01, **p< 0.05, *p< 0.1), as displayed in the main tables. The p-values in Column (2) are derived using randomization inference (RI) based on 3,000 permutations. Column (3) reports p-values adjusted for multiple hypothesis testing following List, Shaikh, and Xu (2019). Column (4) reports Bonferroni-corrected p-values. Column (5) reports Romano-Wolf stepdown p-values. All regressions include the full set of controls and use robust standard errors.

### Table D.3 (p. 75) — Share of Points Achieved: Treatment Effects (Robustness)

Cells found on the page: 60/60 (table_cells).

**Panel Application Development**

**Application Development**
|  | Baseline (1) | Within (2) | Beyond 1 (3) | Beyond 2 (4) |
|---|---|---|---|---|
| Main analysis sample | 0.021 | 0.508*** | 0.249*** | 0.544*** |
| Main analysis sample (SE) | (0.032) | (0.044) | (0.040) | (0.039) |
| Excluding unmotivated students | 0.008 | 0.505*** | 0.228*** | 0.539*** |
| Excluding unmotivated students (SE) | (0.037) | (0.047) | (0.046) | (0.043) |
| Excluding students aware of the research questions | -0.007 | 0.511*** | 0.223*** | 0.521*** |
| Excluding students aware of the research questions (SE) | (0.036) | (0.048) | (0.047) | (0.045) |
| Excluding other specializations | 0.024 | 0.510*** | 0.255*** | 0.551*** |
| Excluding other specializations (SE) | (0.033) | (0.044) | (0.041) | (0.040) |
| Excluding students who use other internet sources | 0.007 | 0.507*** | 0.238*** | 0.548*** |
| Excluding students who use other internet sources (SE) | (0.034) | (0.047) | (0.042) | (0.041) |
| Excluding students free to leave after the experiment | -0.025 | 0.516*** | 0.226*** | 0.494*** |
| Excluding students free to leave after the experiment (SE) | (0.034) | (0.051) | (0.047) | (0.048) |

**Panel System Integration**

**System Integration**
|  | Baseline (1) | Within (2) | Beyond 1 (3) | Beyond 2 (4) |
|---|---|---|---|---|
| Main analysis sample | 0.009 | 0.402*** | 0.269*** | 0.203*** |
| Main analysis sample (SE) | (0.019) | (0.025) | (0.024) | (0.022) |
| Excluding unmotivated students | 0.013 | 0.405*** | 0.264*** | 0.186*** |
| Excluding unmotivated students (SE) | (0.021) | (0.026) | (0.025) | (0.023) |
| Excluding students aware of the research questions | -0.000 | 0.384*** | 0.251*** | 0.187*** |
| Excluding students aware of the research questions (SE) | (0.022) | (0.028) | (0.028) | (0.024) |
| Excluding other specializations | 0.004 | 0.402*** | 0.264*** | 0.196*** |
| Excluding other specializations (SE) | (0.020) | (0.025) | (0.024) | (0.022) |
| Excluding students who use other internet sources | 0.022 | 0.406*** | 0.276*** | 0.203*** |
| Excluding students who use other internet sources (SE) | (0.020) | (0.026) | (0.025) | (0.022) |
| Excluding students free to leave after the experiment | 0.003 | 0.410*** | 0.276*** | 0.213*** |
| Excluding students free to leave after the experiment (SE) | (0.023) | (0.029) | (0.029) | (0.025) |

*Notes:* Notes: Outcome is the share of points achieved on each task. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). Treatment coefficients are from OLS regressions of the outcome on the treatment indicator, including the full set of controls; heteroscedasticity-robust standard errors in parentheses. Rows are grouped by specialization (Application Development, System Integration); within each specialization: Main analysis sample (full sample); Excluding unmotivated apprentices (N = 589; AD N = 168, SI N = 421); Excluding apprentices aware of the research questions (N = 614; AD N = 172, SI N = 442); Excluding other specializations (N = 653; AD N = 194, SI N = 459); Excluding apprentices who use other internet sources (N = 619; AD N = 178, SI N = 441); Excluding apprentices free to leave after the experiment (N = 510; AD N = 156, SI N = 354). See Appendix D for subsample definitions. The full regression table for the main analysis sample is reported in Appendix Table A.4. ***p< 0.01, **p< 0.05, *p< 0.1.

### Table D.4 (p. 76) — Points per Minute: Treatment Effects (Robustness)

Cells found on the page: 60/60 (table_cells).

**Panel Application Development**

**Application Development**
|  | Baseline (1) | Within (2) | Beyond 1 (3) | Beyond 2 (4) |
|---|---|---|---|---|
| Main analysis sample | 0.135 | 5.206*** | 1.709*** | 4.248*** |
| Main analysis sample (SE) | (0.176) | (0.585) | (0.317) | (0.466) |
| Excluding unmotivated students | -0.016 | 4.616*** | 1.349*** | 3.822*** |
| Excluding unmotivated students (SE) | (0.197) | (0.557) | (0.291) | (0.409) |
| Excluding students aware of the research questions | -0.080 | 5.127*** | 1.599*** | 3.847*** |
| Excluding students aware of the research questions (SE) | (0.209) | (0.680) | (0.400) | (0.511) |
| Excluding other specializations | 0.157 | 5.279*** | 1.752*** | 4.307*** |
| Excluding other specializations (SE) | (0.178) | (0.601) | (0.325) | (0.475) |
| Excluding students who use other internet sources | 0.063 | 5.128*** | 1.454*** | 4.054*** |
| Excluding students who use other internet sources (SE) | (0.183) | (0.640) | (0.308) | (0.463) |
| Excluding students free to leave after the experiment | -0.190 | 4.680*** | 1.531*** | 3.743*** |
| Excluding students free to leave after the experiment (SE) | (0.202) | (0.601) | (0.375) | (0.543) |

**Panel System Integration**

**System Integration**
|  | Baseline (1) | Within (2) | Beyond 1 (3) | Beyond 2 (4) |
|---|---|---|---|---|
| Main analysis sample | 0.043 | 1.645*** | 2.519*** | 3.134*** |
| Main analysis sample (SE) | (0.101) | (0.106) | (0.265) | (0.343) |
| Excluding unmotivated students | 0.033 | 1.648*** | 2.391*** | 3.012*** |
| Excluding unmotivated students (SE) | (0.107) | (0.108) | (0.275) | (0.367) |
| Excluding students aware of the research questions | -0.028 | 1.566*** | 2.359*** | 2.867*** |
| Excluding students aware of the research questions (SE) | (0.110) | (0.120) | (0.288) | (0.365) |
| Excluding other specializations | 0.045 | 1.665*** | 2.564*** | 3.158*** |
| Excluding other specializations (SE) | (0.101) | (0.108) | (0.270) | (0.351) |
| Excluding students who use other internet sources | 0.085 | 1.638*** | 2.582*** | 3.183*** |
| Excluding students who use other internet sources (SE) | (0.103) | (0.113) | (0.283) | (0.369) |
| Excluding students free to leave after the experiment | -0.076 | 1.537*** | 2.273*** | 2.936*** |
| Excluding students free to leave after the experiment (SE) | (0.114) | (0.120) | (0.284) | (0.368) |

*Notes:* Notes: Outcome is points achieved per minute spent on each task. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). Treatment coefficients are from OLS regressions of the outcome on the treatment indicator, including the full set of controls; heteroscedasticity-robust standard errors in parentheses. Rows are grouped by specialization (Application Development, System Integration); within each specialization: Main analysis sample (full sample); Excluding unmotivated apprentices (N = 589; AD N = 168, SI N = 421); Excluding apprentices aware of the research questions (N = 614; AD N = 172, SI N = 442); Excluding other specializations (N = 653; AD N = 194, SI N = 459); Excluding apprentices who use other internet sources (N = 619; AD N = 178, SI N = 441); Excluding apprentices free to leave after the experiment (N = 510; AD N = 156, SI N = 354). See Appendix D for subsample definitions. The full regression table for the main analysis sample is reported in Appendix Table A.7. ***p< 0.01, **p< 0.05, *p< 0.1.

### Table D.5 (p. 77) — Answer Given: Treatment Effects (Robustness)

Cells found on the page: 60/60 (table_cells).

**Panel Application Development**

**Application Development**
|  | Baseline (1) | Within (2) | Beyond 1 (3) | Beyond 2 (4) |
|---|---|---|---|---|
| Main analysis sample | -0.011 | 0.109** | 0.058 | 0.163*** |
| Main analysis sample (SE) | (0.019) | (0.053) | (0.046) | (0.059) |
| Excluding unmotivated students | -0.043* | 0.125** | 0.028 | 0.173*** |
| Excluding unmotivated students (SE) | (0.024) | (0.054) | (0.055) | (0.062) |
| Excluding students aware of the research questions | -0.015 | 0.121** | 0.063 | 0.195*** |
| Excluding students aware of the research questions (SE) | (0.022) | (0.055) | (0.055) | (0.065) |
| Excluding other specializations | -0.011 | 0.106** | 0.052 | 0.160*** |
| Excluding other specializations (SE) | (0.020) | (0.053) | (0.047) | (0.059) |
| Excluding students who use other internet sources | -0.015 | 0.138*** | 0.060 | 0.198*** |
| Excluding students who use other internet sources (SE) | (0.022) | (0.052) | (0.047) | (0.058) |
| Excluding students free to leave after the experiment | – | 0.057 | 0.060 | 0.152** |
| Excluding students free to leave after the experiment (SE) |  | (0.062) | (0.056) | (0.071) |

**Panel System Integration**

**System Integration**
|  | Baseline (1) | Within (2) | Beyond 1 (3) | Beyond 2 (4) |
|---|---|---|---|---|
| Main analysis sample | -0.020 | 0.110*** | -0.002 | 0.019 |
| Main analysis sample (SE) | (0.018) | (0.025) | (0.017) | (0.015) |
| Excluding unmotivated students | -0.016 | 0.106*** | -0.005 | 0.010 |
| Excluding unmotivated students (SE) | (0.018) | (0.025) | (0.014) | (0.014) |
| Excluding students aware of the research questions | -0.008 | 0.121*** | -0.025 | 0.013 |
| Excluding students aware of the research questions (SE) | (0.019) | (0.029) | (0.018) | (0.015) |
| Excluding other specializations | -0.026 | 0.101*** | -0.001 | 0.020 |
| Excluding other specializations (SE) | (0.017) | (0.025) | (0.018) | (0.015) |
| Excluding students who use other internet sources | -0.009 | 0.111*** | -0.007 | 0.017 |
| Excluding students who use other internet sources (SE) | (0.017) | (0.026) | (0.018) | (0.016) |
| Excluding students free to leave after the experiment | -0.024 | 0.146*** | 0.013 | 0.023 |
| Excluding students free to leave after the experiment (SE) | (0.018) | (0.029) | (0.021) | (0.017) |

*Notes:* Notes: Outcome is an indicator equal to one if the participant provided an answer to the task (i.e., did not skip it). Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). Treatment coefficients are from OLS regressions of the outcome on the treatment indicator, including the full set of controls; heteroscedasticity-robust standard errors in parentheses. Rows are grouped by specialization (Application Development, System Integration); within each specialization: Main analysis sample (full sample); Excluding unmotivated apprentices (N = 589; AD N = 168, SI N = 421); Excluding apprentices aware of the research questions (N = 614; AD N = 172, SI N = 442); Excluding other specializations (N = 653; AD N = 194, SI N = 459); Excluding apprentices who use other internet sources (N = 619; AD N = 178, SI N = 441); Excluding apprentices free to leave after the experiment (N = 510; AD N = 156, SI N = 354). See Appendix D for subsample definitions. The full regression table for the main analysis sample is reported in Appendix Table A.5. ***p< 0.01, **p< 0.05, *p< 0.1.

### Table D.6 (p. 78) — Comprehension: Treatment Effects (Robustness)

Cells found on the page: 60/60 (table_cells).

**Panel Application Development**

**Application Development**
|  | Baseline (1) | Within (2) | Beyond 1 (3) | Beyond 2 (4) |
|---|---|---|---|---|
| Main analysis sample | -0.014 | -0.006 | 0.069 | 0.179*** |
| Main analysis sample (SE) | (0.029) | (0.040) | (0.043) | (0.055) |
| Excluding unmotivated students | -0.033 | -0.028 | 0.055 | 0.144** |
| Excluding unmotivated students (SE) | (0.033) | (0.039) | (0.047) | (0.062) |
| Excluding students aware of the research questions | -0.064* | -0.006 | 0.058 | 0.201*** |
| Excluding students aware of the research questions (SE) | (0.033) | (0.046) | (0.051) | (0.062) |
| Excluding other specializations | -0.014 | -0.011 | 0.065 | 0.180*** |
| Excluding other specializations (SE) | (0.030) | (0.040) | (0.043) | (0.055) |
| Excluding students who use other internet sources | -0.023 | 0.003 | 0.098** | 0.179*** |
| Excluding students who use other internet sources (SE) | (0.032) | (0.042) | (0.044) | (0.058) |
| Excluding students free to leave after the experiment | -0.035 | -0.002 | 0.109** | 0.209*** |
| Excluding students free to leave after the experiment (SE) | (0.030) | (0.044) | (0.047) | (0.060) |

**Panel System Integration**

**System Integration**
|  | Baseline (1) | Within (2) | Beyond 1 (3) | Beyond 2 (4) |
|---|---|---|---|---|
| Main analysis sample | 0.023 | 0.091*** | 0.110*** | -0.009 |
| Main analysis sample (SE) | (0.021) | (0.026) | (0.023) | (0.021) |
| Excluding unmotivated students | 0.016 | 0.069** | 0.105*** | -0.021 |
| Excluding unmotivated students (SE) | (0.022) | (0.027) | (0.025) | (0.021) |
| Excluding students aware of the research questions | 0.023 | 0.069** | 0.096*** | -0.017 |
| Excluding students aware of the research questions (SE) | (0.023) | (0.029) | (0.025) | (0.023) |
| Excluding other specializations | 0.018 | 0.088*** | 0.111*** | -0.007 |
| Excluding other specializations (SE) | (0.021) | (0.026) | (0.023) | (0.021) |
| Excluding students who use other internet sources | 0.015 | 0.078*** | 0.103*** | -0.015 |
| Excluding students who use other internet sources (SE) | (0.022) | (0.027) | (0.024) | (0.022) |
| Excluding students free to leave after the experiment | 0.024 | 0.099*** | 0.129*** | -0.016 |
| Excluding students free to leave after the experiment (SE) | (0.024) | (0.031) | (0.026) | (0.024) |

*Notes:* Notes: Outcome is the share of comprehension questions answered correctly for each task. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). Treatment coefficients are from OLS regressions of the outcome on the treatment indicator, including the full set of controls; heteroscedasticity-robust standard errors in parentheses. Rows are grouped by specialization (Application Development, System Integration); within each specialization: Main analysis sample (full sample); Excluding unmotivated apprentices (N = 589; AD N = 168, SI N = 421); Excluding apprentices aware of the research questions (N = 614; AD N = 172, SI N = 442); Excluding other specializations (N = 653; AD N = 194, SI N = 459); Excluding apprentices who use other internet sources (N = 619; AD N = 178, SI N = 441); Excluding apprentices free to leave after the experiment (N = 510; AD N = 156, SI N = 354). See Appendix D for subsample definitions. The full regression table for the main analysis sample is reported in Appendix Table A.9. ***p <0.01, ** p< 0.05, *p< 0.1.

### Table D.7 (p. 79) — Task Experience – Fun: Treatment Effects (Robustness)

Cells found on the page: 60/60 (table_cells).

**Panel Application Development**

**Application Development**
|  | Baseline (1) | Within (2) | Beyond 1 (3) | Beyond 2 (4) |
|---|---|---|---|---|
| Main analysis sample | -0.103 | -0.087 | 0.099 | 0.470*** |
| Main analysis sample (SE) | (0.138) | (0.150) | (0.155) | (0.172) |
| Excluding unmotivated students | 0.019 | -0.038 | 0.176 | 0.605*** |
| Excluding unmotivated students (SE) | (0.136) | (0.163) | (0.165) | (0.188) |
| Excluding students aware of the research questions | -0.180 | -0.093 | 0.101 | 0.490** |
| Excluding students aware of the research questions (SE) | (0.159) | (0.176) | (0.184) | (0.201) |
| Excluding other specializations | -0.112 | -0.103 | 0.085 | 0.441** |
| Excluding other specializations (SE) | (0.138) | (0.152) | (0.156) | (0.172) |
| Excluding students who use other internet sources | -0.115 | -0.062 | 0.217 | 0.507*** |
| Excluding students who use other internet sources (SE) | (0.147) | (0.158) | (0.161) | (0.183) |
| Excluding students free to leave after the experiment | -0.208 | -0.140 | 0.061 | 0.536*** |
| Excluding students free to leave after the experiment (SE) | (0.154) | (0.173) | (0.180) | (0.184) |

**Panel System Integration**

**System Integration**
|  | Baseline (1) | Within (2) | Beyond 1 (3) | Beyond 2 (4) |
|---|---|---|---|---|
| Main analysis sample | -0.069 | 0.312*** | -0.121 | 0.073 |
| Main analysis sample (SE) | (0.091) | (0.088) | (0.088) | (0.087) |
| Excluding unmotivated students | -0.010 | 0.323*** | -0.128 | 0.012 |
| Excluding unmotivated students (SE) | (0.094) | (0.095) | (0.092) | (0.091) |
| Excluding students aware of the research questions | -0.069 | 0.340*** | -0.094 | 0.132 |
| Excluding students aware of the research questions (SE) | (0.104) | (0.099) | (0.095) | (0.098) |
| Excluding other specializations | -0.083 | 0.305*** | -0.139 | 0.059 |
| Excluding other specializations (SE) | (0.092) | (0.089) | (0.089) | (0.089) |
| Excluding students who use other internet sources | -0.058 | 0.302*** | -0.098 | 0.122 |
| Excluding students who use other internet sources (SE) | (0.093) | (0.090) | (0.092) | (0.090) |
| Excluding students free to leave after the experiment | -0.092 | 0.410*** | -0.091 | 0.048 |
| Excluding students free to leave after the experiment (SE) | (0.104) | (0.099) | (0.103) | (0.101) |

*Notes:* Notes: Outcome is apprentices’ agreement that the task was fun. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). Treatment coefficients are from OLS regressions of the outcome on the treatment indicator, including the full set of controls; heteroscedasticity-robust standard errors in parentheses. Rows are grouped by specialization (Application Development, System Integration); within each specialization: Main analysis sample (full sample); Excluding unmotivated apprentices (N = 589; AD N = 168, SI N = 421); Excluding apprentices aware of the research questions (N = 614; AD N = 172, SI N = 442); Excluding other specializations (N = 653; AD N = 194, SI N = 459); Excluding apprentices who use other internet sources (N = 619; AD N = 178, SI N = 441); Excluding apprentices free to leave after the experiment (N = 510; AD N = 156, SI N = 354). See Appendix D for subsample definitions. The full regression table for the main analysis sample is reported in Appendix Table A.12. ***p< 0.01, **p< 0.05, *p< 0.1.

### Table D.8 (p. 80) — Task Experience – Frustrating: Treatment Effects (Robustness)

Cells found on the page: 60/60 (table_cells).

**Panel Application Development**

**Application Development**
|  | Baseline (1) | Within (2) | Beyond 1 (3) | Beyond 2 (4) |
|---|---|---|---|---|
| Main analysis sample | -0.001 | -0.505*** | -0.290* | -0.491*** |
| Main analysis sample (SE) | (0.145) | (0.160) | (0.147) | (0.150) |
| Excluding unmotivated students | 0.064 | -0.484*** | -0.300* | -0.545*** |
| Excluding unmotivated students (SE) | (0.158) | (0.173) | (0.166) | (0.170) |
| Excluding students aware of the research questions | 0.136 | -0.455** | -0.283 | -0.458*** |
| Excluding students aware of the research questions (SE) | (0.171) | (0.183) | (0.172) | (0.174) |
| Excluding other specializations | 0.021 | -0.520*** | -0.270* | -0.468*** |
| Excluding other specializations (SE) | (0.144) | (0.161) | (0.150) | (0.152) |
| Excluding students who use other internet sources | -0.046 | -0.517*** | -0.233 | -0.567*** |
| Excluding students who use other internet sources (SE) | (0.155) | (0.172) | (0.156) | (0.156) |
| Excluding students free to leave after the experiment | 0.046 | -0.459** | -0.281 | -0.502*** |
| Excluding students free to leave after the experiment (SE) | (0.163) | (0.184) | (0.172) | (0.172) |

**Panel System Integration**

**System Integration**
|  | Baseline (1) | Within (2) | Beyond 1 (3) | Beyond 2 (4) |
|---|---|---|---|---|
| Main analysis sample | -0.017 | -0.568*** | -0.098 | -0.160* |
| Main analysis sample (SE) | (0.094) | (0.090) | (0.098) | (0.094) |
| Excluding unmotivated students | -0.049 | -0.587*** | -0.119 | -0.141 |
| Excluding unmotivated students (SE) | (0.098) | (0.096) | (0.103) | (0.102) |
| Excluding students aware of the research questions | 0.055 | -0.561*** | -0.044 | -0.141 |
| Excluding students aware of the research questions (SE) | (0.103) | (0.101) | (0.109) | (0.105) |
| Excluding other specializations | -0.005 | -0.550*** | -0.089 | -0.147 |
| Excluding other specializations (SE) | (0.094) | (0.091) | (0.099) | (0.095) |
| Excluding students who use other internet sources | -0.022 | -0.587*** | -0.102 | -0.182* |
| Excluding students who use other internet sources (SE) | (0.098) | (0.094) | (0.102) | (0.097) |
| Excluding students free to leave after the experiment | -0.074 | -0.721*** | -0.076 | -0.175 |
| Excluding students free to leave after the experiment (SE) | (0.105) | (0.102) | (0.111) | (0.107) |

*Notes:* Notes: Outcome is apprentices’ agreement that the task was frustrating. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). Treatment coefficients are from OLS regressions of the outcome on the treatment indicator, including the full set of controls; heteroscedasticity-robust standard errors in parentheses. Rows are grouped by specialization (Application Development, System Integration); within each specialization: Main analysis sample (full sample); Excluding unmotivated apprentices (N = 589; AD N = 168, SI N = 421); Excluding apprentices aware of the research questions (N = 614; AD N = 172, SI N = 442); Excluding other specializations (N = 653; AD N = 194, SI N = 459); Excluding apprentices who use other internet sources (N = 619; AD N = 178, SI N = 441); Excluding apprentices free to leave after the experiment (N = 510; AD N = 156, SI N = 354). See Appendix D for subsample definitions. The full regression table for the main analysis sample is reported in Appendix Table A.13. ***p< 0.01, **p< 0.05, * p< 0.1.

### Table E.1 (p. 83) — Average Treatment Effects on Task Boredom (“I found the task boring”), by Task

Cells found on the page: 60/60 (table_cells).

**Panel Full sample**

**Full sample**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.124* | 0.074 | 0.286*** | 0.271*** | 0.211*** | 0.182** | 0.101 | 0.099 |
| Treatment (SE) | (0.074) | (0.074) | (0.076) | (0.077) | (0.080) | (0.081) | (0.079) | (0.079) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.003 | 0.003 | 0.001 | 0.001 | 0.002 | 0.002 | 0.002 | 0.002 |
| Observations | 673 | 673 | 673 | 673 | 673 | 673 | 673 | 673 |

**Panel Application Development**

**Application Development**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.197 | 0.131 | 0.362** | 0.409*** | 0.253* | 0.265 | 0.336** | 0.380** |
| Treatment (SE) | (0.139) | (0.141) | (0.147) | (0.148) | (0.145) | (0.164) | (0.145) | (0.152) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.000 | 0.000 | 0.000 | 0.000 | -0.000 | -0.000 | 0.000 | 0.000 |
| Observations | 199 | 199 | 199 | 199 | 199 | 199 | 199 | 199 |

**Panel System Integration**

**System Integration**
|  | Baseline (1) | Baseline (2) | Within (3) | Within (4) | Beyond 1 (5) | Beyond 1 (6) | Beyond 2 (7) | Beyond 2 (8) |
|---|---|---|---|---|---|---|---|---|
| Treatment | 0.095 | 0.055 | 0.254*** | 0.237*** | 0.184* | 0.161* | -0.017 | -0.003 |
| Treatment (SE) | (0.087) | (0.088) | (0.089) | (0.091) | (0.095) | (0.097) | (0.093) | (0.093) |
| Controls |  | ✓ |  | ✓ |  | ✓ |  | ✓ |
| Control mean | 0.004 | 0.004 | 0.001 | 0.001 | 0.002 | 0.002 | 0.003 | 0.003 |
| Observations | 474 | 474 | 474 | 474 | 474 | 474 | 474 | 474 |

*Notes:* Notes: Outcome is apprentices’ agreement with the statement “I found the task boring” (Likert scale), standardized by the control-group mean and standard deviation within each sample. Columns correspond to the four tasks ordered by required skill level: Baseline (pre-treatment), Within (within curriculum), and Beyond 1/Beyond 2 (beyond curriculum). For each task, two specifications are reported: without and with controls. Treatment coefficients are from OLS regressions of the outcome on the treatment indicator; heteroscedasticity-robust standard errors in parentheses. Control means refer to the control-group average of the outcome. The full sample pools the Application Development and System Integration subsamples. ***p< 0.01, **p< 0.05, *p< 0.1.

### Figure 1 (p. 19) — Average Treatment Effects on Productivity (Share of Points Achieved), by Task

Outcome is the share of points achieved on each task. Shows treatment effects estimated via OLS.

| label | value |
|---|---|
| Within (Full sample) | +0.44*** |
| Beyond 1 (Full sample) | +0.26*** |
| Beyond 2 (Full sample) | +0.31*** |
| Within (Application Development) | +0.51*** |
| Beyond 1 (Application Development) | +0.25*** |
| Beyond 2 (Application Development) | +0.54*** |
| Within (System Integration) | +0.40*** |
| Beyond 1 (System Integration) | +0.27*** |
| Beyond 2 (System Integration) | +0.20*** |

Numbers found on the page: 9/9.

### Figure 2 (p. 21) — Average Treatment Effects on Productivity per Minute, by Task

Outcome is the number of points achieved per minute spent on the task. Shows treatment effects estimated via OLS.

| label | value |
|---|---|
| Within (Full sample) | +2.74*** |
| Beyond 1 (Full sample) | +2.31*** |
| Beyond 2 (Full sample) | +3.47*** |
| Within (Application Development) | +5.21*** |
| Beyond 1 (Application Development) | +1.71*** |
| Beyond 2 (Application Development) | +4.25*** |
| Within (System Integration) | +1.64*** |
| Beyond 1 (System Integration) | +2.52*** |
| Beyond 2 (System Integration) | +3.13*** |

Numbers found on the page: 9/9.

### Figure 3 (p. 22) — Average Treatment Effects on Comprehension (Share of Questions Correct), by Task

Outcome is the share of comprehension questions answered correctly after each task. Shows treatment effects estimated via OLS.

| label | value |
|---|---|
| Within (Full sample) | +0.07*** |
| Beyond 1 (Full sample) | +0.10*** |
| Beyond 2 (Full sample) | +0.04** |
| Within (Application Development) | -0.01 |
| Beyond 1 (Application Development) | +0.07 |
| Beyond 2 (Application Development) | +0.18*** |
| Within (System Integration) | +0.09*** |
| Beyond 1 (System Integration) | +0.11*** |
| Beyond 2 (System Integration) | -0.01 |

Numbers found on the page: 9/9.

### Figure A.6 (p. 45) — Average Treatment Effects on the Extensive Margin of Productivity (Answer Given), by Task

Outcome is an indicator equal to one if the participant gave an answer on the respective task. Shows treatment effects estimated via OLS.

| label | value |
|---|---|
| Within (Full sample) | +0.11*** |
| Beyond 1 (Full sample) | +0.01 |
| Beyond 2 (Full sample) | +0.06*** |
| Within (Application Development) | +0.11** |
| Beyond 1 (Application Development) | +0.06 |
| Beyond 2 (Application Development) | +0.16*** |
| Within (System Integration) | +0.11*** |
| Beyond 1 (System Integration) | -0.00 |
| Beyond 2 (System Integration) | +0.02 |

Numbers found on the page: 9/9.

### Numbers stated in the text

- p. 19 ✓ “In the full sample, it raises productivity by 44 percentage points on the Within task and by 26 and 31 percentage points on the Beyond 1 and Beyond 2 tasks, respectively.” — Increase in productivity by AI across tasks.
- p. 19 ✓ “The largest effect is observed on the Beyond 2 machine-learning task, where AI access raises productivity by 54 percentage points.” — Largest productivity increase in Beyond 2 task.
- p. 19 ✓ “Without AI, apprentices achieve only 4% of the available points on this task.” — Control group performance on Beyond 2 task.
- p. 19 ✓ “AI also substantially improves performance on the Within task, increasing the share of points achieved by 51 percentage points from a control-group mean of 20%.” — Performance improvement on the Within task.
- p. 19 ✓ “On the Beyond 1 task, control-group performance is somewhat higher at 28%, and AI raises performance by 25 percentage points.” — Performance on the Beyond 1 task.
- p. 20 ✗ “The largest effect is observed on the Within task, where AI access raises performance by 40 percentage points from a control-group mean of 23%.” — Performance improvement on the Within task for System Integration.
- p. 20 ✓ “At the same time, AI also substantially improves performance on both tasks beyond the apprenticeship curriculum, increasing the share of points achieved by 27 percentage points on Beyond 1 and 20 percentage points on Beyond 2.” — Performance improvements on Beyond tasks for System Integration.
- p. 20 ✓ “AI increases the probability of submitting a substantive answer by 11 percentage points on the Within task and by 6 percentage points on Beyond 2 in the full sample, while the effect on Beyond 1 is small and statistically insignificant.” — Increase in probability of submitting an answer.
- p. 20 ✓ “In the full sample, these differences range from 27 to 43 percentage points.” — Higher scores for AI access on the intensive margin.
- p. 21 ✓ “Apprentices in the treatment group achieve on average between 2.3 and 3.5 additional points per minute, with the largest gain observed on Beyond 2.” — Increase in points achieved per minute.
- p. 22 ✓ “icant, ranging from 1.7 to 4.3 additional points per minute for Application Development and from 2.5 to 3.1 additional points per minute for System Integration” — Points per minute effects on Beyond tasks.
- p. 22 ✓ “By contrast, AI access increases comprehension by 6.7 percentage points on the Within task and 9.7 percentage points on Beyond 1.” — Increase in comprehension on tasks.
- p. 22 ✓ “The effect on Beyond 2 is smaller (4.4 percentage points) but remains statistically significant.” — Comprehension effect on Beyond 2 task.
- p. 23 ✓ “Among Application Development apprentices, comprehension gains are concentrated on Beyond 2 (17.9 percentage points), the task with by far the lowest control-group performance (30.7%).” — Comprehension gains on Beyond 2 task for Application Development.
- p. 23 ✓ “Among System Integration apprentices, treatment effects are concentrated on the Within and Beyond 1 tasks (9.1 and 11.0 percentage points, respectively), while effects on Beyond 2 are close to zero.” — Comprehension gains on tasks for System Integration.
- p. 23 ✓ “Overall, 12.68% of treated apprentices either self-reported using AI (6.05%) or were observed submitting a prompt (9.34%) during at least one comprehension block.” — Share of apprentices using AI during comprehension.
- p. 23 ✓ “For Application Development apprentices, treatment substantially reduces frustration on both the Within and Beyond 2 tasks, by 0.51 SD and 0.49 SD, respectively.” — Reduction in frustration on tasks.
- p. 23 ✓ “On the Beyond 2 machine-learning task, treatment also raises enjoyment by 0.47 SD.” — Increase in enjoyment on Beyond 2 task.
- p. 23 ✓ “For System Integration apprentices, treatment reduces frustration by 0.57 SD on the Within task, the largest frustration-reducing effect across all tasks, and raises enjoyment by 0.31 SD.” — Task experience improvements on Within task.
- p. 23 ✓ “Frustration also declines on both Beyond tasks, although the effects are considerably smaller and statistically significant only for Beyond 2 (–0.16 SD).” — Frustration reduction on Beyond tasks.
- p. 25 ✓ “treatment effect is 52 percentage points for apprentices with high AI literacy compared with 38 percentage points for those with low AI literacy, a differential of 14 percentage points significant at the 1% level” — Heterogeneous productivity effect by AI literacy.
- p. 25 ✓ “On Beyond 2, the corresponding treatment effects are 34 and 28 percentage points, with a smaller differential of 7 percentage points that is statistically significant at the 10% level.” — Differential AI literacy treatment effect on Beyond 2.
- p. 25 ✓ “On Beyond 1, however, apprentices with lower pre-apprenticeship education benefit more from AI: the treatment effect is 32 percentage points for apprentices without a university-of-applied-sciences entrance qualification, compared with 24 percentage points for those with this qualification, a difference of 8 percentage points that is statistically significant at the 10% level.” — Differential treatment effect on Beyond 1 by education.
- p. 26 ✓ “We define never-takers as people in the treatment group who visited ChatGPT for less than fifteen seconds and created no prompts, which is the case for 15 apprentices.” — Number of never-takers in the treatment group.
- p. 26 ✓ “AI use is nearly universal: only 5% report never using such tools, while the large majority use them at vocational school (84%), at their training firm (77%), and privately (77%).” — Pre-existing AI experience among apprentices.
- p. 26 ✓ “Prompt-level interaction data are available for 65% of the treatment group; Appendix Table B.5 shows that data availability is not systematically related to education, prior AI use, or AI use during the experiment.” — Share of treatment group with prompt-level interaction data.
- p. 27 ✓ “Among AI users, apprentices submit 6.3 prompts on average across the three post-treatment tasks.” — Average number of prompts submitted.
- p. 27 ✓ “in the multivariate specifications, exact copying is associated with increases in the share of points achieved of 18 percentage points on Within, 20 percentage points on Beyond 1, and 13 percentage points on Beyond 2.” — Association between exact copying and productivity.

## c. The estimates mapped to the estimands

### E1 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table A.4, panel Application Development, col Within (4), row Treatment | OLS with controls |  | 0.204 |  |  |  |  | 199 | 0.508*** | 0.508 | regression_coefficient | share | 0.044 |  |  |  |  | individual apprentice | p. 37 ✓ “0.508***” | p. 19 ✓ “AI also substantially improves performance on the Within task, increasing the share of points achieved by 51 percentage points from a control-group mean of 20%.” |
| E1_supp | supporting | Table A.4, panel Application Development, col Within (3), row Treatment | OLS without controls |  | 0.204 |  |  |  |  | 199 | 0.528*** | 0.528 | regression_coefficient | share | 0.041 |  |  |  |  | individual apprentice | p. 37 ✓ “0.528***” |  |
| E1_rob_unmotivated | robustness | Table D.3, panel Application Development, col Within (2), row Excluding unmotivated students | OLS with controls, excluding unmotivated students |  | 0.204 |  |  |  |  |  | 0.505*** | 0.505 | regression_coefficient | share | 0.047 |  |  |  |  | individual apprentice | p. 76 ✓ “0.505***” |  |
| E1_rob_mht | robustness | Table D.1, panel Treatment effects on productivity (Application Development), col Romano-Wolf (5), row Within | Multiple hypothesis testing adjustment (Romano-Wolf) |  |  |  |  |  |  |  | 0.508*** | 0.508 | regression_coefficient | share |  |  | 0.009 |  |  | individual apprentice | p. 37 ✓ “0.009” |  |

*Why E1_main is the main estimate:* The authors lead with the regression with controls in the text and figures.

### E2 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Table A.4, panel Application Development, col Beyond 1 (6), row Treatment | OLS with controls |  | 0.275 |  |  |  |  | 199 | 0.249*** | 0.249 | regression_coefficient | share | 0.04 |  |  |  |  | individual apprentice | p. 37 ✓ “0.249***” | p. 19 ✓ “On the Beyond 1 task, control-group performance is somewhat higher at 28%, and AI raises performance by 25 percentage points.” |
| E2_supp | supporting | Table A.4, panel Application Development, col Beyond 1 (5), row Treatment | OLS without controls |  | 0.275 |  |  |  |  | 199 | 0.244*** | 0.244 | regression_coefficient | share | 0.038 |  |  |  |  | individual apprentice | p. 37 ✓ “0.244***” |  |
| E2_rob_unmotivated | robustness | Table D.3, panel Application Development, col Beyond 1 (3), row Excluding unmotivated students | OLS with controls, excluding unmotivated students |  | 0.275 |  |  |  |  |  | 0.228*** | 0.228 | regression_coefficient | share | 0.046 |  |  |  |  | individual apprentice | p. 36 ✓ “0.228***” |  |

*Why E2_main is the main estimate:* The authors lead with the regression with controls.

### E3 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Table A.4, panel Application Development, col Beyond 2 (8), row Treatment | OLS with controls |  | 0.036 |  |  |  |  | 199 | 0.544*** | 0.544 | regression_coefficient | share | 0.039 |  |  |  |  | individual apprentice | p. 37 ✓ “0.544***” | p. 19 ✓ “The largest effect is observed on the Beyond 2 machine-learning task, where AI access raises productivity by 54 percentage points.” |
| E3_supp | supporting | Table A.4, panel Application Development, col Beyond 2 (7), row Treatment | OLS without controls |  | 0.036 |  |  |  |  | 199 | 0.552*** | 0.552 | regression_coefficient | share | 0.037 |  |  |  |  | individual apprentice | p. 37 ✓ “0.552***” |  |
| E3_rob_unmotivated | robustness | Table D.3, panel Application Development, col Beyond 2 (4), row Excluding unmotivated students | OLS with controls, excluding unmotivated students |  | 0.036 |  |  |  |  |  | 0.539*** | 0.539 | regression_coefficient | share | 0.043 |  |  |  |  | individual apprentice | p. 78 ✓ “0.539***” |  |

*Why E3_main is the main estimate:* The authors lead with the regression with controls.

### E4 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Table A.7, panel Application Development, col Within (4), row Treatment | OLS with controls |  | 0.547 |  |  |  |  | 199 | 5.206*** | 5.206 | regression_coefficient | points per minute | 0.585 |  |  |  |  | individual apprentice | p. 46 ✓ “5.206***” |  |
| E4_supp | supporting | Table A.7, panel Application Development, col Within (3), row Treatment | OLS without controls |  | 0.547 |  |  |  |  | 199 | 5.395*** | 5.395 | regression_coefficient | points per minute | 0.561 |  |  |  |  | individual apprentice | p. 46 ✓ “5.395***” |  |
| E4_rob_winsorized | robustness | Table A.8, panel Application Development, col Within (4), row Treatment | OLS with controls, winsorized outcome |  | 0.547 |  |  |  |  | 199 | 5.206*** | 5.206 | regression_coefficient | points per minute | 0.585 |  |  |  |  | individual apprentice | p. 47 ✓ “5.206***” |  |

*Why E4_main is the main estimate:* The authors lead with the regression with controls.

### E5 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table A.7, panel Application Development, col Beyond 1 (6), row Treatment | OLS with controls |  | 0.955 |  |  |  |  | 199 | 1.709*** | 1.709 | regression_coefficient | points per minute | 0.317 |  |  |  |  | individual apprentice | p. 46 ✓ “1.709***” | p. 22 ✓ “icant, ranging from 1.7 to 4.3 additional points per minute for Application Development” |
| E5_supp | supporting | Table A.7, panel Application Development, col Beyond 1 (5), row Treatment | OLS without controls |  | 0.955 |  |  |  |  | 199 | 1.742*** | 1.742 | regression_coefficient | points per minute | 0.303 |  |  |  |  | individual apprentice | p. 46 ✓ “1.742***” |  |

*Why E5_main is the main estimate:* The authors lead with the regression with controls.

### E6 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Table A.7, panel Application Development, col Beyond 2 (8), row Treatment | OLS with controls |  | 0.199 |  |  |  |  | 199 | 4.248*** | 4.248 | regression_coefficient | points per minute | 0.466 |  |  |  |  | individual apprentice | p. 46 ✓ “4.248***” |  |
| E6_supp | supporting | Table A.7, panel Application Development, col Beyond 2 (7), row Treatment | OLS without controls |  | 0.199 |  |  |  |  | 199 | 4.284*** | 4.284 | regression_coefficient | points per minute | 0.421 |  |  |  |  | individual apprentice | p. 46 ✓ “4.284***” |  |

*Why E6_main is the main estimate:* The authors lead with the regression with controls.

### E7 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Extensive margin: Gave an answer, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Table A.5, panel Application Development, col Within (4), row Treatment | OLS with controls |  | 0.837 |  |  |  |  | 199 | 0.109** | 0.109 | regression_coefficient | proportion | 0.053 |  |  |  |  | individual apprentice | p. 43 ✓ “0.109**” |  |
| E7_supp | supporting | Table A.5, panel Application Development, col Within (3), row Treatment | OLS without controls |  | 0.837 |  |  |  |  | 199 | 0.107** | 0.107 | regression_coefficient | proportion | 0.045 |  |  |  |  | individual apprentice | p. 43 ✓ “0.107**” |  |

*Why E7_main is the main estimate:* The authors lead with the regression with controls.

### E8 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Extensive margin: Gave an answer, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Table A.5, panel Application Development, col Beyond 1 (6), row Treatment | OLS with controls |  | 0.87 |  |  |  |  | 199 | 0.058 | 0.058 | regression_coefficient | proportion | 0.046 |  |  |  |  | individual apprentice | p. 43 ✓ “0.058” |  |
| E8_supp | supporting | Table A.5, panel Application Development, col Beyond 1 (5), row Treatment | OLS without controls |  | 0.87 |  |  |  |  | 199 | 0.046 | 0.046 | regression_coefficient | proportion | 0.044 |  |  |  |  | individual apprentice | p. 43 ✓ “0.046” |  |

*Why E8_main is the main estimate:* The authors lead with the regression with controls.

### E9 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Extensive margin: Gave an answer, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Table A.5, panel Application Development, col Beyond 2 (8), row Treatment | OLS with controls |  | 0.728 |  |  |  |  | 199 | 0.163*** | 0.163 | regression_coefficient | proportion | 0.059 |  |  |  |  | individual apprentice | p. 43 ✓ “0.163***” |  |
| E9_supp | supporting | Table A.5, panel Application Development, col Beyond 2 (7), row Treatment | OLS without controls |  | 0.728 |  |  |  |  | 199 | 0.169*** | 0.169 | regression_coefficient | proportion | 0.055 |  |  |  |  | individual apprentice | p. 43 ✓ “0.169***” |  |

*Why E9_main is the main estimate:* The authors lead with the regression with controls.

### E10 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Intensive margin: Share of points (if answer given), at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Table A.6, panel Application Development, col Within (4), row Treatment | OLS with controls |  | 0.244 |  |  |  |  | 178 | 0.504*** | 0.504 | regression_coefficient | share | 0.045 |  |  |  |  | individual apprentice | p. 44 ✓ “0.504***” |  |
| E10_supp | supporting | Table A.6, panel Application Development, col Within (3), row Treatment | OLS without controls |  | 0.244 |  |  |  |  | 178 | 0.532*** | 0.532 | regression_coefficient | share | 0.04 |  |  |  |  | individual apprentice | p. 44 ✓ “0.532***” |  |

*Why E10_main is the main estimate:* The authors lead with the regression with controls.

### E11 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Intensive margin: Share of points (if answer given), at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table A.6, panel Application Development, col Beyond 1 (6), row Treatment | OLS with controls |  | 0.316 |  |  |  |  | 178 | 0.251*** | 0.251 | regression_coefficient | share | 0.039 |  |  |  |  | individual apprentice | p. 44 ✓ “0.251***” |  |
| E11_supp | supporting | Table A.6, panel Application Development, col Beyond 1 (5), row Treatment | OLS without controls |  | 0.316 |  |  |  |  | 178 | 0.250*** | 0.25 | regression_coefficient | share | 0.037 |  |  |  |  | individual apprentice | p. 44 ✓ “0.250***” |  |

*Why E11_main is the main estimate:* The authors lead with the regression with controls.

### E12 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Intensive margin: Share of points (if answer given), at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Table A.6, panel Application Development, col Beyond 2 (8), row Treatment | OLS with controls |  | 0.049 |  |  |  |  | 163 | 0.602*** | 0.602 | regression_coefficient | share | 0.04 |  |  |  |  | individual apprentice | p. 44 ✓ “0.602***” |  |
| E12_supp | supporting | Table A.6, panel Application Development, col Beyond 2 (7), row Treatment | OLS without controls |  | 0.049 |  |  |  |  | 163 | 0.606*** | 0.606 | regression_coefficient | share | 0.036 |  |  |  |  | individual apprentice | p. 44 ✓ “0.606***” |  |

*Why E12_main is the main estimate:* The authors lead with the regression with controls.

### E13 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | Table A.9, panel Application Development, col Within (4), row Treatment | OLS with controls |  | 0.647 |  |  |  |  | 199 | -0.006 | -0.006 | regression_coefficient | share | 0.04 |  |  |  |  | individual apprentice | p. 48 ✓ “-0.006” |  |
| E13_supp | supporting | Table A.9, panel Application Development, col Within (3), row Treatment | OLS without controls |  | 0.647 |  |  |  |  | 199 | 0.005 | 0.005 | regression_coefficient | share | 0.041 |  |  |  |  | individual apprentice | p. 48 ✓ “0.005” |  |
| E13_rob_exc_ai | robustness | Table A.10, panel Application Development, col Within (4), row Treatment | OLS with controls, excluding AI users during comprehension |  | 0.647 |  |  |  |  | 180 | 0.011 | 0.011 | regression_coefficient | share | 0.041 |  |  |  |  | individual apprentice | p. 49 ✓ “0.011” |  |

*Why E13_main is the main estimate:* The authors lead with the regression with controls.

### E14 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | Table A.9, panel Application Development, col Beyond 1 (6), row Treatment | OLS with controls |  | 0.486 |  |  |  |  | 199 | 0.069 | 0.069 | regression_coefficient | share | 0.043 |  |  |  |  | individual apprentice | p. 48 ✓ “0.069” |  |
| E14_supp | supporting | Table A.9, panel Application Development, col Beyond 1 (5), row Treatment | OLS without controls |  | 0.486 |  |  |  |  | 199 | 0.053 | 0.053 | regression_coefficient | share | 0.04 |  |  |  |  | individual apprentice | p. 48 ✓ “0.053” |  |

*Why E14_main is the main estimate:* The authors lead with the regression with controls.

### E15 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | Table A.9, panel Application Development, col Beyond 2 (8), row Treatment | OLS with controls |  | 0.307 |  |  |  |  | 199 | 0.179*** | 0.179 | regression_coefficient | share | 0.055 |  |  |  |  | individual apprentice | p. 48 ✓ “0.179***” | p. 23 ✓ “Among Application Development apprentices, comprehension gains are concentrated on Beyond 2 (17.9 percentage points)” |
| E15_supp | supporting | Table A.9, panel Application Development, col Beyond 2 (7), row Treatment | OLS without controls |  | 0.307 |  |  |  |  | 199 | 0.174*** | 0.174 | regression_coefficient | share | 0.049 |  |  |  |  | individual apprentice | p. 48 ✓ “0.174***” |  |

*Why E15_main is the main estimate:* The authors lead with the regression with controls.

### E16 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Task enjoyment, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Table A.12, panel Application Development, col Within (4), row Treatment | OLS with controls |  | 0.0 |  |  |  |  | 199 | -0.087 | -0.087 | regression_coefficient | SDs | 0.15 |  |  |  |  | individual apprentice | p. 51 ✓ “-0.087” |  |
| E16_supp | supporting | Table A.12, panel Application Development, col Within (3), row Treatment | OLS without controls |  | 0.0 |  |  |  |  | 199 | -0.056 | -0.056 | regression_coefficient | SDs | 0.14 |  |  |  |  | individual apprentice | p. 51 ✓ “-0.056” |  |

*Why E16_main is the main estimate:* The authors lead with the regression with controls.

### E17 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Task enjoyment, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | Table A.12, panel Application Development, col Beyond 1 (6), row Treatment | OLS with controls |  | 0.0 |  |  |  |  | 199 | 0.099 | 0.099 | regression_coefficient | SDs | 0.155 |  |  |  |  | individual apprentice | p. 51 ✓ “0.099” |  |
| E17_supp | supporting | Table A.12, panel Application Development, col Beyond 1 (5), row Treatment | OLS without controls |  | 0.0 |  |  |  |  | 199 | 0.081 | 0.081 | regression_coefficient | SDs | 0.141 |  |  |  |  | individual apprentice | p. 51 ✓ “0.081” |  |

*Why E17_main is the main estimate:* The authors lead with the regression with controls.

### E18 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Task enjoyment, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | Table A.12, panel Application Development, col Beyond 2 (8), row Treatment | OLS with controls |  | 0.0 |  |  |  |  | 199 | 0.470*** | 0.47 | regression_coefficient | SDs | 0.172 |  |  |  |  | individual apprentice | p. 51 ✓ “0.470***” | p. 23 ✓ “On the Beyond 2 machine-learning task, treatment also raises enjoyment by 0.47 SD.” |
| E18_supp | supporting | Table A.12, panel Application Development, col Beyond 2 (7), row Treatment | OLS without controls |  | 0.0 |  |  |  |  | 199 | 0.546*** | 0.546 | regression_coefficient | SDs | 0.164 |  |  |  |  | individual apprentice | p. 51 ✓ “0.546***” |  |

*Why E18_main is the main estimate:* The authors lead with the regression with controls.

### E19 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Task frustration, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | Table A.13, panel Application Development, col Within (4), row Treatment | OLS with controls |  | 0.0 |  |  |  |  | 199 | -0.505*** | -0.505 | regression_coefficient | SDs | 0.16 |  |  |  |  | individual apprentice | p. 52 ✓ “-0.505***” | p. 23 ✓ “For Application Development apprentices, treatment substantially reduces frustration on both the Within and Beyond 2 tasks, by 0.51 SD and 0.49 SD, respectively.” |
| E19_supp | supporting | Table A.13, panel Application Development, col Within (3), row Treatment | OLS without controls |  | 0.0 |  |  |  |  | 199 | -0.454*** | -0.454 | regression_coefficient | SDs | 0.151 |  |  |  |  | individual apprentice | p. 52 ✓ “-0.454***” |  |

*Why E19_main is the main estimate:* The authors lead with the regression with controls.

### E20 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Task frustration, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | Table A.13, panel Application Development, col Beyond 1 (6), row Treatment | OLS with controls |  | -0.0 |  |  |  |  | 199 | -0.290* | -0.29 | regression_coefficient | SDs | 0.147 |  |  |  |  | individual apprentice | p. 52 ✓ “-0.290*” |  |
| E20_supp | supporting | Table A.13, panel Application Development, col Beyond 1 (5), row Treatment | OLS without controls |  | -0.0 |  |  |  |  | 199 | -0.254* | -0.254 | regression_coefficient | SDs | 0.142 |  |  |  |  | individual apprentice | p. 52 ✓ “-0.254*” |  |

*Why E20_main is the main estimate:* The authors lead with the regression with controls.

### E21 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Task frustration, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | Table A.13, panel Application Development, col Beyond 2 (8), row Treatment | OLS with controls |  | -0.0 |  |  |  |  | 199 | -0.491*** | -0.491 | regression_coefficient | SDs | 0.15 |  |  | *** |  | individual | p. 52 ✓ “-0.491***” | p. 23 ✓ “For Application Development apprentices, treatment substantially reduces frustration on both the Within and Beyond 2 tasks, by 0.51 SD and 0.49 SD, respectively.” |
| E21_2 | supporting | Table A.13, panel Application Development, col Beyond 2 (7), row Treatment | OLS without controls |  | -0.0 |  |  |  |  | 199 | -0.484*** | -0.484 | regression_coefficient | SDs | 0.149 |  |  | *** |  | individual | p. 52 ✓ “-0.484***” |  |
| E21_3 | robustness | Table D.8, panel Application Development, col Beyond 2 (4), row Excluding unmotivated students | OLS with controls, excluding unmotivated students |  |  |  |  |  |  | 168 | -0.545*** | -0.545 | regression_coefficient | SDs | 0.17 |  |  | *** |  | individual | p. 83 ✓ “-0.545***” |  |
| E21_4 | robustness | Table D.8, panel Application Development, col Beyond 2 (4), row Excluding students aware of the research questions | OLS with controls, excluding students aware of the research questions |  |  |  |  |  |  | 172 | -0.458*** | -0.458 | regression_coefficient | SDs | 0.174 |  |  | *** |  | individual | p. 10 ✓ “-0.458***” |  |
| E21_5 | robustness | Table D.8, panel Application Development, col Beyond 2 (4), row Excluding other specializations | OLS with controls, excluding other specializations |  |  |  |  |  |  | 194 | -0.468*** | -0.468 | regression_coefficient | SDs | 0.152 |  |  | *** |  | individual | p. 79 ✓ “-0.468***” |  |
| E21_6 | robustness | Table D.8, panel Application Development, col Beyond 2 (4), row Excluding students who use other internet sources | OLS with controls, excluding students who use other internet sources |  |  |  |  |  |  | 178 | -0.567*** | -0.567 | regression_coefficient | SDs | 0.156 |  |  | *** |  | individual | p. 52 ✓ “-0.567***” |  |
| E21_7 | robustness | Table D.8, panel Application Development, col Beyond 2 (4), row Excluding students free to leave after the experiment | OLS with controls, excluding students free to leave after the experiment |  |  |  |  |  |  | 156 | -0.502*** | -0.502 | regression_coefficient | SDs | 0.172 |  |  | *** |  | individual | p. 52 ✓ “-0.502***” |  |
| E21_8 | robustness | Table D.1, panel Treatment effects on frustration (Application Development), col Romano-Wolf (5), row Beyond 2 | Romano-Wolf stepdown p-value |  | -0.0 |  |  |  |  | 199 | -0.491*** | -0.491 | regression_coefficient | SDs |  |  | 0.024 | 0.024 |  | individual | p. 24 ✓ “0.024” |  |

*Why E21_1 is the main estimate:* Preferred specification with controls, referenced in text

### E22 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Task boredom, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | Table E.1, panel Application Development, col Within (4), row Treatment | OLS with controls |  | 0.0 |  |  |  |  | 199 | 0.409*** | 0.409 | regression_coefficient | SDs | 0.148 |  |  | *** |  | individual | p. 79 ✓ “0.409***” |  |
| E22_2 | supporting | Table E.1, panel Application Development, col Within (3), row Treatment | OLS without controls |  | 0.0 |  |  |  |  | 199 | 0.362** | 0.362 | regression_coefficient | SDs | 0.147 |  |  | ** |  | individual | p. 86 ✓ “0.362**” |  |

*Why E22_1 is the main estimate:* Preferred specification with controls

### E23 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Task boredom, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | Table E.1, panel Application Development, col Beyond 1 (6), row Treatment | OLS with controls |  | -0.0 |  |  |  |  | 199 | 0.265 | 0.265 | regression_coefficient | SDs | 0.164 |  |  |  |  | individual | p. 10 ✓ “0.265” |  |
| E23_2 | supporting | Table E.1, panel Application Development, col Beyond 1 (5), row Treatment | OLS without controls |  | -0.0 |  |  |  |  | 199 | 0.253* | 0.253 | regression_coefficient | SDs | 0.145 |  |  | * |  | individual | p. 24 ✓ “0.253*” |  |

*Why E23_1 is the main estimate:* Preferred specification with controls

### E24 — In Application Development tasks, Treatment (ChatGPT access) versus Control (No internet) on Task boredom, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | Table E.1, panel Application Development, col Beyond 2 (8), row Treatment | OLS with controls |  | 0.0 |  |  |  |  | 199 | 0.380** | 0.38 | regression_coefficient | SDs | 0.152 |  |  | ** |  | individual | p. 82 ✓ “0.380**” |  |
| E24_2 | supporting | Table E.1, panel Application Development, col Beyond 2 (7), row Treatment | OLS without controls |  | 0.0 |  |  |  |  | 199 | 0.336** | 0.336 | regression_coefficient | SDs | 0.145 |  |  | ** |  | individual | p. 86 ✓ “0.336**” |  |

*Why E24_1 is the main estimate:* Preferred specification with controls

### E25 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_1 | main | Table A.4, panel System Integration, col Within (4), row Treatment | OLS with controls, printed as a proportion |  | 0.225 |  |  |  |  | 474 | 0.402*** | 0.402 | regression_coefficient | percentage points | 0.025 |  |  | *** |  | individual | p. 37 ✓ “0.402***” | p. 20 ✗ “The largest effect is observed on the Within task, where AI access raises performance by 40 percentage points from a control-group mean of 23%.” |
| E25_2 | supporting | Table A.4, panel System Integration, col Within (3), row Treatment | OLS without controls, printed as a proportion |  | 0.225 |  |  |  |  | 474 | 0.404*** | 0.404 | regression_coefficient | percentage points | 0.024 |  |  | *** |  | individual | p. 37 ✓ “0.404***” |  |
| E25_3 | robustness | Table A.3, panel System Integration, col Within, row GPT-5.4 nano | OLS with controls, graded with GPT-5.4 nano, printed as a proportion |  |  |  |  |  |  |  | 0.402*** | 0.402 | regression_coefficient | percentage points | 0.025 |  |  | *** |  | individual | p. 36 ✓ “0.402***” |  |
| E25_4 | robustness | Table A.3, panel System Integration, col Within, row Gemini 3.5 flash | OLS with controls, graded with Gemini 3.5 flash, printed as a proportion |  |  |  |  |  |  |  | 0.402*** | 0.402 | regression_coefficient | percentage points | 0.025 |  |  | *** |  | individual | p. 36 ✓ “0.402***” |  |
| E25_5 | robustness | Table A.3, panel System Integration, col Within, row Gemini 3.5 flash lite | OLS with controls, graded with Gemini 3.5 flash lite, printed as a proportion |  |  |  |  |  |  |  | 0.402*** | 0.402 | regression_coefficient | percentage points | 0.025 |  |  | *** |  | individual | p. 36 ✓ “0.402***” |  |
| E25_6 | robustness | Table A.3, panel System Integration, col Within, row Aggregated (mean) | OLS with controls, graded with aggregated models (mean), printed as a proportion |  |  |  |  |  |  |  | 0.402*** | 0.402 | regression_coefficient | percentage points | 0.025 |  |  | *** |  | individual | p. 36 ✓ “0.402***” |  |
| E25_7 | robustness | Table A.3, panel System Integration, col Within, row Aggregated (median) | OLS with controls, graded with aggregated models (median), printed as a proportion |  |  |  |  |  |  |  | 0.402*** | 0.402 | regression_coefficient | percentage points | 0.025 |  |  | *** |  | individual | p. 36 ✓ “0.402***” |  |
| E25_8 | robustness | Table D.3, panel System Integration, col Within (2), row Excluding unmotivated students | OLS with controls, excluding unmotivated students, printed as a proportion |  |  |  |  |  |  | 421 | 0.405*** | 0.405 | regression_coefficient | percentage points | 0.026 |  |  | *** |  | individual | p. 39 ✓ “0.405***” |  |
| E25_9 | robustness | Table D.3, panel System Integration, col Within (2), row Excluding students aware of the research questions | OLS with controls, excluding students aware of the research questions, printed as a proportion |  |  |  |  |  |  | 442 | 0.384*** | 0.384 | regression_coefficient | percentage points | 0.028 |  |  | *** |  | individual | p. 78 ✓ “0.384***” |  |
| E25_10 | robustness | Table D.3, panel System Integration, col Within (2), row Excluding other specializations | OLS with controls, excluding other specializations, printed as a proportion |  |  |  |  |  |  | 459 | 0.402*** | 0.402 | regression_coefficient | percentage points | 0.025 |  |  | *** |  | individual | p. 76 ✓ “0.402***” |  |
| E25_11 | robustness | Table D.3, panel System Integration, col Within (2), row Excluding students who use other internet sources | OLS with controls, excluding students who use other internet sources, printed as a proportion |  |  |  |  |  |  | 441 | 0.406*** | 0.406 | regression_coefficient | percentage points | 0.026 |  |  | *** |  | individual | p. 38 ✓ “0.406***” |  |
| E25_12 | robustness | Table D.3, panel System Integration, col Within (2), row Excluding students free to leave after the experiment | OLS with controls, excluding students free to leave after the experiment, printed as a proportion |  |  |  |  |  |  | 354 | 0.410*** | 0.41 | regression_coefficient | percentage points | 0.029 |  |  | *** |  | individual | p. 76 ✓ “0.410***” |  |
| E25_13 | robustness | Table D.1, panel Treatment effects on productivity (System Integration), col Romano-Wolf (5), row Within | Romano-Wolf stepdown p-value |  | 0.225 |  |  |  |  | 474 | 0.402*** | 0.402 | regression_coefficient | percentage points |  |  | 0.006 | 0.006 |  | individual | p. 28 ✓ “0.006” |  |

*Why E25_1 is the main estimate:* Preferred specification with controls, referenced in text

### E26 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_1 | main | Table A.4, panel System Integration, col Beyond 1 (6), row Treatment | OLS with controls; raw differences are printed as proportions; text states them as percentage points |  | 0.44 |  |  |  |  | 474 | 0.269*** | 0.269 | regression_coefficient | proportion | 0.024 |  |  | *** |  |  | p. 37 ✓ “Treatment \| 0.009 \| 0.009 \| 0.404*** \| 0.402*** \| 0.271*** \| 0.269*** \| 0.206*** \| 0.203*** Treatment (SE) \| (0.019) \| (0.019) \| (0.024) \| (0.025) \| (0.025) \| (0.024) \| (0.022) \| (0.022) Control mean \| 0.376 \| 0.376 \| 0.225 \| 0.225 \| 0.440 \| 0.440 \| 0.575 \| 0.575” | p. 20 ✓ “At the same time, AI also substantially improves performance on both tasks beyond the apprenticeship curriculum, increasing the share of points achieved by 27 percentage points on Beyond 1 and 20 percentage points on Beyond 2.” |
| E26_2 | supporting | Table A.4, panel System Integration, col Beyond 1 (5), row Treatment | OLS without controls |  | 0.44 |  |  |  |  | 474 | 0.271*** | 0.271 | regression_coefficient | proportion | 0.025 |  |  | *** |  |  | p. 37 ✓ “Treatment \| 0.009 \| 0.009 \| 0.404*** \| 0.402*** \| 0.271*** \| 0.269*** \| 0.206*** \| 0.203*** Treatment (SE) \| (0.019) \| (0.019) \| (0.024) \| (0.025) \| (0.025) \| (0.024) \| (0.022) \| (0.022)” |  |
| E26_3 | robustness | Table A.3, col System Integration Beyond 1, row GPT-5.4 mini | Graded with GPT-5.4 mini |  |  |  |  |  |  |  | 0.269*** | 0.269 | regression_coefficient | proportion | 0.024 |  |  | *** |  |  | p. 36 ✓ “GPT-5.4 mini \| 0.443*** \| 0.265*** \| 0.306*** \| 0.508*** \| 0.249*** \| 0.544*** \| 0.402*** \| 0.269*** \| 0.203*** GPT-5.4 mini (SE) \| (0.021) \| (0.020) \| (0.020) \| (0.044) \| (0.040) \| (0.039) \| (0.025) \| (0.024) \| (0.022)” |  |
| E26_4 | robustness | Table A.3, col System Integration Beyond 1, row GPT-5.4 nano | Graded with GPT-5.4 nano |  |  |  |  |  |  |  | 0.287*** | 0.287 | regression_coefficient | proportion | 0.024 |  |  | *** |  |  | p. 36 ✓ “GPT-5.4 nano \| 0.448*** \| 0.282*** \| 0.333*** \| 0.525*** \| 0.261*** \| 0.537*** \| 0.402*** \| 0.287*** \| 0.245*** GPT-5.4 nano (SE) \| (0.021) \| (0.020) \| (0.019) \| (0.042) \| (0.037) \| (0.038) \| (0.025) \| (0.024) \| (0.021)” |  |
| E26_5 | robustness | Table A.3, col System Integration Beyond 1, row Gemini 3.5 flash | Graded with Gemini 3.5 flash |  |  |  |  |  |  |  | 0.296*** | 0.296 | regression_coefficient | proportion | 0.025 |  |  | *** |  |  | p. 36 ✓ “Gemini 3.5 flash \| 0.452*** \| 0.290*** \| 0.332*** \| 0.540*** \| 0.274*** \| 0.582*** \| 0.402*** \| 0.296*** \| 0.225*** Gemini 3.5 flash (SE) \| (0.022) \| (0.021) \| (0.021) \| (0.045) \| (0.040) \| (0.041) \| (0.025) \| (0.025) \| (0.023)” |  |
| E26_6 | robustness | Table A.3, col System Integration Beyond 1, row Gemini 3.5 flash lite | Graded with Gemini 3.5 flash lite |  |  |  |  |  |  |  | 0.307*** | 0.307 | regression_coefficient | proportion | 0.025 |  |  | *** |  |  | p. 36 ✓ “Gemini 3.5 flash lite \| 0.454*** \| 0.292*** \| 0.341*** \| 0.548*** \| 0.254*** \| 0.587*** \| 0.402*** \| 0.307*** \| 0.235*** Gemini 3.5 flash lite (SE) \| (0.021) \| (0.021) \| (0.021) \| (0.044) \| (0.039) \| (0.041) \| (0.025) \| (0.025) \| (0.023)” |  |
| E26_7 | robustness | Table A.3, col System Integration Beyond 1, row Aggregated (mean) | Graded using aggregated mean across AI models |  |  |  |  |  |  |  | 0.288*** | 0.288 | regression_coefficient | proportion | 0.024 |  |  | *** |  |  | p. 36 ✓ “Aggregated (mean) \| 0.448*** \| 0.282*** \| 0.326*** \| 0.525*** \| 0.266*** \| 0.551*** \| 0.402*** \| 0.288*** \| 0.228*** Aggregated (mean) (SE) \| (0.021) \| (0.020) \| (0.020) \| (0.042) \| (0.038) \| (0.039) \| (0.025) \| (0.024) \| (0.022)” |  |
| E26_8 | robustness | Table A.3, col System Integration Beyond 1, row Aggregated (median) | Graded using aggregated median across AI models |  |  |  |  |  |  |  | 0.291*** | 0.291 | regression_coefficient | proportion | 0.024 |  |  | *** |  |  | p. 36 ✓ “Aggregated (median) \| 0.453*** \| 0.287*** \| 0.332*** \| 0.543*** \| 0.272*** \| 0.560*** \| 0.402*** \| 0.291*** \| 0.234*** Aggregated (median) (SE) \| (0.021) \| (0.020) \| (0.020) \| (0.044) \| (0.039) \| (0.039) \| (0.025) \| (0.024) \| (0.022)” |  |
| E26_9 | robustness | Table D.3, panel System Integration, col Beyond 1 (3), row Excluding unmotivated students | Excluding unmotivated students |  |  |  |  |  |  |  | 0.264*** | 0.264 | regression_coefficient | proportion | 0.025 |  |  | *** |  |  | p. 78 ✓ “Excluding unmotivated students 0.013 0.405*** 0.264*** 0.186*** (0.021) (0.026) (0.025) (0.023” |  |
| E26_10 | robustness | Table D.3, panel System Integration, col Beyond 1 (3), row Excluding students aware of the research questions | Excluding students aware of the research questions |  |  |  |  |  |  |  | 0.251*** | 0.251 | regression_coefficient | proportion | 0.028 |  |  | *** |  |  | p. 78 ✓ “Excluding students aware of the research questions \| -0.000 \| 0.384*** \| 0.251*** \| 0.187*** Excluding students aware of the research questions (SE) \| (0.022) \| (0.028) \| (0.028) \| (0.024)” |  |
| E26_11 | robustness | Table D.3, panel System Integration, col Beyond 1 (3), row Excluding other specializations | Excluding other specializations |  |  |  |  |  |  |  | 0.264*** | 0.264 | regression_coefficient | proportion | 0.024 |  |  | *** |  |  | p. 78 ✓ “Excluding other specializations \| 0.004 \| 0.402*** \| 0.264*** \| 0.196*** Excluding other specializations (SE) \| (0.020) \| (0.025) \| (0.024) \| (0.022)” |  |
| E26_12 | robustness | Table D.3, panel System Integration, col Beyond 1 (3), row Excluding students who use other internet sources | Excluding students who use other internet sources |  |  |  |  |  |  |  | 0.276*** | 0.276 | regression_coefficient | proportion | 0.025 |  |  | *** |  |  | p. 78 ✓ “Excluding students who use other internet sources \| 0.022 \| 0.406*** \| 0.276*** \| 0.203*** Excluding students who use other internet sources (SE) \| (0.020) \| (0.026) \| (0.025) \| (0.022)” |  |
| E26_13 | robustness | Table D.3, panel System Integration, col Beyond 1 (3), row Excluding students free to leave after the experiment | Excluding students free to leave after the experiment |  |  |  |  |  |  |  | 0.276*** | 0.276 | regression_coefficient | proportion | 0.029 |  |  | *** |  |  | p. 78 ✓ “Excluding students free to leave after the experiment \| 0.003 \| 0.410*** \| 0.276*** \| 0.213*** Excluding students free to leave after the experiment (SE) \| (0.023) \| (0.029) \| (0.029) \| (0.025)” |  |

*Why E26_1 is the main estimate:* Full-sample estimate in the main results table that carries the paper's preferred controls.

### E27 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_1 | main | Table A.4, panel System Integration, col Beyond 2 (8), row Treatment | OLS with controls |  | 0.575 |  |  |  |  | 474 | 0.203*** | 0.203 | regression_coefficient | proportion | 0.022 |  |  | *** |  |  | p. 37 ✓ “Treatment \| 0.009 \| 0.009 \| 0.404*** \| 0.402*** \| 0.271*** \| 0.269*** \| 0.206*** \| 0.203*** Treatment (SE) \| (0.019) \| (0.019) \| (0.024) \| (0.025) \| (0.025) \| (0.024) \| (0.022) \| (0.022) Control mean \| 0.376 \| 0.376 \| 0.225 \| 0.225 \| 0.440 \| 0.440 \| 0.575 \| 0.575” | p. 20 ✓ “At the same time, AI also substantially improves performance on both tasks beyond the apprenticeship curriculum, increasing the share of points achieved by 27 percentage points on Beyond 1 and 20 percentage points on Beyond 2.” |
| E27_2 | supporting | Table A.4, panel System Integration, col Beyond 2 (7), row Treatment | OLS without controls |  | 0.575 |  |  |  |  | 474 | 0.206*** | 0.206 | regression_coefficient | proportion | 0.022 |  |  | *** |  |  | p. 37 ✓ “Treatment \| 0.009 \| 0.009 \| 0.404*** \| 0.402*** \| 0.271*** \| 0.269*** \| 0.206*** \| 0.203*** Treatment (SE) \| (0.019) \| (0.019) \| (0.024) \| (0.025) \| (0.025) \| (0.024) \| (0.022) \| (0.022)” |  |
| E27_3 | robustness | Table A.3, col System Integration Beyond 2, row GPT-5.4 mini | Graded with GPT-5.4 mini |  |  |  |  |  |  |  | 0.203*** | 0.203 | regression_coefficient | proportion | 0.022 |  |  | *** |  |  | p. 36 ✓ “GPT-5.4 mini \| 0.443*** \| 0.265*** \| 0.306*** \| 0.508*** \| 0.249*** \| 0.544*** \| 0.402*** \| 0.269*** \| 0.203*** GPT-5.4 mini (SE) \| (0.021) \| (0.020) \| (0.020) \| (0.044) \| (0.040) \| (0.039) \| (0.025) \| (0.024) \| (0.022)” |  |
| E27_4 | robustness | Table A.3, col System Integration Beyond 2, row GPT-5.4 nano | Graded with GPT-5.4 nano |  |  |  |  |  |  |  | 0.245*** | 0.245 | regression_coefficient | proportion | 0.021 |  |  | *** |  |  | p. 36 ✓ “GPT-5.4 nano \| 0.448*** \| 0.282*** \| 0.333*** \| 0.525*** \| 0.261*** \| 0.537*** \| 0.402*** \| 0.287*** \| 0.245*** GPT-5.4 nano (SE) \| (0.021) \| (0.020) \| (0.019) \| (0.042) \| (0.037) \| (0.038) \| (0.025) \| (0.024) \| (0.021)” |  |
| E27_5 | robustness | Table A.3, col System Integration Beyond 2, row Gemini 3.5 flash | Graded with Gemini 3.5 flash |  |  |  |  |  |  |  | 0.225*** | 0.225 | regression_coefficient | proportion | 0.023 |  |  | *** |  |  | p. 36 ✓ “Gemini 3.5 flash \| 0.452*** \| 0.290*** \| 0.332*** \| 0.540*** \| 0.274*** \| 0.582*** \| 0.402*** \| 0.296*** \| 0.225*** Gemini 3.5 flash (SE) \| (0.022) \| (0.021) \| (0.021) \| (0.045) \| (0.040) \| (0.041) \| (0.025) \| (0.025) \| (0.023)” |  |
| E27_6 | robustness | Table A.3, col System Integration Beyond 2, row Gemini 3.5 flash lite | Graded with Gemini 3.5 flash lite |  |  |  |  |  |  |  | 0.235*** | 0.235 | regression_coefficient | proportion | 0.023 |  |  | *** |  |  | p. 36 ✓ “Gemini 3.5 flash lite \| 0.454*** \| 0.292*** \| 0.341*** \| 0.548*** \| 0.254*** \| 0.587*** \| 0.402*** \| 0.307*** \| 0.235*** Gemini 3.5 flash lite (SE) \| (0.021) \| (0.021) \| (0.021) \| (0.044) \| (0.039) \| (0.041) \| (0.025) \| (0.025) \| (0.023)” |  |
| E27_7 | robustness | Table A.3, col System Integration Beyond 2, row Aggregated (mean) | Graded using aggregated mean across AI models |  |  |  |  |  |  |  | 0.228*** | 0.228 | regression_coefficient | proportion | 0.022 |  |  | *** |  |  | p. 36 ✓ “Aggregated (mean) \| 0.448*** \| 0.282*** \| 0.326*** \| 0.525*** \| 0.266*** \| 0.551*** \| 0.402*** \| 0.288*** \| 0.228*** Aggregated (mean) (SE) \| (0.021) \| (0.020) \| (0.020) \| (0.042) \| (0.038) \| (0.039) \| (0.025) \| (0.024) \| (0.022)” |  |
| E27_8 | robustness | Table A.3, col System Integration Beyond 2, row Aggregated (median) | Graded using aggregated median across AI models |  |  |  |  |  |  |  | 0.234*** | 0.234 | regression_coefficient | proportion | 0.022 |  |  | *** |  |  | p. 36 ✓ “Aggregated (median) \| 0.453*** \| 0.287*** \| 0.332*** \| 0.543*** \| 0.272*** \| 0.560*** \| 0.402*** \| 0.291*** \| 0.234*** Aggregated (median) (SE) \| (0.021) \| (0.020) \| (0.020) \| (0.044) \| (0.039) \| (0.039) \| (0.025) \| (0.024) \| (0.022)” |  |
| E27_9 | robustness | Table D.3, panel System Integration, col Beyond 2 (4), row Excluding unmotivated students | Excluding unmotivated students |  |  |  |  |  |  |  | 0.186*** | 0.186 | regression_coefficient | proportion | 0.023 |  |  | *** |  |  | p. 78 ✓ “Excluding unmotivated students 0.013 0.405*** 0.264*** 0.186*** (0.021) (0.026) (0.025) (0.023” |  |
| E27_10 | robustness | Table D.3, panel System Integration, col Beyond 2 (4), row Excluding students aware of the research questions | Excluding students aware of the research questions |  |  |  |  |  |  |  | 0.187*** | 0.187 | regression_coefficient | proportion | 0.024 |  |  | *** |  |  | p. 78 ✓ “Excluding students aware of the research questions \| -0.000 \| 0.384*** \| 0.251*** \| 0.187*** Excluding students aware of the research questions (SE) \| (0.022) \| (0.028) \| (0.028) \| (0.024)” |  |
| E27_11 | robustness | Table D.3, panel System Integration, col Beyond 2 (4), row Excluding other specializations | Excluding other specializations |  |  |  |  |  |  |  | 0.196*** | 0.196 | regression_coefficient | proportion | 0.022 |  |  | *** |  |  | p. 78 ✓ “Excluding other specializations \| 0.004 \| 0.402*** \| 0.264*** \| 0.196*** Excluding other specializations (SE) \| (0.020) \| (0.025) \| (0.024) \| (0.022)” |  |
| E27_12 | robustness | Table D.3, panel System Integration, col Beyond 2 (4), row Excluding students who use other internet sources | Excluding students who use other internet sources |  |  |  |  |  |  |  | 0.203*** | 0.203 | regression_coefficient | proportion | 0.022 |  |  | *** |  |  | p. 78 ✓ “Excluding students who use other internet sources \| 0.022 \| 0.406*** \| 0.276*** \| 0.203*** Excluding students who use other internet sources (SE) \| (0.020) \| (0.026) \| (0.025) \| (0.022)” |  |
| E27_13 | robustness | Table D.3, panel System Integration, col Beyond 2 (4), row Excluding students free to leave after the experiment | Excluding students free to leave after the experiment |  |  |  |  |  |  |  | 0.213*** | 0.213 | regression_coefficient | proportion | 0.025 |  |  | *** |  |  | p. 78 ✓ “Excluding students free to leave after the experiment \| 0.003 \| 0.410*** \| 0.276*** \| 0.213*** Excluding students free to leave after the experiment (SE) \| (0.023) \| (0.029) \| (0.029) \| (0.025)” |  |

*Why E27_1 is the main estimate:* Full-sample estimate in the main results table that carries the paper's preferred controls.

### E28 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_1 | main | Table A.7, panel System Integration, col Within (4), row Treatment | OLS with controls |  | 0.765 |  |  |  |  | 474 | 1.645*** | 1.645 | regression_coefficient | points per minute | 0.106 |  |  | *** |  |  | p. 46 ✓ “Treatment \| 0.073 \| 0.043 \| 1.686*** \| 1.645*** \| 2.599*** \| 2.519*** \| 3.164*** \| 3.134*** Treatment (SE) \| (0.102) \| (0.101) \| (0.109) \| (0.106) \| (0.279) \| (0.265) \| (0.346) \| (0.343) Control mean \| 1.750 \| 1.750 \| 0.765 \| 0.765 \| 1.952 \| 1.952 \| 2.885 \| 2.885” |  |
| E28_2 | supporting | Table A.7, panel System Integration, col Within (3), row Treatment | OLS without controls |  | 0.765 |  |  |  |  | 474 | 1.686*** | 1.686 | regression_coefficient | points per minute | 0.109 |  |  | *** |  |  | p. 46 ✓ “Treatment \| 0.073 \| 0.043 \| 1.686*** \| 1.645*** \| 2.599*** \| 2.519*** \| 3.164*** \| 3.134*** Treatment (SE) \| (0.102) \| (0.101) \| (0.109) \| (0.106) \| (0.279) \| (0.265) \| (0.346) \| (0.343)” |  |
| E28_3 | robustness | Table A.8, panel System Integration, col Within (4), row Treatment | OLS with controls; winsorized at 1st and 99th percentiles |  | 0.765 |  |  |  |  | 474 | 1.645*** | 1.645 | regression_coefficient | points per minute | 0.106 |  |  | *** |  |  | p. 47 ✓ “Treatment \| 0.066 \| 0.037 \| 1.686*** \| 1.645*** \| 2.588*** \| 2.511*** \| 3.080*** \| 3.064*** Treatment (SE) \| (0.101) \| (0.100) \| (0.109) \| (0.106) \| (0.277) \| (0.263) \| (0.321) \| (0.326) Control mean \| 1.750 \| 1.750 \| 0.765 \| 0.765 \| 1.952 \| 1.952 \| 2.885 \| 2.885” |  |
| E28_4 | robustness | Table A.8, panel System Integration, col Within (3), row Treatment | OLS without controls; winsorized at 1st and 99th percentiles |  | 0.765 |  |  |  |  | 474 | 1.686*** | 1.686 | regression_coefficient | points per minute | 0.109 |  |  | *** |  |  | p. 47 ✓ “Treatment \| 0.066 \| 0.037 \| 1.686*** \| 1.645*** \| 2.588*** \| 2.511*** \| 3.080*** \| 3.064*** Treatment (SE) \| (0.101) \| (0.100) \| (0.109) \| (0.106) \| (0.277) \| (0.263) \| (0.321) \| (0.326)” |  |
| E28_5 | robustness | Table D.4, panel System Integration, col Within (2), row Excluding unmotivated students | Excluding unmotivated students |  |  |  |  |  |  |  | 1.648*** | 1.648 | regression_coefficient | points per minute | 0.108 |  |  | *** |  |  | p. 79 ✓ “Excluding unmotivated students 0.033 1.648*** 2.391*** 3.012*** (0.107) (0.108) (0.275) (0.367” |  |
| E28_6 | robustness | Table D.4, panel System Integration, col Within (2), row Excluding students aware of the research questions | Excluding students aware of the research questions |  |  |  |  |  |  |  | 1.566*** | 1.566 | regression_coefficient | points per minute | 0.12 |  |  | *** |  |  | p. 79 ✓ “Excluding students aware of the research questions \| -0.028 \| 1.566*** \| 2.359*** \| 2.867*** Excluding students aware of the research questions (SE) \| (0.110) \| (0.120) \| (0.288) \| (0.365)” |  |
| E28_7 | robustness | Table D.4, panel System Integration, col Within (2), row Excluding other specializations | Excluding other specializations |  |  |  |  |  |  |  | 1.665*** | 1.665 | regression_coefficient | points per minute | 0.108 |  |  | *** |  |  | p. 79 ✓ “Excluding other specializations \| 0.045 \| 1.665*** \| 2.564*** \| 3.158*** Excluding other specializations (SE) \| (0.101) \| (0.108) \| (0.270) \| (0.351)” |  |
| E28_8 | robustness | Table D.4, panel System Integration, col Within (2), row Excluding students who use other internet sources | Excluding students who use other internet sources |  |  |  |  |  |  |  | 1.638*** | 1.638 | regression_coefficient | points per minute | 0.113 |  |  | *** |  |  | p. 79 ✓ “Excluding students who use other internet sources \| 0.085 \| 1.638*** \| 2.582*** \| 3.183*** Excluding students who use other internet sources (SE) \| (0.103) \| (0.113) \| (0.283) \| (0.369)” |  |
| E28_9 | robustness | Table D.4, panel System Integration, col Within (2), row Excluding students free to leave after the experiment | Excluding students free to leave after the experiment |  |  |  |  |  |  |  | 1.537*** | 1.537 | regression_coefficient | points per minute | 0.12 |  |  | *** |  |  | p. 79 ✓ “Excluding students free to leave after the experiment \| -0.076 \| 1.537*** \| 2.273*** \| 2.936*** Excluding students free to leave after the experiment (SE) \| (0.114) \| (0.120) \| (0.284) \| (0.368)” |  |

*Why E28_1 is the main estimate:* Full-sample estimate in the main results table that carries the paper's preferred controls.

### E29 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_1 | main | Table A.7, panel System Integration, col Beyond 1 (6), row Treatment | OLS with controls |  | 1.952 |  |  |  |  | 474 | 2.519*** | 2.519 | regression_coefficient | points per minute | 0.265 |  |  | *** |  |  | p. 46 ✓ “Treatment \| 0.073 \| 0.043 \| 1.686*** \| 1.645*** \| 2.599*** \| 2.519*** \| 3.164*** \| 3.134*** Treatment (SE) \| (0.102) \| (0.101) \| (0.109) \| (0.106) \| (0.279) \| (0.265) \| (0.346) \| (0.343) Control mean \| 1.750 \| 1.750 \| 0.765 \| 0.765 \| 1.952 \| 1.952 \| 2.885 \| 2.885” | p. 22 ✓ “icant, ranging from 1.7 to 4.3 additional points per minute for Application Development and from 2.5 to 3.1 additional points per minute for System Integration” |
| E29_2 | supporting | Table A.7, panel System Integration, col Beyond 1 (5), row Treatment | OLS without controls |  | 1.952 |  |  |  |  | 474 | 2.599*** | 2.599 | regression_coefficient | points per minute | 0.279 |  |  | *** |  |  | p. 46 ✓ “Treatment \| 0.073 \| 0.043 \| 1.686*** \| 1.645*** \| 2.599*** \| 2.519*** \| 3.164*** \| 3.134*** Treatment (SE) \| (0.102) \| (0.101) \| (0.109) \| (0.106) \| (0.279) \| (0.265) \| (0.346) \| (0.343)” |  |
| E29_3 | robustness | Table A.8, panel System Integration, col Beyond 1 (6), row Treatment | OLS with controls; winsorized at 1st and 99th percentiles |  | 1.952 |  |  |  |  | 474 | 2.511*** | 2.511 | regression_coefficient | points per minute | 0.263 |  |  | *** |  |  | p. 47 ✓ “Treatment \| 0.066 \| 0.037 \| 1.686*** \| 1.645*** \| 2.588*** \| 2.511*** \| 3.080*** \| 3.064*** Treatment (SE) \| (0.101) \| (0.100) \| (0.109) \| (0.106) \| (0.277) \| (0.263) \| (0.321) \| (0.326) Control mean \| 1.750 \| 1.750 \| 0.765 \| 0.765 \| 1.952 \| 1.952 \| 2.885 \| 2.885” |  |
| E29_4 | robustness | Table A.8, panel System Integration, col Beyond 1 (5), row Treatment | OLS without controls; winsorized at 1st and 99th percentiles |  | 1.952 |  |  |  |  | 474 | 2.588*** | 2.588 | regression_coefficient | points per minute | 0.277 |  |  | *** |  |  | p. 47 ✓ “Treatment \| 0.066 \| 0.037 \| 1.686*** \| 1.645*** \| 2.588*** \| 2.511*** \| 3.080*** \| 3.064*** Treatment (SE) \| (0.101) \| (0.100) \| (0.109) \| (0.106) \| (0.277) \| (0.263) \| (0.321) \| (0.326)” |  |
| E29_5 | robustness | Table D.4, panel System Integration, col Beyond 1 (3), row Excluding unmotivated students | Excluding unmotivated students |  |  |  |  |  |  |  | 2.391*** | 2.391 | regression_coefficient | points per minute | 0.275 |  |  | *** |  |  | p. 79 ✓ “Excluding unmotivated students 0.033 1.648*** 2.391*** 3.012*** (0.107) (0.108) (0.275) (0.367” |  |
| E29_6 | robustness | Table D.4, panel System Integration, col Beyond 1 (3), row Excluding students aware of the research questions | Excluding students aware of the research questions |  |  |  |  |  |  |  | 2.359*** | 2.359 | regression_coefficient | points per minute | 0.288 |  |  | *** |  |  | p. 79 ✓ “Excluding students aware of the research questions \| -0.028 \| 1.566*** \| 2.359*** \| 2.867*** Excluding students aware of the research questions (SE) \| (0.110) \| (0.120) \| (0.288) \| (0.365)” |  |
| E29_7 | robustness | Table D.4, panel System Integration, col Beyond 1 (3), row Excluding other specializations | Excluding other specializations |  |  |  |  |  |  |  | 2.564*** | 2.564 | regression_coefficient | points per minute | 0.27 |  |  | *** |  |  | p. 79 ✓ “Excluding other specializations \| 0.045 \| 1.665*** \| 2.564*** \| 3.158*** Excluding other specializations (SE) \| (0.101) \| (0.108) \| (0.270) \| (0.351)” |  |
| E29_8 | robustness | Table D.4, panel System Integration, col Beyond 1 (3), row Excluding students who use other internet sources | Excluding students who use other internet sources |  |  |  |  |  |  |  | 2.582*** | 2.582 | regression_coefficient | points per minute | 0.283 |  |  | *** |  |  | p. 79 ✓ “Excluding students who use other internet sources \| 0.085 \| 1.638*** \| 2.582*** \| 3.183*** Excluding students who use other internet sources (SE) \| (0.103) \| (0.113) \| (0.283) \| (0.369)” |  |
| E29_9 | robustness | Table D.4, panel System Integration, col Beyond 1 (3), row Excluding students free to leave after the experiment | Excluding students free to leave after the experiment |  |  |  |  |  |  |  | 2.273*** | 2.273 | regression_coefficient | points per minute | 0.284 |  |  | *** |  |  | p. 79 ✓ “Excluding students free to leave after the experiment \| -0.076 \| 1.537*** \| 2.273*** \| 2.936*** Excluding students free to leave after the experiment (SE) \| (0.114) \| (0.120) \| (0.284) \| (0.368)” |  |

*Why E29_1 is the main estimate:* Full-sample estimate in the main results table that carries the paper's preferred controls.

### E30 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_1 | main | Table A.7, panel System Integration, col Beyond 2 (8), row Treatment | OLS with controls |  | 2.885 |  |  |  |  | 474 | 3.134*** | 3.134 | regression_coefficient | points per minute | 0.343 |  |  | *** |  |  | p. 46 ✓ “Treatment \| 0.073 \| 0.043 \| 1.686*** \| 1.645*** \| 2.599*** \| 2.519*** \| 3.164*** \| 3.134*** Treatment (SE) \| (0.102) \| (0.101) \| (0.109) \| (0.106) \| (0.279) \| (0.265) \| (0.346) \| (0.343) Control mean \| 1.750 \| 1.750 \| 0.765 \| 0.765 \| 1.952 \| 1.952 \| 2.885 \| 2.885” | p. 22 ✓ “icant, ranging from 1.7 to 4.3 additional points per minute for Application Development and from 2.5 to 3.1 additional points per minute for System Integration” |
| E30_2 | supporting | Table A.7, panel System Integration, col Beyond 2 (7), row Treatment | OLS without controls |  | 2.885 |  |  |  |  | 474 | 3.164*** | 3.164 | regression_coefficient | points per minute | 0.346 |  |  | *** |  |  | p. 46 ✓ “Treatment \| 0.073 \| 0.043 \| 1.686*** \| 1.645*** \| 2.599*** \| 2.519*** \| 3.164*** \| 3.134*** Treatment (SE) \| (0.102) \| (0.101) \| (0.109) \| (0.106) \| (0.279) \| (0.265) \| (0.346) \| (0.343)” |  |
| E30_3 | robustness | Table A.8, panel System Integration, col Beyond 2 (8), row Treatment | OLS with controls; winsorized at 1st and 99th percentiles |  | 2.885 |  |  |  |  | 474 | 3.064*** | 3.064 | regression_coefficient | points per minute | 0.326 |  |  | *** |  |  | p. 47 ✓ “Treatment \| 0.066 \| 0.037 \| 1.686*** \| 1.645*** \| 2.588*** \| 2.511*** \| 3.080*** \| 3.064*** Treatment (SE) \| (0.101) \| (0.100) \| (0.109) \| (0.106) \| (0.277) \| (0.263) \| (0.321) \| (0.326) Control mean \| 1.750 \| 1.750 \| 0.765 \| 0.765 \| 1.952 \| 1.952 \| 2.885 \| 2.885” |  |
| E30_4 | robustness | Table A.8, panel System Integration, col Beyond 2 (7), row Treatment | OLS without controls; winsorized at 1st and 99th percentiles |  | 2.885 |  |  |  |  | 474 | 3.080*** | 3.08 | regression_coefficient | points per minute | 0.321 |  |  | *** |  |  | p. 47 ✓ “Treatment \| 0.066 \| 0.037 \| 1.686*** \| 1.645*** \| 2.588*** \| 2.511*** \| 3.080*** \| 3.064*** Treatment (SE) \| (0.101) \| (0.100) \| (0.109) \| (0.106) \| (0.277) \| (0.263) \| (0.321) \| (0.326)” |  |
| E30_5 | robustness | Table D.4, panel System Integration, col Beyond 2 (4), row Excluding unmotivated students | Excluding unmotivated students |  |  |  |  |  |  |  | 3.012*** | 3.012 | regression_coefficient | points per minute | 0.367 |  |  | *** |  |  | p. 79 ✓ “Excluding unmotivated students 0.033 1.648*** 2.391*** 3.012*** (0.107) (0.108) (0.275) (0.367” |  |
| E30_6 | robustness | Table D.4, panel System Integration, col Beyond 2 (4), row Excluding students aware of the research questions | Excluding students aware of the research questions |  |  |  |  |  |  |  | 2.867*** | 2.867 | regression_coefficient | points per minute | 0.365 |  |  | *** |  |  | p. 79 ✓ “Excluding students aware of the research questions \| -0.028 \| 1.566*** \| 2.359*** \| 2.867*** Excluding students aware of the research questions (SE) \| (0.110) \| (0.120) \| (0.288) \| (0.365)” |  |
| E30_7 | robustness | Table D.4, panel System Integration, col Beyond 2 (4), row Excluding other specializations | Excluding other specializations |  |  |  |  |  |  |  | 3.158*** | 3.158 | regression_coefficient | points per minute | 0.351 |  |  | *** |  |  | p. 79 ✓ “Excluding other specializations \| 0.045 \| 1.665*** \| 2.564*** \| 3.158*** Excluding other specializations (SE) \| (0.101) \| (0.108) \| (0.270) \| (0.351)” |  |
| E30_8 | robustness | Table D.4, panel System Integration, col Beyond 2 (4), row Excluding students who use other internet sources | Excluding students who use other internet sources |  |  |  |  |  |  |  | 3.183*** | 3.183 | regression_coefficient | points per minute | 0.369 |  |  | *** |  |  | p. 79 ✓ “Excluding students who use other internet sources \| 0.085 \| 1.638*** \| 2.582*** \| 3.183*** Excluding students who use other internet sources (SE) \| (0.103) \| (0.113) \| (0.283) \| (0.369)” |  |
| E30_9 | robustness | Table D.4, panel System Integration, col Beyond 2 (4), row Excluding students free to leave after the experiment | Excluding students free to leave after the experiment |  |  |  |  |  |  |  | 2.936*** | 2.936 | regression_coefficient | points per minute | 0.368 |  |  | *** |  |  | p. 79 ✓ “Excluding students free to leave after the experiment \| -0.076 \| 1.537*** \| 2.273*** \| 2.936*** Excluding students free to leave after the experiment (SE) \| (0.114) \| (0.120) \| (0.284) \| (0.368)” |  |

*Why E30_1 is the main estimate:* Full-sample estimate in the main results table that carries the paper's preferred controls.

### E31 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Extensive margin: Gave an answer, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_1 | supporting | Table A.5, panel System Integration, col Within (3), row Treatment | without controls |  | 0.859 |  |  |  |  | 474 | 0.108*** | 0.108 | regression_coefficient | proportion | 0.026 |  |  | *** |  | individual apprentice | p. 43 ✓ “Treatment \| -0.020 \| -0.020 \| 0.108*** \| 0.110*** \| -0.003 \| -0.002 \| 0.018 \| 0.019 \|” |  |
| E31_2 | main | Table A.5, panel System Integration, col Within (4), row Treatment | with controls |  | 0.859 |  |  |  |  | 474 | 0.110*** | 0.11 | regression_coefficient | proportion | 0.025 |  |  | *** |  | individual apprentice | p. 43 ✓ “Treatment \| -0.020 \| -0.020 \| 0.108*** \| 0.110*** \| -0.003 \| -0.002 \| 0.018 \| 0.019 \|” |  |
| E31_3 | robustness | Table D.5, panel System Integration, col Within (2), row Excluding unmotivated students | Excluding unmotivated students |  |  |  |  |  |  | 421 | 0.106*** | 0.106 | regression_coefficient | proportion | 0.025 |  |  | *** |  | individual apprentice | p. 77 ✓ “Excluding unmotivated students \| -0.016 \| 0.106*** \| -0.005 \| 0.010 \|” |  |
| E31_4 | robustness | Table D.5, panel System Integration, col Within (2), row Excluding students aware of the research questions | Excluding students aware of the research questions |  |  |  |  |  |  | 442 | 0.121*** | 0.121 | regression_coefficient | proportion | 0.029 |  |  | *** |  | individual apprentice | p. 77 ✓ “Excluding students aware of the research questions \| -0.008 \| 0.121*** \| -0.025 \| 0.013 \|” |  |
| E31_5 | robustness | Table D.5, panel System Integration, col Within (2), row Excluding other specializations | Excluding other specializations |  |  |  |  |  |  | 459 | 0.101*** | 0.101 | regression_coefficient | proportion | 0.025 |  |  | *** |  | individual apprentice | p. 77 ✓ “Excluding other specializations \| -0.026 \| 0.101*** \| -0.001 \| 0.020 \|” |  |
| E31_6 | robustness | Table D.5, panel System Integration, col Within (2), row Excluding students who use other internet sources | Excluding students who use other internet sources |  |  |  |  |  |  | 441 | 0.111*** | 0.111 | regression_coefficient | proportion | 0.026 |  |  | *** |  | individual apprentice | p. 77 ✓ “Excluding students who use other internet sources \| -0.009 \| 0.111*** \| -0.007 \| 0.017 \|” |  |
| E31_7 | robustness | Table D.5, panel System Integration, col Within (2), row Excluding students free to leave after the experiment | Excluding students free to leave after the experiment |  |  |  |  |  |  | 354 | 0.146*** | 0.146 | regression_coefficient | proportion | 0.029 |  |  | *** |  | individual apprentice | p. 77 ✓ “Excluding students free to leave after the experiment \| -0.024 \| 0.146*** \| 0.013 \| 0.023 \|” |  |

*Why E31_2 is the main estimate:* with preferred controls

### E32 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Extensive margin: Gave an answer, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_1 | supporting | Table A.5, panel System Integration, col Beyond 1 (5), row Treatment | without controls |  | 0.966 |  |  |  |  | 474 | -0.003 | -0.003 | regression_coefficient | proportion | 0.017 |  |  |  |  | individual apprentice | p. 43 ✓ “Treatment \| -0.020 \| -0.020 \| 0.108*** \| 0.110*** \| -0.003 \| -0.002 \| 0.018 \| 0.019 \|” |  |
| E32_2 | main | Table A.5, panel System Integration, col Beyond 1 (6), row Treatment | with controls |  | 0.966 |  |  |  |  | 474 | -0.002 | -0.002 | regression_coefficient | proportion | 0.017 |  |  |  |  | individual apprentice | p. 43 ✓ “Treatment \| -0.020 \| -0.020 \| 0.108*** \| 0.110*** \| -0.003 \| -0.002 \| 0.018 \| 0.019 \|” |  |
| E32_3 | robustness | Table D.5, panel System Integration, col Beyond 1 (3), row Excluding unmotivated students | Excluding unmotivated students |  |  |  |  |  |  | 421 | -0.005 | -0.005 | regression_coefficient | proportion | 0.014 |  |  |  |  | individual apprentice | p. 77 ✓ “Excluding unmotivated students \| -0.016 \| 0.106*** \| -0.005 \| 0.010 \|” |  |
| E32_4 | robustness | Table D.5, panel System Integration, col Beyond 1 (3), row Excluding students aware of the research questions | Excluding students aware of the research questions |  |  |  |  |  |  | 442 | -0.025 | -0.025 | regression_coefficient | proportion | 0.018 |  |  |  |  | individual apprentice | p. 77 ✓ “Excluding students aware of the research questions \| -0.008 \| 0.121*** \| -0.025 \| 0.013 \|” |  |
| E32_5 | robustness | Table D.5, panel System Integration, col Beyond 1 (3), row Excluding other specializations | Excluding other specializations |  |  |  |  |  |  | 459 | -0.001 | -0.001 | regression_coefficient | proportion | 0.018 |  |  |  |  | individual apprentice | p. 77 ✓ “Excluding other specializations \| -0.026 \| 0.101*** \| -0.001 \| 0.020 \|” |  |
| E32_6 | robustness | Table D.5, panel System Integration, col Beyond 1 (3), row Excluding students who use other internet sources | Excluding students who use other internet sources |  |  |  |  |  |  | 441 | -0.007 | -0.007 | regression_coefficient | proportion | 0.018 |  |  |  |  | individual apprentice | p. 77 ✓ “Excluding students who use other internet sources \| -0.009 \| 0.111*** \| -0.007 \| 0.017 \|” |  |
| E32_7 | robustness | Table D.5, panel System Integration, col Beyond 1 (3), row Excluding students free to leave after the experiment | Excluding students free to leave after the experiment |  |  |  |  |  |  | 354 | 0.013 | 0.013 | regression_coefficient | proportion | 0.021 |  |  |  |  | individual apprentice | p. 77 ✓ “Excluding students free to leave after the experiment \| -0.024 \| 0.146*** \| 0.013 \| 0.023 \|” |  |

*Why E32_2 is the main estimate:* with preferred controls

### E33 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Extensive margin: Gave an answer, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_1 | supporting | Table A.5, panel System Integration, col Beyond 2 (7), row Treatment | without controls |  | 0.962 |  |  |  |  | 474 | 0.018 | 0.018 | regression_coefficient | proportion | 0.016 |  |  |  |  | individual apprentice | p. 43 ✓ “Treatment \| -0.020 \| -0.020 \| 0.108*** \| 0.110*** \| -0.003 \| -0.002 \| 0.018 \| 0.019 \|” |  |
| E33_2 | main | Table A.5, panel System Integration, col Beyond 2 (8), row Treatment | with controls |  | 0.962 |  |  |  |  | 474 | 0.019 | 0.019 | regression_coefficient | proportion | 0.015 |  |  |  |  | individual apprentice | p. 43 ✓ “Treatment \| -0.020 \| -0.020 \| 0.108*** \| 0.110*** \| -0.003 \| -0.002 \| 0.018 \| 0.019 \|” |  |
| E33_3 | robustness | Table D.5, panel System Integration, col Beyond 2 (4), row Excluding unmotivated students | Excluding unmotivated students |  |  |  |  |  |  | 421 | 0.010 | 0.01 | regression_coefficient | proportion | 0.014 |  |  |  |  | individual apprentice | p. 77 ✓ “Excluding unmotivated students \| -0.016 \| 0.106*** \| -0.005 \| 0.010 \|” |  |
| E33_4 | robustness | Table D.5, panel System Integration, col Beyond 2 (4), row Excluding students aware of the research questions | Excluding students aware of the research questions |  |  |  |  |  |  | 442 | 0.013 | 0.013 | regression_coefficient | proportion | 0.015 |  |  |  |  | individual apprentice | p. 77 ✓ “Excluding students aware of the research questions \| -0.008 \| 0.121*** \| -0.025 \| 0.013 \|” |  |
| E33_5 | robustness | Table D.5, panel System Integration, col Beyond 2 (4), row Excluding other specializations | Excluding other specializations |  |  |  |  |  |  | 459 | 0.020 | 0.02 | regression_coefficient | proportion | 0.015 |  |  |  |  | individual apprentice | p. 77 ✓ “Excluding other specializations \| -0.026 \| 0.101*** \| -0.001 \| 0.020 \|” |  |
| E33_6 | robustness | Table D.5, panel System Integration, col Beyond 2 (4), row Excluding students who use other internet sources | Excluding students who use other internet sources |  |  |  |  |  |  | 441 | 0.017 | 0.017 | regression_coefficient | proportion | 0.016 |  |  |  |  | individual apprentice | p. 77 ✓ “Excluding students who use other internet sources \| -0.009 \| 0.111*** \| -0.007 \| 0.017 \|” |  |
| E33_7 | robustness | Table D.5, panel System Integration, col Beyond 2 (4), row Excluding students free to leave after the experiment | Excluding students free to leave after the experiment |  |  |  |  |  |  | 354 | 0.023 | 0.023 | regression_coefficient | proportion | 0.017 |  |  |  |  | individual apprentice | p. 77 ✓ “Excluding students free to leave after the experiment \| -0.024 \| 0.146*** \| 0.013 \| 0.023 \|” |  |

*Why E33_2 is the main estimate:* with preferred controls

### E34 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Intensive margin: Share of points (if answer given), at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_1 | supporting | Table A.6, panel System Integration, col Within (3), row Treatment | without controls |  | 0.262 |  |  |  |  | 433 | 0.389*** | 0.389 | regression_coefficient | share | 0.024 |  |  | *** |  | individual apprentice | p. 44 ✓ “Treatment \| 0.017 \| 0.018 \| 0.389*** \| 0.390*** \| 0.283*** \| 0.277*** \| 0.199*** \| 0.196*** \|” |  |
| E34_2 | main | Table A.6, panel System Integration, col Within (4), row Treatment | with controls |  | 0.262 |  |  |  |  | 433 | 0.390*** | 0.39 | regression_coefficient | share | 0.025 |  |  | *** |  | individual apprentice | p. 44 ✓ “Treatment \| 0.017 \| 0.018 \| 0.389*** \| 0.390*** \| 0.283*** \| 0.277*** \| 0.199*** \| 0.196*** \|” |  |

*Why E34_2 is the main estimate:* with preferred controls

### E35 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Intensive margin: Share of points (if answer given), at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_1 | supporting | Table A.6, panel System Integration, col Beyond 1 (5), row Treatment | without controls |  | 0.456 |  |  |  |  | 457 | 0.283*** | 0.283 | regression_coefficient | share | 0.023 |  |  | *** |  | individual apprentice | p. 44 ✓ “Treatment \| 0.017 \| 0.018 \| 0.389*** \| 0.390*** \| 0.283*** \| 0.277*** \| 0.199*** \| 0.196*** \|” |  |
| E35_2 | main | Table A.6, panel System Integration, col Beyond 1 (6), row Treatment | with controls |  | 0.456 |  |  |  |  | 457 | 0.277*** | 0.277 | regression_coefficient | share | 0.023 |  |  | *** |  | individual apprentice | p. 44 ✓ “Treatment \| 0.017 \| 0.018 \| 0.389*** \| 0.390*** \| 0.283*** \| 0.277*** \| 0.199*** \| 0.196*** \|” |  |

*Why E35_2 is the main estimate:* with preferred controls

### E36 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Intensive margin: Share of points (if answer given), at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_1 | main | Table A.6, panel System Integration, col Beyond 2 (8), row Treatment | With controls |  | 0.598 |  |  |  |  | 460 | 0.196*** | 0.196 | regression_coefficient | proportion | 0.02 |  |  |  |  | individual apprentice | p. 44 ✓ “0.196***” |  |
| E36_2 | supporting | Table A.6, panel System Integration, col Beyond 2 (7), row Treatment | Without controls |  | 0.598 |  |  |  |  | 460 | 0.199*** | 0.199 | regression_coefficient | proportion | 0.02 |  |  |  |  | individual apprentice | p. 44 ✓ “0.199***” |  |

*Why E36_1 is the main estimate:* Preferred specification with controls

### E37 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_1 | main | Table A.9, panel System Integration, col Within (4), row Treatment | With controls |  | 0.658 |  |  |  |  | 474 | 0.091*** | 0.091 | regression_coefficient | proportion | 0.026 |  |  |  |  | individual apprentice | p. 48 ✓ “0.091***” | p. 23 ✓ “Among System Integration apprentices, treatment effects are concentrated on the Within and Beyond 1 tasks (9.1 and 11.0 percentage points, respectively), while effects on Beyond 2 are close to zero.” |
| E37_2 | supporting | Table A.9, panel System Integration, col Within (3), row Treatment | Without controls |  | 0.658 |  |  |  |  | 474 | 0.087*** | 0.087 | regression_coefficient | proportion | 0.027 |  |  |  |  | individual apprentice | p. 48 ✓ “0.087***” |  |
| E37_3 | supporting | Figure 3, panel System Integration, col Within | OLS with controls |  |  |  |  |  |  |  | +0.09*** | 0.09 | regression_coefficient | proportion |  |  |  |  |  | individual apprentice | p. 22 ✓ “+0.09***” |  |
| E37_4 | robustness | Table A.10, panel System Integration, col Within (4), row Treatment | With controls, excluding AI users during comprehension |  | 0.658 |  |  |  |  | 449 | 0.089*** | 0.089 | regression_coefficient | proportion | 0.027 |  |  |  |  | individual apprentice | p. 49 ✓ “0.089***” |  |
| E37_5 | robustness | Table A.10, panel System Integration, col Within (3), row Treatment | Without controls, excluding AI users during comprehension |  | 0.658 |  |  |  |  | 449 | 0.092*** | 0.092 | regression_coefficient | proportion | 0.027 |  |  |  |  | individual apprentice | p. 49 ✓ “0.092***” |  |
| E37_6 | robustness | Table A.11, panel System Integration, col Within (4), row Treatment | With controls, excluding non-answers |  | 0.693 |  |  |  |  | 433 | 0.072*** | 0.072 | regression_coefficient | proportion | 0.026 |  |  |  |  | individual apprentice | p. 50 ✓ “0.072***” |  |
| E37_7 | robustness | Table A.11, panel System Integration, col Within (3), row Treatment | Without controls, excluding non-answers |  | 0.693 |  |  |  |  | 433 | 0.060** | 0.06 | regression_coefficient | proportion | 0.027 |  |  |  |  | individual apprentice | p. 50 ✓ “0.060**” |  |
| E37_8 | robustness | Table D.1, panel Treatment effects on comprehension (System Integration), col Romano-Wolf (5), row Within | Romano-Wolf multiple hypothesis correction |  |  |  |  |  |  |  | 0.091*** | 0.091 | regression_coefficient | proportion |  |  | 0.007 | 0.007 |  | individual apprentice | p. 48 ✓ “0.091***” |  |
| E37_9 | robustness | Table D.6, panel System Integration, col Within (2), row Main analysis sample | With controls, main analysis sample |  |  |  |  |  |  |  | 0.091*** | 0.091 | regression_coefficient | proportion | 0.026 |  |  |  |  | individual apprentice | p. 48 ✓ “0.091***” |  |
| E37_10 | robustness | Table D.6, panel System Integration, col Within (2), row Excluding unmotivated students | With controls, excluding unmotivated apprentices |  |  |  |  |  |  |  | 0.069** | 0.069 | regression_coefficient | proportion | 0.027 |  |  |  |  | individual apprentice | p. 10 ✓ “0.069**” |  |
| E37_11 | robustness | Table D.6, panel System Integration, col Within (2), row Excluding students aware of the research questions | With controls, excluding apprentices aware of research questions |  |  |  |  |  |  |  | 0.069** | 0.069 | regression_coefficient | proportion | 0.029 |  |  |  |  | individual apprentice | p. 10 ✓ “0.069**” |  |
| E37_12 | robustness | Table D.6, panel System Integration, col Within (2), row Excluding other specializations | With controls, excluding other specializations |  |  |  |  |  |  |  | 0.088*** | 0.088 | regression_coefficient | proportion | 0.026 |  |  |  |  | individual apprentice | p. 51 ✓ “0.088***” |  |
| E37_13 | robustness | Table D.6, panel System Integration, col Within (2), row Excluding students who use other internet sources | With controls, excluding apprentices who use other internet sources |  |  |  |  |  |  |  | 0.078*** | 0.078 | regression_coefficient | proportion | 0.027 |  |  |  |  | individual apprentice | p. 28 ✓ “0.078***” |  |
| E37_14 | robustness | Table D.6, panel System Integration, col Within (2), row Excluding students free to leave after the experiment | With controls, excluding apprentices free to leave after experiment |  |  |  |  |  |  |  | 0.099*** | 0.099 | regression_coefficient | proportion | 0.031 |  |  |  |  | individual apprentice | p. 51 ✓ “0.099***” |  |

*Why E37_1 is the main estimate:* Preferred specification quoted in text

### E38 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_1 | main | Table A.9, panel System Integration, col Beyond 1 (6), row Treatment | With controls |  | 0.709 |  |  |  |  | 474 | 0.110*** | 0.11 | regression_coefficient | proportion | 0.023 |  |  |  |  | individual apprentice | p. 48 ✓ “0.110***” | p. 23 ✓ “Among System Integration apprentices, treatment effects are concentrated on the Within and Beyond 1 tasks (9.1 and 11.0 percentage points, respectively), while effects on Beyond 2 are close to zero.” |
| E38_2 | supporting | Table A.9, panel System Integration, col Beyond 1 (5), row Treatment | Without controls |  | 0.709 |  |  |  |  | 474 | 0.109*** | 0.109 | regression_coefficient | proportion | 0.022 |  |  |  |  | individual apprentice | p. 48 ✓ “0.109***” |  |
| E38_3 | supporting | Figure 3, panel System Integration, col Beyond 1 | OLS with controls |  |  |  |  |  |  |  | +0.11*** | 0.11 | regression_coefficient | proportion |  |  |  |  |  | individual apprentice | p. 22 ✓ “+0.11***” |  |
| E38_4 | robustness | Table A.10, panel System Integration, col Beyond 1 (6), row Treatment | With controls, excluding AI users during comprehension |  | 0.709 |  |  |  |  | 449 | 0.101*** | 0.101 | regression_coefficient | proportion | 0.023 |  |  |  |  | individual apprentice | p. 49 ✓ “0.101***” |  |
| E38_5 | robustness | Table A.10, panel System Integration, col Beyond 1 (5), row Treatment | Without controls, excluding AI users during comprehension |  | 0.709 |  |  |  |  | 449 | 0.100*** | 0.1 | regression_coefficient | proportion | 0.023 |  |  |  |  | individual apprentice | p. 49 ✓ “0.100***” |  |
| E38_6 | robustness | Table A.11, panel System Integration, col Beyond 1 (6), row Treatment | With controls, excluding non-answers |  | 0.712 |  |  |  |  | 457 | 0.116*** | 0.116 | regression_coefficient | proportion | 0.023 |  |  |  |  | individual apprentice | p. 50 ✓ “0.116***” |  |
| E38_7 | robustness | Table A.11, panel System Integration, col Beyond 1 (5), row Treatment | Without controls, excluding non-answers |  | 0.712 |  |  |  |  | 457 | 0.116*** | 0.116 | regression_coefficient | proportion | 0.022 |  |  |  |  | individual apprentice | p. 50 ✓ “0.116***” |  |
| E38_8 | robustness | Table D.1, panel Treatment effects on comprehension (System Integration), col Romano-Wolf (5), row Beyond 1 | Romano-Wolf multiple hypothesis correction |  |  |  |  |  |  |  | 0.110*** | 0.11 | regression_coefficient | proportion |  |  | 0.008 | 0.008 |  | individual apprentice | p. 15 ✓ “0.110***” |  |
| E38_9 | robustness | Table D.6, panel System Integration, col Beyond 1 (3), row Main analysis sample | With controls, main analysis sample |  |  |  |  |  |  |  | 0.110*** | 0.11 | regression_coefficient | proportion | 0.023 |  |  |  |  | individual apprentice | p. 79 ✓ “0.110***” |  |
| E38_10 | robustness | Table D.6, panel System Integration, col Beyond 1 (3), row Excluding unmotivated students | With controls, excluding unmotivated apprentices |  |  |  |  |  |  |  | 0.105*** | 0.105 | regression_coefficient | proportion | 0.025 |  |  |  |  | individual apprentice | p. 53 ✓ “0.105***” |  |
| E38_11 | robustness | Table D.6, panel System Integration, col Beyond 1 (3), row Excluding students aware of the research questions | With controls, excluding apprentices aware of research questions |  |  |  |  |  |  |  | 0.096*** | 0.096 | regression_coefficient | proportion | 0.025 |  |  |  |  | individual apprentice | p. 46 ✓ “0.096***” |  |
| E38_12 | robustness | Table D.6, panel System Integration, col Beyond 1 (3), row Excluding other specializations | With controls, excluding other specializations |  |  |  |  |  |  |  | 0.111*** | 0.111 | regression_coefficient | proportion | 0.023 |  |  |  |  | individual apprentice | p. 55 ✓ “0.111***” |  |
| E38_13 | robustness | Table D.6, panel System Integration, col Beyond 1 (3), row Excluding students who use other internet sources | With controls, excluding apprentices who use other internet sources |  |  |  |  |  |  |  | 0.103*** | 0.103 | regression_coefficient | proportion | 0.024 |  |  |  |  | individual apprentice | p. 79 ✓ “0.103***” |  |
| E38_14 | robustness | Table D.6, panel System Integration, col Beyond 1 (3), row Excluding students free to leave after the experiment | With controls, excluding apprentices free to leave after experiment |  |  |  |  |  |  |  | 0.129*** | 0.129 | regression_coefficient | proportion | 0.026 |  |  |  |  | individual apprentice | p. 32 ✓ “0.129***” |  |

*Why E38_1 is the main estimate:* Preferred specification quoted in text

### E39 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_1 | main | Table A.9, panel System Integration, col Beyond 2 (8), row Treatment | With controls |  | 0.851 |  |  |  |  | 474 | -0.009 | -0.009 | regression_coefficient | proportion | 0.021 |  |  |  |  | individual apprentice | p. 48 ✓ “-0.009” | p. 23 ✓ “Among System Integration apprentices, treatment effects are concentrated on the Within and Beyond 1 tasks (9.1 and 11.0 percentage points, respectively), while effects on Beyond 2 are close to zero.” |
| E39_2 | supporting | Table A.9, panel System Integration, col Beyond 2 (7), row Treatment | Without controls |  | 0.851 |  |  |  |  | 474 | -0.016 | -0.016 | regression_coefficient | proportion | 0.021 |  |  |  |  | individual apprentice | p. 48 ✓ “-0.016” |  |
| E39_3 | supporting | Figure 3, panel System Integration, col Beyond 2 | OLS with controls |  |  |  |  |  |  |  | -0.01 | -0.01 | regression_coefficient | proportion |  |  |  |  |  | individual apprentice | p. 22 ✓ “-0.01” |  |
| E39_4 | robustness | Table A.10, panel System Integration, col Beyond 2 (8), row Treatment | With controls, excluding AI users during comprehension |  | 0.851 |  |  |  |  | 449 | -0.001 | -0.001 | regression_coefficient | proportion | 0.021 |  |  |  |  | individual apprentice | p. 49 ✓ “-0.001” |  |
| E39_5 | robustness | Table A.10, panel System Integration, col Beyond 2 (7), row Treatment | Without controls, excluding AI users during comprehension |  | 0.851 |  |  |  |  | 449 | -0.010 | -0.01 | regression_coefficient | proportion | 0.021 |  |  |  |  | individual apprentice | p. 49 ✓ “-0.010” |  |
| E39_6 | robustness | Table A.11, panel System Integration, col Beyond 2 (8), row Treatment | With controls, excluding non-answers |  | 0.864 |  |  |  |  | 460 | -0.014 | -0.014 | regression_coefficient | proportion | 0.02 |  |  |  |  | individual apprentice | p. 50 ✓ “-0.014” |  |
| E39_7 | robustness | Table A.11, panel System Integration, col Beyond 2 (7), row Treatment | Without controls, excluding non-answers |  | 0.864 |  |  |  |  | 460 | -0.022 | -0.022 | regression_coefficient | proportion | 0.02 |  |  |  |  | individual apprentice | p. 50 ✓ “-0.022” |  |
| E39_8 | robustness | Table D.1, panel Treatment effects on comprehension (System Integration), col Romano-Wolf (5), row Beyond 2 | Romano-Wolf multiple hypothesis correction |  |  |  |  |  |  |  | -0.009 | -0.009 | regression_coefficient | proportion |  |  | 1.0 | 1.000 |  | individual apprentice | p. 37 ✓ “-0.009” |  |
| E39_9 | robustness | Table D.6, panel System Integration, col Beyond 2 (4), row Main analysis sample | With controls, main analysis sample |  |  |  |  |  |  |  | -0.009 | -0.009 | regression_coefficient | proportion | 0.021 |  |  |  |  | individual apprentice | p. 78 ✓ “-0.009” |  |
| E39_10 | robustness | Table D.6, panel System Integration, col Beyond 2 (4), row Excluding unmotivated students | With controls, excluding unmotivated apprentices |  |  |  |  |  |  |  | -0.021 | -0.021 | regression_coefficient | proportion | 0.021 |  |  |  |  | individual apprentice | p. 78 ✓ “-0.021” |  |
| E39_11 | robustness | Table D.6, panel System Integration, col Beyond 2 (4), row Excluding students aware of the research questions | With controls, excluding apprentices aware of research questions |  |  |  |  |  |  |  | -0.017 | -0.017 | regression_coefficient | proportion | 0.023 |  |  |  |  | individual apprentice | p. 28 ✓ “-0.017” |  |
| E39_12 | robustness | Table D.6, panel System Integration, col Beyond 2 (4), row Excluding other specializations | With controls, excluding other specializations |  |  |  |  |  |  |  | -0.007 | -0.007 | regression_coefficient | proportion | 0.021 |  |  |  |  | individual apprentice | p. 78 ✓ “-0.007” |  |
| E39_13 | robustness | Table D.6, panel System Integration, col Beyond 2 (4), row Excluding students who use other internet sources | With controls, excluding apprentices who use other internet sources |  |  |  |  |  |  |  | -0.015 | -0.015 | regression_coefficient | proportion | 0.022 |  |  |  |  | individual apprentice | p. 28 ✓ “-0.015” |  |
| E39_14 | robustness | Table D.6, panel System Integration, col Beyond 2 (4), row Excluding students free to leave after the experiment | With controls, excluding apprentices free to leave after experiment |  |  |  |  |  |  |  | -0.016 | -0.016 | regression_coefficient | proportion | 0.024 |  |  |  |  | individual apprentice | p. 79 ✓ “-0.016” |  |

*Why E39_1 is the main estimate:* Preferred specification quoted in text

### E40 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Task enjoyment, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_1 | main | Table A.12, panel System Integration, col Within (4), row Treatment | With controls |  | -0.004 |  |  |  |  | 474 | 0.312*** | 0.312 | regression_coefficient | SDs | 0.088 |  |  |  |  | individual apprentice | p. 51 ✓ “0.312***” | p. 23 ✓ “For System Integration apprentices, treatment reduces frustration by 0.57 SD on the Within task, the largest frustration-reducing effect across all tasks, and raises enjoyment by 0.31 SD.” |
| E40_2 | supporting | Table A.12, panel System Integration, col Within (3), row Treatment | Without controls |  | -0.004 |  |  |  |  | 474 | 0.289*** | 0.289 | regression_coefficient | SDs | 0.088 |  |  |  |  | individual apprentice | p. 51 ✓ “0.289***” |  |
| E40_3 | robustness | Table D.1, panel Treatment effects on task enjoyment (System Integration), col Romano-Wolf (5), row Within | Romano-Wolf multiple hypothesis correction |  |  |  |  |  |  |  | 0.312*** | 0.312 | regression_coefficient | SDs |  |  | 0.009 | 0.009 |  | individual apprentice | p. 51 ✓ “0.312***” |  |
| E40_4 | robustness | Table D.7, panel System Integration, col Within (2), row Main analysis sample | With controls, main analysis sample |  |  |  |  |  |  |  | 0.312*** | 0.312 | regression_coefficient | SDs | 0.088 |  |  |  |  | individual apprentice | p. 51 ✓ “0.312***” |  |
| E40_5 | robustness | Table D.7, panel System Integration, col Within (2), row Excluding unmotivated students | With controls, excluding unmotivated apprentices |  |  |  |  |  |  |  | 0.323*** | 0.323 | regression_coefficient | SDs | 0.095 |  |  |  |  | individual apprentice | p. 82 ✓ “0.323***” |  |
| E40_6 | robustness | Table D.7, panel System Integration, col Within (2), row Excluding students aware of the research questions | With controls, excluding apprentices aware of research questions |  |  |  |  |  |  |  | 0.340*** | 0.34 | regression_coefficient | SDs | 0.099 |  |  |  |  | individual apprentice | p. 78 ✓ “0.340***” |  |
| E40_7 | robustness | Table D.7, panel System Integration, col Within (2), row Excluding other specializations | With controls, excluding other specializations |  |  |  |  |  |  |  | 0.305*** | 0.305 | regression_coefficient | SDs | 0.089 |  |  |  |  | individual apprentice | p. 53 ✓ “0.305***” |  |
| E40_8 | robustness | Table D.7, panel System Integration, col Within (2), row Excluding students who use other internet sources | With controls, excluding apprentices who use other internet sources |  |  |  |  |  |  |  | 0.302*** | 0.302 | regression_coefficient | SDs | 0.09 |  |  |  |  | individual apprentice | p. 44 ✓ “0.302***” |  |
| E40_9 | robustness | Table D.7, panel System Integration, col Within (2), row Excluding students free to leave after the experiment | With controls, excluding apprentices free to leave after experiment |  |  |  |  |  |  |  | 0.410*** | 0.41 | regression_coefficient | SDs | 0.099 |  |  |  |  | individual apprentice | p. 78 ✓ “0.410***” |  |

*Why E40_1 is the main estimate:* Preferred specification quoted in text

### E41 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Task enjoyment, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_A12_col5 | supporting | Table A.12, panel System Integration, col Beyond 1 (5), row Treatment | OLS without controls |  | -0.003 |  |  |  |  | 474 | -0.109 | -0.109 | regression_coefficient | SDs | 0.091 |  |  |  |  | individual apprentice | p. 51 ✓ “Treatment \| -0.101 \| -0.069 \| 0.289*** \| 0.312*** \| -0.109 \| -0.121 \| 0.112 \| 0.073 \|” |  |
| E41_A12_col6 | main | Table A.12, panel System Integration, col Beyond 1 (6), row Treatment | OLS with controls |  | -0.003 |  |  |  |  | 474 | -0.121 | -0.121 | regression_coefficient | SDs | 0.088 |  |  |  |  | individual apprentice | p. 51 ✓ “Treatment \| -0.101 \| -0.069 \| 0.289*** \| 0.312*** \| -0.109 \| -0.121 \| 0.112 \| 0.073 \|” | p. 23 ✓ “On the two Beyond tasks, effects on enjoyment are small and statistically insignificant.” |
| E41_D7_unmotivated | robustness | Table D.7, panel System Integration, col Beyond 1 (3), row Excluding unmotivated students | OLS with controls; excluding unmotivated students |  |  |  |  |  |  | 421 | -0.128 | -0.128 | regression_coefficient | SDs | 0.092 |  |  |  |  | individual apprentice | p. 79 ✓ “Excluding unmotivated students \| -0.010 \| 0.323*** \| -0.128 \| 0.012 \|” |  |
| E41_D7_aware | robustness | Table D.7, panel System Integration, col Beyond 1 (3), row Excluding students aware of the research questions | OLS with controls; excluding apprentices aware of the research questions |  |  |  |  |  |  | 442 | -0.094 | -0.094 | regression_coefficient | SDs | 0.095 |  |  |  |  | individual apprentice | p. 79 ✓ “Excluding students aware of the research questions \| -0.069 \| 0.340*** \| -0.094 \| 0.132 \|” |  |
| E41_D7_other_spec | robustness | Table D.7, panel System Integration, col Beyond 1 (3), row Excluding other specializations | OLS with controls; excluding other specializations |  |  |  |  |  |  | 459 | -0.139 | -0.139 | regression_coefficient | SDs | 0.089 |  |  |  |  | individual apprentice | p. 79 ✓ “Excluding other specializations \| -0.083 \| 0.305*** \| -0.139 \| 0.059 \|” |  |
| E41_D7_other_internet | robustness | Table D.7, panel System Integration, col Beyond 1 (3), row Excluding students who use other internet sources | OLS with controls; excluding apprentices who use other internet sources |  |  |  |  |  |  | 441 | -0.098 | -0.098 | regression_coefficient | SDs | 0.092 |  |  |  |  | individual apprentice | p. 79 ✓ “Excluding students who use other internet sources \| -0.058 \| 0.302*** \| -0.098 \| 0.122 \|” |  |
| E41_D7_free_leave | robustness | Table D.7, panel System Integration, col Beyond 1 (3), row Excluding students free to leave after the experiment | OLS with controls; excluding apprentices free to leave after the experiment |  |  |  |  |  |  | 354 | -0.091 | -0.091 | regression_coefficient | SDs | 0.103 |  |  |  |  | individual apprentice | p. 79 ✓ “Excluding students free to leave after the experiment \| -0.092 \| 0.410*** \| -0.091 \| 0.048 \|” |  |
| E41_D1_RI | robustness | Table D.1, panel Treatment effects on task enjoyment (System Integration), col Rand. Inference (2), row Beyond 1 | OLS with controls; multiple hypothesis testing, Randomization Inference p-value |  | -0.003 |  |  |  |  |  | -0.121 | -0.121 | regression_coefficient | SDs |  |  | 0.158 |  |  | multiple hypothesis testing regression with 3,000 bootstrap replications | p. 74 ✓ “Beyond 1” |  |
| E41_D1_RW | robustness | Table D.1, panel Treatment effects on task enjoyment (System Integration), col Romano-Wolf (5), row Beyond 1 | OLS with controls; multiple hypothesis testing, Romano-Wolf stepdown p-value |  | -0.003 |  |  |  |  |  | -0.121 | -0.121 | regression_coefficient | SDs |  |  | 1.0 |  |  | multiple hypothesis testing regression with 3,000 bootstrap replications | p. 74 ✓ “Beyond 1” |  |

*Why E41_A12_col6 is the main estimate:* Main specification with controls

### E42 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Task enjoyment, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_A12_col7 | supporting | Table A.12, panel System Integration, col Beyond 2 (7), row Treatment | OLS without controls |  | -0.003 |  |  |  |  | 474 | 0.112 | 0.112 | regression_coefficient | SDs | 0.089 |  |  |  |  | individual apprentice | p. 51 ✓ “Treatment \| -0.101 \| -0.069 \| 0.289*** \| 0.312*** \| -0.109 \| -0.121 \| 0.112 \| 0.073 \|” |  |
| E42_A12_col8 | main | Table A.12, panel System Integration, col Beyond 2 (8), row Treatment | OLS with controls |  | -0.003 |  |  |  |  | 474 | 0.073 | 0.073 | regression_coefficient | SDs | 0.087 |  |  |  |  | individual apprentice | p. 51 ✓ “Treatment \| -0.101 \| -0.069 \| 0.289*** \| 0.312*** \| -0.109 \| -0.121 \| 0.112 \| 0.073 \|” | p. 23 ✓ “On the two Beyond tasks, effects on enjoyment are small and statistically insignificant.” |
| E42_D7_unmotivated | robustness | Table D.7, panel System Integration, col Beyond 2 (4), row Excluding unmotivated students | OLS with controls; excluding unmotivated students |  |  |  |  |  |  | 421 | 0.012 | 0.012 | regression_coefficient | SDs | 0.091 |  |  |  |  | individual apprentice | p. 79 ✓ “Excluding unmotivated students \| -0.010 \| 0.323*** \| -0.128 \| 0.012 \|” |  |
| E42_D7_aware | robustness | Table D.7, panel System Integration, col Beyond 2 (4), row Excluding students aware of the research questions | OLS with controls; excluding apprentices aware of the research questions |  |  |  |  |  |  | 442 | 0.132 | 0.132 | regression_coefficient | SDs | 0.098 |  |  |  |  | individual apprentice | p. 79 ✓ “Excluding students aware of the research questions \| -0.069 \| 0.340*** \| -0.094 \| 0.132 \|” |  |
| E42_D7_other_spec | robustness | Table D.7, panel System Integration, col Beyond 2 (4), row Excluding other specializations | OLS with controls; excluding other specializations |  |  |  |  |  |  | 459 | 0.059 | 0.059 | regression_coefficient | SDs | 0.089 |  |  |  |  | individual apprentice | p. 79 ✓ “Excluding other specializations \| -0.083 \| 0.305*** \| -0.139 \| 0.059 \|” |  |
| E42_D7_other_internet | robustness | Table D.7, panel System Integration, col Beyond 2 (4), row Excluding students who use other internet sources | OLS with controls; excluding apprentices who use other internet sources |  |  |  |  |  |  | 441 | 0.122 | 0.122 | regression_coefficient | SDs | 0.09 |  |  |  |  | individual apprentice | p. 79 ✓ “Excluding students who use other internet sources \| -0.058 \| 0.302*** \| -0.098 \| 0.122 \|” |  |
| E42_D7_free_leave | robustness | Table D.7, panel System Integration, col Beyond 2 (4), row Excluding students free to leave after the experiment | OLS with controls; excluding apprentices free to leave after the experiment |  |  |  |  |  |  | 354 | 0.048 | 0.048 | regression_coefficient | SDs | 0.101 |  |  |  |  | individual apprentice | p. 79 ✓ “Excluding students free to leave after the experiment \| -0.092 \| 0.410*** \| -0.091 \| 0.048 \|” |  |
| E42_D1_RI | robustness | Table D.1, panel Treatment effects on task enjoyment (System Integration), col Rand. Inference (2), row Beyond 2 | OLS with controls; multiple hypothesis testing, Randomization Inference p-value |  | -0.003 |  |  |  |  |  | 0.073 | 0.073 | regression_coefficient | SDs |  |  | 0.401 |  |  | multiple hypothesis testing regression with 3,000 bootstrap replications | p. 74 ✓ “Beyond 2” |  |
| E42_D1_RW | robustness | Table D.1, panel Treatment effects on task enjoyment (System Integration), col Romano-Wolf (5), row Beyond 2 | OLS with controls; multiple hypothesis testing, Romano-Wolf stepdown p-value |  | -0.003 |  |  |  |  |  | 0.073 | 0.073 | regression_coefficient | SDs |  |  | 1.0 |  |  | multiple hypothesis testing regression with 3,000 bootstrap replications | p. 74 ✓ “Beyond 2” |  |

*Why E42_A12_col8 is the main estimate:* Main specification with controls

### E43 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Task frustration, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_A13_col3 | supporting | Table A.13, panel System Integration, col Within (3), row Treatment | OLS without controls |  | 0.001 |  |  |  |  | 474 | -0.567*** | -0.567 | regression_coefficient | SDs | 0.089 |  |  |  |  | individual apprentice | p. 52 ✓ “Treatment \| 0.032 \| -0.017 \| -0.567*** \| -0.568*** \| -0.121 \| -0.098 \| -0.170* \| -0.160* \|” |  |
| E43_A13_col4 | main | Table A.13, panel System Integration, col Within (4), row Treatment | OLS with controls |  | 0.001 |  |  |  |  | 474 | -0.568*** | -0.568 | regression_coefficient | SDs | 0.09 |  |  |  |  | individual apprentice | p. 52 ✓ “Treatment \| 0.032 \| -0.017 \| -0.567*** \| -0.568*** \| -0.121 \| -0.098 \| -0.170* \| -0.160* \|” | p. 23 ✓ “For System Integration apprentices, treatment reduces frustration by 0.57 SD on the Within task, the largest frustration-reducing effect across all tasks, and raises enjoyment by 0.31 SD.” |
| E43_D8_unmotivated | robustness | Table D.8, panel System Integration, col Within (2), row Excluding unmotivated students | OLS with controls; excluding unmotivated students |  |  |  |  |  |  | 421 | -0.587*** | -0.587 | regression_coefficient | SDs | 0.096 |  |  |  |  | individual apprentice | p. 80 ✓ “Excluding unmotivated students \| -0.049 \| -0.587*** \| -0.119 \| -0.141 \|” |  |
| E43_D8_aware | robustness | Table D.8, panel System Integration, col Within (2), row Excluding students aware of the research questions | OLS with controls; excluding apprentices aware of the research questions |  |  |  |  |  |  | 442 | -0.561*** | -0.561 | regression_coefficient | SDs | 0.101 |  |  |  |  | individual apprentice | p. 80 ✓ “Excluding students aware of the research questions \| 0.055 \| -0.561*** \| -0.044 \| -0.141 \|” |  |
| E43_D8_other_spec | robustness | Table D.8, panel System Integration, col Within (2), row Excluding other specializations | OLS with controls; excluding other specializations |  |  |  |  |  |  | 459 | -0.550*** | -0.55 | regression_coefficient | SDs | 0.091 |  |  |  |  | individual apprentice | p. 80 ✓ “Excluding other specializations \| -0.005 \| -0.550*** \| -0.089 \| -0.147 \|” |  |
| E43_D8_other_internet | robustness | Table D.8, panel System Integration, col Within (2), row Excluding students who use other internet sources | OLS with controls; excluding apprentices who use other internet sources |  |  |  |  |  |  | 441 | -0.587*** | -0.587 | regression_coefficient | SDs | 0.094 |  |  |  |  | individual apprentice | p. 80 ✓ “Excluding students who use other internet sources \| -0.022 \| -0.587*** \| -0.102 \| -0.182* \|” |  |
| E43_D8_free_leave | robustness | Table D.8, panel System Integration, col Within (2), row Excluding students free to leave after the experiment | OLS with controls; excluding apprentices free to leave after the experiment |  |  |  |  |  |  | 354 | -0.721*** | -0.721 | regression_coefficient | SDs | 0.102 |  |  |  |  | individual apprentice | p. 80 ✓ “Excluding students free to leave after the experiment \| -0.074 \| -0.721*** \| -0.076 \| -0.175 \|” |  |
| E43_D1_RI | robustness | Table D.1, panel Treatment effects on frustration (System Integration), col Rand. Inference (2), row Within | OLS with controls; multiple hypothesis testing, Randomization Inference p-value |  | 0.001 |  |  |  |  |  | -0.568*** | -0.568 | regression_coefficient | SDs |  |  |  | <0.001 |  | multiple hypothesis testing regression with 3,000 bootstrap replications | p. 73 ✓ “Within \| -0.568*** \| <0.001 \| <0.001 \| 0.010 \| 0.010 \|” |  |
| E43_D1_RW | robustness | Table D.1, panel Treatment effects on frustration (System Integration), col Romano-Wolf (5), row Within | OLS with controls; multiple hypothesis testing, Romano-Wolf stepdown p-value |  | 0.001 |  |  |  |  |  | -0.568*** | -0.568 | regression_coefficient | SDs |  |  | 0.01 |  |  | multiple hypothesis testing regression with 3,000 bootstrap replications | p. 73 ✓ “Within \| -0.568*** \| <0.001 \| <0.001 \| 0.010 \| 0.010 \|” |  |

*Why E43_A13_col4 is the main estimate:* Main specification with controls

### E44 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Task frustration, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_A13_col5 | supporting | Table A.13, panel System Integration, col Beyond 1 (5), row Treatment | OLS without controls |  | 0.007 |  |  |  |  | 474 | -0.121 | -0.121 | regression_coefficient | SDs | 0.098 |  |  |  |  | individual apprentice | p. 52 ✓ “Treatment \| 0.032 \| -0.017 \| -0.567*** \| -0.568*** \| -0.121 \| -0.098 \| -0.170* \| -0.160* \|” |  |
| E44_A13_col6 | main | Table A.13, panel System Integration, col Beyond 1 (6), row Treatment | OLS with controls |  | 0.007 |  |  |  |  | 474 | -0.098 | -0.098 | regression_coefficient | SDs | 0.098 |  |  |  |  | individual apprentice | p. 52 ✓ “Treatment \| 0.032 \| -0.017 \| -0.567*** \| -0.568*** \| -0.121 \| -0.098 \| -0.170* \| -0.160* \|” | p. 23 ✓ “Frustration also declines on both Beyond tasks, although the effects are considerably smaller and statistically significant only for Beyond 2 (–0.16 SD).” |
| E44_D8_unmotivated | robustness | Table D.8, panel System Integration, col Beyond 1 (3), row Excluding unmotivated students | OLS with controls; excluding unmotivated students |  |  |  |  |  |  | 421 | -0.119 | -0.119 | regression_coefficient | SDs | 0.103 |  |  |  |  | individual apprentice | p. 80 ✓ “Excluding unmotivated students \| -0.049 \| -0.587*** \| -0.119 \| -0.141 \|” |  |
| E44_D8_aware | robustness | Table D.8, panel System Integration, col Beyond 1 (3), row Excluding students aware of the research questions | OLS with controls; excluding apprentices aware of the research questions |  |  |  |  |  |  | 442 | -0.044 | -0.044 | regression_coefficient | SDs | 0.109 |  |  |  |  | individual apprentice | p. 80 ✓ “Excluding students aware of the research questions \| 0.055 \| -0.561*** \| -0.044 \| -0.141 \|” |  |
| E44_D8_other_spec | robustness | Table D.8, panel System Integration, col Beyond 1 (3), row Excluding other specializations | OLS with controls; excluding other specializations |  |  |  |  |  |  | 459 | -0.089 | -0.089 | regression_coefficient | SDs | 0.099 |  |  |  |  | individual apprentice | p. 80 ✓ “Excluding other specializations \| -0.005 \| -0.550*** \| -0.089 \| -0.147 \|” |  |
| E44_D8_other_internet | robustness | Table D.8, panel System Integration, col Beyond 1 (3), row Excluding students who use other internet sources | OLS with controls; excluding apprentices who use other internet sources |  |  |  |  |  |  | 441 | -0.102 | -0.102 | regression_coefficient | SDs | 0.102 |  |  |  |  | individual apprentice | p. 80 ✓ “Excluding students who use other internet sources \| -0.022 \| -0.587*** \| -0.102 \| -0.182* \|” |  |
| E44_D8_free_leave | robustness | Table D.8, panel System Integration, col Beyond 1 (3), row Excluding students free to leave after the experiment | OLS with controls; excluding apprentices free to leave after the experiment |  |  |  |  |  |  | 354 | -0.076 | -0.076 | regression_coefficient | SDs | 0.111 |  |  |  |  | individual apprentice | p. 80 ✓ “Excluding students free to leave after the experiment \| -0.074 \| -0.721*** \| -0.076 \| -0.175 \|” |  |
| E44_D1_RI | robustness | Table D.1, panel Treatment effects on frustration (System Integration), col Rand. Inference (2), row Beyond 1 | OLS with controls; multiple hypothesis testing, Randomization Inference p-value |  | 0.007 |  |  |  |  |  | -0.098 | -0.098 | regression_coefficient | SDs |  |  | 0.326 |  |  | multiple hypothesis testing regression with 3,000 bootstrap replications | p. 74 ✓ “Beyond 1” |  |
| E44_D1_RW | robustness | Table D.1, panel Treatment effects on frustration (System Integration), col Romano-Wolf (5), row Beyond 1 | OLS with controls; multiple hypothesis testing, Romano-Wolf stepdown p-value |  | 0.007 |  |  |  |  |  | -0.098 | -0.098 | regression_coefficient | SDs |  |  | 1.0 |  |  | multiple hypothesis testing regression with 3,000 bootstrap replications | p. 74 ✓ “Beyond 1” |  |

*Why E44_A13_col6 is the main estimate:* Main specification with controls

### E45 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Task frustration, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_A13_col7 | supporting | Table A.13, panel System Integration, col Beyond 2 (7), row Treatment | OLS without controls |  | 0.007 |  |  |  |  | 474 | -0.170* | -0.17 | regression_coefficient | SDs | 0.092 |  |  |  |  | individual apprentice | p. 52 ✓ “Treatment \| 0.032 \| -0.017 \| -0.567*** \| -0.568*** \| -0.121 \| -0.098 \| -0.170* \| -0.160* \|” |  |
| E45_A13_col8 | main | Table A.13, panel System Integration, col Beyond 2 (8), row Treatment | OLS with controls |  | 0.007 |  |  |  |  | 474 | -0.160* | -0.16 | regression_coefficient | SDs | 0.094 |  |  |  |  | individual apprentice | p. 52 ✓ “Treatment \| 0.032 \| -0.017 \| -0.567*** \| -0.568*** \| -0.121 \| -0.098 \| -0.170* \| -0.160* \|” | p. 23 ✓ “Frustration also declines on both Beyond tasks, although the effects are considerably smaller and statistically significant only for Beyond 2 (–0.16 SD).” |
| E45_D8_unmotivated | robustness | Table D.8, panel System Integration, col Beyond 2 (4), row Excluding unmotivated students | OLS with controls; excluding unmotivated students |  |  |  |  |  |  | 421 | -0.141 | -0.141 | regression_coefficient | SDs | 0.102 |  |  |  |  | individual apprentice | p. 80 ✓ “Excluding unmotivated students \| -0.049 \| -0.587*** \| -0.119 \| -0.141 \|” |  |
| E45_D8_aware | robustness | Table D.8, panel System Integration, col Beyond 2 (4), row Excluding students aware of the research questions | OLS with controls; excluding apprentices aware of the research questions |  |  |  |  |  |  | 442 | -0.141 | -0.141 | regression_coefficient | SDs | 0.105 |  |  |  |  | individual apprentice | p. 80 ✓ “Excluding students aware of the research questions \| 0.055 \| -0.561*** \| -0.044 \| -0.141 \|” |  |
| E45_D8_other_spec | robustness | Table D.8, panel System Integration, col Beyond 2 (4), row Excluding other specializations | OLS with controls; excluding other specializations |  |  |  |  |  |  | 459 | -0.147 | -0.147 | regression_coefficient | SDs | 0.095 |  |  |  |  | individual apprentice | p. 80 ✓ “Excluding other specializations \| -0.005 \| -0.550*** \| -0.089 \| -0.147 \|” |  |
| E45_D8_other_internet | robustness | Table D.8, panel System Integration, col Beyond 2 (4), row Excluding students who use other internet sources | OLS with controls; excluding apprentices who use other internet sources |  |  |  |  |  |  | 441 | -0.182* | -0.182 | regression_coefficient | SDs | 0.097 |  |  |  |  | individual apprentice | p. 80 ✓ “Excluding students who use other internet sources \| -0.022 \| -0.587*** \| -0.102 \| -0.182* \|” |  |
| E45_D8_free_leave | robustness | Table D.8, panel System Integration, col Beyond 2 (4), row Excluding students free to leave after the experiment | OLS with controls; excluding apprentices free to leave after the experiment |  |  |  |  |  |  | 354 | -0.175 | -0.175 | regression_coefficient | SDs | 0.107 |  |  |  |  | individual apprentice | p. 80 ✓ “Excluding students free to leave after the experiment \| -0.074 \| -0.721*** \| -0.076 \| -0.175 \|” |  |
| E45_D1_RI | robustness | Table D.1, panel Treatment effects on frustration (System Integration), col Rand. Inference (2), row Beyond 2 | OLS with controls; multiple hypothesis testing, Randomization Inference p-value |  | 0.007 |  |  |  |  |  | -0.160* | -0.16 | regression_coefficient | SDs |  |  | 0.087 |  |  | multiple hypothesis testing regression with 3,000 bootstrap replications | p. 74 ✓ “Beyond 2” |  |
| E45_D1_RW | robustness | Table D.1, panel Treatment effects on frustration (System Integration), col Romano-Wolf (5), row Beyond 2 | OLS with controls; multiple hypothesis testing, Romano-Wolf stepdown p-value |  | 0.007 |  |  |  |  |  | -0.160* | -0.16 | regression_coefficient | SDs |  |  | 0.78 |  |  | multiple hypothesis testing regression with 3,000 bootstrap replications | p. 74 ✓ “Beyond 2” |  |

*Why E45_A13_col8 is the main estimate:* Main specification with controls

### E46 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Task boredom, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_E1_col3 | supporting | Table E.1, panel System Integration, col Within (3), row Treatment | OLS without controls |  | 0.001 |  |  |  |  | 474 | 0.254*** | 0.254 | regression_coefficient | SDs | 0.089 |  |  |  |  | individual apprentice | p. 83 ✓ “Treatment \| 0.095 \| 0.055 \| 0.254*** \| 0.237*** \| 0.184* \| 0.161* \| -0.017 \| -0.003 \|” |  |
| E46_E1_col4 | main | Table E.1, panel System Integration, col Within (4), row Treatment | OLS with controls |  | 0.001 |  |  |  |  | 474 | 0.237*** | 0.237 | regression_coefficient | SDs | 0.091 |  |  |  |  | individual apprentice | p. 83 ✓ “Treatment \| 0.095 \| 0.055 \| 0.254*** \| 0.237*** \| 0.184* \| 0.161* \| -0.017 \| -0.003 \|” |  |

*Why E46_E1_col4 is the main estimate:* Main specification with controls

### E47 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Task boredom, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_E1_col5 | supporting | Table E.1, panel System Integration, col Beyond 1 (5), row Treatment | OLS without controls |  | 0.002 |  |  |  |  | 474 | 0.184* | 0.184 | regression_coefficient | SDs | 0.095 |  |  |  |  | individual apprentice | p. 83 ✓ “Treatment \| 0.095 \| 0.055 \| 0.254*** \| 0.237*** \| 0.184* \| 0.161* \| -0.017 \| -0.003 \|” |  |
| E47_E1_col6 | main | Table E.1, panel System Integration, col Beyond 1 (6), row Treatment | OLS with controls |  | 0.002 |  |  |  |  | 474 | 0.161* | 0.161 | regression_coefficient | SDs | 0.097 |  |  |  |  | individual apprentice | p. 83 ✓ “Treatment \| 0.095 \| 0.055 \| 0.254*** \| 0.237*** \| 0.184* \| 0.161* \| -0.017 \| -0.003 \|” |  |

*Why E47_E1_col6 is the main estimate:* Main specification with controls

### E48 — In System Integration tasks, Treatment (ChatGPT access) versus Control (No internet) on Task boredom, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_E1_col7 | supporting | Table E.1, panel System Integration, col Beyond 2 (7), row Treatment | OLS without controls |  | 0.003 |  |  |  |  | 474 | -0.017 | -0.017 | regression_coefficient | SDs | 0.093 |  |  |  |  | individual apprentice | p. 83 ✓ “Treatment \| 0.095 \| 0.055 \| 0.254*** \| 0.237*** \| 0.184* \| 0.161* \| -0.017 \| -0.003 \|” |  |
| E48_E1_col8 | main | Table E.1, panel System Integration, col Beyond 2 (8), row Treatment | OLS with controls |  | 0.003 |  |  |  |  | 474 | -0.003 | -0.003 | regression_coefficient | SDs | 0.093 |  |  |  |  | individual apprentice | p. 83 ✓ “Treatment \| 0.095 \| 0.055 \| 0.254*** \| 0.237*** \| 0.184* \| 0.161* \| -0.017 \| -0.003 \|” |  |

*Why E48_E1_col8 is the main estimate:* Main specification with controls

### E49 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_A4_col3 | supporting | Table A.4, panel Full sample, col Within (3), row Treatment | OLS without controls |  | 0.219 |  |  |  |  | 673 | 0.442*** | 0.442 | regression_coefficient | share | 0.021 |  |  |  |  | individual apprentice | p. 37 ✓ “Treatment \| 0.016 \| 0.009 \| 0.442*** \| 0.443*** \| 0.259*** \| 0.265*** \| 0.298*** \| 0.306*** \|” |  |
| E49_A4_col4 | main | Table A.4, panel Full sample, col Within (4), row Treatment | OLS with controls; effect stated in percentage points in text but printed as proportion in table |  | 0.219 |  |  |  |  | 673 | 0.443*** | 0.443 | regression_coefficient | share | 0.021 |  |  |  |  | individual apprentice | p. 37 ✓ “Treatment \| 0.016 \| 0.009 \| 0.442*** \| 0.443*** \| 0.259*** \| 0.265*** \| 0.298*** \| 0.306*** \|” | p. 19 ✓ “In the full sample, it raises productivity by 44 percentage points on the Within task and by 26 and 31 percentage points on the Beyond 1 and Beyond 2 tasks, respectively.” |
| E49_A3_GPT54mini | robustness | Table A.3, panel Full Sample Within, col Full Sample Within, row GPT-5.4 mini | Graded with GPT-5.4 mini |  |  |  |  |  |  |  | 0.443*** | 0.443 | regression_coefficient | share | 0.021 |  |  |  |  | individual apprentice | p. 36 ✓ “GPT-5.4 mini” |  |
| E49_A3_GPT54nano | robustness | Table A.3, panel Full Sample Within, col Full Sample Within, row GPT-5.4 nano | Graded with GPT-5.4 nano |  |  |  |  |  |  |  | 0.448*** | 0.448 | regression_coefficient | share | 0.021 |  |  |  |  | individual apprentice | p. 36 ✓ “GPT-5.4 nano” |  |
| E49_A3_Gemini_flash | robustness | Table A.3, panel Full Sample Within, col Full Sample Within, row Gemini 3.5 flash | Graded with Gemini 3.5 flash |  |  |  |  |  |  |  | 0.452*** | 0.452 | regression_coefficient | share | 0.022 |  |  |  |  | individual apprentice | p. 36 ✓ “Gemini 3.5 flash” |  |
| E49_A3_Gemini_lite | robustness | Table A.3, panel Full Sample Within, col Full Sample Within, row Gemini 3.5 flash lite | Graded with Gemini 3.5 flash lite |  |  |  |  |  |  |  | 0.454*** | 0.454 | regression_coefficient | share | 0.021 |  |  |  |  | individual apprentice | p. 36 ✓ “Gemini 3.5 flash lite” |  |
| E49_A3_Agg_mean | robustness | Table A.3, panel Full Sample Within, col Full Sample Within, row Aggregated (mean) | Graded with aggregated versions of all models (mean grading score) |  |  |  |  |  |  |  | 0.448*** | 0.448 | regression_coefficient | share | 0.021 |  |  |  |  | individual apprentice | p. 36 ✓ “Aggregated (mean) \| 0.448*** \| 0.282*** \| 0.326*** \| 0.525*** \| 0.266*** \| 0.551*** \| 0.402*** \| 0.288*** \| 0.228*** \|” |  |
| E49_A3_Agg_median | robustness | Table A.3, panel Full Sample Within, col Full Sample Within, row Aggregated (median) | Graded with aggregated versions of all models (median grading score) |  |  |  |  |  |  |  | 0.453*** | 0.453 | regression_coefficient | share | 0.021 |  |  |  |  | individual apprentice | p. 36 ✓ “Aggregated (median) \| 0.453*** \| 0.287*** \| 0.332*** \| 0.543*** \| 0.272*** \| 0.560*** \| 0.402*** \| 0.291*** \| 0.234*** \|” |  |

*Why E49_A4_col4 is the main estimate:* Main specification with controls

### E50 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_A4_col5 | supporting | Table A.4, panel Full sample, col Beyond 1 (5), row Treatment | OLS without controls |  | 0.394 |  |  |  |  | 673 | 0.259*** | 0.259 | regression_coefficient | share | 0.022 |  |  |  |  | individual apprentice | p. 37 ✓ “Treatment \| 0.016 \| 0.009 \| 0.442*** \| 0.443*** \| 0.259*** \| 0.265*** \| 0.298*** \| 0.306*** \|” |  |
| E50_A4_col6 | main | Table A.4, panel Full sample, col Beyond 1 (6), row Treatment | OLS with controls; effect stated in percentage points in text but printed as proportion in table |  | 0.394 |  |  |  |  | 673 | 0.265*** | 0.265 | regression_coefficient | share | 0.02 |  |  |  |  | individual apprentice | p. 37 ✓ “Treatment \| 0.016 \| 0.009 \| 0.442*** \| 0.443*** \| 0.259*** \| 0.265*** \| 0.298*** \| 0.306*** \|” | p. 19 ✓ “In the full sample, it raises productivity by 44 percentage points on the Within task and by 26 and 31 percentage points on the Beyond 1 and Beyond 2 tasks, respectively.” |
| E50_A3_GPT54mini | robustness | Table A.3, panel Full Sample Beyond 1, col Full Sample Beyond 1, row GPT-5.4 mini | Graded with GPT-5.4 mini |  |  |  |  |  |  |  | 0.265*** | 0.265 | regression_coefficient | share | 0.02 |  |  |  |  | individual apprentice | p. 36 ✓ “GPT-5.4 mini” |  |
| E50_A3_GPT54nano | robustness | Table A.3, panel Full Sample Beyond 1, col Full Sample Beyond 1, row GPT-5.4 nano | Graded with GPT-5.4 nano |  |  |  |  |  |  |  | 0.282*** | 0.282 | regression_coefficient | share | 0.02 |  |  |  |  | individual apprentice | p. 36 ✓ “GPT-5.4 nano” |  |
| E50_A3_Gemini_flash | robustness | Table A.3, panel Full Sample Beyond 1, col Full Sample Beyond 1, row Gemini 3.5 flash | Graded with Gemini 3.5 flash |  |  |  |  |  |  |  | 0.290*** | 0.29 | regression_coefficient | share | 0.021 |  |  |  |  | individual apprentice | p. 36 ✓ “Gemini 3.5 flash” |  |
| E50_A3_Gemini_lite | robustness | Table A.3, panel Full Sample Beyond 1, col Full Sample Beyond 1, row Gemini 3.5 flash lite | Graded with Gemini 3.5 flash lite |  |  |  |  |  |  |  | 0.292*** | 0.292 | regression_coefficient | share | 0.021 |  |  |  |  | individual apprentice | p. 36 ✓ “Gemini 3.5 flash lite” |  |
| E50_A3_Agg_mean | robustness | Table A.3, panel Full Sample Beyond 1, col Full Sample Beyond 1, row Aggregated (mean) | Graded with aggregated versions of all models (mean grading score) |  |  |  |  |  |  |  | 0.282*** | 0.282 | regression_coefficient | share | 0.02 |  |  |  |  | individual apprentice | p. 36 ✓ “Aggregated (mean) \| 0.448*** \| 0.282*** \| 0.326*** \| 0.525*** \| 0.266*** \| 0.551*** \| 0.402*** \| 0.288*** \| 0.228*** \|” |  |
| E50_A3_Agg_median | robustness | Table A.3, panel Full Sample Beyond 1, col Full Sample Beyond 1, row Aggregated (median) | Graded with aggregated versions of all models (median grading score) |  |  |  |  |  |  |  | 0.287*** | 0.287 | regression_coefficient | share | 0.02 |  |  |  |  | individual apprentice | p. 36 ✓ “Aggregated (median) \| 0.453*** \| 0.287*** \| 0.332*** \| 0.543*** \| 0.272*** \| 0.560*** \| 0.402*** \| 0.291*** \| 0.234*** \|” |  |

*Why E50_A4_col6 is the main estimate:* Main specification with controls

### E51 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_1 | main | Table A.4, panel Full sample, col Beyond 2 (8), row Treatment | OLS regression with controls |  | 0.423 |  |  |  |  | 673 | 0.306*** | 0.306 | regression_coefficient | share | 0.02 |  |  | *** |  | individual apprentice | p. 37 ✓ “Treatment \| 0.016 \| 0.009 \| 0.442*** \| 0.443*** \| 0.259*** \| 0.265*** \| 0.298*** \| 0.306*** \|” | p. 19 ✓ “In the full sample, it raises productivity by 44 percentage points on the Within task and by 26 and 31 percentage points on the Beyond 1 and Beyond 2 tasks, respectively.” |
| E51_2 | supporting | Table A.4, panel Full sample, col Beyond 2 (7), row Treatment | OLS regression without controls |  | 0.423 |  |  |  |  | 673 | 0.298*** | 0.298 | regression_coefficient | share | 0.024 |  |  | *** |  | individual apprentice | p. 37 ✓ “Treatment \| 0.016 \| 0.009 \| 0.442*** \| 0.443*** \| 0.259*** \| 0.265*** \| 0.298*** \| 0.306*** \|” |  |

*Why E51_1 is the main estimate:* The text quotes the specification with controls as the main finding.

### E52 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_1 | main | Table A.7, panel Full sample, col Within (4), row Treatment | OLS regression with controls |  | 0.704 |  |  |  |  | 673 | 2.742*** | 2.742 | regression_coefficient | points per minute | 0.195 |  |  | *** |  | individual apprentice | p. 46 ✓ “Treatment \| 0.089 \| 0.043 \| 2.824*** \| 2.742*** \| 2.308*** \| 2.311*** \| 3.439*** \| 3.467*** \|” | p. 21 ✓ “Apprentices in the treatment group achieve on average between 2.3 and 3.5 additional points per minute, with the largest gain observed on Beyond 2.” |
| E52_2 | supporting | Table A.7, panel Full sample, col Within (3), row Treatment | OLS regression without controls |  | 0.704 |  |  |  |  | 673 | 2.824*** | 2.824 | regression_coefficient | points per minute | 0.207 |  |  | *** |  | individual apprentice | p. 46 ✓ “Treatment \| 0.089 \| 0.043 \| 2.824*** \| 2.742*** \| 2.308*** \| 2.311*** \| 3.439*** \| 3.467*** \|” |  |
| E52_3 | robustness | Table A.8, panel Full sample, col Within (4), row Treatment | OLS regression with controls, outcome winsorized at 1st and 99th percentiles |  | 0.704 |  |  |  |  | 673 | 2.742*** | 2.742 | regression_coefficient | points per minute | 0.195 |  |  | *** |  | individual apprentice | p. 47 ✓ “Treatment \| 0.090 \| 0.042 \| 2.824*** \| 2.742*** \| 2.301*** \| 2.305*** \| 3.381*** \| 3.425*** \|” |  |
| E52_4 | robustness | Table A.8, panel Full sample, col Within (3), row Treatment | OLS regression without controls, outcome winsorized at 1st and 99th percentiles |  | 0.704 |  |  |  |  | 673 | 2.824*** | 2.824 | regression_coefficient | points per minute | 0.207 |  |  | *** |  | individual apprentice | p. 47 ✓ “Treatment \| 0.090 \| 0.042 \| 2.824*** \| 2.742*** \| 2.301*** \| 2.305*** \| 3.381*** \| 3.425*** \|” |  |

*Why E52_1 is the main estimate:* The text quotes the specification with controls as the main finding.

### E53 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_1 | main | Table A.7, panel Full sample, col Beyond 1 (6), row Treatment | OLS regression with controls |  | 1.671 |  |  |  |  | 673 | 2.311*** | 2.311 | regression_coefficient | points per minute | 0.212 |  |  | *** |  | individual apprentice | p. 46 ✓ “Treatment \| 0.089 \| 0.043 \| 2.824*** \| 2.742*** \| 2.308*** \| 2.311*** \| 3.439*** \| 3.467*** \|” | p. 21 ✓ “Apprentices in the treatment group achieve on average between 2.3 and 3.5 additional points per minute, with the largest gain observed on Beyond 2.” |
| E53_2 | supporting | Table A.7, panel Full sample, col Beyond 1 (5), row Treatment | OLS regression without controls |  | 1.671 |  |  |  |  | 673 | 2.308*** | 2.308 | regression_coefficient | points per minute | 0.221 |  |  | *** |  | individual apprentice | p. 46 ✓ “Treatment \| 0.089 \| 0.043 \| 2.824*** \| 2.742*** \| 2.308*** \| 2.311*** \| 3.439*** \| 3.467*** \|” |  |
| E53_3 | robustness | Table A.8, panel Full sample, col Beyond 1 (6), row Treatment | OLS regression with controls, outcome winsorized at 1st and 99th percentiles |  | 1.671 |  |  |  |  | 673 | 2.305*** | 2.305 | regression_coefficient | points per minute | 0.211 |  |  | *** |  | individual apprentice | p. 47 ✓ “Treatment \| 0.090 \| 0.042 \| 2.824*** \| 2.742*** \| 2.301*** \| 2.305*** \| 3.381*** \| 3.425*** \|” |  |
| E53_4 | robustness | Table A.8, panel Full sample, col Beyond 1 (5), row Treatment | OLS regression without controls, outcome winsorized at 1st and 99th percentiles |  | 1.671 |  |  |  |  | 673 | 2.301*** | 2.301 | regression_coefficient | points per minute | 0.219 |  |  | *** |  | individual apprentice | p. 47 ✓ “Treatment \| 0.090 \| 0.042 \| 2.824*** \| 2.742*** \| 2.301*** \| 2.305*** \| 3.381*** \| 3.425*** \|” |  |

*Why E53_1 is the main estimate:* The text quotes the specification with controls as the main finding.

### E54 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_1 | main | Table A.7, panel Full sample, col Beyond 2 (8), row Treatment | OLS regression with controls |  | 2.127 |  |  |  |  | 673 | 3.467*** | 3.467 | regression_coefficient | points per minute | 0.271 |  |  | *** |  | individual apprentice | p. 46 ✓ “Treatment \| 0.089 \| 0.043 \| 2.824*** \| 2.742*** \| 2.308*** \| 2.311*** \| 3.439*** \| 3.467*** \|” | p. 21 ✓ “Apprentices in the treatment group achieve on average between 2.3 and 3.5 additional points per minute, with the largest gain observed on Beyond 2.” |
| E54_2 | supporting | Table A.7, panel Full sample, col Beyond 2 (7), row Treatment | OLS regression without controls |  | 2.127 |  |  |  |  | 673 | 3.439*** | 3.439 | regression_coefficient | points per minute | 0.283 |  |  | *** |  | individual apprentice | p. 46 ✓ “Treatment \| 0.089 \| 0.043 \| 2.824*** \| 2.742*** \| 2.308*** \| 2.311*** \| 3.439*** \| 3.467*** \|” |  |
| E54_3 | robustness | Table A.8, panel Full sample, col Beyond 2 (8), row Treatment | OLS regression with controls, outcome winsorized at 1st and 99th percentiles |  | 2.127 |  |  |  |  | 673 | 3.425*** | 3.425 | regression_coefficient | points per minute | 0.263 |  |  | *** |  | individual apprentice | p. 47 ✓ “Treatment \| 0.090 \| 0.042 \| 2.824*** \| 2.742*** \| 2.301*** \| 2.305*** \| 3.381*** \| 3.425*** \|” |  |
| E54_4 | robustness | Table A.8, panel Full sample, col Beyond 2 (7), row Treatment | OLS regression without controls, outcome winsorized at 1st and 99th percentiles |  | 2.127 |  |  |  |  | 673 | 3.381*** | 3.381 | regression_coefficient | points per minute | 0.268 |  |  | *** |  | individual apprentice | p. 47 ✓ “Treatment \| 0.090 \| 0.042 \| 2.824*** \| 2.742*** \| 2.301*** \| 2.305*** \| 3.381*** \| 3.425*** \|” |  |

*Why E54_1 is the main estimate:* The text quotes the specification with controls as the main finding.

### E55 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Extensive margin: Gave an answer, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_1 | main | Table A.5, panel Full sample, col Within (4), row Treatment | OLS regression with controls |  | 0.853 |  |  |  |  | 673 | 0.113*** | 0.113 | regression_coefficient | proportion | 0.022 |  |  | *** |  | individual apprentice | p. 43 ✓ “Treatment \| -0.019 \| -0.020 \| 0.107*** \| 0.113*** \| 0.009 \| 0.013 \| 0.058*** \| 0.060*** \|” | p. 20 ✓ “AI increases the probability of submitting a substantive answer by 11 percentage points on the Within task and by 6 percentage points on Beyond 2 in the full sample, while the effect on Beyond 1 is small and statistically insignificant.” |
| E55_2 | supporting | Table A.5, panel Full sample, col Within (3), row Treatment | OLS regression without controls |  | 0.853 |  |  |  |  | 673 | 0.107*** | 0.107 | regression_coefficient | proportion | 0.022 |  |  | *** |  | individual apprentice | p. 43 ✓ “Treatment \| -0.019 \| -0.020 \| 0.107*** \| 0.113*** \| 0.009 \| 0.013 \| 0.058*** \| 0.060*** \|” |  |

*Why E55_1 is the main estimate:* The text quotes the specification with controls as the main finding.

### E56 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Extensive margin: Gave an answer, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56_1 | main | Table A.5, panel Full sample, col Beyond 1 (6), row Treatment | OLS regression with controls |  | 0.939 |  |  |  |  | 673 | 0.013 | 0.013 | regression_coefficient | proportion | 0.018 |  |  |  |  | individual apprentice | p. 43 ✓ “Treatment \| -0.019 \| -0.020 \| 0.107*** \| 0.113*** \| 0.009 \| 0.013 \| 0.058*** \| 0.060*** \|” | p. 20 ✓ “AI increases the probability of submitting a substantive answer by 11 percentage points on the Within task and by 6 percentage points on Beyond 2 in the full sample, while the effect on Beyond 1 is small and statistically insignificant.” |
| E56_2 | supporting | Table A.5, panel Full sample, col Beyond 1 (5), row Treatment | OLS regression without controls |  | 0.939 |  |  |  |  | 673 | 0.009 | 0.009 | regression_coefficient | proportion | 0.018 |  |  |  |  | individual apprentice | p. 43 ✓ “Treatment \| -0.019 \| -0.020 \| 0.107*** \| 0.113*** \| 0.009 \| 0.013 \| 0.058*** \| 0.060*** \|” |  |

*Why E56_1 is the main estimate:* The text quotes the specification with controls as the main finding.

### E57 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Extensive margin: Gave an answer, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57_1 | main | Table A.5, panel Full sample, col Beyond 2 (8), row Treatment | OLS regression with controls |  | 0.896 |  |  |  |  | 673 | 0.060*** | 0.06 | regression_coefficient | proportion | 0.02 |  |  | *** |  | individual apprentice | p. 43 ✓ “Treatment \| -0.019 \| -0.020 \| 0.107*** \| 0.113*** \| 0.009 \| 0.013 \| 0.058*** \| 0.060*** \|” | p. 20 ✓ “AI increases the probability of submitting a substantive answer by 11 percentage points on the Within task and by 6 percentage points on Beyond 2 in the full sample, while the effect on Beyond 1 is small and statistically insignificant.” |
| E57_2 | supporting | Table A.5, panel Full sample, col Beyond 2 (7), row Treatment | OLS regression without controls |  | 0.896 |  |  |  |  | 673 | 0.058*** | 0.058 | regression_coefficient | proportion | 0.02 |  |  | *** |  | individual apprentice | p. 43 ✓ “Treatment \| -0.019 \| -0.020 \| 0.107*** \| 0.113*** \| 0.009 \| 0.013 \| 0.058*** \| 0.060*** \|” |  |

*Why E57_1 is the main estimate:* The text quotes the specification with controls as the main finding.

### E58 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Intensive margin: Share of points (if answer given), at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E58_1 | main | Table A.6, panel Full sample, col Within (4), row Treatment | OLS regression with controls |  | 0.257 |  |  |  |  | 611 | 0.432*** | 0.432 | regression_coefficient | share | 0.021 |  |  | *** |  | individual apprentice | p. 44 ✓ “Treatment \| 0.025 \| 0.019 \| 0.432*** \| 0.432*** \| 0.268*** \| 0.274*** \| 0.284*** \| 0.302*** \|” | p. 20 ✓ “In the full sample, these differences range from 27 to 43 percentage points.” |
| E58_2 | supporting | Table A.6, panel Full sample, col Within (3), row Treatment | OLS regression without controls |  | 0.257 |  |  |  |  | 611 | 0.432*** | 0.432 | regression_coefficient | share | 0.021 |  |  | *** |  | individual apprentice | p. 44 ✓ “Treatment \| 0.025 \| 0.019 \| 0.432*** \| 0.432*** \| 0.268*** \| 0.274*** \| 0.284*** \| 0.302*** \|” |  |

*Why E58_1 is the main estimate:* The text quotes the specification with controls as the main finding.

### E59 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Intensive margin: Share of points (if answer given), at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E59_1 | main | Table A.6, panel Full sample, col Beyond 1 (6), row Treatment | OLS regression with controls |  | 0.42 |  |  |  |  | 635 | 0.274*** | 0.274 | regression_coefficient | share | 0.019 |  |  | *** |  | individual apprentice | p. 44 ✓ “Treatment \| 0.025 \| 0.019 \| 0.432*** \| 0.432*** \| 0.268*** \| 0.274*** \| 0.284*** \| 0.302*** \|” | p. 20 ✓ “In the full sample, these differences range from 27 to 43 percentage points.” |
| E59_2 | supporting | Table A.6, panel Full sample, col Beyond 1 (5), row Treatment | OLS regression without controls |  | 0.42 |  |  |  |  | 635 | 0.268*** | 0.268 | regression_coefficient | share | 0.02 |  |  | *** |  | individual apprentice | p. 44 ✓ “Treatment \| 0.025 \| 0.019 \| 0.432*** \| 0.432*** \| 0.268*** \| 0.274*** \| 0.284*** \| 0.302*** \|” |  |

*Why E59_1 is the main estimate:* The text quotes the specification with controls as the main finding.

### E60 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Intensive margin: Share of points (if answer given), at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E60_1 | main | Table A.6, panel Full sample, col Beyond 2 (8), row Treatment | OLS regression with controls |  | 0.472 |  |  |  |  | 623 | 0.302*** | 0.302 | regression_coefficient | share | 0.019 |  |  | *** |  | individual apprentice | p. 44 ✓ “Treatment \| 0.025 \| 0.019 \| 0.432*** \| 0.432*** \| 0.268*** \| 0.274*** \| 0.284*** \| 0.302*** \|” | p. 20 ✓ “In the full sample, these differences range from 27 to 43 percentage points.” |
| E60_2 | supporting | Table A.6, panel Full sample, col Beyond 2 (7), row Treatment | OLS regression without controls |  | 0.472 |  |  |  |  | 623 | 0.284*** | 0.284 | regression_coefficient | share | 0.023 |  |  | *** |  | individual apprentice | p. 44 ✓ “Treatment \| 0.025 \| 0.019 \| 0.432*** \| 0.432*** \| 0.268*** \| 0.274*** \| 0.284*** \| 0.302*** \|” |  |

*Why E60_1 is the main estimate:* The text quotes the specification with controls as the main finding.

### E61 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E61_main | main | Table A.9, panel Full sample, col Within (4), row Treatment | OLS regression with controls |  | 0.655 |  |  |  |  | 673 | 0.067*** | 0.067 | regression_coefficient | share | 0.022 |  |  | *** |  | individual | p. 48 ✓ “0.067*** (0.022)” | p. 22 ✓ “By contrast, AI access increases comprehension by 6.7 percentage points on the Within task and 9.7 percentage points on Beyond 1.” |
| E61_supp1 | supporting | Table A.9, panel Full sample, col Within (3), row Treatment | OLS regression without controls |  | 0.655 |  |  |  |  | 673 | 0.061*** | 0.061 | regression_coefficient | share | 0.022 |  |  | *** |  | individual | p. 48 ✓ “0.061*** (0.022)” |  |
| E61_supp2 | robustness | Figure 3, panel Full sample, col Within | OLS regression with controls (rounded for figure) |  |  |  |  |  |  |  | +0.07*** | 0.07 | regression_coefficient | share |  |  |  | *** |  |  | p. 22 ✓ “+0.07***” |  |

*Why E61_main is the main estimate:* Quoted in the text as the main effect and includes preferred controls.

### E62 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E62_main | main | Table A.9, panel Full sample, col Beyond 1 (6), row Treatment | OLS regression with controls |  | 0.646 |  |  |  |  | 673 | 0.097*** | 0.097 | regression_coefficient | share | 0.02 |  |  | *** |  | individual | p. 48 ✓ “0.097*** (0.020)” | p. 22 ✓ “and 9.7 percentage points on Beyond 1.” |
| E62_supp1 | supporting | Table A.9, panel Full sample, col Beyond 1 (5), row Treatment | OLS regression without controls |  | 0.646 |  |  |  |  | 673 | 0.086*** | 0.086 | regression_coefficient | share | 0.021 |  |  | *** |  | individual | p. 48 ✓ “0.086*** (0.021)” |  |
| E62_supp2 | robustness | Figure 3, panel Full sample, col Beyond 1 | OLS regression with controls (rounded for figure) |  |  |  |  |  |  |  | +0.10*** | 0.1 | regression_coefficient | share |  |  |  | *** |  |  | p. 22 ✓ “+0.10***” |  |

*Why E62_main is the main estimate:* Quoted in the text as the main effect and includes preferred controls.

### E63 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E63_main | main | Table A.9, panel Full sample, col Beyond 2 (8), row Treatment | OLS regression with controls |  | 0.698 |  |  |  |  | 673 | 0.044** | 0.044 | regression_coefficient | share | 0.021 |  |  | ** |  | individual | p. 48 ✓ “0.044** (0.021)” | p. 22 ✓ “The effect on Beyond 2 is smaller (4.4 percentage points) but remains statistically significant.” |
| E63_supp1 | supporting | Table A.9, panel Full sample, col Beyond 2 (7), row Treatment | OLS regression without controls |  | 0.698 |  |  |  |  | 673 | 0.028 | 0.028 | regression_coefficient | share | 0.026 |  |  |  |  | individual | p. 48 ✓ “0.028 (0.026)” |  |
| E63_supp2 | robustness | Figure 3, panel Full sample, col Beyond 2 | OLS regression with controls (rounded for figure) |  |  |  |  |  |  |  | +0.04** | 0.04 | regression_coefficient | share |  |  |  | ** |  |  | p. 22 ✓ “+0.04**” |  |

*Why E63_main is the main estimate:* Quoted in the text as the main effect and includes preferred controls.

### E64 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Task enjoyment, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E64_main | main | Table A.12, panel Full sample, col Within (4), row Treatment | OLS regression with controls |  | -0.003 |  |  |  |  | 673 | 0.209*** | 0.209 | regression_coefficient | SDs | 0.075 |  |  | *** |  | individual | p. 51 ✓ “0.209*** (0.075)” |  |
| E64_supp1 | supporting | Table A.12, panel Full sample, col Within (3), row Treatment | OLS regression without controls |  | -0.003 |  |  |  |  | 673 | 0.194*** | 0.194 | regression_coefficient | SDs | 0.074 |  |  | *** |  | individual | p. 51 ✓ “0.194*** (0.074)” |  |

*Why E64_main is the main estimate:* Preferred specification with controls for this estimand.

### E65 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Task enjoyment, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E65_main | main | Table A.12, panel Full sample, col Beyond 1 (6), row Treatment | OLS regression with controls |  | -0.003 |  |  |  |  | 673 | -0.044 | -0.044 | regression_coefficient | SDs | 0.073 |  |  |  |  | individual | p. 51 ✓ “-0.044 (0.073)” |  |
| E65_supp1 | supporting | Table A.12, panel Full sample, col Beyond 1 (5), row Treatment | OLS regression without controls |  | -0.003 |  |  |  |  | 673 | -0.061 | -0.061 | regression_coefficient | SDs | 0.076 |  |  |  |  | individual | p. 51 ✓ “-0.061 (0.076)” |  |

*Why E65_main is the main estimate:* Preferred specification with controls for this estimand.

### E66 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Task enjoyment, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E66_main | main | Table A.12, panel Full sample, col Beyond 2 (8), row Treatment | OLS regression with controls |  | -0.003 |  |  |  |  | 673 | 0.172*** | 0.172 | regression_coefficient | SDs | 0.066 |  |  | *** |  | individual | p. 51 ✓ “0.172*** (0.066)” |  |
| E66_supp1 | supporting | Table A.12, panel Full sample, col Beyond 2 (7), row Treatment | OLS regression without controls |  | -0.003 |  |  |  |  | 673 | 0.157** | 0.157 | regression_coefficient | SDs | 0.076 |  |  | ** |  | individual | p. 51 ✓ “0.157** (0.076)” |  |

*Why E66_main is the main estimate:* Preferred specification with controls for this estimand.

### E67 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Task frustration, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E67_main | main | Table A.13, panel Full sample, col Within (4), row Treatment | OLS regression with controls |  | 0.001 |  |  |  |  | 673 | -0.550*** | -0.55 | regression_coefficient | SDs | 0.076 |  |  | *** |  | individual | p. 52 ✓ “-0.550*** (0.076)” |  |
| E67_supp1 | supporting | Table A.13, panel Full sample, col Within (3), row Treatment | OLS regression without controls |  | 0.001 |  |  |  |  | 673 | -0.536*** | -0.536 | regression_coefficient | SDs | 0.077 |  |  | *** |  | individual | p. 52 ✓ “-0.536*** (0.077)” |  |

*Why E67_main is the main estimate:* Preferred specification with controls for this estimand.

### E68 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Task frustration, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E68_main | main | Table A.13, panel Full sample, col Beyond 1 (6), row Treatment | OLS regression with controls |  | 0.005 |  |  |  |  | 673 | -0.151** | -0.151 | regression_coefficient | SDs | 0.075 |  |  | ** |  | individual | p. 52 ✓ “-0.151** (0.075)” |  |
| E68_supp1 | supporting | Table A.13, panel Full sample, col Beyond 1 (5), row Treatment | OLS regression without controls |  | 0.005 |  |  |  |  | 673 | -0.141* | -0.141 | regression_coefficient | SDs | 0.079 |  |  | * |  | individual | p. 52 ✓ “-0.141* (0.079)” |  |

*Why E68_main is the main estimate:* Preferred specification with controls for this estimand.

### E69 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Task frustration, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E69_main | main | Table A.13, panel Full sample, col Beyond 2 (8), row Treatment | OLS regression with controls |  | 0.005 |  |  |  |  | 673 | -0.218*** | -0.218 | regression_coefficient | SDs | 0.066 |  |  | *** |  | individual | p. 52 ✓ “-0.218*** (0.066)” |  |
| E69_supp1 | supporting | Table A.13, panel Full sample, col Beyond 2 (7), row Treatment | OLS regression without controls |  | 0.005 |  |  |  |  | 673 | -0.206*** | -0.206 | regression_coefficient | SDs | 0.076 |  |  | *** |  | individual | p. 52 ✓ “-0.206*** (0.076)” |  |

*Why E69_main is the main estimate:* Preferred specification with controls for this estimand.

### E70 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Task boredom, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E70_main | main | Table E.1, panel Full sample, col Within (4), row Treatment | OLS regression with controls |  | 0.001 |  |  |  |  | 673 | 0.271*** | 0.271 | regression_coefficient | SDs | 0.077 |  |  | *** |  | individual | p. 86 ✓ “0.271*** (0.077)” |  |
| E70_supp1 | supporting | Table E.1, panel Full sample, col Within (3), row Treatment | OLS regression without controls |  | 0.001 |  |  |  |  | 673 | 0.286*** | 0.286 | regression_coefficient | SDs | 0.076 |  |  | *** |  | individual | p. 86 ✓ “0.286*** (0.076)” |  |

*Why E70_main is the main estimate:* Preferred specification with controls for this estimand, though reported in an appendix table.

### E71 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Task boredom, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E71_main | main | Table E.1, panel Full sample, col Beyond 1 (6), row Treatment | OLS regression with controls |  | 0.002 |  |  |  |  | 673 | 0.182** | 0.182 | regression_coefficient | SDs | 0.081 |  |  | ** |  | individual | p. 86 ✓ “0.182** (0.081)” |  |
| E71_supp1 | supporting | Table E.1, panel Full sample, col Beyond 1 (5), row Treatment | OLS regression without controls |  | 0.002 |  |  |  |  | 673 | 0.211*** | 0.211 | regression_coefficient | SDs | 0.08 |  |  | *** |  | individual | p. 86 ✓ “0.211*** (0.080)” |  |

*Why E71_main is the main estimate:* Preferred specification with controls for this estimand.

### E72 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Task boredom, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E72_main | main | Table E.1, panel Full sample, col Beyond 2 (8), row Treatment | OLS regression with controls |  | 0.002 |  |  |  |  | 673 | 0.099 | 0.099 | regression_coefficient | SDs | 0.079 |  |  |  |  | individual | p. 51 ✓ “0.099 (0.079)” |  |
| E72_supp1 | supporting | Table E.1, panel Full sample, col Beyond 2 (7), row Treatment | OLS regression without controls |  | 0.002 |  |  |  |  | 673 | 0.101 | 0.101 | regression_coefficient | SDs | 0.079 |  |  |  |  | individual | p. 51 ✓ “0.101 (0.079)” |  |

*Why E72_main is the main estimate:* Preferred specification with controls for this estimand.

### E73 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median AI literacy, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E73_main | main | Table 3, col Within (4), row Treatment (Low AI literacy) | OLS regression with controls |  | 0.223 |  |  |  |  | 653 | 0.375*** | 0.375 | regression_coefficient | share | 0.032 |  |  | *** |  | individual | p. 24 ✓ “0.375*** (0.032)” | p. 25 ✓ “treatment effect is 52 percentage points for apprentices with high AI literacy compared with 38 percentage points for those with low AI literacy, a differential of 14 percentage points significant at the 1% level” |
| E73_supp1 | supporting | Table 3, col Within (3), row Treatment (Low AI literacy) | OLS regression without controls |  | 0.223 |  |  |  |  | 653 | 0.368*** | 0.368 | regression_coefficient | share | 0.032 |  |  | *** |  | individual | p. 24 ✓ “0.368*** (0.032)” |  |

*Why E73_main is the main estimate:* Quoted in the text and includes preferred controls.

### E74 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median AI literacy, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E74_main | main | Table 3, col Beyond 1 (6), row Treatment (Low AI literacy) | OLS regression with controls |  | 0.395 |  |  |  |  | 653 | 0.254*** | 0.254 | regression_coefficient | share | 0.029 |  |  | *** |  | individual | p. 24 ✓ “0.254*** (0.029)” |  |
| E74_supp1 | supporting | Table 3, col Beyond 1 (5), row Treatment (Low AI literacy) | OLS regression without controls |  | 0.395 |  |  |  |  | 653 | 0.238*** | 0.238 | regression_coefficient | share | 0.031 |  |  | *** |  | individual | p. 24 ✓ “0.238*** (0.031)” |  |

*Why E74_main is the main estimate:* Preferred specification with controls for this estimand.

### E75 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median AI literacy, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E75_main | main | Table 3, col Beyond 2 (8), row Treatment (Low AI literacy) | OLS regression with controls |  | 0.436 |  |  |  |  | 653 | 0.275*** | 0.275 | regression_coefficient | share | 0.028 |  |  | *** |  | individual | p. 24 ✓ “0.275*** (0.028)” | p. 25 ✓ “On Beyond 2, the corresponding treatment effects are 34 and 28 percentage points, with a smaller differential of 7 percentage points that is statistically significant at the 10% level.” |
| E75_supp1 | supporting | Table 3, col Beyond 2 (7), row Treatment (Low AI literacy) | OLS regression without controls |  | 0.436 |  |  |  |  | 653 | 0.253*** | 0.253 | regression_coefficient | share | 0.034 |  |  | *** |  | individual | p. 24 ✓ “0.253*** (0.034)” |  |

*Why E75_main is the main estimate:* Quoted in the text and includes preferred controls.

### E76 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median AI literacy, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E76_main | main | Table 3, col Within (4), row Treatment (High AI literacy) | OLS regression with controls |  | 0.213 |  |  |  |  | 653 | 0.517*** | 0.517 | regression_coefficient | share | 0.029 |  |  | *** |  | individual | p. 24 ✓ “0.517*** (0.029)” | p. 25 ✓ “treatment effect is 52 percentage points for apprentices with high AI literacy compared with 38 percentage points for those with low AI literacy, a differential of 14 percentage points significant at the 1% level” |
| E76_supp1 | supporting | Table 3, col Within (3), row Treatment (High AI literacy) | OLS regression without controls |  | 0.213 |  |  |  |  | 653 | 0.515*** | 0.515 | regression_coefficient | share | 0.029 |  |  | *** |  | individual | p. 24 ✓ “0.515*** (0.029)” |  |

*Why E76_main is the main estimate:* Quoted in the text and includes preferred controls.

### E77 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median AI literacy, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E77_main | main | Table 3, col Beyond 1 (6), row Treatment (High AI literacy) | OLS regression with controls |  | 0.394 |  |  |  |  | 653 | 0.290*** | 0.29 | regression_coefficient | share | 0.029 |  |  | *** |  | individual | p. 24 ✓ “0.290*** (0.029)” |  |
| E77_supp1 | supporting | Table 3, col Beyond 1 (5), row Treatment (High AI literacy) | OLS regression without controls |  | 0.394 |  |  |  |  | 653 | 0.294*** | 0.294 | regression_coefficient | share | 0.03 |  |  | *** |  | individual | p. 24 ✓ “0.294*** (0.030)” |  |

*Why E77_main is the main estimate:* Preferred specification with controls for this estimand.

### E78 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median AI literacy, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E78_main | main | Table 3, col Beyond 2 (8), row Treatment (High AI literacy) | OLS regression with controls |  | 0.417 |  |  |  |  | 653 | 0.344*** | 0.344 | regression_coefficient | share | 0.029 |  |  | *** |  | individual | p. 24 ✓ “0.344*** (0.029)” | p. 25 ✓ “On Beyond 2, the corresponding treatment effects are 34 and 28 percentage points, with a smaller differential of 7 percentage points that is statistically significant at the 10% level.” |
| E78_supp1 | supporting | Table 3, col Beyond 2 (7), row Treatment (High AI literacy) | OLS regression without controls |  | 0.417 |  |  |  |  | 653 | 0.351*** | 0.351 | regression_coefficient | share | 0.035 |  |  | *** |  | individual | p. 24 ✓ “0.351*** (0.035)” |  |

*Why E78_main is the main estimate:* Quoted in the text and includes preferred controls.

### E79 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median vs below-median AI literacy, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E79_main | main | Table 3, col Within (4), row Difference | OLS regression with controls |  |  |  |  |  |  | 653 | 0.142*** | 0.142 | regression_coefficient | share | 0.043 |  |  | *** |  | individual | p. 24 ✓ “0.142*** (0.043)” | p. 25 ✓ “treatment effect is 52 percentage points for apprentices with high AI literacy compared with 38 percentage points for those with low AI literacy, a differential of 14 percentage points significant at the 1% level” |
| E79_supp1 | supporting | Table 3, col Within (3), row Difference | OLS regression without controls |  |  |  |  |  |  | 653 | 0.147*** | 0.147 | regression_coefficient | share | 0.043 |  |  | *** |  | individual | p. 24 ✓ “0.147*** (0.043)” |  |

*Why E79_main is the main estimate:* Quoted in the text and includes preferred controls.

### E80 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median vs below-median AI literacy, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E80_main | main | Table 3, col Beyond 1 (6), row Difference | OLS regression with controls |  |  |  |  |  |  | 653 | 0.036 | 0.036 | regression_coefficient | share | 0.041 |  |  |  |  | individual | p. 24 ✓ “0.036 (0.041)” | p. 25 ✓ “The differential on Beyond 1 is smaller and not statistically significant.” |
| E80_supp1 | supporting | Table 3, col Beyond 1 (5), row Difference | OLS regression without controls |  |  |  |  |  |  | 653 | 0.055 | 0.055 | regression_coefficient | share | 0.043 |  |  |  |  | individual | p. 24 ✓ “0.055 (0.043)” |  |

*Why E80_main is the main estimate:* Preferred specification with controls for this estimand.

### E81 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median vs below-median AI literacy, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E81_1 | robustness | Table 3, col Beyond 2 (7), row Difference | Without controls |  |  |  |  |  |  | 653 | 0.098** | 0.098 | regression_coefficient | share of points | 0.048 |  |  | ** |  | individual | p. 24 ✓ “Difference \| 0.098** \| (0.048)” |  |
| E81_2 | main | Table 3, col Beyond 2 (8), row Difference | With controls |  |  |  |  |  |  | 653 | 0.069* | 0.069 | regression_coefficient | share of points | 0.041 |  |  | * |  | individual | p. 24 ✓ “Difference \| 0.069* \| (0.041)” | p. 25 ✓ “On Beyond 2, the corresponding treatment effects are 34 and 28 percentage points, with a smaller differential of 7 percentage points that is statistically significant at the 10% level.” |

*Why E81_2 is the main estimate:* Preferred specification with controls in main-text table

### E82 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Lower pre-apprenticeship education, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E82_1 | robustness | Table A.17, col Within (3), row Treatment (No university entrance qualification) | Without controls |  | 0.188 |  |  |  |  | 616 | 0.457*** | 0.457 | regression_coefficient | share of points | 0.037 |  |  | *** |  | individual | p. 56 ✓ “Treatment (No university entrance qualification) \| 0.457*** \| (0.037)” |  |
| E82_2 | main | Table A.17, col Within (4), row Treatment (No university entrance qualification) | With controls |  | 0.188 |  |  |  |  | 616 | 0.463*** | 0.463 | regression_coefficient | share of points | 0.038 |  |  | *** |  | individual | p. 56 ✓ “Treatment (No university entrance qualification) \| 0.463*** \| (0.038)” |  |

*Why E82_2 is the main estimate:* Preferred specification with controls in appendix table

### E83 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Lower pre-apprenticeship education, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E83_1 | robustness | Table A.17, col Beyond 1 (5), row Treatment (No university entrance qualification) | Without controls |  | 0.363 |  |  |  |  | 616 | 0.320*** | 0.32 | regression_coefficient | share of points | 0.037 |  |  | *** |  | individual | p. 56 ✓ “Treatment (No university entrance qualification) 0.011 0.003 0.457” |  |
| E83_2 | main | Table A.17, col Beyond 1 (6), row Treatment (No university entrance qualification) | With controls |  | 0.363 |  |  |  |  | 616 | 0.322*** | 0.322 | regression_coefficient | share of points | 0.036 |  |  | *** |  | individual | p. 56 ✓ “Treatment (No university entrance qualification) \| 0.322*** \| (0.036)” | p. 25 ✓ “On Beyond 1, however, apprentices with lower pre-apprenticeship education benefit more from AI: the treatment effect is 32 percentage points for apprentices without a university-of-applied-sciences entrance qualification...” |

*Why E83_2 is the main estimate:* Preferred specification with controls in appendix table

### E84 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Lower pre-apprenticeship education, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E84_1 | robustness | Table A.17, col Beyond 2 (7), row Treatment (No university entrance qualification) | Without controls |  | 0.406 |  |  |  |  | 616 | 0.340*** | 0.34 | regression_coefficient | share of points | 0.04 |  |  | *** |  | individual | p. 56 ✓ “Treatment (No university entrance qualification) \| 0.340*** \| (0.040)” |  |
| E84_2 | main | Table A.17, col Beyond 2 (8), row Treatment (No university entrance qualification) | With controls |  | 0.406 |  |  |  |  | 616 | 0.343*** | 0.343 | regression_coefficient | share of points | 0.036 |  |  | *** |  | individual | p. 56 ✓ “Treatment (No university entrance qualification) \| 0.343*** \| (0.036)” |  |

*Why E84_2 is the main estimate:* Preferred specification with controls in appendix table

### E85 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Higher pre-apprenticeship education, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E85_1 | robustness | Table A.17, col Within (3), row Treatment (University entrance qualification) | Without controls |  | 0.233 |  |  |  |  | 616 | 0.434*** | 0.434 | regression_coefficient | share of points | 0.028 |  |  | *** |  | individual | p. 56 ✓ “Treatment (University entrance qualification) -0.002 -0.005 0.434*** 0” |  |
| E85_2 | main | Table A.17, col Within (4), row Treatment (University entrance qualification) | With controls |  | 0.233 |  |  |  |  | 616 | 0.429*** | 0.429 | regression_coefficient | share of points | 0.028 |  |  | *** |  | individual | p. 56 ✓ “Treatment (University entrance qualification) -0.002” |  |

*Why E85_2 is the main estimate:* Preferred specification with controls in appendix table

### E86 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Higher pre-apprenticeship education, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E86_1 | robustness | Table A.17, col Beyond 1 (5), row Treatment (University entrance qualification) | Without controls |  | 0.414 |  |  |  |  | 616 | 0.235*** | 0.235 | regression_coefficient | share of points | 0.028 |  |  | *** |  | individual | p. 56 ✓ “Treatment (University entrance qualification) -0.002” |  |
| E86_2 | main | Table A.17, col Beyond 1 (6), row Treatment (University entrance qualification) | With controls |  | 0.414 |  |  |  |  | 616 | 0.243*** | 0.243 | regression_coefficient | share of points | 0.027 |  |  | *** |  | individual | p. 56 ✓ “Treatment (University entrance qualification) \| 0.243*** \| (0.027)” | p. 25 ✓ “...compared with 24 percentage points for those with this qualification...” |

*Why E86_2 is the main estimate:* Preferred specification with controls in appendix table

### E87 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Higher pre-apprenticeship education, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E87_1 | robustness | Table A.17, col Beyond 2 (7), row Treatment (University entrance qualification) | Without controls |  | 0.448 |  |  |  |  | 616 | 0.280*** | 0.28 | regression_coefficient | share of points | 0.032 |  |  | *** |  | individual | p. 56 ✓ “Treatment (University entrance qualification) \| 0.280*** \| (0.032)” |  |
| E87_2 | main | Table A.17, col Beyond 2 (8), row Treatment (University entrance qualification) | With controls |  | 0.448 |  |  |  |  | 616 | 0.288*** | 0.288 | regression_coefficient | share of points | 0.026 |  |  | *** |  | individual | p. 56 ✓ “Treatment (University entrance qualification) \| 0.288*** \| (0.026)” |  |

*Why E87_2 is the main estimate:* Preferred specification with controls in appendix table

### E88 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Higher vs lower pre-apprenticeship education, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E88_1 | robustness | Table A.17, col Within (3), row Difference | Without controls |  |  |  |  |  |  | 616 | -0.023 | -0.023 | regression_coefficient | share of points | 0.047 |  |  |  |  | individual | p. 56 ✓ “Difference \| -0.023 \| (0.047)” |  |
| E88_2 | main | Table A.17, col Within (4), row Difference | With controls |  |  |  |  |  |  | 616 | -0.034 | -0.034 | regression_coefficient | share of points | 0.048 |  |  |  |  | individual | p. 56 ✓ “Difference \| -0.034 \| (0.048)” |  |

*Why E88_2 is the main estimate:* Preferred specification with controls in appendix table

### E89 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Higher vs lower pre-apprenticeship education, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E89_1 | robustness | Table A.17, col Beyond 1 (5), row Difference | Without controls |  |  |  |  |  |  | 616 | -0.085* | -0.085 | regression_coefficient | share of points | 0.047 |  |  | * |  | individual | p. 56 ✓ “Difference \| -0.085* \| (0.047)” |  |
| E89_2 | main | Table A.17, col Beyond 1 (6), row Difference | With controls |  |  |  |  |  |  | 616 | -0.079* | -0.079 | regression_coefficient | share of points | 0.045 |  |  | * |  | individual | p. 56 ✓ “Difference \| -0.079* \| (0.045)” | p. 25 ✓ “...a difference of 8 percentage points that is statistically significant at the 10% level.” |

*Why E89_2 is the main estimate:* Preferred specification with controls in appendix table

### E90 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Higher vs lower pre-apprenticeship education, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E90_1 | robustness | Table A.17, col Beyond 2 (7), row Difference | Without controls |  |  |  |  |  |  | 616 | -0.060 | -0.06 | regression_coefficient | share of points | 0.051 |  |  |  |  | individual | p. 56 ✓ “Difference \| -0.060 \| (0.051)” |  |
| E90_2 | main | Table A.17, col Beyond 2 (8), row Difference | With controls |  |  |  |  |  |  | 616 | -0.055 | -0.055 | regression_coefficient | share of points | 0.045 |  |  |  |  | individual | p. 56 ✓ “Difference \| -0.055 \| (0.045)” |  |

*Why E90_2 is the main estimate:* Preferred specification with controls in appendix table

### E91 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Below-median AI literacy, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E91_1 | robustness | Table A.15, col Within (3), row Treatment (Low AI literacy) | Without controls |  | 0.71 |  |  |  |  | 653 | 2.268*** | 2.268 | regression_coefficient | points per minute | 0.269 |  |  | *** |  | individual | p. 54 ✓ “Treatment (Low AI literacy) -0.100 -0.149 2.268*** 2” |  |
| E91_2 | main | Table A.15, col Within (4), row Treatment (Low AI literacy) | With controls |  | 0.71 |  |  |  |  | 653 | 2.120*** | 2.12 | regression_coefficient | points per minute | 0.265 |  |  | *** |  | individual | p. 54 ✓ “Treatment (Low AI literacy) -0.100 -0.149 2.268” |  |

*Why E91_2 is the main estimate:* Preferred specification with controls in appendix table

### E92 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Below-median AI literacy, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E92_1 | robustness | Table A.15, col Beyond 1 (5), row Treatment (Low AI literacy) | Without controls |  | 1.615 |  |  |  |  | 653 | 1.889*** | 1.889 | regression_coefficient | points per minute | 0.277 |  |  | *** |  | individual | p. 54 ✓ “Treatment (Low AI literacy) \| 1.889*** \| (0.277)” |  |
| E92_2 | main | Table A.15, col Beyond 1 (6), row Treatment (Low AI literacy) | With controls |  | 1.615 |  |  |  |  | 653 | 1.909*** | 1.909 | regression_coefficient | points per minute | 0.267 |  |  | *** |  | individual | p. 54 ✓ “Treatment (Low AI literacy) -0.100 -0.149 2.268” |  |

*Why E92_2 is the main estimate:* Preferred specification with controls in appendix table

### E93 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Below-median AI literacy, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E93_1 | robustness | Table A.15, col Beyond 2 (7), row Treatment (Low AI literacy) | Without controls |  | 2.213 |  |  |  |  | 653 | 2.797*** | 2.797 | regression_coefficient | points per minute | 0.378 |  |  | *** |  | individual | p. 24 ✓ “Treatment (Low AI literacy) -0.003 -0.008” |  |
| E93_2 | main | Table A.15, col Beyond 2 (8), row Treatment (Low AI literacy) | With controls |  | 2.213 |  |  |  |  | 653 | 2.913*** | 2.913 | regression_coefficient | points per minute | 0.382 |  |  | *** |  | individual | p. 24 ✓ “Treatment (Low AI literacy) -0.003 -0.008 0.368” |  |

*Why E93_2 is the main estimate:* Preferred specification with controls in appendix table

### E94 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Above-median AI literacy, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E94_1 | robustness | Table A.15, col Within (3), row Treatment (High AI literacy) | Without controls |  | 0.704 |  |  |  |  | 653 | 3.436*** | 3.436 | regression_coefficient | points per minute | 0.328 |  |  | *** |  | individual | p. 54 ✓ “Treatment (High AI literacy) 0.306** 0.263** 3.436*** 3” |  |
| E94_2 | main | Table A.15, col Within (4), row Treatment (High AI literacy) | With controls |  | 0.704 |  |  |  |  | 653 | 3.454*** | 3.454 | regression_coefficient | points per minute | 0.318 |  |  | *** |  | individual | p. 54 ✓ “Treatment (High AI literacy) 0.306** 0.263** 3.436” |  |

*Why E94_2 is the main estimate:* Preferred specification with controls in appendix table

### E95 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Above-median AI literacy, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E95_1 | robustness | Table A.15, col Beyond 1 (5), row Treatment (High AI literacy) | Without controls |  | 1.743 |  |  |  |  | 653 | 2.937*** | 2.937 | regression_coefficient | points per minute | 0.355 |  |  | *** |  | individual | p. 54 ✓ “Treatment (High AI literacy) 0.306” |  |
| E95_2 | main | Table A.15, col Beyond 1 (6), row Treatment (High AI literacy) | With controls |  | 1.743 |  |  |  |  | 653 | 2.891*** | 2.891 | regression_coefficient | points per minute | 0.344 |  |  | *** |  | individual | p. 54 ✓ “Treatment (High AI literacy) 0.306** 0.263** 3.436” |  |

*Why E95_2 is the main estimate:* Preferred specification with controls in appendix table

### E96 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Above-median AI literacy, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E96_1 | robustness | Table A.15, col Beyond 2 (7), row Treatment (High AI literacy) | Without controls |  | 2.077 |  |  |  |  | 653 | 4.299*** | 4.299 | regression_coefficient | points per minute | 0.437 |  |  | *** |  | individual | p. 54 ✓ “Treatment (High AI literacy) 0.306** 0.263** 3.436” |  |
| E96_2 | main | Table A.15, col Beyond 2 (8), row Treatment (High AI literacy) | With controls |  | 2.077 |  |  |  |  | 653 | 4.206*** | 4.206 | regression_coefficient | points per minute | 0.408 |  |  | *** |  | individual | p. 54 ✓ “Treatment (High AI literacy) 0.306** 0.263** 3.436” |  |

*Why E96_2 is the main estimate:* Preferred specification with controls in appendix table

### E97 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Above-median vs below-median AI literacy, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E97_1 | robustness | Table A.15, col Within (3), row Difference | Without controls |  |  |  |  |  |  | 653 | 1.168*** | 1.168 | regression_coefficient | points per minute | 0.424 |  |  | *** |  | individual | p. 54 ✓ “Difference \| 1.168*** \| (0.424)” |  |
| E97_2 | main | Table A.15, col Within (4), row Difference | With controls |  |  |  |  |  |  | 653 | 1.335*** | 1.335 | regression_coefficient | points per minute | 0.435 |  |  | *** |  | individual | p. 54 ✓ “Difference \| 1.335*** \| (0.435)” |  |

*Why E97_2 is the main estimate:* Preferred specification with controls in appendix table

### E98 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Above-median vs below-median AI literacy, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E98_1 | robustness | Table A.15, col Beyond 1 (5), row Difference | Without controls |  |  |  |  |  |  | 653 | 1.048** | 1.048 | regression_coefficient | points per minute | 0.451 |  |  | ** |  | individual | p. 54 ✓ “Difference \| 1.048** \| (0.451)” |  |
| E98_2 | main | Table A.15, col Beyond 1 (6), row Difference | With controls |  |  |  |  |  |  | 653 | 0.982** | 0.982 | regression_coefficient | points per minute | 0.437 |  |  | ** |  | individual | p. 54 ✓ “Difference \| 0.982** \| (0.437)” |  |

*Why E98_2 is the main estimate:* Preferred specification with controls in appendix table

### E99 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Above-median vs below-median AI literacy, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E99_1 | robustness | Table A.15, col Beyond 2 (7), row Difference | Without controls |  |  |  |  |  |  | 653 | 1.502*** | 1.502 | regression_coefficient | points per minute | 0.578 |  |  | *** |  | individual | p. 54 ✓ “Difference \| 1.502*** \| (0.578)” |  |
| E99_2 | main | Table A.15, col Beyond 2 (8), row Difference | With controls |  |  |  |  |  |  | 653 | 1.293** | 1.293 | regression_coefficient | points per minute | 0.563 |  |  | ** |  | individual | p. 54 ✓ “Difference \| 1.293** \| (0.563)” |  |

*Why E99_2 is the main estimate:* Preferred specification with controls in appendix table

### E100 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Below-median AI literacy, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E100_1 | robustness | Table A.16, col Within (3), row Treatment (Low AI literacy) | Without controls |  | 0.655 |  |  |  |  | 653 | 0.051 | 0.051 | regression_coefficient | share of questions | 0.033 |  |  |  |  | individual | p. 55 ✓ “Treatment (Low AI literacy) \| 0.051 \| (0.033)” |  |
| E100_2 | main | Table A.16, col Within (4), row Treatment (Low AI literacy) | With controls |  | 0.655 |  |  |  |  | 653 | 0.074** | 0.074 | regression_coefficient | share of questions | 0.031 |  |  | ** |  | individual | p. 55 ✓ “Treatment (Low AI literacy) -0.005 -0.008 0.051” |  |

*Why E100_2 is the main estimate:* Preferred specification with controls in appendix table

### E101 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Below-median AI literacy, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E101_1 | robustness | Table A.16, col Beyond 1 (5), row Treatment (Low AI literacy) | Without controls |  | 0.671 |  |  |  |  | 653 | 0.057* | 0.057 | regression_coefficient | share of questions | 0.03 |  |  | * |  | individual | p. 55 ✓ “Treatment (Low AI literacy) \| 0.057* \| (0.030)” |  |
| E101_2 | main | Table A.16, col Beyond 1 (6), row Treatment (Low AI literacy) | With controls |  | 0.671 |  |  |  |  | 653 | 0.072** | 0.072 | regression_coefficient | share of questions | 0.028 |  |  | ** |  | individual | p. 55 ✓ “Treatment (Low AI literacy) -0.005 -0.008” |  |

*Why E101_2 is the main estimate:* Preferred specification with controls in appendix table

### E102 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Below-median AI literacy, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E102_1 | robustness | Table A.16, col Beyond 2 (7), row Treatment (Low AI literacy) | Without controls |  | 0.718 |  |  |  |  | 653 | -0.003 | -0.003 | regression_coefficient | share of questions | 0.037 |  |  |  |  | individual | p. 55 ✓ “Treatment (Low AI literacy) -0.005 -0.008” |  |
| E102_2 | main | Table A.16, col Beyond 2 (8), row Treatment (Low AI literacy) | With controls |  | 0.718 |  |  |  |  | 653 | 0.044 | 0.044 | regression_coefficient | share of questions | 0.03 |  |  |  |  | individual | p. 55 ✓ “Treatment (Low AI literacy) \| 0.044 \| (0.030)” |  |

*Why E102_2 is the main estimate:* Preferred specification with controls in appendix table

### E103 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Above-median AI literacy, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E103_1 | robustness | Table A.16, col Within (3), row Treatment (High AI literacy) | Without controls |  | 0.652 |  |  |  |  | 653 | 0.069** | 0.069 | regression_coefficient | share of questions | 0.032 |  |  | ** |  | individual | p. 55 ✓ “Treatment (High AI literacy) 0.015 0.016 0.069** 0” |  |
| E103_2 | main | Table A.16, col Within (4), row Treatment (High AI literacy) | With controls |  | 0.652 |  |  |  |  | 653 | 0.064** | 0.064 | regression_coefficient | share of questions | 0.032 |  |  | ** |  | individual | p. 55 ✓ “Treatment (High AI literacy) 0.015 0.016” |  |

*Why E103_2 is the main estimate:* Preferred specification with controls in appendix table

### E104 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Above-median AI literacy, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E104_1 | robustness | Table A.16, col Beyond 1 (5), row Treatment (High AI literacy) | Without controls |  | 0.626 |  |  |  |  | 653 | 0.111*** | 0.111 | regression_coefficient | share of questions | 0.032 |  |  | *** |  | individual | p. 55 ✓ “Treatment (High AI literacy) 0.015 0.016” |  |
| E104_2 | main | Table A.16, col Beyond 1 (6), row Treatment (High AI literacy) | With controls |  | 0.626 |  |  |  |  | 653 | 0.111*** | 0.111 | regression_coefficient | share of questions | 0.029 |  |  | *** |  | individual | p. 55 ✓ “Treatment (High AI literacy) 0.015 0.016 0.069” |  |

*Why E104_2 is the main estimate:* Preferred specification with controls in appendix table

### E105 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Above-median AI literacy, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E105_1 | robustness | Table A.16, col Beyond 2 (7), row Treatment (High AI literacy) | Without controls |  | 0.684 |  |  |  |  | 653 | 0.064* | 0.064 | regression_coefficient | share of questions | 0.037 |  |  | * |  | individual | p. 55 ✓ “Treatment (High AI literacy) 0.015 0.016” |  |
| E105_2 | main | Table A.16, col Beyond 2 (8), row Treatment (High AI literacy) | With controls |  | 0.684 |  |  |  |  | 653 | 0.045 | 0.045 | regression_coefficient | share of questions | 0.029 |  |  |  |  | individual | p. 55 ✓ “Treatment (High AI literacy) 0.015 0.016 0.069” |  |

*Why E105_2 is the main estimate:* Preferred specification with controls in appendix table

### E106 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Above-median vs below-median AI literacy, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E106_1 | robustness | Table A.16, col Within (3), row Difference | Without controls |  |  |  |  |  |  | 653 | 0.018 | 0.018 | regression_coefficient | share of questions | 0.046 |  |  |  |  | individual | p. 55 ✓ “Difference \| 0.018 \| (0.046)” |  |
| E106_2 | main | Table A.16, col Within (4), row Difference | With controls |  |  |  |  |  |  | 653 | -0.010 | -0.01 | regression_coefficient | share of questions | 0.044 |  |  |  |  | individual | p. 55 ✓ “Difference \| -0.010 \| (0.044)” |  |

*Why E106_2 is the main estimate:* Preferred specification with controls in appendix table

### E107 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Above-median vs below-median AI literacy, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E107_1 | robustness | Table A.16, col Beyond 1 (5), row Difference | Without controls |  |  |  |  |  |  | 653 | 0.054 | 0.054 | regression_coefficient | share of questions | 0.044 |  |  |  |  | individual | p. 55 ✓ “Difference \| 0.054 \| (0.044)” |  |
| E107_2 | main | Table A.16, col Beyond 1 (6), row Difference | With controls |  |  |  |  |  |  | 653 | 0.039 | 0.039 | regression_coefficient | share of questions | 0.04 |  |  |  |  | individual | p. 55 ✓ “Difference \| 0.039 \| (0.040)” |  |

*Why E107_2 is the main estimate:* Preferred specification with controls in appendix table

### E108 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Above-median vs below-median AI literacy, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E108_1 | robustness | Table A.16, col Beyond 2 (7), row Difference | Without controls |  |  |  |  |  |  | 653 | 0.067 | 0.067 | regression_coefficient | share of questions | 0.053 |  |  |  |  | individual | p. 55 ✓ “Difference \| 0.067 \| (0.053)” |  |
| E108_2 | main | Table A.16, col Beyond 2 (8), row Difference | With controls |  |  |  |  |  |  | 653 | 0.001 | 0.001 | regression_coefficient | share of questions | 0.041 |  |  |  |  | individual | p. 55 ✓ “Difference \| 0.001 \| (0.041)” |  |

*Why E108_2 is the main estimate:* Preferred specification with controls in appendix table

### E109 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Lower pre-apprenticeship education, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E109_1 | robustness | Table A.19, col Within (3), row Treatment (No university entrance qualification) | Without controls |  | 0.651 |  |  |  |  | 616 | 2.933*** | 2.933 | regression_coefficient | points per minute | 0.373 |  |  | *** |  | individual | p. 58 ✓ “Treatment (No university entrance qualification) 0.116 0.015 2.933” |  |
| E109_2 | main | Table A.19, col Within (4), row Treatment (No university entrance qualification) | With controls |  | 0.651 |  |  |  |  | 616 | 2.815*** | 2.815 | regression_coefficient | points per minute | 0.366 |  |  | *** |  | individual | p. 58 ✓ “Treatment (No university entrance qualification) \| 2.815*** \| (0.366)” |  |

*Why E109_2 is the main estimate:* Preferred specification with controls in appendix table

### E110 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Lower pre-apprenticeship education, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E110_1 | robustness | Table A.19, col Beyond 1 (5), row Treatment (No university entrance qualification) | Without controls |  | 1.666 |  |  |  |  | 616 | 2.750*** | 2.75 | regression_coefficient | points per minute | 0.371 |  |  | *** |  | individual | p. 58 ✓ “Treatment (No university entrance qualification) 0.116 0.015 2.933” |  |
| E110_2 | main | Table A.19, col Beyond 1 (6), row Treatment (No university entrance qualification) | With controls |  | 1.666 |  |  |  |  | 616 | 2.656*** | 2.656 | regression_coefficient | points per minute | 0.369 |  |  | *** |  | individual | p. 58 ✓ “Treatment (No university entrance qualification) 0.116 0.015 2.933” |  |

*Why E110_2 is the main estimate:* Preferred specification with controls in appendix table

### E111 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Lower pre-apprenticeship education, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E111_1 | robustness | Table A.19, col Beyond 2 (7), row Treatment (No university entrance qualification) | Without controls |  | 2.249 |  |  |  |  | 616 | 4.161*** | 4.161 | regression_coefficient | points per minute | 0.51 |  |  | *** |  | individual | p. 58 ✓ “Treatment (No university entrance qualification) 0.116 0.015” |  |
| E111_2 | main | Table A.19, col Beyond 2 (8), row Treatment (No university entrance qualification) | With controls |  | 2.249 |  |  |  |  | 616 | 4.127*** | 4.127 | regression_coefficient | points per minute | 0.525 |  |  | *** |  | individual | p. 58 ✓ “Treatment (No university entrance qualification) 0.116 0.015 2” |  |

*Why E111_2 is the main estimate:* Preferred specification with controls in appendix table

### E112 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Higher pre-apprenticeship education, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E112_1 | robustness | Table A.19, col Within (3), row Treatment (University entrance qualification) | Without controls |  | 0.731 |  |  |  |  | 616 | 2.839*** | 2.839 | regression_coefficient | points per minute | 0.275 |  |  | *** |  | individual | p. 58 ✓ “Treatment (University entrance qualification) 0.037 0.005 2.839*** 2” |  |
| E112_2 | main | Table A.19, col Within (4), row Treatment (University entrance qualification) | With controls |  | 0.731 |  |  |  |  | 616 | 2.734*** | 2.734 | regression_coefficient | points per minute | 0.261 |  |  | *** |  | individual | p. 58 ✓ “Treatment (University entrance qualification) 0.037 0.005 2.839*** 2” |  |

*Why E112_2 is the main estimate:* Preferred specification with controls in appendix table

### E113 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Higher pre-apprenticeship education, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E113_1 | robustness | Table A.19, col Beyond 1 (5), row Treatment (University entrance qualification) | Without controls |  | 1.703 |  |  |  |  | 616 | 2.325*** | 2.325 | regression_coefficient | points per minute | 0.306 |  |  | *** |  | individual | p. 58 ✓ “Treatment (University entrance qualification) 0.037 0” |  |
| E113_2 | main | Table A.19, col Beyond 1 (6), row Treatment (University entrance qualification) | With controls |  | 1.703 |  |  |  |  | 616 | 2.377*** | 2.377 | regression_coefficient | points per minute | 0.305 |  |  | *** |  | individual | p. 58 ✓ “Treatment (University entrance qualification) 0.037 0.005” |  |

*Why E113_2 is the main estimate:* Preferred specification with controls in appendix table

### E114 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Higher pre-apprenticeship education, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E114_1 | robustness | Table A.19, col Beyond 2 (7), row Treatment (University entrance qualification) | Without controls |  | 2.146 |  |  |  |  | 616 | 3.295*** | 3.295 | regression_coefficient | points per minute | 0.376 |  |  | *** |  | individual | p. 58 ✓ “Treatment (University entrance qualification) 0.037” |  |
| E114_2 | main | Table A.19, col Beyond 2 (8), row Treatment (University entrance qualification) | With controls |  | 2.146 |  |  |  |  | 616 | 3.367*** | 3.367 | regression_coefficient | points per minute | 0.376 |  |  | *** |  | individual | p. 58 ✓ “Treatment (University entrance qualification) \| 3.367*** \| (0.376)” |  |

*Why E114_2 is the main estimate:* Preferred specification with controls in appendix table

### E115 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Higher vs lower pre-apprenticeship education, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E115_1 | robustness | Table A.19, col Within (3), row Difference | Without controls |  |  |  |  |  |  | 616 | -0.094 | -0.094 | regression_coefficient | points per minute | 0.463 |  |  |  |  | individual | p. 58 ✓ “Difference \| -0.094 \| (0.463)” |  |
| E115_2 | main | Table A.19, col Within (4), row Difference | With controls |  |  |  |  |  |  | 616 | -0.081 | -0.081 | regression_coefficient | points per minute | 0.47 |  |  |  |  | individual | p. 58 ✓ “Difference \| -0.081 \| (0.470)” |  |

*Why E115_2 is the main estimate:* Preferred specification with controls in appendix table

### E116 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Higher vs lower pre-apprenticeship education, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E116_1 | robustness | Table A.19, col Beyond 1 (5), row Difference | Without controls |  |  |  |  |  |  | 616 | -0.426 | -0.426 | regression_coefficient | points per minute | 0.481 |  |  |  |  | individual | p. 58 ✓ “Difference \| -0.426 \| (0.481)” |  |
| E116_2 | main | Table A.19, col Beyond 1 (6), row Difference | With controls |  |  |  |  |  |  | 616 | -0.279 | -0.279 | regression_coefficient | points per minute | 0.49 |  |  |  |  | individual | p. 58 ✓ “Difference \| -0.279 \| (0.490)” |  |

*Why E116_2 is the main estimate:* Preferred specification with controls in appendix table

### E117 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Points per minute, for Higher vs lower pre-apprenticeship education, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E117_1 | robustness | Table A.19, col Beyond 2 (7), row Difference | Without controls |  |  |  |  |  |  | 616 | -0.866 | -0.866 | regression_coefficient | points per minute | 0.634 |  |  |  |  | individual | p. 58 ✓ “Difference \| -0.866 \| (0.634)” |  |
| E117_2 | main | Table A.19, col Beyond 2 (8), row Difference | With controls |  |  |  |  |  |  | 616 | -0.761 | -0.761 | regression_coefficient | points per minute | 0.673 |  |  |  |  | individual | p. 58 ✓ “Difference \| -0.761 \| (0.673)” |  |

*Why E117_2 is the main estimate:* Preferred specification with controls in appendix table

### E118 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Lower pre-apprenticeship education, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E118_1 | robustness | Table A.20, col Within (3), row Treatment (No university entrance qualification) | Without controls |  | 0.601 |  |  |  |  | 616 | 0.069 | 0.069 | regression_coefficient | share of questions | 0.042 |  |  |  |  | individual | p. 59 ✓ “Treatment (No university entrance qualification) 0.034 0.039 0.069 0” |  |
| E118_2 | main | Table A.20, col Within (4), row Treatment (No university entrance qualification) | With controls |  | 0.601 |  |  |  |  | 616 | 0.111*** | 0.111 | regression_coefficient | share of questions | 0.042 |  |  | *** |  | individual | p. 59 ✓ “Treatment (No university entrance qualification) 0.034 0.039” |  |

*Why E118_2 is the main estimate:* Preferred specification with controls in appendix table

### E119 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Lower pre-apprenticeship education, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E119_1 | robustness | Table A.20, col Beyond 1 (5), row Treatment (No university entrance qualification) | Without controls |  | 0.649 |  |  |  |  | 616 | 0.093** | 0.093 | regression_coefficient | share of questions | 0.037 |  |  | ** |  | individual | p. 59 ✓ “Treatment (No university entrance qualification) \| 0.093** \| (0.037)” |  |
| E119_2 | main | Table A.20, col Beyond 1 (6), row Treatment (No university entrance qualification) | With controls |  | 0.649 |  |  |  |  | 616 | 0.103*** | 0.103 | regression_coefficient | share of questions | 0.035 |  |  | *** |  | individual | p. 59 ✓ “Treatment (No university entrance qualification) \| 0.103*** \| (0.035)” |  |

*Why E119_2 is the main estimate:* Preferred specification with controls in appendix table

### E120 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Lower pre-apprenticeship education, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E120_1 | robustness | Table A.20, col Beyond 2 (7), row Treatment (No university entrance qualification) | Without controls |  | 0.716 |  |  |  |  | 616 | 0.005 | 0.005 | regression_coefficient | share of questions | 0.043 |  |  |  |  | individual | p. 59 ✓ “Treatment (No university entrance qualification) \| 0.005 \| (0.043)” |  |
| E120_2 | main | Table A.20, col Beyond 2 (8), row Treatment (No university entrance qualification) | With controls |  | 0.716 |  |  |  |  | 616 | 0.014 | 0.014 | regression_coefficient | share of questions | 0.037 |  |  |  |  | individual | p. 59 ✓ “Treatment (No university entrance qualification) \| 0.014 \| (0.037)” |  |

*Why E120_2 is the main estimate:* Preferred specification with controls in appendix table

### E121 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Higher pre-apprenticeship education, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E121_main | main | Table A.20, col Within (4), row Treatment (University entrance qualification) | OLS with controls |  | 0.668 |  |  |  |  | 616 | 0.060** | 0.06 | regression_coefficient | share | 0.028 |  |  | ** |  | apprentice | p. 59 ✓ “Treatment (University entrance qualification) \| -0.016 \| -0.019 \| 0.063** \| 0.060** \| 0.074*** \| 0.084*** \| 0.036 \| 0.055** \|” |  |
| E121_supp | supporting | Table A.20, col Within (3), row Treatment (University entrance qualification) | OLS without controls |  | 0.668 |  |  |  |  | 616 | 0.063** | 0.063 | regression_coefficient | share | 0.028 |  |  | ** |  | apprentice | p. 59 ✓ “Treatment (University entrance qualification) \| -0.016 \| -0.019 \| 0.063** \| 0.060** \| 0.074*** \| 0.084*** \| 0.036 \| 0.055** \|” |  |

*Why E121_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E122 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Higher pre-apprenticeship education, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E122_main | main | Table A.20, col Beyond 1 (6), row Treatment (University entrance qualification) | OLS with controls |  | 0.654 |  |  |  |  | 616 | 0.084*** | 0.084 | regression_coefficient | share | 0.027 |  |  | *** |  | apprentice | p. 59 ✓ “Treatment (University entrance qualification) \| -0.016 \| -0.019 \| 0.063** \| 0.060** \| 0.074*** \| 0.084*** \| 0.036 \| 0.055** \|” |  |
| E122_supp | supporting | Table A.20, col Beyond 1 (5), row Treatment (University entrance qualification) | OLS without controls |  | 0.654 |  |  |  |  | 616 | 0.074*** | 0.074 | regression_coefficient | share | 0.028 |  |  | *** |  | apprentice | p. 59 ✓ “Treatment (University entrance qualification) \| -0.016 \| -0.019 \| 0.063** \| 0.060** \| 0.074*** \| 0.084*** \| 0.036 \| 0.055** \|” |  |

*Why E122_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E123 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Higher pre-apprenticeship education, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E123_main | main | Table A.20, col Beyond 2 (8), row Treatment (University entrance qualification) | OLS with controls |  | 0.697 |  |  |  |  | 616 | 0.055** | 0.055 | regression_coefficient | share | 0.027 |  |  | ** |  | apprentice | p. 59 ✓ “Treatment (University entrance qualification) \| -0.016 \| -0.019 \| 0.063** \| 0.060** \| 0.074*** \| 0.084*** \| 0.036 \| 0.055** \|” |  |
| E123_supp | supporting | Table A.20, col Beyond 2 (7), row Treatment (University entrance qualification) | OLS without controls |  | 0.697 |  |  |  |  | 616 | 0.036 | 0.036 | regression_coefficient | share | 0.035 |  |  |  |  | apprentice | p. 59 ✓ “Treatment (University entrance qualification) \| -0.016 \| -0.019 \| 0.063** \| 0.060** \| 0.074*** \| 0.084*** \| 0.036 \| 0.055** \|” |  |

*Why E123_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E124 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Higher vs lower pre-apprenticeship education, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E124_main | main | Table A.20, col Within (4), row Difference | OLS with controls |  |  |  |  |  |  | 616 | -0.051 | -0.051 | regression_coefficient | share | 0.051 |  |  |  |  | apprentice | p. 59 ✓ “Difference \| -0.049 \| -0.058 \| -0.006 \| -0.051 \| -0.019 \| -0.019 \| 0.032 \| 0.041 \|” |  |
| E124_supp | supporting | Table A.20, col Within (3), row Difference | OLS without controls |  |  |  |  |  |  | 616 | -0.006 | -0.006 | regression_coefficient | share | 0.051 |  |  |  |  | apprentice | p. 59 ✓ “Difference \| -0.049 \| -0.058 \| -0.006 \| -0.051 \| -0.019 \| -0.019 \| 0.032 \| 0.041 \|” |  |

*Why E124_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E125 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Higher vs lower pre-apprenticeship education, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E125_main | main | Table A.20, col Beyond 1 (6), row Difference | OLS with controls |  |  |  |  |  |  | 616 | -0.019 | -0.019 | regression_coefficient | share | 0.044 |  |  |  |  | apprentice | p. 59 ✓ “Difference \| -0.049 \| -0.058 \| -0.006 \| -0.051 \| -0.019 \| -0.019 \| 0.032 \| 0.041 \|” |  |
| E125_supp | supporting | Table A.20, col Beyond 1 (5), row Difference | OLS without controls |  |  |  |  |  |  | 616 | -0.019 | -0.019 | regression_coefficient | share | 0.046 |  |  |  |  | apprentice | p. 59 ✓ “Difference \| -0.049 \| -0.058 \| -0.006 \| -0.051 \| -0.019 \| -0.019 \| 0.032 \| 0.041 \|” |  |

*Why E125_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E126 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Comprehension questions answered correctly, for Higher vs lower pre-apprenticeship education, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E126_main | main | Table A.20, col Beyond 2 (8), row Difference | OLS with controls |  |  |  |  |  |  | 616 | 0.041 | 0.041 | regression_coefficient | share | 0.046 |  |  |  |  | apprentice | p. 59 ✓ “Difference \| -0.049 \| -0.058 \| -0.006 \| -0.051 \| -0.019 \| -0.019 \| 0.032 \| 0.041 \|” |  |
| E126_supp | supporting | Table A.20, col Beyond 2 (7), row Difference | OLS without controls |  |  |  |  |  |  | 616 | 0.032 | 0.032 | regression_coefficient | share | 0.055 |  |  |  |  | apprentice | p. 59 ✓ “Difference \| -0.049 \| -0.058 \| -0.006 \| -0.051 \| -0.019 \| -0.019 \| 0.032 \| 0.041 \|” |  |

*Why E126_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E127 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I understand how ChatGPT generates answers, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E127_main | main | Table A.14, panel I understand how ChatGPT generates answers., col Within (4), row Treatment (Below Median) | OLS with controls |  |  |  |  |  |  |  | 0.442*** | 0.442 | regression_coefficient | share | 0.022 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.012 \| 0.009 \| 0.439*** \| 0.442*** \| 0.263*** \| 0.269*** \| 0.300*** \| 0.307*** \|” |  |
| E127_supp | supporting | Table A.14, panel I understand how ChatGPT generates answers., col Within (3), row Treatment (Below Median) | OLS without controls |  |  |  |  |  |  |  | 0.439*** | 0.439 | regression_coefficient | share | 0.022 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.012 \| 0.009 \| 0.439*** \| 0.442*** \| 0.263*** \| 0.269*** \| 0.300*** \| 0.307*** \|” |  |

*Why E127_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E128 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I understand how ChatGPT generates answers, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E128_main | main | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 1 (6), row Treatment (Below Median) | OLS with controls |  |  |  |  |  |  |  | 0.269*** | 0.269 | regression_coefficient | share | 0.02 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.012 \| 0.009 \| 0.439*** \| 0.442*** \| 0.263*** \| 0.269*** \| 0.300*** \| 0.307*** \|” |  |
| E128_supp | supporting | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 1 (5), row Treatment (Below Median) | OLS without controls |  |  |  |  |  |  |  | 0.263*** | 0.263 | regression_coefficient | share | 0.022 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.012 \| 0.009 \| 0.439*** \| 0.442*** \| 0.263*** \| 0.269*** \| 0.300*** \| 0.307*** \|” |  |

*Why E128_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E129 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I understand how ChatGPT generates answers, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E129_main | main | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 2 (8), row Treatment (Below Median) | OLS with controls |  |  |  |  |  |  |  | 0.307*** | 0.307 | regression_coefficient | share | 0.02 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.012 \| 0.009 \| 0.439*** \| 0.442*** \| 0.263*** \| 0.269*** \| 0.300*** \| 0.307*** \|” |  |
| E129_supp | supporting | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 2 (7), row Treatment (Below Median) | OLS without controls |  |  |  |  |  |  |  | 0.300*** | 0.3 | regression_coefficient | share | 0.024 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.012 \| 0.009 \| 0.439*** \| 0.442*** \| 0.263*** \| 0.269*** \| 0.300*** \| 0.307*** \|” |  |

*Why E129_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E130 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I understand how ChatGPT generates answers, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E130_main | main | Table A.14, panel I understand how ChatGPT generates answers., col Within (4), row Treatment (Above Median) | OLS with controls |  |  |  |  |  |  |  | 0.473*** | 0.473 | regression_coefficient | share | 0.029 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| 0.023 \| 0.019 \| 0.474*** \| 0.473*** \| 0.278*** \| 0.284*** \| 0.313*** \| 0.310*** \|” |  |
| E130_supp | supporting | Table A.14, panel I understand how ChatGPT generates answers., col Within (3), row Treatment (Above Median) | OLS without controls |  |  |  |  |  |  |  | 0.474*** | 0.474 | regression_coefficient | share | 0.03 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| 0.023 \| 0.019 \| 0.474*** \| 0.473*** \| 0.278*** \| 0.284*** \| 0.313*** \| 0.310*** \|” |  |

*Why E130_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E131 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I understand how ChatGPT generates answers, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E131_main | main | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 1 (6), row Treatment (Above Median) | OLS with controls |  |  |  |  |  |  |  | 0.284*** | 0.284 | regression_coefficient | share | 0.029 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| 0.023 \| 0.019 \| 0.474*** \| 0.473*** \| 0.278*** \| 0.284*** \| 0.313*** \| 0.310*** \|” |  |
| E131_supp | supporting | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 1 (5), row Treatment (Above Median) | OLS without controls |  |  |  |  |  |  |  | 0.278*** | 0.278 | regression_coefficient | share | 0.031 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| 0.023 \| 0.019 \| 0.474*** \| 0.473*** \| 0.278*** \| 0.284*** \| 0.313*** \| 0.310*** \|” |  |

*Why E131_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E132 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I understand how ChatGPT generates answers, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E132_main | main | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 2 (8), row Treatment (Above Median) | OLS with controls |  |  |  |  |  |  |  | 0.310*** | 0.31 | regression_coefficient | share | 0.029 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| 0.023 \| 0.019 \| 0.474*** \| 0.473*** \| 0.278*** \| 0.284*** \| 0.313*** \| 0.310*** \|” |  |
| E132_supp | supporting | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 2 (7), row Treatment (Above Median) | OLS without controls |  |  |  |  |  |  |  | 0.313*** | 0.313 | regression_coefficient | share | 0.035 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| 0.023 \| 0.019 \| 0.474*** \| 0.473*** \| 0.278*** \| 0.284*** \| 0.313*** \| 0.310*** \|” |  |

*Why E132_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E133 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I understand how ChatGPT generates answers, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E133_main | main | Table A.14, panel I understand how ChatGPT generates answers., col Within (4), row Difference | OLS with controls |  |  |  |  |  |  |  | 0.030 | 0.03 | regression_coefficient | share | 0.022 |  |  |  |  | apprentice | p. 53 ✓ “Difference \| 0.010 \| 0.009 \| 0.035 \| 0.030 \| 0.014 \| 0.015 \| 0.013 \| 0.003 \|” |  |
| E133_supp | supporting | Table A.14, panel I understand how ChatGPT generates answers., col Within (3), row Difference | OLS without controls |  |  |  |  |  |  |  | 0.035 | 0.035 | regression_coefficient | share | 0.022 |  |  |  |  | apprentice | p. 53 ✓ “Difference \| 0.010 \| 0.009 \| 0.035 \| 0.030 \| 0.014 \| 0.015 \| 0.013 \| 0.003 \|” |  |

*Why E133_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E134 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I understand how ChatGPT generates answers, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E134_main | main | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 1 (6), row Difference | OLS with controls |  |  |  |  |  |  |  | 0.015 | 0.015 | regression_coefficient | share | 0.021 |  |  |  |  | apprentice | p. 53 ✓ “Difference \| 0.010 \| 0.009 \| 0.035 \| 0.030 \| 0.014 \| 0.015 \| 0.013 \| 0.003 \|” |  |
| E134_supp | supporting | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 1 (5), row Difference | OLS without controls |  |  |  |  |  |  |  | 0.014 | 0.014 | regression_coefficient | share | 0.023 |  |  |  |  | apprentice | p. 53 ✓ “Difference \| 0.010 \| 0.009 \| 0.035 \| 0.030 \| 0.014 \| 0.015 \| 0.013 \| 0.003 \|” |  |

*Why E134_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E135 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I understand how ChatGPT generates answers, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E135_main | main | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 2 (8), row Difference | OLS with controls |  |  |  |  |  |  |  | 0.003 | 0.003 | regression_coefficient | share | 0.021 |  |  |  |  | apprentice | p. 53 ✓ “Difference \| 0.010 \| 0.009 \| 0.035 \| 0.030 \| 0.014 \| 0.015 \| 0.013 \| 0.003 \|” |  |
| E135_supp | supporting | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 2 (7), row Difference | OLS without controls |  |  |  |  |  |  |  | 0.013 | 0.013 | regression_coefficient | share | 0.023 |  |  |  |  | apprentice | p. 53 ✓ “Difference \| 0.010 \| 0.009 \| 0.035 \| 0.030 \| 0.014 \| 0.015 \| 0.013 \| 0.003 \|” |  |

*Why E135_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E136 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can identify errors in ChatGPT’s responses, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E136_main | main | Table A.14, panel I can identify errors in ChatGPT’s responses., col Within (4), row Treatment (Below Median) | OLS with controls |  |  |  |  |  |  |  | 0.443*** | 0.443 | regression_coefficient | share | 0.022 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.013 \| 0.010 \| 0.440*** \| 0.443*** \| 0.265*** \| 0.273*** \| 0.301*** \| 0.309*** \|” |  |
| E136_supp | supporting | Table A.14, panel I can identify errors in ChatGPT’s responses., col Within (3), row Treatment (Below Median) | OLS without controls |  |  |  |  |  |  |  | 0.440*** | 0.44 | regression_coefficient | share | 0.022 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.013 \| 0.010 \| 0.440*** \| 0.443*** \| 0.265*** \| 0.273*** \| 0.301*** \| 0.309*** \|” |  |

*Why E136_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E137 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can identify errors in ChatGPT’s responses, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E137_main | main | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 1 (6), row Treatment (Below Median) | OLS with controls |  |  |  |  |  |  |  | 0.273*** | 0.273 | regression_coefficient | share | 0.02 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.013 \| 0.010 \| 0.440*** \| 0.443*** \| 0.265*** \| 0.273*** \| 0.301*** \| 0.309*** \|” |  |
| E137_supp | supporting | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 1 (5), row Treatment (Below Median) | OLS without controls |  |  |  |  |  |  |  | 0.265*** | 0.265 | regression_coefficient | share | 0.022 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.013 \| 0.010 \| 0.440*** \| 0.443*** \| 0.265*** \| 0.273*** \| 0.301*** \| 0.309*** \|” |  |

*Why E137_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E138 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can identify errors in ChatGPT’s responses, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E138_main | main | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 2 (8), row Treatment (Below Median) | OLS with controls |  |  |  |  |  |  |  | 0.309*** | 0.309 | regression_coefficient | share | 0.02 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.013 \| 0.010 \| 0.440*** \| 0.443*** \| 0.265*** \| 0.273*** \| 0.301*** \| 0.309*** \|” |  |
| E138_supp | supporting | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 2 (7), row Treatment (Below Median) | OLS without controls |  |  |  |  |  |  |  | 0.301*** | 0.301 | regression_coefficient | share | 0.024 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.013 \| 0.010 \| 0.440*** \| 0.443*** \| 0.265*** \| 0.273*** \| 0.301*** \| 0.309*** \|” |  |

*Why E138_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E139 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can identify errors in ChatGPT’s responses, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E139_main | main | Table A.14, panel I can identify errors in ChatGPT’s responses., col Within (4), row Treatment (Above Median) | OLS with controls |  |  |  |  |  |  |  | 0.455*** | 0.455 | regression_coefficient | share | 0.031 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| 0.005 \| 0.003 \| 0.459*** \| 0.455*** \| 0.205*** \| 0.200*** \| 0.316*** \| 0.305*** \|” |  |
| E139_supp | supporting | Table A.14, panel I can identify errors in ChatGPT’s responses., col Within (3), row Treatment (Above Median) | OLS without controls |  |  |  |  |  |  |  | 0.459*** | 0.459 | regression_coefficient | share | 0.031 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| 0.005 \| 0.003 \| 0.459*** \| 0.455*** \| 0.205*** \| 0.200*** \| 0.316*** \| 0.305*** \|” |  |

*Why E139_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E140 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can identify errors in ChatGPT’s responses, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E140_main | main | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 1 (6), row Treatment (Above Median) | OLS with controls |  |  |  |  |  |  |  | 0.200*** | 0.2 | regression_coefficient | share | 0.029 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| 0.005 \| 0.003 \| 0.459*** \| 0.455*** \| 0.205*** \| 0.200*** \| 0.316*** \| 0.305*** \|” |  |
| E140_supp | supporting | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 1 (5), row Treatment (Above Median) | OLS without controls |  |  |  |  |  |  |  | 0.205*** | 0.205 | regression_coefficient | share | 0.03 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| 0.005 \| 0.003 \| 0.459*** \| 0.455*** \| 0.205*** \| 0.200*** \| 0.316*** \| 0.305*** \|” |  |

*Why E140_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E141 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can identify errors in ChatGPT’s responses, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E141_main | main | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 2 (8), row Treatment (Above Median) | OLS with controls |  |  |  |  |  |  |  | 0.305*** | 0.305 | regression_coefficient | share | 0.03 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| 0.005 \| 0.003 \| 0.459*** \| 0.455*** \| 0.205*** \| 0.200*** \| 0.316*** \| 0.305*** \|” |  |
| E141_supp | supporting | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 2 (7), row Treatment (Above Median) | OLS without controls |  |  |  |  |  |  |  | 0.316*** | 0.316 | regression_coefficient | share | 0.036 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| 0.005 \| 0.003 \| 0.459*** \| 0.455*** \| 0.205*** \| 0.200*** \| 0.316*** \| 0.305*** \|” |  |

*Why E141_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E142 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can identify errors in ChatGPT’s responses, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E142_main | main | Table A.14, panel I can identify errors in ChatGPT’s responses., col Within (4), row Difference | OLS with controls |  |  |  |  |  |  |  | 0.012 | 0.012 | regression_coefficient | share | 0.025 |  |  |  |  | apprentice | p. 53 ✓ “Difference \| -0.008 \| -0.006 \| 0.020 \| 0.012 \| -0.060*** \| -0.073*** \| 0.014 \| -0.004 \|” |  |
| E142_supp | supporting | Table A.14, panel I can identify errors in ChatGPT’s responses., col Within (3), row Difference | OLS without controls |  |  |  |  |  |  |  | 0.020 | 0.02 | regression_coefficient | share | 0.024 |  |  |  |  | apprentice | p. 53 ✓ “Difference \| -0.008 \| -0.006 \| 0.020 \| 0.012 \| -0.060*** \| -0.073*** \| 0.014 \| -0.004 \|” |  |

*Why E142_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E143 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can identify errors in ChatGPT’s responses, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E143_main | main | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 1 (6), row Difference | OLS with controls |  |  |  |  |  |  |  | -0.073*** | -0.073 | regression_coefficient | share | 0.02 |  |  | *** |  | apprentice | p. 53 ✓ “Difference \| -0.008 \| -0.006 \| 0.020 \| 0.012 \| -0.060*** \| -0.073*** \| 0.014 \| -0.004 \|” |  |
| E143_supp | supporting | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 1 (5), row Difference | OLS without controls |  |  |  |  |  |  |  | -0.060*** | -0.06 | regression_coefficient | share | 0.021 |  |  | *** |  | apprentice | p. 53 ✓ “Difference \| -0.008 \| -0.006 \| 0.020 \| 0.012 \| -0.060*** \| -0.073*** \| 0.014 \| -0.004 \|” |  |

*Why E143_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E144 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can identify errors in ChatGPT’s responses, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E144_main | main | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 2 (8), row Difference | OLS with controls |  |  |  |  |  |  |  | -0.004 | -0.004 | regression_coefficient | share | 0.021 |  |  |  |  | apprentice | p. 53 ✓ “Difference \| -0.008 \| -0.006 \| 0.020 \| 0.012 \| -0.060*** \| -0.073*** \| 0.014 \| -0.004 \|” |  |
| E144_supp | supporting | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 2 (7), row Difference | OLS without controls |  |  |  |  |  |  |  | 0.014 | 0.014 | regression_coefficient | share | 0.025 |  |  |  |  | apprentice | p. 53 ✓ “Difference \| -0.008 \| -0.006 \| 0.020 \| 0.012 \| -0.060*** \| -0.073*** \| 0.014 \| -0.004 \|” |  |

*Why E144_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E145 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can formulate appropriate and effective questions, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E145_main | main | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Within (4), row Treatment (Below Median) | OLS with controls |  |  |  |  |  |  |  | 0.443*** | 0.443 | regression_coefficient | share | 0.021 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.013 \| 0.010 \| 0.439*** \| 0.443*** \| 0.264*** \| 0.271*** \| 0.301*** \| 0.308*** \|” |  |
| E145_supp | supporting | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Within (3), row Treatment (Below Median) | OLS without controls |  |  |  |  |  |  |  | 0.439*** | 0.439 | regression_coefficient | share | 0.022 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.013 \| 0.010 \| 0.439*** \| 0.443*** \| 0.264*** \| 0.271*** \| 0.301*** \| 0.308*** \|” |  |

*Why E145_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E146 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can formulate appropriate and effective questions, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E146_main | main | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 1 (6), row Treatment (Below Median) | OLS with controls |  |  |  |  |  |  |  | 0.271*** | 0.271 | regression_coefficient | share | 0.02 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.013 \| 0.010 \| 0.439*** \| 0.443*** \| 0.264*** \| 0.271*** \| 0.301*** \| 0.308*** \|” |  |
| E146_supp | supporting | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 1 (5), row Treatment (Below Median) | OLS without controls |  |  |  |  |  |  |  | 0.264*** | 0.264 | regression_coefficient | share | 0.022 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.013 \| 0.010 \| 0.439*** \| 0.443*** \| 0.264*** \| 0.271*** \| 0.301*** \| 0.308*** \|” |  |

*Why E146_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E147 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can formulate appropriate and effective questions, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E147_main | main | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 2 (8), row Treatment (Below Median) | OLS with controls |  |  |  |  |  |  |  | 0.308*** | 0.308 | regression_coefficient | share | 0.02 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.013 \| 0.010 \| 0.439*** \| 0.443*** \| 0.264*** \| 0.271*** \| 0.301*** \| 0.308*** \|” |  |
| E147_supp | supporting | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 2 (7), row Treatment (Below Median) | OLS without controls |  |  |  |  |  |  |  | 0.301*** | 0.301 | regression_coefficient | share | 0.024 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.013 \| 0.010 \| 0.439*** \| 0.443*** \| 0.264*** \| 0.271*** \| 0.301*** \| 0.308*** \|” |  |

*Why E147_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E148 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can formulate appropriate and effective questions, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E148_main | main | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Within (4), row Treatment (Above Median) | OLS with controls |  |  |  |  |  |  |  | 0.498*** | 0.498 | regression_coefficient | share | 0.03 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| -0.005 \| -0.001 \| 0.500*** \| 0.498*** \| 0.291*** \| 0.279*** \| 0.350*** \| 0.335*** \|” |  |
| E148_supp | supporting | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Within (3), row Treatment (Above Median) | OLS without controls |  |  |  |  |  |  |  | 0.500*** | 0.5 | regression_coefficient | share | 0.03 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| -0.005 \| -0.001 \| 0.500*** \| 0.498*** \| 0.291*** \| 0.279*** \| 0.350*** \| 0.335*** \|” |  |

*Why E148_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E149 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can formulate appropriate and effective questions, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E149_main | main | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 1 (6), row Treatment (Above Median) | OLS with controls |  |  |  |  |  |  |  | 0.279*** | 0.279 | regression_coefficient | share | 0.029 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| -0.005 \| -0.001 \| 0.500*** \| 0.498*** \| 0.291*** \| 0.279*** \| 0.350*** \| 0.335*** \|” |  |
| E149_supp | supporting | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 1 (5), row Treatment (Above Median) | OLS without controls |  |  |  |  |  |  |  | 0.291*** | 0.291 | regression_coefficient | share | 0.03 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| -0.005 \| -0.001 \| 0.500*** \| 0.498*** \| 0.291*** \| 0.279*** \| 0.350*** \| 0.335*** \|” |  |

*Why E149_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E150 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can formulate appropriate and effective questions, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E150_main | main | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 2 (8), row Treatment (Above Median) | OLS with controls |  |  |  |  |  |  |  | 0.335*** | 0.335 | regression_coefficient | share | 0.03 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| -0.005 \| -0.001 \| 0.500*** \| 0.498*** \| 0.291*** \| 0.279*** \| 0.350*** \| 0.335*** \|” |  |
| E150_supp | supporting | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 2 (7), row Treatment (Above Median) | OLS without controls |  |  |  |  |  |  |  | 0.350*** | 0.35 | regression_coefficient | share | 0.035 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| -0.005 \| -0.001 \| 0.500*** \| 0.498*** \| 0.291*** \| 0.279*** \| 0.350*** \| 0.335*** \|” |  |

*Why E150_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E151 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can formulate appropriate and effective questions, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E151_main | main | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Within (4), row Difference | OLS with controls |  |  |  |  |  |  |  | 0.055** | 0.055 | regression_coefficient | share | 0.023 |  |  | ** |  | apprentice | p. 53 ✓ “Difference \| -0.018 \| -0.011 \| 0.061*** \| 0.055** \| 0.027 \| 0.008 \| 0.050* \| 0.026 \|” |  |
| E151_supp | supporting | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Within (3), row Difference | OLS without controls |  |  |  |  |  |  |  | 0.061*** | 0.061 | regression_coefficient | share | 0.023 |  |  | *** |  | apprentice | p. 53 ✓ “Difference \| -0.018 \| -0.011 \| 0.061*** \| 0.055** \| 0.027 \| 0.008 \| 0.050* \| 0.026 \|” |  |

*Why E151_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E152 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can formulate appropriate and effective questions, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E152_main | main | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 1 (6), row Difference | OLS with controls |  |  |  |  |  |  |  | 0.008 | 0.008 | regression_coefficient | share | 0.02 |  |  |  |  | apprentice | p. 53 ✓ “Difference \| -0.018 \| -0.011 \| 0.061*** \| 0.055** \| 0.027 \| 0.008 \| 0.050* \| 0.026 \|” |  |
| E152_supp | supporting | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 1 (5), row Difference | OLS without controls |  |  |  |  |  |  |  | 0.027 | 0.027 | regression_coefficient | share | 0.022 |  |  |  |  | apprentice | p. 53 ✓ “Difference \| -0.018 \| -0.011 \| 0.061*** \| 0.055** \| 0.027 \| 0.008 \| 0.050* \| 0.026 \|” |  |

*Why E152_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E153 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can formulate appropriate and effective questions, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E153_main | main | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 2 (8), row Difference | OLS with controls |  |  |  |  |  |  |  | 0.026 | 0.026 | regression_coefficient | share | 0.022 |  |  |  |  | apprentice | p. 53 ✓ “Difference \| -0.018 \| -0.011 \| 0.061*** \| 0.055** \| 0.027 \| 0.008 \| 0.050* \| 0.026 \|” |  |
| E153_supp | supporting | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 2 (7), row Difference | OLS without controls |  |  |  |  |  |  |  | 0.050* | 0.05 | regression_coefficient | share | 0.025 |  |  | * |  | apprentice | p. 53 ✓ “Difference \| -0.018 \| -0.011 \| 0.061*** \| 0.055** \| 0.027 \| 0.008 \| 0.050* \| 0.026 \|” |  |

*Why E153_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E154 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can use ChatGPT to support my decision-making process, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E154_main | main | Table A.14, panel I can use ChatGPT to support my decision-making process., col Within (4), row Treatment (Below Median) | OLS with controls |  |  |  |  |  |  |  | 0.439*** | 0.439 | regression_coefficient | share | 0.022 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.013 \| 0.010 \| 0.436*** \| 0.439*** \| 0.262*** \| 0.267*** \| 0.298*** \| 0.304*** \|” |  |
| E154_supp | supporting | Table A.14, panel I can use ChatGPT to support my decision-making process., col Within (3), row Treatment (Below Median) | OLS without controls |  |  |  |  |  |  |  | 0.436*** | 0.436 | regression_coefficient | share | 0.022 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.013 \| 0.010 \| 0.436*** \| 0.439*** \| 0.262*** \| 0.267*** \| 0.298*** \| 0.304*** \|” |  |

*Why E154_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E155 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can use ChatGPT to support my decision-making process, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E155_main | main | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 1 (6), row Treatment (Below Median) | OLS with controls |  |  |  |  |  |  |  | 0.267*** | 0.267 | regression_coefficient | share | 0.02 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.013 \| 0.010 \| 0.436*** \| 0.439*** \| 0.262*** \| 0.267*** \| 0.298*** \| 0.304*** \|” |  |
| E155_supp | supporting | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 1 (5), row Treatment (Below Median) | OLS without controls |  |  |  |  |  |  |  | 0.262*** | 0.262 | regression_coefficient | share | 0.021 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.013 \| 0.010 \| 0.436*** \| 0.439*** \| 0.262*** \| 0.267*** \| 0.298*** \| 0.304*** \|” |  |

*Why E155_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E156 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can use ChatGPT to support my decision-making process, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E156_main | main | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 2 (8), row Treatment (Below Median) | OLS with controls |  |  |  |  |  |  |  | 0.304*** | 0.304 | regression_coefficient | share | 0.02 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.013 \| 0.010 \| 0.436*** \| 0.439*** \| 0.262*** \| 0.267*** \| 0.298*** \| 0.304*** \|” |  |
| E156_supp | supporting | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 2 (7), row Treatment (Below Median) | OLS without controls |  |  |  |  |  |  |  | 0.298*** | 0.298 | regression_coefficient | share | 0.024 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Below Median) \| 0.013 \| 0.010 \| 0.436*** \| 0.439*** \| 0.262*** \| 0.267*** \| 0.298*** \| 0.304*** \|” |  |

*Why E156_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E157 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can use ChatGPT to support my decision-making process, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E157_main | main | Table A.14, panel I can use ChatGPT to support my decision-making process., col Within (4), row Treatment (Above Median) | OLS with controls |  |  |  |  |  |  |  | 0.509*** | 0.509 | regression_coefficient | share | 0.03 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| 0.013 \| 0.014 \| 0.508*** \| 0.509*** \| 0.314*** \| 0.307*** \| 0.368*** \| 0.361*** \|” |  |
| E157_supp | supporting | Table A.14, panel I can use ChatGPT to support my decision-making process., col Within (3), row Treatment (Above Median) | OLS without controls |  |  |  |  |  |  |  | 0.508*** | 0.508 | regression_coefficient | share | 0.029 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| 0.013 \| 0.014 \| 0.508*** \| 0.509*** \| 0.314*** \| 0.307*** \| 0.368*** \| 0.361*** \|” |  |

*Why E157_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E158 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can use ChatGPT to support my decision-making process, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E158_main | main | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 1 (6), row Treatment (Above Median) | OLS with controls |  |  |  |  |  |  |  | 0.307*** | 0.307 | regression_coefficient | share | 0.029 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| 0.013 \| 0.014 \| 0.508*** \| 0.509*** \| 0.314*** \| 0.307*** \| 0.368*** \| 0.361*** \|” |  |
| E158_supp | supporting | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 1 (5), row Treatment (Above Median) | OLS without controls |  |  |  |  |  |  |  | 0.314*** | 0.314 | regression_coefficient | share | 0.03 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| 0.013 \| 0.014 \| 0.508*** \| 0.509*** \| 0.314*** \| 0.307*** \| 0.368*** \| 0.361*** \|” |  |

*Why E158_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E159 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can use ChatGPT to support my decision-making process, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E159_main | main | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 2 (8), row Treatment (Above Median) | OLS with controls |  |  |  |  |  |  |  | 0.361*** | 0.361 | regression_coefficient | share | 0.029 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| 0.013 \| 0.014 \| 0.508*** \| 0.509*** \| 0.314*** \| 0.307*** \| 0.368*** \| 0.361*** \|” |  |
| E159_supp | supporting | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 2 (7), row Treatment (Above Median) | OLS without controls |  |  |  |  |  |  |  | 0.368*** | 0.368 | regression_coefficient | share | 0.035 |  |  | *** |  | apprentice | p. 53 ✓ “Treatment (Above Median) \| 0.013 \| 0.014 \| 0.508*** \| 0.509*** \| 0.314*** \| 0.307*** \| 0.368*** \| 0.361*** \|” |  |

*Why E159_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E160 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can use ChatGPT to support my decision-making process, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E160_main | main | Table A.14, panel I can use ChatGPT to support my decision-making process., col Within (4), row Difference | OLS with controls |  |  |  |  |  |  |  | 0.070*** | 0.07 | regression_coefficient | share | 0.023 |  |  | *** |  | apprentice | p. 53 ✓ “Difference \| 0.000 \| 0.004 \| 0.072*** \| 0.070*** \| 0.051** \| 0.039* \| 0.071*** \| 0.057*** \|” |  |
| E160_supp | supporting | Table A.14, panel I can use ChatGPT to support my decision-making process., col Within (3), row Difference | OLS without controls |  |  |  |  |  |  |  | 0.072*** | 0.072 | regression_coefficient | share | 0.023 |  |  | *** |  | apprentice | p. 53 ✓ “Difference \| 0.000 \| 0.004 \| 0.072*** \| 0.070*** \| 0.051** \| 0.039* \| 0.071*** \| 0.057*** \|” |  |

*Why E160_main is the main estimate:* The specification with preferred controls is the main estimate, while the one without controls is supporting.

### E161 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can use ChatGPT to support my decision-making process, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E161_main | main | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 1 (6), row Difference | OLS regression with controls |  |  |  |  |  |  |  | 0.039* | 0.039 | regression_coefficient | outcome_units | 0.022 |  |  | <0.1 |  | individual apprentice | p. 53 ✓ “0.039*” |  |
| E161_supp | supporting | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 1 (5), row Difference | OLS regression without controls |  |  |  |  |  |  |  | 0.051** | 0.051 | regression_coefficient | outcome_units | 0.022 |  |  | <0.05 |  | individual apprentice | p. 53 ✓ “0.051**” |  |

*Why E161_main is the main estimate:* The main specification includes controls, as stated in the table notes.

### E162 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can use ChatGPT to support my decision-making process, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E162_main | main | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 2 (8), row Difference | OLS regression with controls |  |  |  |  |  |  |  | 0.057*** | 0.057 | regression_coefficient | outcome_units | 0.022 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.057***” |  |
| E162_supp | supporting | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 2 (7), row Difference | OLS regression without controls |  |  |  |  |  |  |  | 0.071*** | 0.071 | regression_coefficient | outcome_units | 0.025 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.071***” |  |

*Why E162_main is the main estimate:* The main specification includes controls, as stated in the table notes.

### E163 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can use ChatGPT to work more efficiently and productively, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E163_main | main | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Within (4), row Treatment (Below Median) | OLS regression with controls |  |  |  |  |  |  |  | 0.443*** | 0.443 | regression_coefficient | outcome_units | 0.022 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.443***” |  |
| E163_supp | supporting | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Within (3), row Treatment (Below Median) | OLS regression without controls |  |  |  |  |  |  |  | 0.440*** | 0.44 | regression_coefficient | outcome_units | 0.022 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.440***” |  |

*Why E163_main is the main estimate:* The main specification includes controls, as stated in the table notes.

### E164 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can use ChatGPT to work more efficiently and productively, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E164_main | main | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 1 (6), row Treatment (Below Median) | OLS regression with controls |  |  |  |  |  |  |  | 0.271*** | 0.271 | regression_coefficient | outcome_units | 0.02 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.271***” |  |
| E164_supp | supporting | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 1 (5), row Treatment (Below Median) | OLS regression without controls |  |  |  |  |  |  |  | 0.265*** | 0.265 | regression_coefficient | outcome_units | 0.021 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.265***” |  |

*Why E164_main is the main estimate:* The main specification includes controls, as stated in the table notes.

### E165 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can use ChatGPT to work more efficiently and productively, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E165_main | main | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 2 (8), row Treatment (Below Median) | OLS regression with controls |  |  |  |  |  |  |  | 0.309*** | 0.309 | regression_coefficient | outcome_units | 0.02 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.309***” |  |
| E165_supp | supporting | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 2 (7), row Treatment (Below Median) | OLS regression without controls |  |  |  |  |  |  |  | 0.301*** | 0.301 | regression_coefficient | outcome_units | 0.024 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.301***” |  |

*Why E165_main is the main estimate:* The main specification includes controls, as stated in the table notes.

### E166 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can use ChatGPT to work more efficiently and productively, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E166_main | main | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Within (4), row Treatment (Above Median) | OLS regression with controls |  |  |  |  |  |  |  | 0.510*** | 0.51 | regression_coefficient | outcome_units | 0.03 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.510***” |  |
| E166_supp | supporting | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Within (3), row Treatment (Above Median) | OLS regression without controls |  |  |  |  |  |  |  | 0.506*** | 0.506 | regression_coefficient | outcome_units | 0.03 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.506***” |  |

*Why E166_main is the main estimate:* The main specification includes controls, as stated in the table notes.

### E167 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can use ChatGPT to work more efficiently and productively, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E167_main | main | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 1 (6), row Treatment (Above Median) | OLS regression with controls |  |  |  |  |  |  |  | 0.332*** | 0.332 | regression_coefficient | outcome_units | 0.029 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.332***” |  |
| E167_supp | supporting | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 1 (5), row Treatment (Above Median) | OLS regression without controls |  |  |  |  |  |  |  | 0.338*** | 0.338 | regression_coefficient | outcome_units | 0.03 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.338***” |  |

*Why E167_main is the main estimate:* The main specification includes controls, as stated in the table notes.

### E168 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can use ChatGPT to work more efficiently and productively, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E168_main | main | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 2 (8), row Treatment (Above Median) | OLS regression with controls |  |  |  |  |  |  |  | 0.342*** | 0.342 | regression_coefficient | outcome_units | 0.029 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.342***” |  |
| E168_supp | supporting | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 2 (7), row Treatment (Above Median) | OLS regression without controls |  |  |  |  |  |  |  | 0.360*** | 0.36 | regression_coefficient | outcome_units | 0.034 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.360***” |  |

*Why E168_main is the main estimate:* The main specification includes controls, as stated in the table notes.

### E169 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can use ChatGPT to work more efficiently and productively, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E169_main | main | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Within (4), row Difference | OLS regression with controls |  |  |  |  |  |  |  | 0.067*** | 0.067 | regression_coefficient | outcome_units | 0.024 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.067***” |  |
| E169_supp | supporting | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Within (3), row Difference | OLS regression without controls |  |  |  |  |  |  |  | 0.066*** | 0.066 | regression_coefficient | outcome_units | 0.024 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.066***” |  |

*Why E169_main is the main estimate:* The main specification includes controls, as stated in the table notes.

### E170 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can use ChatGPT to work more efficiently and productively, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E170_main | main | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 1 (6), row Difference | OLS regression with controls |  |  |  |  |  |  |  | 0.060*** | 0.06 | regression_coefficient | outcome_units | 0.022 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.060***” |  |
| E170_supp | supporting | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 1 (5), row Difference | OLS regression without controls |  |  |  |  |  |  |  | 0.072*** | 0.072 | regression_coefficient | outcome_units | 0.023 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.072***” |  |

*Why E170_main is the main estimate:* The main specification includes controls, as stated in the table notes.

### E171 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can use ChatGPT to work more efficiently and productively, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E171_main | main | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 2 (8), row Difference | OLS regression with controls |  |  |  |  |  |  |  | 0.034 | 0.034 | regression_coefficient | outcome_units | 0.021 |  |  |  |  | individual apprentice | p. 53 ✓ “0.034” |  |
| E171_supp | supporting | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 2 (7), row Difference | OLS regression without controls |  |  |  |  |  |  |  | 0.059** | 0.059 | regression_coefficient | outcome_units | 0.025 |  |  | <0.05 |  | individual apprentice | p. 53 ✓ “0.059**” |  |

*Why E171_main is the main estimate:* The main specification includes controls, as stated in the table notes.

### E172 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can use ChatGPT to achieve my learning and educational goals, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E172_main | main | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Within (4), row Treatment (Below Median) | OLS regression with controls |  |  |  |  |  |  |  | 0.442*** | 0.442 | regression_coefficient | outcome_units | 0.022 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.442***” |  |
| E172_supp | supporting | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Within (3), row Treatment (Below Median) | OLS regression without controls |  |  |  |  |  |  |  | 0.440*** | 0.44 | regression_coefficient | outcome_units | 0.022 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.440***” |  |

*Why E172_main is the main estimate:* The main specification includes controls, as stated in the table notes.

### E173 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can use ChatGPT to achieve my learning and educational goals, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E173_main | main | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 1 (6), row Treatment (Below Median) | OLS regression with controls |  |  |  |  |  |  |  | 0.271*** | 0.271 | regression_coefficient | outcome_units | 0.02 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.271***” |  |
| E173_supp | supporting | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 1 (5), row Treatment (Below Median) | OLS regression without controls |  |  |  |  |  |  |  | 0.266*** | 0.266 | regression_coefficient | outcome_units | 0.022 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.266***” |  |

*Why E173_main is the main estimate:* The main specification includes controls, as stated in the table notes.

### E174 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Below-median: I can use ChatGPT to achieve my learning and educational goals, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E174_main | main | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 2 (8), row Treatment (Below Median) | OLS regression with controls |  |  |  |  |  |  |  | 0.309*** | 0.309 | regression_coefficient | outcome_units | 0.02 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.309***” |  |
| E174_supp | supporting | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 2 (7), row Treatment (Below Median) | OLS regression without controls |  |  |  |  |  |  |  | 0.302*** | 0.302 | regression_coefficient | outcome_units | 0.024 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.302***” |  |

*Why E174_main is the main estimate:* The main specification includes controls, as stated in the table notes.

### E175 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can use ChatGPT to achieve my learning and educational goals, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E175_main | main | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Within (4), row Treatment (Above Median) | OLS regression with controls |  |  |  |  |  |  |  | 0.505*** | 0.505 | regression_coefficient | outcome_units | 0.029 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.505***” |  |
| E175_supp | supporting | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Within (3), row Treatment (Above Median) | OLS regression without controls |  |  |  |  |  |  |  | 0.504*** | 0.504 | regression_coefficient | outcome_units | 0.03 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.504***” |  |

*Why E175_main is the main estimate:* The main specification includes controls, as stated in the table notes.

### E176 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can use ChatGPT to achieve my learning and educational goals, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E176_main | main | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 1 (6), row Treatment (Above Median) | OLS regression with controls |  |  |  |  |  |  |  | 0.311*** | 0.311 | regression_coefficient | outcome_units | 0.029 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.311***” |  |
| E176_supp | supporting | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 1 (5), row Treatment (Above Median) | OLS regression without controls |  |  |  |  |  |  |  | 0.314*** | 0.314 | regression_coefficient | outcome_units | 0.03 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.314***” |  |

*Why E176_main is the main estimate:* The main specification includes controls, as stated in the table notes.

### E177 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above-median: I can use ChatGPT to achieve my learning and educational goals, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E177_main | main | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 2 (8), row Treatment (Above Median) | OLS regression with controls |  |  |  |  |  |  |  | 0.340*** | 0.34 | regression_coefficient | outcome_units | 0.028 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.340***” |  |
| E177_supp | supporting | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 2 (7), row Treatment (Above Median) | OLS regression without controls |  |  |  |  |  |  |  | 0.344*** | 0.344 | regression_coefficient | outcome_units | 0.034 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.344***” |  |

*Why E177_main is the main estimate:* The main specification includes controls, as stated in the table notes.

### E178 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can use ChatGPT to achieve my learning and educational goals, at Within.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E178_main | main | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Within (4), row Difference | OLS regression with controls |  |  |  |  |  |  |  | 0.062*** | 0.062 | regression_coefficient | outcome_units | 0.023 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.062***” |  |
| E178_supp | supporting | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Within (3), row Difference | OLS regression without controls |  |  |  |  |  |  |  | 0.064*** | 0.064 | regression_coefficient | outcome_units | 0.023 |  |  | <0.01 |  | individual apprentice | p. 53 ✓ “0.064***” |  |

*Why E178_main is the main estimate:* The main specification includes controls, as stated in the table notes.

### E179 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can use ChatGPT to achieve my learning and educational goals, at Beyond 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E179_main | main | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 1 (6), row Difference | OLS regression with controls |  |  |  |  |  |  |  | 0.039* | 0.039 | regression_coefficient | outcome_units | 0.021 |  |  | <0.1 |  | individual apprentice | p. 53 ✓ “0.039*” |  |
| E179_supp | supporting | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 1 (5), row Difference | OLS regression without controls |  |  |  |  |  |  |  | 0.048** | 0.048 | regression_coefficient | outcome_units | 0.023 |  |  | <0.05 |  | individual apprentice | p. 53 ✓ “0.048**” |  |

*Why E179_main is the main estimate:* The main specification includes controls, as stated in the table notes.

### E180 — In Pooled IT tasks, Treatment (ChatGPT access) versus Control (No internet) on Share of points achieved, for Above vs below median: I can use ChatGPT to achieve my learning and educational goals, at Beyond 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E180_main | main | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 2 (8), row Difference | OLS regression with controls |  |  |  |  |  |  |  | 0.032 | 0.032 | regression_coefficient | outcome_units | 0.02 |  |  |  |  | individual apprentice | p. 53 ✓ “0.032” |  |
| E180_supp | supporting | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 2 (7), row Difference | OLS regression without controls |  |  |  |  |  |  |  | 0.042* | 0.042 | regression_coefficient | outcome_units | 0.025 |  |  | <0.1 |  | individual apprentice | p. 53 ✓ “0.042*” |  |

*Why E180_main is the main estimate:* The main specification includes controls, as stated in the table notes.

### Effect estimates in the exhibits that belong to no estimand

- Table A.4, columns Baseline (1) and Baseline (2): Pre-treatment task performance
- Table A.5, columns Baseline (1) and Baseline (2): Pre-treatment task extensive margin
- Table A.6, columns Baseline (1) and Baseline (2): Pre-treatment task intensive margin
- Table A.7, columns Baseline (1) and Baseline (2): Pre-treatment task points per minute
- Table A.8, columns Baseline (1) and Baseline (2): Pre-treatment task points per minute (winsorized)
- Table A.9, columns Baseline (1) and Baseline (2): Pre-treatment task comprehension
- Table A.10, columns Baseline (1) and Baseline (2): Pre-treatment task comprehension (excluding AI access)
- Table A.11, columns Baseline (1) and Baseline (2): Pre-treatment task comprehension (if answer given)
- Table A.12, columns Baseline (1) and Baseline (2): Pre-treatment task enjoyment
- Table A.13, columns Baseline (1) and Baseline (2): Pre-treatment task frustration
- Table 3, columns Baseline (1) and Baseline (2): Pre-treatment task performance by AI literacy
- Table A.14, columns Baseline (1) and Baseline (2): Pre-treatment task performance by AI literacy sub-items
- Table A.15, columns Baseline (1) and Baseline (2): Pre-treatment task points per minute by AI literacy
- Table A.16, columns Baseline (1) and Baseline (2): Pre-treatment task comprehension by AI literacy
- Table A.17, columns Baseline (1) and Baseline (2): Pre-treatment task performance by education
- Table A.18, columns Baseline (1) and Baseline (2): Pre-treatment task performance by education (general qual)
- Table A.19, columns Baseline (1) and Baseline (2): Pre-treatment task points per minute by education
- Table A.20, columns Baseline (1) and Baseline (2): Pre-treatment task comprehension by education
- Table D.3, column Baseline (1): Pre-treatment task performance robustness
- Table D.4, column Baseline (1): Pre-treatment task points per minute robustness
- Table D.5, column Baseline (1): Pre-treatment task extensive margin robustness
- Table D.6, column Baseline (1): Pre-treatment task comprehension robustness
- Table D.7, column Baseline (1): Pre-treatment task enjoyment robustness
- Table D.8, column Baseline (1): Pre-treatment task frustration robustness
- Table E.1, columns Baseline (1) and Baseline (2): Pre-treatment task boredom
- Table 4, all columns: Association between AI usage and productivity
- Table B.7, all columns: Association between AI usage and comprehension

*Pass c was asked in 11 request(s) of 20, 5, 5, 5, 5, 10, 10, 20, 40, 40, 20 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "field_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 7 ✓) |
| period_start_year | 2025 (p. 6 ✓) |
| period_start_month | 10 |
| period_end_year | 2026 (p. 6 ✓) |
| period_end_month | 1 |
| sample_size | 673 (p. 7 ✓) |
| preregistered | "yes" (p. 3 ✓) |
| preregistration_id | "AEARCTR-16936" (p. 3 ✓) |
| also_reported_in | null |
| incentivized | "no" (p. 10 ✓) |
| focus_topic | "productivity" (p. 5 ✓) |
| focus_topic_secondary | ["entry_level"] (p. 4 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "None" |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Application Development tasks" |
| task_label | null (p. 10 ✓) |
| soc_major_group | "15" (p. 4 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Bundle of multiple tasks differing in curricular alignment." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (No internet)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✓) |
| sample_population | "Control-group apprentices" (p. 8 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["Germany"] (p. 7 ✓) |
| n_arm | 326 (p. 7 ✓) |
| arm_description | "Assigned to complete tasks without internet access (and without AI)." (p. 8 ✓) |
| arm_notes | null |
| ai_model | null (p. 8 ✓) |
| ai_role | "none" (p. 8 ✓) |
| ai_use_required | null (p. 8 ✓) |
| is_agentic | null (p. 8 ✓) |
| ai_measure | null (p. 8 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment (ChatGPT access)" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "Treatment-group apprentices" (p. 8 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["Germany"] (p. 7 ✓) |
| n_arm | 347 (p. 7 ✓) |
| arm_description | "Given unrestricted access to individual ChatGPT Pro accounts and the broader internet." (p. 8 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT Pro" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✓) |
| ai_use_required | "optional" (p. 8 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "System Integration tasks" |
| task_label | null (p. 10 ✓) |
| soc_major_group | "15" (p. 4 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Bundle of multiple tasks differing in curricular alignment." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (No internet)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✓) |
| sample_population | "Control-group apprentices" (p. 8 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["Germany"] (p. 7 ✓) |
| n_arm | 326 (p. 7 ✓) |
| arm_description | "Assigned to complete tasks without internet access (and without AI)." (p. 8 ✓) |
| arm_notes | null |
| ai_model | null (p. 8 ✓) |
| ai_role | "none" (p. 8 ✓) |
| ai_use_required | null (p. 8 ✓) |
| is_agentic | null (p. 8 ✓) |
| ai_measure | null (p. 8 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment (ChatGPT access)" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "Treatment-group apprentices" (p. 8 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["Germany"] (p. 7 ✓) |
| n_arm | 347 (p. 7 ✓) |
| arm_description | "Given unrestricted access to individual ChatGPT Pro accounts and the broader internet." (p. 8 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT Pro" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✓) |
| ai_use_required | "optional" (p. 8 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Pooled IT tasks" |
| task_label | null (p. 9 ✓) |
| soc_major_group | "15" (p. 4 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Pooled over Application Development and System Integration tasks." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (No internet)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✓) |
| sample_population | "Control-group apprentices" (p. 8 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["Germany"] (p. 7 ✓) |
| n_arm | 326 (p. 7 ✓) |
| arm_description | "Assigned to complete tasks without internet access (and without AI)." (p. 8 ✓) |
| arm_notes | null |
| ai_model | null (p. 8 ✓) |
| ai_role | "none" (p. 8 ✓) |
| ai_use_required | null (p. 8 ✓) |
| is_agentic | null (p. 8 ✓) |
| ai_measure | null (p. 8 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment (ChatGPT access)" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "Treatment-group apprentices" (p. 8 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["Germany"] (p. 7 ✓) |
| n_arm | 347 (p. 7 ✓) |
| arm_description | "Given unrestricted access to individual ChatGPT Pro accounts and the broader internet." (p. 8 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT Pro" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✓) |
| ai_use_required | "optional" (p. 8 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 720 result row(s) (180 reference-arm rows, 318 marked main). Quotes found: 1374/1377.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Share of points achieved | full sample | Within | reference | ✓ |  | 0.204 |  |  |  |  | Table A.4, panel Application Development, col Within (4), row Treatment |
| T1 | T1 | C | Share of points achieved | full sample | Within | main | ✓ |  |  |  | 0.508*** | 0.044 |  | Table A.4, panel Application Development, col Within (4), row Treatment |
| T1 | T1 | C | Share of points achieved | full sample | Within | supporting |  |  |  |  | 0.528*** | 0.041 |  | Table A.4, panel Application Development, col Within (3), row Treatment |
| T1 | T1 | C | Share of points achieved | full sample | Within | robustness |  |  |  |  | 0.505*** | 0.047 |  | Table D.3, panel Application Development, col Within (2), row Excluding unmotivated students |
| T1 | T1 | C | Share of points achieved | full sample | Within | robustness |  |  |  |  | 0.508*** |  | 0.009 | Table D.1, panel Treatment effects on productivity (Application Development), col Romano-Wolf (5), row Within |
| T1 | C |  | Share of points achieved | full sample | Beyond 1 | reference | ✓ |  | 0.275 |  |  |  |  | Table A.4, panel Application Development, col Beyond 1 (6), row Treatment |
| T1 | T1 | C | Share of points achieved | full sample | Beyond 1 | main | ✓ |  |  |  | 0.249*** | 0.04 |  | Table A.4, panel Application Development, col Beyond 1 (6), row Treatment |
| T1 | T1 | C | Share of points achieved | full sample | Beyond 1 | supporting |  |  |  |  | 0.244*** | 0.038 |  | Table A.4, panel Application Development, col Beyond 1 (5), row Treatment |
| T1 | T1 | C | Share of points achieved | full sample | Beyond 1 | robustness |  |  |  |  | 0.228*** | 0.046 |  | Table D.3, panel Application Development, col Beyond 1 (3), row Excluding unmotivated students |
| T1 | C |  | Share of points achieved | full sample | Beyond 2 | reference | ✓ |  | 0.036 |  |  |  |  | Table A.4, panel Application Development, col Beyond 2 (8), row Treatment |
| T1 | T1 | C | Share of points achieved | full sample | Beyond 2 | main | ✓ |  |  |  | 0.544*** | 0.039 |  | Table A.4, panel Application Development, col Beyond 2 (8), row Treatment |
| T1 | T1 | C | Share of points achieved | full sample | Beyond 2 | supporting |  |  |  |  | 0.552*** | 0.037 |  | Table A.4, panel Application Development, col Beyond 2 (7), row Treatment |
| T1 | T1 | C | Share of points achieved | full sample | Beyond 2 | robustness |  |  |  |  | 0.539*** | 0.043 |  | Table D.3, panel Application Development, col Beyond 2 (4), row Excluding unmotivated students |
| T1 | C |  | Points per minute | full sample | Within | reference | ✓ |  | 0.547 |  |  |  |  | Table A.7, panel Application Development, col Within (4), row Treatment |
| T1 | T1 | C | Points per minute | full sample | Within | main | ✓ |  |  |  | 5.206*** | 0.585 |  | Table A.7, panel Application Development, col Within (4), row Treatment |
| T1 | T1 | C | Points per minute | full sample | Within | supporting |  |  |  |  | 5.395*** | 0.561 |  | Table A.7, panel Application Development, col Within (3), row Treatment |
| T1 | T1 | C | Points per minute | full sample | Within | robustness |  |  |  |  | 5.206*** | 0.585 |  | Table A.8, panel Application Development, col Within (4), row Treatment |
| T1 | C |  | Points per minute | full sample | Beyond 1 | reference | ✓ |  | 0.955 |  |  |  |  | Table A.7, panel Application Development, col Beyond 1 (6), row Treatment |
| T1 | T1 | C | Points per minute | full sample | Beyond 1 | main | ✓ |  |  |  | 1.709*** | 0.317 |  | Table A.7, panel Application Development, col Beyond 1 (6), row Treatment |
| T1 | T1 | C | Points per minute | full sample | Beyond 1 | supporting |  |  |  |  | 1.742*** | 0.303 |  | Table A.7, panel Application Development, col Beyond 1 (5), row Treatment |
| T1 | C |  | Points per minute | full sample | Beyond 2 | reference | ✓ |  | 0.199 |  |  |  |  | Table A.7, panel Application Development, col Beyond 2 (8), row Treatment |
| T1 | T1 | C | Points per minute | full sample | Beyond 2 | main | ✓ |  |  |  | 4.248*** | 0.466 |  | Table A.7, panel Application Development, col Beyond 2 (8), row Treatment |
| T1 | T1 | C | Points per minute | full sample | Beyond 2 | supporting |  |  |  |  | 4.284*** | 0.421 |  | Table A.7, panel Application Development, col Beyond 2 (7), row Treatment |
| T1 | C |  | Extensive margin: Gave an answer | full sample | Within | reference | ✓ |  | 0.837 |  |  |  |  | Table A.5, panel Application Development, col Within (4), row Treatment |
| T1 | T1 | C | Extensive margin: Gave an answer | full sample | Within | main | ✓ |  |  |  | 0.109** | 0.053 |  | Table A.5, panel Application Development, col Within (4), row Treatment |
| T1 | T1 | C | Extensive margin: Gave an answer | full sample | Within | supporting |  |  |  |  | 0.107** | 0.045 |  | Table A.5, panel Application Development, col Within (3), row Treatment |
| T1 | C |  | Extensive margin: Gave an answer | full sample | Beyond 1 | reference | ✓ |  | 0.87 |  |  |  |  | Table A.5, panel Application Development, col Beyond 1 (6), row Treatment |
| T1 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 1 | main | ✓ |  |  |  | 0.058 | 0.046 |  | Table A.5, panel Application Development, col Beyond 1 (6), row Treatment |
| T1 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 1 | supporting |  |  |  |  | 0.046 | 0.044 |  | Table A.5, panel Application Development, col Beyond 1 (5), row Treatment |
| T1 | C |  | Extensive margin: Gave an answer | full sample | Beyond 2 | reference | ✓ |  | 0.728 |  |  |  |  | Table A.5, panel Application Development, col Beyond 2 (8), row Treatment |
| T1 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 2 | main | ✓ |  |  |  | 0.163*** | 0.059 |  | Table A.5, panel Application Development, col Beyond 2 (8), row Treatment |
| T1 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 2 | supporting |  |  |  |  | 0.169*** | 0.055 |  | Table A.5, panel Application Development, col Beyond 2 (7), row Treatment |
| T1 | C |  | Intensive margin: Share of points (if answer given) | full sample | Within | reference | ✓ |  | 0.244 |  |  |  |  | Table A.6, panel Application Development, col Within (4), row Treatment |
| T1 | T1 | C | Intensive margin: Share of points (if answer given) | full sample | Within | main | ✓ |  |  |  | 0.504*** | 0.045 |  | Table A.6, panel Application Development, col Within (4), row Treatment |
| T1 | T1 | C | Intensive margin: Share of points (if answer given) | full sample | Within | supporting |  |  |  |  | 0.532*** | 0.04 |  | Table A.6, panel Application Development, col Within (3), row Treatment |
| T1 | C |  | Intensive margin: Share of points (if answer given) | full sample | Beyond 1 | reference | ✓ |  | 0.316 |  |  |  |  | Table A.6, panel Application Development, col Beyond 1 (6), row Treatment |
| T1 | T1 | C | Intensive margin: Share of points (if answer given) | full sample | Beyond 1 | main | ✓ |  |  |  | 0.251*** | 0.039 |  | Table A.6, panel Application Development, col Beyond 1 (6), row Treatment |
| T1 | T1 | C | Intensive margin: Share of points (if answer given) | full sample | Beyond 1 | supporting |  |  |  |  | 0.250*** | 0.037 |  | Table A.6, panel Application Development, col Beyond 1 (5), row Treatment |
| T1 | C |  | Intensive margin: Share of points (if answer given) | full sample | Beyond 2 | reference | ✓ |  | 0.049 |  |  |  |  | Table A.6, panel Application Development, col Beyond 2 (8), row Treatment |
| T1 | T1 | C | Intensive margin: Share of points (if answer given) | full sample | Beyond 2 | main | ✓ |  |  |  | 0.602*** | 0.04 |  | Table A.6, panel Application Development, col Beyond 2 (8), row Treatment |
| T1 | T1 | C | Intensive margin: Share of points (if answer given) | full sample | Beyond 2 | supporting |  |  |  |  | 0.606*** | 0.036 |  | Table A.6, panel Application Development, col Beyond 2 (7), row Treatment |
| T1 | C |  | Comprehension questions answered correctly | full sample | Within | reference | ✓ |  | 0.647 |  |  |  |  | Table A.9, panel Application Development, col Within (4), row Treatment |
| T1 | T1 | C | Comprehension questions answered correctly | full sample | Within | main | ✓ |  |  |  | -0.006 | 0.04 |  | Table A.9, panel Application Development, col Within (4), row Treatment |
| T1 | T1 | C | Comprehension questions answered correctly | full sample | Within | supporting |  |  |  |  | 0.005 | 0.041 |  | Table A.9, panel Application Development, col Within (3), row Treatment |
| T1 | T1 | C | Comprehension questions answered correctly | full sample | Within | robustness |  |  |  |  | 0.011 | 0.041 |  | Table A.10, panel Application Development, col Within (4), row Treatment |
| T1 | C |  | Comprehension questions answered correctly | full sample | Beyond 1 | reference | ✓ |  | 0.486 |  |  |  |  | Table A.9, panel Application Development, col Beyond 1 (6), row Treatment |
| T1 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 1 | main | ✓ |  |  |  | 0.069 | 0.043 |  | Table A.9, panel Application Development, col Beyond 1 (6), row Treatment |
| T1 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 1 | supporting |  |  |  |  | 0.053 | 0.04 |  | Table A.9, panel Application Development, col Beyond 1 (5), row Treatment |
| T1 | C |  | Comprehension questions answered correctly | full sample | Beyond 2 | reference | ✓ |  | 0.307 |  |  |  |  | Table A.9, panel Application Development, col Beyond 2 (8), row Treatment |
| T1 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 2 | main | ✓ |  |  |  | 0.179*** | 0.055 |  | Table A.9, panel Application Development, col Beyond 2 (8), row Treatment |
| T1 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 2 | supporting |  |  |  |  | 0.174*** | 0.049 |  | Table A.9, panel Application Development, col Beyond 2 (7), row Treatment |
| T1 | C |  | Task enjoyment | full sample | Within | reference | ✓ |  | 0.0 |  |  |  |  | Table A.12, panel Application Development, col Within (4), row Treatment |
| T1 | T1 | C | Task enjoyment | full sample | Within | main | ✓ |  |  |  | -0.087 | 0.15 |  | Table A.12, panel Application Development, col Within (4), row Treatment |
| T1 | T1 | C | Task enjoyment | full sample | Within | supporting |  |  |  |  | -0.056 | 0.14 |  | Table A.12, panel Application Development, col Within (3), row Treatment |
| T1 | C |  | Task enjoyment | full sample | Beyond 1 | reference | ✓ |  | 0.0 |  |  |  |  | Table A.12, panel Application Development, col Beyond 1 (6), row Treatment |
| T1 | T1 | C | Task enjoyment | full sample | Beyond 1 | main | ✓ |  |  |  | 0.099 | 0.155 |  | Table A.12, panel Application Development, col Beyond 1 (6), row Treatment |
| T1 | T1 | C | Task enjoyment | full sample | Beyond 1 | supporting |  |  |  |  | 0.081 | 0.141 |  | Table A.12, panel Application Development, col Beyond 1 (5), row Treatment |
| T1 | C |  | Task enjoyment | full sample | Beyond 2 | reference | ✓ |  | 0.0 |  |  |  |  | Table A.12, panel Application Development, col Beyond 2 (8), row Treatment |
| T1 | T1 | C | Task enjoyment | full sample | Beyond 2 | main | ✓ |  |  |  | 0.470*** | 0.172 |  | Table A.12, panel Application Development, col Beyond 2 (8), row Treatment |
| T1 | T1 | C | Task enjoyment | full sample | Beyond 2 | supporting |  |  |  |  | 0.546*** | 0.164 |  | Table A.12, panel Application Development, col Beyond 2 (7), row Treatment |
| T1 | C |  | Task frustration | full sample | Within | reference | ✓ |  | 0.0 |  |  |  |  | Table A.13, panel Application Development, col Within (4), row Treatment |
| T1 | T1 | C | Task frustration | full sample | Within | main | ✓ |  |  |  | -0.505*** | 0.16 |  | Table A.13, panel Application Development, col Within (4), row Treatment |
| T1 | T1 | C | Task frustration | full sample | Within | supporting |  |  |  |  | -0.454*** | 0.151 |  | Table A.13, panel Application Development, col Within (3), row Treatment |
| T1 | C |  | Task frustration | full sample | Beyond 1 | reference | ✓ |  | -0.0 |  |  |  |  | Table A.13, panel Application Development, col Beyond 1 (6), row Treatment |
| T1 | T1 | C | Task frustration | full sample | Beyond 1 | main | ✓ |  |  |  | -0.290* | 0.147 |  | Table A.13, panel Application Development, col Beyond 1 (6), row Treatment |
| T1 | T1 | C | Task frustration | full sample | Beyond 1 | supporting |  |  |  |  | -0.254* | 0.142 |  | Table A.13, panel Application Development, col Beyond 1 (5), row Treatment |
| T1 | C |  | Task frustration | full sample | Beyond 2 | reference | ✓ |  | -0.0 |  |  |  |  | Table A.13, panel Application Development, col Beyond 2 (8), row Treatment |
| T1 | T1 | C | Task frustration | full sample | Beyond 2 | main | ✓ |  |  |  | -0.491*** | 0.15 | *** | Table A.13, panel Application Development, col Beyond 2 (8), row Treatment |
| T1 | T1 | C | Task frustration | full sample | Beyond 2 | supporting |  |  |  |  | -0.484*** | 0.149 | *** | Table A.13, panel Application Development, col Beyond 2 (7), row Treatment |
| T1 | T1 | C | Task frustration | full sample | Beyond 2 | robustness |  |  |  |  | -0.545*** | 0.17 | *** | Table D.8, panel Application Development, col Beyond 2 (4), row Excluding unmotivated students |
| T1 | T1 | C | Task frustration | full sample | Beyond 2 | robustness |  |  |  |  | -0.458*** | 0.174 | *** | Table D.8, panel Application Development, col Beyond 2 (4), row Excluding students aware of the research questions |
| T1 | T1 | C | Task frustration | full sample | Beyond 2 | robustness |  |  |  |  | -0.468*** | 0.152 | *** | Table D.8, panel Application Development, col Beyond 2 (4), row Excluding other specializations |
| T1 | T1 | C | Task frustration | full sample | Beyond 2 | robustness |  |  |  |  | -0.567*** | 0.156 | *** | Table D.8, panel Application Development, col Beyond 2 (4), row Excluding students who use other internet sources |
| T1 | T1 | C | Task frustration | full sample | Beyond 2 | robustness |  |  |  |  | -0.502*** | 0.172 | *** | Table D.8, panel Application Development, col Beyond 2 (4), row Excluding students free to leave after the experiment |
| T1 | T1 | C | Task frustration | full sample | Beyond 2 | robustness |  |  |  |  | -0.491*** |  | 0.024 | Table D.1, panel Treatment effects on frustration (Application Development), col Romano-Wolf (5), row Beyond 2 |
| T1 | C |  | Task boredom | full sample | Within | reference | ✓ |  | 0.0 |  |  |  |  | Table E.1, panel Application Development, col Within (4), row Treatment |
| T1 | T1 | C | Task boredom | full sample | Within | main | ✓ |  |  |  | 0.409*** | 0.148 | *** | Table E.1, panel Application Development, col Within (4), row Treatment |
| T1 | T1 | C | Task boredom | full sample | Within | supporting |  |  |  |  | 0.362** | 0.147 | ** | Table E.1, panel Application Development, col Within (3), row Treatment |
| T1 | C |  | Task boredom | full sample | Beyond 1 | reference | ✓ |  | -0.0 |  |  |  |  | Table E.1, panel Application Development, col Beyond 1 (6), row Treatment |
| T1 | T1 | C | Task boredom | full sample | Beyond 1 | main | ✓ |  |  |  | 0.265 | 0.164 |  | Table E.1, panel Application Development, col Beyond 1 (6), row Treatment |
| T1 | T1 | C | Task boredom | full sample | Beyond 1 | supporting |  |  |  |  | 0.253* | 0.145 | * | Table E.1, panel Application Development, col Beyond 1 (5), row Treatment |
| T1 | C |  | Task boredom | full sample | Beyond 2 | reference | ✓ |  | 0.0 |  |  |  |  | Table E.1, panel Application Development, col Beyond 2 (8), row Treatment |
| T1 | T1 | C | Task boredom | full sample | Beyond 2 | main | ✓ |  |  |  | 0.380** | 0.152 | ** | Table E.1, panel Application Development, col Beyond 2 (8), row Treatment |
| T1 | T1 | C | Task boredom | full sample | Beyond 2 | supporting |  |  |  |  | 0.336** | 0.145 | ** | Table E.1, panel Application Development, col Beyond 2 (7), row Treatment |
| T2 | C |  | Share of points achieved | full sample | Within | reference | ✓ |  | 0.225 |  |  |  |  | Table A.4, panel System Integration, col Within (4), row Treatment |
| T2 | T1 | C | Share of points achieved | full sample | Within | main | ✓ |  |  |  | 0.402*** | 0.025 | *** | Table A.4, panel System Integration, col Within (4), row Treatment |
| T2 | T1 | C | Share of points achieved | full sample | Within | supporting |  |  |  |  | 0.404*** | 0.024 | *** | Table A.4, panel System Integration, col Within (3), row Treatment |
| T2 | T1 | C | Share of points achieved | full sample | Within | robustness |  |  |  |  | 0.402*** | 0.025 | *** | Table A.3, panel System Integration, col Within, row GPT-5.4 nano |
| T2 | T1 | C | Share of points achieved | full sample | Within | robustness |  |  |  |  | 0.402*** | 0.025 | *** | Table A.3, panel System Integration, col Within, row Gemini 3.5 flash |
| T2 | T1 | C | Share of points achieved | full sample | Within | robustness |  |  |  |  | 0.402*** | 0.025 | *** | Table A.3, panel System Integration, col Within, row Gemini 3.5 flash lite |
| T2 | T1 | C | Share of points achieved | full sample | Within | robustness |  |  |  |  | 0.402*** | 0.025 | *** | Table A.3, panel System Integration, col Within, row Aggregated (mean) |
| T2 | T1 | C | Share of points achieved | full sample | Within | robustness |  |  |  |  | 0.402*** | 0.025 | *** | Table A.3, panel System Integration, col Within, row Aggregated (median) |
| T2 | T1 | C | Share of points achieved | full sample | Within | robustness |  |  |  |  | 0.405*** | 0.026 | *** | Table D.3, panel System Integration, col Within (2), row Excluding unmotivated students |
| T2 | T1 | C | Share of points achieved | full sample | Within | robustness |  |  |  |  | 0.384*** | 0.028 | *** | Table D.3, panel System Integration, col Within (2), row Excluding students aware of the research questions |
| T2 | T1 | C | Share of points achieved | full sample | Within | robustness |  |  |  |  | 0.402*** | 0.025 | *** | Table D.3, panel System Integration, col Within (2), row Excluding other specializations |
| T2 | T1 | C | Share of points achieved | full sample | Within | robustness |  |  |  |  | 0.406*** | 0.026 | *** | Table D.3, panel System Integration, col Within (2), row Excluding students who use other internet sources |
| T2 | T1 | C | Share of points achieved | full sample | Within | robustness |  |  |  |  | 0.410*** | 0.029 | *** | Table D.3, panel System Integration, col Within (2), row Excluding students free to leave after the experiment |
| T2 | T1 | C | Share of points achieved | full sample | Within | robustness |  |  |  |  | 0.402*** |  | 0.006 | Table D.1, panel Treatment effects on productivity (System Integration), col Romano-Wolf (5), row Within |
| T2 | C |  | Share of points achieved | full sample | Beyond 1 | reference | ✓ |  | 0.44 |  |  |  |  | Table A.4, panel System Integration, col Beyond 1 (6), row Treatment |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 1 | main | ✓ |  |  |  | 0.269*** | 0.024 | *** | Table A.4, panel System Integration, col Beyond 1 (6), row Treatment |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 1 | supporting |  |  |  |  | 0.271*** | 0.025 | *** | Table A.4, panel System Integration, col Beyond 1 (5), row Treatment |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 1 | robustness |  |  |  |  | 0.269*** | 0.024 | *** | Table A.3, col System Integration Beyond 1, row GPT-5.4 mini |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 1 | robustness |  |  |  |  | 0.287*** | 0.024 | *** | Table A.3, col System Integration Beyond 1, row GPT-5.4 nano |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 1 | robustness |  |  |  |  | 0.296*** | 0.025 | *** | Table A.3, col System Integration Beyond 1, row Gemini 3.5 flash |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 1 | robustness |  |  |  |  | 0.307*** | 0.025 | *** | Table A.3, col System Integration Beyond 1, row Gemini 3.5 flash lite |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 1 | robustness |  |  |  |  | 0.288*** | 0.024 | *** | Table A.3, col System Integration Beyond 1, row Aggregated (mean) |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 1 | robustness |  |  |  |  | 0.291*** | 0.024 | *** | Table A.3, col System Integration Beyond 1, row Aggregated (median) |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 1 | robustness |  |  |  |  | 0.264*** | 0.025 | *** | Table D.3, panel System Integration, col Beyond 1 (3), row Excluding unmotivated students |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 1 | robustness |  |  |  |  | 0.251*** | 0.028 | *** | Table D.3, panel System Integration, col Beyond 1 (3), row Excluding students aware of the research questions |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 1 | robustness |  |  |  |  | 0.264*** | 0.024 | *** | Table D.3, panel System Integration, col Beyond 1 (3), row Excluding other specializations |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 1 | robustness |  |  |  |  | 0.276*** | 0.025 | *** | Table D.3, panel System Integration, col Beyond 1 (3), row Excluding students who use other internet sources |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 1 | robustness |  |  |  |  | 0.276*** | 0.029 | *** | Table D.3, panel System Integration, col Beyond 1 (3), row Excluding students free to leave after the experiment |
| T2 | C |  | Share of points achieved | full sample | Beyond 2 | reference | ✓ |  | 0.575 |  |  |  |  | Table A.4, panel System Integration, col Beyond 2 (8), row Treatment |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 2 | main | ✓ |  |  |  | 0.203*** | 0.022 | *** | Table A.4, panel System Integration, col Beyond 2 (8), row Treatment |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 2 | supporting |  |  |  |  | 0.206*** | 0.022 | *** | Table A.4, panel System Integration, col Beyond 2 (7), row Treatment |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 2 | robustness |  |  |  |  | 0.203*** | 0.022 | *** | Table A.3, col System Integration Beyond 2, row GPT-5.4 mini |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 2 | robustness |  |  |  |  | 0.245*** | 0.021 | *** | Table A.3, col System Integration Beyond 2, row GPT-5.4 nano |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 2 | robustness |  |  |  |  | 0.225*** | 0.023 | *** | Table A.3, col System Integration Beyond 2, row Gemini 3.5 flash |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 2 | robustness |  |  |  |  | 0.235*** | 0.023 | *** | Table A.3, col System Integration Beyond 2, row Gemini 3.5 flash lite |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 2 | robustness |  |  |  |  | 0.228*** | 0.022 | *** | Table A.3, col System Integration Beyond 2, row Aggregated (mean) |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 2 | robustness |  |  |  |  | 0.234*** | 0.022 | *** | Table A.3, col System Integration Beyond 2, row Aggregated (median) |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 2 | robustness |  |  |  |  | 0.186*** | 0.023 | *** | Table D.3, panel System Integration, col Beyond 2 (4), row Excluding unmotivated students |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 2 | robustness |  |  |  |  | 0.187*** | 0.024 | *** | Table D.3, panel System Integration, col Beyond 2 (4), row Excluding students aware of the research questions |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 2 | robustness |  |  |  |  | 0.196*** | 0.022 | *** | Table D.3, panel System Integration, col Beyond 2 (4), row Excluding other specializations |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 2 | robustness |  |  |  |  | 0.203*** | 0.022 | *** | Table D.3, panel System Integration, col Beyond 2 (4), row Excluding students who use other internet sources |
| T2 | T1 | C | Share of points achieved | full sample | Beyond 2 | robustness |  |  |  |  | 0.213*** | 0.025 | *** | Table D.3, panel System Integration, col Beyond 2 (4), row Excluding students free to leave after the experiment |
| T2 | C |  | Points per minute | full sample | Within | reference | ✓ |  | 0.765 |  |  |  |  | Table A.7, panel System Integration, col Within (4), row Treatment |
| T2 | T1 | C | Points per minute | full sample | Within | main | ✓ |  |  |  | 1.645*** | 0.106 | *** | Table A.7, panel System Integration, col Within (4), row Treatment |
| T2 | T1 | C | Points per minute | full sample | Within | supporting |  |  |  |  | 1.686*** | 0.109 | *** | Table A.7, panel System Integration, col Within (3), row Treatment |
| T2 | T1 | C | Points per minute | full sample | Within | robustness |  |  |  |  | 1.645*** | 0.106 | *** | Table A.8, panel System Integration, col Within (4), row Treatment |
| T2 | T1 | C | Points per minute | full sample | Within | robustness |  |  |  |  | 1.686*** | 0.109 | *** | Table A.8, panel System Integration, col Within (3), row Treatment |
| T2 | T1 | C | Points per minute | full sample | Within | robustness |  |  |  |  | 1.648*** | 0.108 | *** | Table D.4, panel System Integration, col Within (2), row Excluding unmotivated students |
| T2 | T1 | C | Points per minute | full sample | Within | robustness |  |  |  |  | 1.566*** | 0.12 | *** | Table D.4, panel System Integration, col Within (2), row Excluding students aware of the research questions |
| T2 | T1 | C | Points per minute | full sample | Within | robustness |  |  |  |  | 1.665*** | 0.108 | *** | Table D.4, panel System Integration, col Within (2), row Excluding other specializations |
| T2 | T1 | C | Points per minute | full sample | Within | robustness |  |  |  |  | 1.638*** | 0.113 | *** | Table D.4, panel System Integration, col Within (2), row Excluding students who use other internet sources |
| T2 | T1 | C | Points per minute | full sample | Within | robustness |  |  |  |  | 1.537*** | 0.12 | *** | Table D.4, panel System Integration, col Within (2), row Excluding students free to leave after the experiment |
| T2 | C |  | Points per minute | full sample | Beyond 1 | reference | ✓ |  | 1.952 |  |  |  |  | Table A.7, panel System Integration, col Beyond 1 (6), row Treatment |
| T2 | T1 | C | Points per minute | full sample | Beyond 1 | main | ✓ |  |  |  | 2.519*** | 0.265 | *** | Table A.7, panel System Integration, col Beyond 1 (6), row Treatment |
| T2 | T1 | C | Points per minute | full sample | Beyond 1 | supporting |  |  |  |  | 2.599*** | 0.279 | *** | Table A.7, panel System Integration, col Beyond 1 (5), row Treatment |
| T2 | T1 | C | Points per minute | full sample | Beyond 1 | robustness |  |  |  |  | 2.511*** | 0.263 | *** | Table A.8, panel System Integration, col Beyond 1 (6), row Treatment |
| T2 | T1 | C | Points per minute | full sample | Beyond 1 | robustness |  |  |  |  | 2.588*** | 0.277 | *** | Table A.8, panel System Integration, col Beyond 1 (5), row Treatment |
| T2 | T1 | C | Points per minute | full sample | Beyond 1 | robustness |  |  |  |  | 2.391*** | 0.275 | *** | Table D.4, panel System Integration, col Beyond 1 (3), row Excluding unmotivated students |
| T2 | T1 | C | Points per minute | full sample | Beyond 1 | robustness |  |  |  |  | 2.359*** | 0.288 | *** | Table D.4, panel System Integration, col Beyond 1 (3), row Excluding students aware of the research questions |
| T2 | T1 | C | Points per minute | full sample | Beyond 1 | robustness |  |  |  |  | 2.564*** | 0.27 | *** | Table D.4, panel System Integration, col Beyond 1 (3), row Excluding other specializations |
| T2 | T1 | C | Points per minute | full sample | Beyond 1 | robustness |  |  |  |  | 2.582*** | 0.283 | *** | Table D.4, panel System Integration, col Beyond 1 (3), row Excluding students who use other internet sources |
| T2 | T1 | C | Points per minute | full sample | Beyond 1 | robustness |  |  |  |  | 2.273*** | 0.284 | *** | Table D.4, panel System Integration, col Beyond 1 (3), row Excluding students free to leave after the experiment |
| T2 | C |  | Points per minute | full sample | Beyond 2 | reference | ✓ |  | 2.885 |  |  |  |  | Table A.7, panel System Integration, col Beyond 2 (8), row Treatment |
| T2 | T1 | C | Points per minute | full sample | Beyond 2 | main | ✓ |  |  |  | 3.134*** | 0.343 | *** | Table A.7, panel System Integration, col Beyond 2 (8), row Treatment |
| T2 | T1 | C | Points per minute | full sample | Beyond 2 | supporting |  |  |  |  | 3.164*** | 0.346 | *** | Table A.7, panel System Integration, col Beyond 2 (7), row Treatment |
| T2 | T1 | C | Points per minute | full sample | Beyond 2 | robustness |  |  |  |  | 3.064*** | 0.326 | *** | Table A.8, panel System Integration, col Beyond 2 (8), row Treatment |
| T2 | T1 | C | Points per minute | full sample | Beyond 2 | robustness |  |  |  |  | 3.080*** | 0.321 | *** | Table A.8, panel System Integration, col Beyond 2 (7), row Treatment |
| T2 | T1 | C | Points per minute | full sample | Beyond 2 | robustness |  |  |  |  | 3.012*** | 0.367 | *** | Table D.4, panel System Integration, col Beyond 2 (4), row Excluding unmotivated students |
| T2 | T1 | C | Points per minute | full sample | Beyond 2 | robustness |  |  |  |  | 2.867*** | 0.365 | *** | Table D.4, panel System Integration, col Beyond 2 (4), row Excluding students aware of the research questions |
| T2 | T1 | C | Points per minute | full sample | Beyond 2 | robustness |  |  |  |  | 3.158*** | 0.351 | *** | Table D.4, panel System Integration, col Beyond 2 (4), row Excluding other specializations |
| T2 | T1 | C | Points per minute | full sample | Beyond 2 | robustness |  |  |  |  | 3.183*** | 0.369 | *** | Table D.4, panel System Integration, col Beyond 2 (4), row Excluding students who use other internet sources |
| T2 | T1 | C | Points per minute | full sample | Beyond 2 | robustness |  |  |  |  | 2.936*** | 0.368 | *** | Table D.4, panel System Integration, col Beyond 2 (4), row Excluding students free to leave after the experiment |
| T2 | C |  | Extensive margin: Gave an answer | full sample | Within | reference |  |  | 0.859 |  |  |  |  | Table A.5, panel System Integration, col Within (3), row Treatment |
| T2 | T1 | C | Extensive margin: Gave an answer | full sample | Within | supporting |  |  |  |  | 0.108*** | 0.026 | *** | Table A.5, panel System Integration, col Within (3), row Treatment |
| T2 | T1 | C | Extensive margin: Gave an answer | full sample | Within | main | ✓ |  |  |  | 0.110*** | 0.025 | *** | Table A.5, panel System Integration, col Within (4), row Treatment |
| T2 | T1 | C | Extensive margin: Gave an answer | full sample | Within | robustness |  |  |  |  | 0.106*** | 0.025 | *** | Table D.5, panel System Integration, col Within (2), row Excluding unmotivated students |
| T2 | T1 | C | Extensive margin: Gave an answer | full sample | Within | robustness |  |  |  |  | 0.121*** | 0.029 | *** | Table D.5, panel System Integration, col Within (2), row Excluding students aware of the research questions |
| T2 | T1 | C | Extensive margin: Gave an answer | full sample | Within | robustness |  |  |  |  | 0.101*** | 0.025 | *** | Table D.5, panel System Integration, col Within (2), row Excluding other specializations |
| T2 | T1 | C | Extensive margin: Gave an answer | full sample | Within | robustness |  |  |  |  | 0.111*** | 0.026 | *** | Table D.5, panel System Integration, col Within (2), row Excluding students who use other internet sources |
| T2 | T1 | C | Extensive margin: Gave an answer | full sample | Within | robustness |  |  |  |  | 0.146*** | 0.029 | *** | Table D.5, panel System Integration, col Within (2), row Excluding students free to leave after the experiment |
| T2 | C |  | Extensive margin: Gave an answer | full sample | Beyond 1 | reference |  |  | 0.966 |  |  |  |  | Table A.5, panel System Integration, col Beyond 1 (5), row Treatment |
| T2 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 1 | supporting |  |  |  |  | -0.003 | 0.017 |  | Table A.5, panel System Integration, col Beyond 1 (5), row Treatment |
| T2 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 1 | main | ✓ |  |  |  | -0.002 | 0.017 |  | Table A.5, panel System Integration, col Beyond 1 (6), row Treatment |
| T2 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 1 | robustness |  |  |  |  | -0.005 | 0.014 |  | Table D.5, panel System Integration, col Beyond 1 (3), row Excluding unmotivated students |
| T2 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 1 | robustness |  |  |  |  | -0.025 | 0.018 |  | Table D.5, panel System Integration, col Beyond 1 (3), row Excluding students aware of the research questions |
| T2 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 1 | robustness |  |  |  |  | -0.001 | 0.018 |  | Table D.5, panel System Integration, col Beyond 1 (3), row Excluding other specializations |
| T2 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 1 | robustness |  |  |  |  | -0.007 | 0.018 |  | Table D.5, panel System Integration, col Beyond 1 (3), row Excluding students who use other internet sources |
| T2 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 1 | robustness |  |  |  |  | 0.013 | 0.021 |  | Table D.5, panel System Integration, col Beyond 1 (3), row Excluding students free to leave after the experiment |
| T2 | C |  | Extensive margin: Gave an answer | full sample | Beyond 2 | reference |  |  | 0.962 |  |  |  |  | Table A.5, panel System Integration, col Beyond 2 (7), row Treatment |
| T2 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 2 | supporting |  |  |  |  | 0.018 | 0.016 |  | Table A.5, panel System Integration, col Beyond 2 (7), row Treatment |
| T2 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 2 | main | ✓ |  |  |  | 0.019 | 0.015 |  | Table A.5, panel System Integration, col Beyond 2 (8), row Treatment |
| T2 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 2 | robustness |  |  |  |  | 0.010 | 0.014 |  | Table D.5, panel System Integration, col Beyond 2 (4), row Excluding unmotivated students |
| T2 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 2 | robustness |  |  |  |  | 0.013 | 0.015 |  | Table D.5, panel System Integration, col Beyond 2 (4), row Excluding students aware of the research questions |
| T2 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 2 | robustness |  |  |  |  | 0.020 | 0.015 |  | Table D.5, panel System Integration, col Beyond 2 (4), row Excluding other specializations |
| T2 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 2 | robustness |  |  |  |  | 0.017 | 0.016 |  | Table D.5, panel System Integration, col Beyond 2 (4), row Excluding students who use other internet sources |
| T2 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 2 | robustness |  |  |  |  | 0.023 | 0.017 |  | Table D.5, panel System Integration, col Beyond 2 (4), row Excluding students free to leave after the experiment |
| T2 | C |  | Intensive margin: Share of points (if answer given) | full sample | Within | reference |  |  | 0.262 |  |  |  |  | Table A.6, panel System Integration, col Within (3), row Treatment |
| T2 | T1 | C | Intensive margin: Share of points (if answer given) | full sample | Within | supporting |  |  |  |  | 0.389*** | 0.024 | *** | Table A.6, panel System Integration, col Within (3), row Treatment |
| T2 | T1 | C | Intensive margin: Share of points (if answer given) | full sample | Within | main | ✓ |  |  |  | 0.390*** | 0.025 | *** | Table A.6, panel System Integration, col Within (4), row Treatment |
| T2 | C |  | Intensive margin: Share of points (if answer given) | full sample | Beyond 1 | reference |  |  | 0.456 |  |  |  |  | Table A.6, panel System Integration, col Beyond 1 (5), row Treatment |
| T2 | T1 | C | Intensive margin: Share of points (if answer given) | full sample | Beyond 1 | supporting |  |  |  |  | 0.283*** | 0.023 | *** | Table A.6, panel System Integration, col Beyond 1 (5), row Treatment |
| T2 | T1 | C | Intensive margin: Share of points (if answer given) | full sample | Beyond 1 | main | ✓ |  |  |  | 0.277*** | 0.023 | *** | Table A.6, panel System Integration, col Beyond 1 (6), row Treatment |
| T2 | C |  | Intensive margin: Share of points (if answer given) | full sample | Beyond 2 | reference | ✓ |  | 0.598 |  |  |  |  | Table A.6, panel System Integration, col Beyond 2 (8), row Treatment |
| T2 | T1 | C | Intensive margin: Share of points (if answer given) | full sample | Beyond 2 | main | ✓ |  |  |  | 0.196*** | 0.02 |  | Table A.6, panel System Integration, col Beyond 2 (8), row Treatment |
| T2 | T1 | C | Intensive margin: Share of points (if answer given) | full sample | Beyond 2 | supporting |  |  |  |  | 0.199*** | 0.02 |  | Table A.6, panel System Integration, col Beyond 2 (7), row Treatment |
| T2 | C |  | Comprehension questions answered correctly | full sample | Within | reference | ✓ |  | 0.658 |  |  |  |  | Table A.9, panel System Integration, col Within (4), row Treatment |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Within | main | ✓ |  |  |  | 0.091*** | 0.026 |  | Table A.9, panel System Integration, col Within (4), row Treatment |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Within | supporting |  |  |  |  | 0.087*** | 0.027 |  | Table A.9, panel System Integration, col Within (3), row Treatment |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Within | supporting |  |  |  |  | +0.09*** |  |  | Figure 3, panel System Integration, col Within |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Within | robustness |  |  |  |  | 0.089*** | 0.027 |  | Table A.10, panel System Integration, col Within (4), row Treatment |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Within | robustness |  |  |  |  | 0.092*** | 0.027 |  | Table A.10, panel System Integration, col Within (3), row Treatment |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Within | robustness |  |  |  |  | 0.072*** | 0.026 |  | Table A.11, panel System Integration, col Within (4), row Treatment |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Within | robustness |  |  |  |  | 0.060** | 0.027 |  | Table A.11, panel System Integration, col Within (3), row Treatment |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Within | robustness |  |  |  |  | 0.091*** |  | 0.007 | Table D.1, panel Treatment effects on comprehension (System Integration), col Romano-Wolf (5), row Within |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Within | robustness |  |  |  |  | 0.091*** | 0.026 |  | Table D.6, panel System Integration, col Within (2), row Main analysis sample |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Within | robustness |  |  |  |  | 0.069** | 0.027 |  | Table D.6, panel System Integration, col Within (2), row Excluding unmotivated students |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Within | robustness |  |  |  |  | 0.069** | 0.029 |  | Table D.6, panel System Integration, col Within (2), row Excluding students aware of the research questions |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Within | robustness |  |  |  |  | 0.088*** | 0.026 |  | Table D.6, panel System Integration, col Within (2), row Excluding other specializations |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Within | robustness |  |  |  |  | 0.078*** | 0.027 |  | Table D.6, panel System Integration, col Within (2), row Excluding students who use other internet sources |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Within | robustness |  |  |  |  | 0.099*** | 0.031 |  | Table D.6, panel System Integration, col Within (2), row Excluding students free to leave after the experiment |
| T2 | C |  | Comprehension questions answered correctly | full sample | Beyond 1 | reference | ✓ |  | 0.709 |  |  |  |  | Table A.9, panel System Integration, col Beyond 1 (6), row Treatment |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 1 | main | ✓ |  |  |  | 0.110*** | 0.023 |  | Table A.9, panel System Integration, col Beyond 1 (6), row Treatment |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 1 | supporting |  |  |  |  | 0.109*** | 0.022 |  | Table A.9, panel System Integration, col Beyond 1 (5), row Treatment |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 1 | supporting |  |  |  |  | +0.11*** |  |  | Figure 3, panel System Integration, col Beyond 1 |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 1 | robustness |  |  |  |  | 0.101*** | 0.023 |  | Table A.10, panel System Integration, col Beyond 1 (6), row Treatment |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 1 | robustness |  |  |  |  | 0.100*** | 0.023 |  | Table A.10, panel System Integration, col Beyond 1 (5), row Treatment |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 1 | robustness |  |  |  |  | 0.116*** | 0.023 |  | Table A.11, panel System Integration, col Beyond 1 (6), row Treatment |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 1 | robustness |  |  |  |  | 0.116*** | 0.022 |  | Table A.11, panel System Integration, col Beyond 1 (5), row Treatment |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 1 | robustness |  |  |  |  | 0.110*** |  | 0.008 | Table D.1, panel Treatment effects on comprehension (System Integration), col Romano-Wolf (5), row Beyond 1 |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 1 | robustness |  |  |  |  | 0.110*** | 0.023 |  | Table D.6, panel System Integration, col Beyond 1 (3), row Main analysis sample |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 1 | robustness |  |  |  |  | 0.105*** | 0.025 |  | Table D.6, panel System Integration, col Beyond 1 (3), row Excluding unmotivated students |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 1 | robustness |  |  |  |  | 0.096*** | 0.025 |  | Table D.6, panel System Integration, col Beyond 1 (3), row Excluding students aware of the research questions |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 1 | robustness |  |  |  |  | 0.111*** | 0.023 |  | Table D.6, panel System Integration, col Beyond 1 (3), row Excluding other specializations |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 1 | robustness |  |  |  |  | 0.103*** | 0.024 |  | Table D.6, panel System Integration, col Beyond 1 (3), row Excluding students who use other internet sources |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 1 | robustness |  |  |  |  | 0.129*** | 0.026 |  | Table D.6, panel System Integration, col Beyond 1 (3), row Excluding students free to leave after the experiment |
| T2 | C |  | Comprehension questions answered correctly | full sample | Beyond 2 | reference | ✓ |  | 0.851 |  |  |  |  | Table A.9, panel System Integration, col Beyond 2 (8), row Treatment |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 2 | main | ✓ |  |  |  | -0.009 | 0.021 |  | Table A.9, panel System Integration, col Beyond 2 (8), row Treatment |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 2 | supporting |  |  |  |  | -0.016 | 0.021 |  | Table A.9, panel System Integration, col Beyond 2 (7), row Treatment |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 2 | supporting |  |  |  |  | -0.01 |  |  | Figure 3, panel System Integration, col Beyond 2 |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 2 | robustness |  |  |  |  | -0.001 | 0.021 |  | Table A.10, panel System Integration, col Beyond 2 (8), row Treatment |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 2 | robustness |  |  |  |  | -0.010 | 0.021 |  | Table A.10, panel System Integration, col Beyond 2 (7), row Treatment |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 2 | robustness |  |  |  |  | -0.014 | 0.02 |  | Table A.11, panel System Integration, col Beyond 2 (8), row Treatment |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 2 | robustness |  |  |  |  | -0.022 | 0.02 |  | Table A.11, panel System Integration, col Beyond 2 (7), row Treatment |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 2 | robustness |  |  |  |  | -0.009 |  | 1.0 | Table D.1, panel Treatment effects on comprehension (System Integration), col Romano-Wolf (5), row Beyond 2 |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 2 | robustness |  |  |  |  | -0.009 | 0.021 |  | Table D.6, panel System Integration, col Beyond 2 (4), row Main analysis sample |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 2 | robustness |  |  |  |  | -0.021 | 0.021 |  | Table D.6, panel System Integration, col Beyond 2 (4), row Excluding unmotivated students |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 2 | robustness |  |  |  |  | -0.017 | 0.023 |  | Table D.6, panel System Integration, col Beyond 2 (4), row Excluding students aware of the research questions |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 2 | robustness |  |  |  |  | -0.007 | 0.021 |  | Table D.6, panel System Integration, col Beyond 2 (4), row Excluding other specializations |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 2 | robustness |  |  |  |  | -0.015 | 0.022 |  | Table D.6, panel System Integration, col Beyond 2 (4), row Excluding students who use other internet sources |
| T2 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 2 | robustness |  |  |  |  | -0.016 | 0.024 |  | Table D.6, panel System Integration, col Beyond 2 (4), row Excluding students free to leave after the experiment |
| T2 | C |  | Task enjoyment | full sample | Within | reference | ✓ |  | -0.004 |  |  |  |  | Table A.12, panel System Integration, col Within (4), row Treatment |
| T2 | T1 | C | Task enjoyment | full sample | Within | main | ✓ |  |  |  | 0.312*** | 0.088 |  | Table A.12, panel System Integration, col Within (4), row Treatment |
| T2 | T1 | C | Task enjoyment | full sample | Within | supporting |  |  |  |  | 0.289*** | 0.088 |  | Table A.12, panel System Integration, col Within (3), row Treatment |
| T2 | T1 | C | Task enjoyment | full sample | Within | robustness |  |  |  |  | 0.312*** |  | 0.009 | Table D.1, panel Treatment effects on task enjoyment (System Integration), col Romano-Wolf (5), row Within |
| T2 | T1 | C | Task enjoyment | full sample | Within | robustness |  |  |  |  | 0.312*** | 0.088 |  | Table D.7, panel System Integration, col Within (2), row Main analysis sample |
| T2 | T1 | C | Task enjoyment | full sample | Within | robustness |  |  |  |  | 0.323*** | 0.095 |  | Table D.7, panel System Integration, col Within (2), row Excluding unmotivated students |
| T2 | T1 | C | Task enjoyment | full sample | Within | robustness |  |  |  |  | 0.340*** | 0.099 |  | Table D.7, panel System Integration, col Within (2), row Excluding students aware of the research questions |
| T2 | T1 | C | Task enjoyment | full sample | Within | robustness |  |  |  |  | 0.305*** | 0.089 |  | Table D.7, panel System Integration, col Within (2), row Excluding other specializations |
| T2 | T1 | C | Task enjoyment | full sample | Within | robustness |  |  |  |  | 0.302*** | 0.09 |  | Table D.7, panel System Integration, col Within (2), row Excluding students who use other internet sources |
| T2 | T1 | C | Task enjoyment | full sample | Within | robustness |  |  |  |  | 0.410*** | 0.099 |  | Table D.7, panel System Integration, col Within (2), row Excluding students free to leave after the experiment |
| T2 | C |  | Task enjoyment | full sample | Beyond 1 | reference |  |  | -0.003 |  |  |  |  | Table A.12, panel System Integration, col Beyond 1 (5), row Treatment |
| T2 | T1 | C | Task enjoyment | full sample | Beyond 1 | supporting |  |  |  |  | -0.109 | 0.091 |  | Table A.12, panel System Integration, col Beyond 1 (5), row Treatment |
| T2 | T1 | C | Task enjoyment | full sample | Beyond 1 | main | ✓ |  |  |  | -0.121 | 0.088 |  | Table A.12, panel System Integration, col Beyond 1 (6), row Treatment |
| T2 | T1 | C | Task enjoyment | full sample | Beyond 1 | robustness |  |  |  |  | -0.128 | 0.092 |  | Table D.7, panel System Integration, col Beyond 1 (3), row Excluding unmotivated students |
| T2 | T1 | C | Task enjoyment | full sample | Beyond 1 | robustness |  |  |  |  | -0.094 | 0.095 |  | Table D.7, panel System Integration, col Beyond 1 (3), row Excluding students aware of the research questions |
| T2 | T1 | C | Task enjoyment | full sample | Beyond 1 | robustness |  |  |  |  | -0.139 | 0.089 |  | Table D.7, panel System Integration, col Beyond 1 (3), row Excluding other specializations |
| T2 | T1 | C | Task enjoyment | full sample | Beyond 1 | robustness |  |  |  |  | -0.098 | 0.092 |  | Table D.7, panel System Integration, col Beyond 1 (3), row Excluding students who use other internet sources |
| T2 | T1 | C | Task enjoyment | full sample | Beyond 1 | robustness |  |  |  |  | -0.091 | 0.103 |  | Table D.7, panel System Integration, col Beyond 1 (3), row Excluding students free to leave after the experiment |
| T2 | T1 | C | Task enjoyment | full sample | Beyond 1 | robustness |  |  |  |  | -0.121 |  | 0.158 | Table D.1, panel Treatment effects on task enjoyment (System Integration), col Rand. Inference (2), row Beyond 1 |
| T2 | T1 | C | Task enjoyment | full sample | Beyond 1 | robustness |  |  |  |  | -0.121 |  | 1.0 | Table D.1, panel Treatment effects on task enjoyment (System Integration), col Romano-Wolf (5), row Beyond 1 |
| T2 | C |  | Task enjoyment | full sample | Beyond 2 | reference |  |  | -0.003 |  |  |  |  | Table A.12, panel System Integration, col Beyond 2 (7), row Treatment |
| T2 | T1 | C | Task enjoyment | full sample | Beyond 2 | supporting |  |  |  |  | 0.112 | 0.089 |  | Table A.12, panel System Integration, col Beyond 2 (7), row Treatment |
| T2 | T1 | C | Task enjoyment | full sample | Beyond 2 | main | ✓ |  |  |  | 0.073 | 0.087 |  | Table A.12, panel System Integration, col Beyond 2 (8), row Treatment |
| T2 | T1 | C | Task enjoyment | full sample | Beyond 2 | robustness |  |  |  |  | 0.012 | 0.091 |  | Table D.7, panel System Integration, col Beyond 2 (4), row Excluding unmotivated students |
| T2 | T1 | C | Task enjoyment | full sample | Beyond 2 | robustness |  |  |  |  | 0.132 | 0.098 |  | Table D.7, panel System Integration, col Beyond 2 (4), row Excluding students aware of the research questions |
| T2 | T1 | C | Task enjoyment | full sample | Beyond 2 | robustness |  |  |  |  | 0.059 | 0.089 |  | Table D.7, panel System Integration, col Beyond 2 (4), row Excluding other specializations |
| T2 | T1 | C | Task enjoyment | full sample | Beyond 2 | robustness |  |  |  |  | 0.122 | 0.09 |  | Table D.7, panel System Integration, col Beyond 2 (4), row Excluding students who use other internet sources |
| T2 | T1 | C | Task enjoyment | full sample | Beyond 2 | robustness |  |  |  |  | 0.048 | 0.101 |  | Table D.7, panel System Integration, col Beyond 2 (4), row Excluding students free to leave after the experiment |
| T2 | T1 | C | Task enjoyment | full sample | Beyond 2 | robustness |  |  |  |  | 0.073 |  | 0.401 | Table D.1, panel Treatment effects on task enjoyment (System Integration), col Rand. Inference (2), row Beyond 2 |
| T2 | T1 | C | Task enjoyment | full sample | Beyond 2 | robustness |  |  |  |  | 0.073 |  | 1.0 | Table D.1, panel Treatment effects on task enjoyment (System Integration), col Romano-Wolf (5), row Beyond 2 |
| T2 | C |  | Task frustration | full sample | Within | reference |  |  | 0.001 |  |  |  |  | Table A.13, panel System Integration, col Within (3), row Treatment |
| T2 | T1 | C | Task frustration | full sample | Within | supporting |  |  |  |  | -0.567*** | 0.089 |  | Table A.13, panel System Integration, col Within (3), row Treatment |
| T2 | T1 | C | Task frustration | full sample | Within | main | ✓ |  |  |  | -0.568*** | 0.09 |  | Table A.13, panel System Integration, col Within (4), row Treatment |
| T2 | T1 | C | Task frustration | full sample | Within | robustness |  |  |  |  | -0.587*** | 0.096 |  | Table D.8, panel System Integration, col Within (2), row Excluding unmotivated students |
| T2 | T1 | C | Task frustration | full sample | Within | robustness |  |  |  |  | -0.561*** | 0.101 |  | Table D.8, panel System Integration, col Within (2), row Excluding students aware of the research questions |
| T2 | T1 | C | Task frustration | full sample | Within | robustness |  |  |  |  | -0.550*** | 0.091 |  | Table D.8, panel System Integration, col Within (2), row Excluding other specializations |
| T2 | T1 | C | Task frustration | full sample | Within | robustness |  |  |  |  | -0.587*** | 0.094 |  | Table D.8, panel System Integration, col Within (2), row Excluding students who use other internet sources |
| T2 | T1 | C | Task frustration | full sample | Within | robustness |  |  |  |  | -0.721*** | 0.102 |  | Table D.8, panel System Integration, col Within (2), row Excluding students free to leave after the experiment |
| T2 | T1 | C | Task frustration | full sample | Within | robustness |  |  |  |  | -0.568*** |  | <0.001 | Table D.1, panel Treatment effects on frustration (System Integration), col Rand. Inference (2), row Within |
| T2 | T1 | C | Task frustration | full sample | Within | robustness |  |  |  |  | -0.568*** |  | 0.01 | Table D.1, panel Treatment effects on frustration (System Integration), col Romano-Wolf (5), row Within |
| T2 | C |  | Task frustration | full sample | Beyond 1 | reference |  |  | 0.007 |  |  |  |  | Table A.13, panel System Integration, col Beyond 1 (5), row Treatment |
| T2 | T1 | C | Task frustration | full sample | Beyond 1 | supporting |  |  |  |  | -0.121 | 0.098 |  | Table A.13, panel System Integration, col Beyond 1 (5), row Treatment |
| T2 | T1 | C | Task frustration | full sample | Beyond 1 | main | ✓ |  |  |  | -0.098 | 0.098 |  | Table A.13, panel System Integration, col Beyond 1 (6), row Treatment |
| T2 | T1 | C | Task frustration | full sample | Beyond 1 | robustness |  |  |  |  | -0.119 | 0.103 |  | Table D.8, panel System Integration, col Beyond 1 (3), row Excluding unmotivated students |
| T2 | T1 | C | Task frustration | full sample | Beyond 1 | robustness |  |  |  |  | -0.044 | 0.109 |  | Table D.8, panel System Integration, col Beyond 1 (3), row Excluding students aware of the research questions |
| T2 | T1 | C | Task frustration | full sample | Beyond 1 | robustness |  |  |  |  | -0.089 | 0.099 |  | Table D.8, panel System Integration, col Beyond 1 (3), row Excluding other specializations |
| T2 | T1 | C | Task frustration | full sample | Beyond 1 | robustness |  |  |  |  | -0.102 | 0.102 |  | Table D.8, panel System Integration, col Beyond 1 (3), row Excluding students who use other internet sources |
| T2 | T1 | C | Task frustration | full sample | Beyond 1 | robustness |  |  |  |  | -0.076 | 0.111 |  | Table D.8, panel System Integration, col Beyond 1 (3), row Excluding students free to leave after the experiment |
| T2 | T1 | C | Task frustration | full sample | Beyond 1 | robustness |  |  |  |  | -0.098 |  | 0.326 | Table D.1, panel Treatment effects on frustration (System Integration), col Rand. Inference (2), row Beyond 1 |
| T2 | T1 | C | Task frustration | full sample | Beyond 1 | robustness |  |  |  |  | -0.098 |  | 1.0 | Table D.1, panel Treatment effects on frustration (System Integration), col Romano-Wolf (5), row Beyond 1 |
| T2 | C |  | Task frustration | full sample | Beyond 2 | reference |  |  | 0.007 |  |  |  |  | Table A.13, panel System Integration, col Beyond 2 (7), row Treatment |
| T2 | T1 | C | Task frustration | full sample | Beyond 2 | supporting |  |  |  |  | -0.170* | 0.092 |  | Table A.13, panel System Integration, col Beyond 2 (7), row Treatment |
| T2 | T1 | C | Task frustration | full sample | Beyond 2 | main | ✓ |  |  |  | -0.160* | 0.094 |  | Table A.13, panel System Integration, col Beyond 2 (8), row Treatment |
| T2 | T1 | C | Task frustration | full sample | Beyond 2 | robustness |  |  |  |  | -0.141 | 0.102 |  | Table D.8, panel System Integration, col Beyond 2 (4), row Excluding unmotivated students |
| T2 | T1 | C | Task frustration | full sample | Beyond 2 | robustness |  |  |  |  | -0.141 | 0.105 |  | Table D.8, panel System Integration, col Beyond 2 (4), row Excluding students aware of the research questions |
| T2 | T1 | C | Task frustration | full sample | Beyond 2 | robustness |  |  |  |  | -0.147 | 0.095 |  | Table D.8, panel System Integration, col Beyond 2 (4), row Excluding other specializations |
| T2 | T1 | C | Task frustration | full sample | Beyond 2 | robustness |  |  |  |  | -0.182* | 0.097 |  | Table D.8, panel System Integration, col Beyond 2 (4), row Excluding students who use other internet sources |
| T2 | T1 | C | Task frustration | full sample | Beyond 2 | robustness |  |  |  |  | -0.175 | 0.107 |  | Table D.8, panel System Integration, col Beyond 2 (4), row Excluding students free to leave after the experiment |
| T2 | T1 | C | Task frustration | full sample | Beyond 2 | robustness |  |  |  |  | -0.160* |  | 0.087 | Table D.1, panel Treatment effects on frustration (System Integration), col Rand. Inference (2), row Beyond 2 |
| T2 | T1 | C | Task frustration | full sample | Beyond 2 | robustness |  |  |  |  | -0.160* |  | 0.78 | Table D.1, panel Treatment effects on frustration (System Integration), col Romano-Wolf (5), row Beyond 2 |
| T2 | C |  | Task boredom | full sample | Within | reference |  |  | 0.001 |  |  |  |  | Table E.1, panel System Integration, col Within (3), row Treatment |
| T2 | T1 | C | Task boredom | full sample | Within | supporting |  |  |  |  | 0.254*** | 0.089 |  | Table E.1, panel System Integration, col Within (3), row Treatment |
| T2 | T1 | C | Task boredom | full sample | Within | main | ✓ |  |  |  | 0.237*** | 0.091 |  | Table E.1, panel System Integration, col Within (4), row Treatment |
| T2 | C |  | Task boredom | full sample | Beyond 1 | reference |  |  | 0.002 |  |  |  |  | Table E.1, panel System Integration, col Beyond 1 (5), row Treatment |
| T2 | T1 | C | Task boredom | full sample | Beyond 1 | supporting |  |  |  |  | 0.184* | 0.095 |  | Table E.1, panel System Integration, col Beyond 1 (5), row Treatment |
| T2 | T1 | C | Task boredom | full sample | Beyond 1 | main | ✓ |  |  |  | 0.161* | 0.097 |  | Table E.1, panel System Integration, col Beyond 1 (6), row Treatment |
| T2 | C |  | Task boredom | full sample | Beyond 2 | reference |  |  | 0.003 |  |  |  |  | Table E.1, panel System Integration, col Beyond 2 (7), row Treatment |
| T2 | T1 | C | Task boredom | full sample | Beyond 2 | supporting |  |  |  |  | -0.017 | 0.093 |  | Table E.1, panel System Integration, col Beyond 2 (7), row Treatment |
| T2 | T1 | C | Task boredom | full sample | Beyond 2 | main | ✓ |  |  |  | -0.003 | 0.093 |  | Table E.1, panel System Integration, col Beyond 2 (8), row Treatment |
| T3 | C |  | Share of points achieved | full sample | Within | reference |  |  | 0.219 |  |  |  |  | Table A.4, panel Full sample, col Within (3), row Treatment |
| T3 | T1 | C | Share of points achieved | full sample | Within | supporting |  |  |  |  | 0.442*** | 0.021 |  | Table A.4, panel Full sample, col Within (3), row Treatment |
| T3 | T1 | C | Share of points achieved | full sample | Within | main | ✓ |  |  |  | 0.443*** | 0.021 |  | Table A.4, panel Full sample, col Within (4), row Treatment |
| T3 | T1 | C | Share of points achieved | full sample | Within | robustness |  |  |  |  | 0.443*** | 0.021 |  | Table A.3, panel Full Sample Within, col Full Sample Within, row GPT-5.4 mini |
| T3 | T1 | C | Share of points achieved | full sample | Within | robustness |  |  |  |  | 0.448*** | 0.021 |  | Table A.3, panel Full Sample Within, col Full Sample Within, row GPT-5.4 nano |
| T3 | T1 | C | Share of points achieved | full sample | Within | robustness |  |  |  |  | 0.452*** | 0.022 |  | Table A.3, panel Full Sample Within, col Full Sample Within, row Gemini 3.5 flash |
| T3 | T1 | C | Share of points achieved | full sample | Within | robustness |  |  |  |  | 0.454*** | 0.021 |  | Table A.3, panel Full Sample Within, col Full Sample Within, row Gemini 3.5 flash lite |
| T3 | T1 | C | Share of points achieved | full sample | Within | robustness |  |  |  |  | 0.448*** | 0.021 |  | Table A.3, panel Full Sample Within, col Full Sample Within, row Aggregated (mean) |
| T3 | T1 | C | Share of points achieved | full sample | Within | robustness |  |  |  |  | 0.453*** | 0.021 |  | Table A.3, panel Full Sample Within, col Full Sample Within, row Aggregated (median) |
| T3 | C |  | Share of points achieved | full sample | Beyond 1 | reference |  |  | 0.394 |  |  |  |  | Table A.4, panel Full sample, col Beyond 1 (5), row Treatment |
| T3 | T1 | C | Share of points achieved | full sample | Beyond 1 | supporting |  |  |  |  | 0.259*** | 0.022 |  | Table A.4, panel Full sample, col Beyond 1 (5), row Treatment |
| T3 | T1 | C | Share of points achieved | full sample | Beyond 1 | main | ✓ |  |  |  | 0.265*** | 0.02 |  | Table A.4, panel Full sample, col Beyond 1 (6), row Treatment |
| T3 | T1 | C | Share of points achieved | full sample | Beyond 1 | robustness |  |  |  |  | 0.265*** | 0.02 |  | Table A.3, panel Full Sample Beyond 1, col Full Sample Beyond 1, row GPT-5.4 mini |
| T3 | T1 | C | Share of points achieved | full sample | Beyond 1 | robustness |  |  |  |  | 0.282*** | 0.02 |  | Table A.3, panel Full Sample Beyond 1, col Full Sample Beyond 1, row GPT-5.4 nano |
| T3 | T1 | C | Share of points achieved | full sample | Beyond 1 | robustness |  |  |  |  | 0.290*** | 0.021 |  | Table A.3, panel Full Sample Beyond 1, col Full Sample Beyond 1, row Gemini 3.5 flash |
| T3 | T1 | C | Share of points achieved | full sample | Beyond 1 | robustness |  |  |  |  | 0.292*** | 0.021 |  | Table A.3, panel Full Sample Beyond 1, col Full Sample Beyond 1, row Gemini 3.5 flash lite |
| T3 | T1 | C | Share of points achieved | full sample | Beyond 1 | robustness |  |  |  |  | 0.282*** | 0.02 |  | Table A.3, panel Full Sample Beyond 1, col Full Sample Beyond 1, row Aggregated (mean) |
| T3 | T1 | C | Share of points achieved | full sample | Beyond 1 | robustness |  |  |  |  | 0.287*** | 0.02 |  | Table A.3, panel Full Sample Beyond 1, col Full Sample Beyond 1, row Aggregated (median) |
| T3 | C |  | Share of points achieved | full sample | Beyond 2 | reference | ✓ |  | 0.423 |  |  |  |  | Table A.4, panel Full sample, col Beyond 2 (8), row Treatment |
| T3 | T1 | C | Share of points achieved | full sample | Beyond 2 | main | ✓ |  |  |  | 0.306*** | 0.02 | *** | Table A.4, panel Full sample, col Beyond 2 (8), row Treatment |
| T3 | T1 | C | Share of points achieved | full sample | Beyond 2 | supporting |  |  |  |  | 0.298*** | 0.024 | *** | Table A.4, panel Full sample, col Beyond 2 (7), row Treatment |
| T3 | C |  | Points per minute | full sample | Within | reference | ✓ |  | 0.704 |  |  |  |  | Table A.7, panel Full sample, col Within (4), row Treatment |
| T3 | T1 | C | Points per minute | full sample | Within | main | ✓ |  |  |  | 2.742*** | 0.195 | *** | Table A.7, panel Full sample, col Within (4), row Treatment |
| T3 | T1 | C | Points per minute | full sample | Within | supporting |  |  |  |  | 2.824*** | 0.207 | *** | Table A.7, panel Full sample, col Within (3), row Treatment |
| T3 | T1 | C | Points per minute | full sample | Within | robustness |  |  |  |  | 2.742*** | 0.195 | *** | Table A.8, panel Full sample, col Within (4), row Treatment |
| T3 | T1 | C | Points per minute | full sample | Within | robustness |  |  |  |  | 2.824*** | 0.207 | *** | Table A.8, panel Full sample, col Within (3), row Treatment |
| T3 | C |  | Points per minute | full sample | Beyond 1 | reference | ✓ |  | 1.671 |  |  |  |  | Table A.7, panel Full sample, col Beyond 1 (6), row Treatment |
| T3 | T1 | C | Points per minute | full sample | Beyond 1 | main | ✓ |  |  |  | 2.311*** | 0.212 | *** | Table A.7, panel Full sample, col Beyond 1 (6), row Treatment |
| T3 | T1 | C | Points per minute | full sample | Beyond 1 | supporting |  |  |  |  | 2.308*** | 0.221 | *** | Table A.7, panel Full sample, col Beyond 1 (5), row Treatment |
| T3 | T1 | C | Points per minute | full sample | Beyond 1 | robustness |  |  |  |  | 2.305*** | 0.211 | *** | Table A.8, panel Full sample, col Beyond 1 (6), row Treatment |
| T3 | T1 | C | Points per minute | full sample | Beyond 1 | robustness |  |  |  |  | 2.301*** | 0.219 | *** | Table A.8, panel Full sample, col Beyond 1 (5), row Treatment |
| T3 | C |  | Points per minute | full sample | Beyond 2 | reference | ✓ |  | 2.127 |  |  |  |  | Table A.7, panel Full sample, col Beyond 2 (8), row Treatment |
| T3 | T1 | C | Points per minute | full sample | Beyond 2 | main | ✓ |  |  |  | 3.467*** | 0.271 | *** | Table A.7, panel Full sample, col Beyond 2 (8), row Treatment |
| T3 | T1 | C | Points per minute | full sample | Beyond 2 | supporting |  |  |  |  | 3.439*** | 0.283 | *** | Table A.7, panel Full sample, col Beyond 2 (7), row Treatment |
| T3 | T1 | C | Points per minute | full sample | Beyond 2 | robustness |  |  |  |  | 3.425*** | 0.263 | *** | Table A.8, panel Full sample, col Beyond 2 (8), row Treatment |
| T3 | T1 | C | Points per minute | full sample | Beyond 2 | robustness |  |  |  |  | 3.381*** | 0.268 | *** | Table A.8, panel Full sample, col Beyond 2 (7), row Treatment |
| T3 | C |  | Extensive margin: Gave an answer | full sample | Within | reference | ✓ |  | 0.853 |  |  |  |  | Table A.5, panel Full sample, col Within (4), row Treatment |
| T3 | T1 | C | Extensive margin: Gave an answer | full sample | Within | main | ✓ |  |  |  | 0.113*** | 0.022 | *** | Table A.5, panel Full sample, col Within (4), row Treatment |
| T3 | T1 | C | Extensive margin: Gave an answer | full sample | Within | supporting |  |  |  |  | 0.107*** | 0.022 | *** | Table A.5, panel Full sample, col Within (3), row Treatment |
| T3 | C |  | Extensive margin: Gave an answer | full sample | Beyond 1 | reference | ✓ |  | 0.939 |  |  |  |  | Table A.5, panel Full sample, col Beyond 1 (6), row Treatment |
| T3 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 1 | main | ✓ |  |  |  | 0.013 | 0.018 |  | Table A.5, panel Full sample, col Beyond 1 (6), row Treatment |
| T3 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 1 | supporting |  |  |  |  | 0.009 | 0.018 |  | Table A.5, panel Full sample, col Beyond 1 (5), row Treatment |
| T3 | C |  | Extensive margin: Gave an answer | full sample | Beyond 2 | reference | ✓ |  | 0.896 |  |  |  |  | Table A.5, panel Full sample, col Beyond 2 (8), row Treatment |
| T3 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 2 | main | ✓ |  |  |  | 0.060*** | 0.02 | *** | Table A.5, panel Full sample, col Beyond 2 (8), row Treatment |
| T3 | T1 | C | Extensive margin: Gave an answer | full sample | Beyond 2 | supporting |  |  |  |  | 0.058*** | 0.02 | *** | Table A.5, panel Full sample, col Beyond 2 (7), row Treatment |
| T3 | C |  | Intensive margin: Share of points (if answer given) | full sample | Within | reference | ✓ |  | 0.257 |  |  |  |  | Table A.6, panel Full sample, col Within (4), row Treatment |
| T3 | T1 | C | Intensive margin: Share of points (if answer given) | full sample | Within | main | ✓ |  |  |  | 0.432*** | 0.021 | *** | Table A.6, panel Full sample, col Within (4), row Treatment |
| T3 | T1 | C | Intensive margin: Share of points (if answer given) | full sample | Within | supporting |  |  |  |  | 0.432*** | 0.021 | *** | Table A.6, panel Full sample, col Within (3), row Treatment |
| T3 | C |  | Intensive margin: Share of points (if answer given) | full sample | Beyond 1 | reference | ✓ |  | 0.42 |  |  |  |  | Table A.6, panel Full sample, col Beyond 1 (6), row Treatment |
| T3 | T1 | C | Intensive margin: Share of points (if answer given) | full sample | Beyond 1 | main | ✓ |  |  |  | 0.274*** | 0.019 | *** | Table A.6, panel Full sample, col Beyond 1 (6), row Treatment |
| T3 | T1 | C | Intensive margin: Share of points (if answer given) | full sample | Beyond 1 | supporting |  |  |  |  | 0.268*** | 0.02 | *** | Table A.6, panel Full sample, col Beyond 1 (5), row Treatment |
| T3 | C |  | Intensive margin: Share of points (if answer given) | full sample | Beyond 2 | reference | ✓ |  | 0.472 |  |  |  |  | Table A.6, panel Full sample, col Beyond 2 (8), row Treatment |
| T3 | T1 | C | Intensive margin: Share of points (if answer given) | full sample | Beyond 2 | main | ✓ |  |  |  | 0.302*** | 0.019 | *** | Table A.6, panel Full sample, col Beyond 2 (8), row Treatment |
| T3 | T1 | C | Intensive margin: Share of points (if answer given) | full sample | Beyond 2 | supporting |  |  |  |  | 0.284*** | 0.023 | *** | Table A.6, panel Full sample, col Beyond 2 (7), row Treatment |
| T3 | C |  | Comprehension questions answered correctly | full sample | Within | reference | ✓ |  | 0.655 |  |  |  |  | Table A.9, panel Full sample, col Within (4), row Treatment |
| T3 | T1 | C | Comprehension questions answered correctly | full sample | Within | main | ✓ |  |  |  | 0.067*** | 0.022 | *** | Table A.9, panel Full sample, col Within (4), row Treatment |
| T3 | T1 | C | Comprehension questions answered correctly | full sample | Within | supporting |  |  |  |  | 0.061*** | 0.022 | *** | Table A.9, panel Full sample, col Within (3), row Treatment |
| T3 | T1 | C | Comprehension questions answered correctly | full sample | Within | robustness |  |  |  |  | +0.07*** |  | *** | Figure 3, panel Full sample, col Within |
| T3 | C |  | Comprehension questions answered correctly | full sample | Beyond 1 | reference | ✓ |  | 0.646 |  |  |  |  | Table A.9, panel Full sample, col Beyond 1 (6), row Treatment |
| T3 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 1 | main | ✓ |  |  |  | 0.097*** | 0.02 | *** | Table A.9, panel Full sample, col Beyond 1 (6), row Treatment |
| T3 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 1 | supporting |  |  |  |  | 0.086*** | 0.021 | *** | Table A.9, panel Full sample, col Beyond 1 (5), row Treatment |
| T3 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 1 | robustness |  |  |  |  | +0.10*** |  | *** | Figure 3, panel Full sample, col Beyond 1 |
| T3 | C |  | Comprehension questions answered correctly | full sample | Beyond 2 | reference | ✓ |  | 0.698 |  |  |  |  | Table A.9, panel Full sample, col Beyond 2 (8), row Treatment |
| T3 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 2 | main | ✓ |  |  |  | 0.044** | 0.021 | ** | Table A.9, panel Full sample, col Beyond 2 (8), row Treatment |
| T3 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 2 | supporting |  |  |  |  | 0.028 | 0.026 |  | Table A.9, panel Full sample, col Beyond 2 (7), row Treatment |
| T3 | T1 | C | Comprehension questions answered correctly | full sample | Beyond 2 | robustness |  |  |  |  | +0.04** |  | ** | Figure 3, panel Full sample, col Beyond 2 |
| T3 | C |  | Task enjoyment | full sample | Within | reference | ✓ |  | -0.003 |  |  |  |  | Table A.12, panel Full sample, col Within (4), row Treatment |
| T3 | T1 | C | Task enjoyment | full sample | Within | main | ✓ |  |  |  | 0.209*** | 0.075 | *** | Table A.12, panel Full sample, col Within (4), row Treatment |
| T3 | T1 | C | Task enjoyment | full sample | Within | supporting |  |  |  |  | 0.194*** | 0.074 | *** | Table A.12, panel Full sample, col Within (3), row Treatment |
| T3 | C |  | Task enjoyment | full sample | Beyond 1 | reference | ✓ |  | -0.003 |  |  |  |  | Table A.12, panel Full sample, col Beyond 1 (6), row Treatment |
| T3 | T1 | C | Task enjoyment | full sample | Beyond 1 | main | ✓ |  |  |  | -0.044 | 0.073 |  | Table A.12, panel Full sample, col Beyond 1 (6), row Treatment |
| T3 | T1 | C | Task enjoyment | full sample | Beyond 1 | supporting |  |  |  |  | -0.061 | 0.076 |  | Table A.12, panel Full sample, col Beyond 1 (5), row Treatment |
| T3 | C |  | Task enjoyment | full sample | Beyond 2 | reference | ✓ |  | -0.003 |  |  |  |  | Table A.12, panel Full sample, col Beyond 2 (8), row Treatment |
| T3 | T1 | C | Task enjoyment | full sample | Beyond 2 | main | ✓ |  |  |  | 0.172*** | 0.066 | *** | Table A.12, panel Full sample, col Beyond 2 (8), row Treatment |
| T3 | T1 | C | Task enjoyment | full sample | Beyond 2 | supporting |  |  |  |  | 0.157** | 0.076 | ** | Table A.12, panel Full sample, col Beyond 2 (7), row Treatment |
| T3 | C |  | Task frustration | full sample | Within | reference | ✓ |  | 0.001 |  |  |  |  | Table A.13, panel Full sample, col Within (4), row Treatment |
| T3 | T1 | C | Task frustration | full sample | Within | main | ✓ |  |  |  | -0.550*** | 0.076 | *** | Table A.13, panel Full sample, col Within (4), row Treatment |
| T3 | T1 | C | Task frustration | full sample | Within | supporting |  |  |  |  | -0.536*** | 0.077 | *** | Table A.13, panel Full sample, col Within (3), row Treatment |
| T3 | C |  | Task frustration | full sample | Beyond 1 | reference | ✓ |  | 0.005 |  |  |  |  | Table A.13, panel Full sample, col Beyond 1 (6), row Treatment |
| T3 | T1 | C | Task frustration | full sample | Beyond 1 | main | ✓ |  |  |  | -0.151** | 0.075 | ** | Table A.13, panel Full sample, col Beyond 1 (6), row Treatment |
| T3 | T1 | C | Task frustration | full sample | Beyond 1 | supporting |  |  |  |  | -0.141* | 0.079 | * | Table A.13, panel Full sample, col Beyond 1 (5), row Treatment |
| T3 | C |  | Task frustration | full sample | Beyond 2 | reference | ✓ |  | 0.005 |  |  |  |  | Table A.13, panel Full sample, col Beyond 2 (8), row Treatment |
| T3 | T1 | C | Task frustration | full sample | Beyond 2 | main | ✓ |  |  |  | -0.218*** | 0.066 | *** | Table A.13, panel Full sample, col Beyond 2 (8), row Treatment |
| T3 | T1 | C | Task frustration | full sample | Beyond 2 | supporting |  |  |  |  | -0.206*** | 0.076 | *** | Table A.13, panel Full sample, col Beyond 2 (7), row Treatment |
| T3 | C |  | Task boredom | full sample | Within | reference | ✓ |  | 0.001 |  |  |  |  | Table E.1, panel Full sample, col Within (4), row Treatment |
| T3 | T1 | C | Task boredom | full sample | Within | main | ✓ |  |  |  | 0.271*** | 0.077 | *** | Table E.1, panel Full sample, col Within (4), row Treatment |
| T3 | T1 | C | Task boredom | full sample | Within | supporting |  |  |  |  | 0.286*** | 0.076 | *** | Table E.1, panel Full sample, col Within (3), row Treatment |
| T3 | C |  | Task boredom | full sample | Beyond 1 | reference | ✓ |  | 0.002 |  |  |  |  | Table E.1, panel Full sample, col Beyond 1 (6), row Treatment |
| T3 | T1 | C | Task boredom | full sample | Beyond 1 | main | ✓ |  |  |  | 0.182** | 0.081 | ** | Table E.1, panel Full sample, col Beyond 1 (6), row Treatment |
| T3 | T1 | C | Task boredom | full sample | Beyond 1 | supporting |  |  |  |  | 0.211*** | 0.08 | *** | Table E.1, panel Full sample, col Beyond 1 (5), row Treatment |
| T3 | C |  | Task boredom | full sample | Beyond 2 | reference | ✓ |  | 0.002 |  |  |  |  | Table E.1, panel Full sample, col Beyond 2 (8), row Treatment |
| T3 | T1 | C | Task boredom | full sample | Beyond 2 | main | ✓ |  |  |  | 0.099 | 0.079 |  | Table E.1, panel Full sample, col Beyond 2 (8), row Treatment |
| T3 | T1 | C | Task boredom | full sample | Beyond 2 | supporting |  |  |  |  | 0.101 | 0.079 |  | Table E.1, panel Full sample, col Beyond 2 (7), row Treatment |
| T3 | C |  | Share of points achieved | Below-median AI literacy | Within | reference | ✓ |  | 0.223 |  |  |  |  | Table 3, col Within (4), row Treatment (Low AI literacy) |
| T3 | T1 | C | Share of points achieved | Below-median AI literacy | Within | main | ✓ |  |  |  | 0.375*** | 0.032 | *** | Table 3, col Within (4), row Treatment (Low AI literacy) |
| T3 | T1 | C | Share of points achieved | Below-median AI literacy | Within | supporting |  |  |  |  | 0.368*** | 0.032 | *** | Table 3, col Within (3), row Treatment (Low AI literacy) |
| T3 | C |  | Share of points achieved | Below-median AI literacy | Beyond 1 | reference | ✓ |  | 0.395 |  |  |  |  | Table 3, col Beyond 1 (6), row Treatment (Low AI literacy) |
| T3 | T1 | C | Share of points achieved | Below-median AI literacy | Beyond 1 | main | ✓ |  |  |  | 0.254*** | 0.029 | *** | Table 3, col Beyond 1 (6), row Treatment (Low AI literacy) |
| T3 | T1 | C | Share of points achieved | Below-median AI literacy | Beyond 1 | supporting |  |  |  |  | 0.238*** | 0.031 | *** | Table 3, col Beyond 1 (5), row Treatment (Low AI literacy) |
| T3 | C |  | Share of points achieved | Below-median AI literacy | Beyond 2 | reference | ✓ |  | 0.436 |  |  |  |  | Table 3, col Beyond 2 (8), row Treatment (Low AI literacy) |
| T3 | T1 | C | Share of points achieved | Below-median AI literacy | Beyond 2 | main | ✓ |  |  |  | 0.275*** | 0.028 | *** | Table 3, col Beyond 2 (8), row Treatment (Low AI literacy) |
| T3 | T1 | C | Share of points achieved | Below-median AI literacy | Beyond 2 | supporting |  |  |  |  | 0.253*** | 0.034 | *** | Table 3, col Beyond 2 (7), row Treatment (Low AI literacy) |
| T3 | C |  | Share of points achieved | Above-median AI literacy | Within | reference | ✓ |  | 0.213 |  |  |  |  | Table 3, col Within (4), row Treatment (High AI literacy) |
| T3 | T1 | C | Share of points achieved | Above-median AI literacy | Within | main | ✓ |  |  |  | 0.517*** | 0.029 | *** | Table 3, col Within (4), row Treatment (High AI literacy) |
| T3 | T1 | C | Share of points achieved | Above-median AI literacy | Within | supporting |  |  |  |  | 0.515*** | 0.029 | *** | Table 3, col Within (3), row Treatment (High AI literacy) |
| T3 | C |  | Share of points achieved | Above-median AI literacy | Beyond 1 | reference | ✓ |  | 0.394 |  |  |  |  | Table 3, col Beyond 1 (6), row Treatment (High AI literacy) |
| T3 | T1 | C | Share of points achieved | Above-median AI literacy | Beyond 1 | main | ✓ |  |  |  | 0.290*** | 0.029 | *** | Table 3, col Beyond 1 (6), row Treatment (High AI literacy) |
| T3 | T1 | C | Share of points achieved | Above-median AI literacy | Beyond 1 | supporting |  |  |  |  | 0.294*** | 0.03 | *** | Table 3, col Beyond 1 (5), row Treatment (High AI literacy) |
| T3 | C |  | Share of points achieved | Above-median AI literacy | Beyond 2 | reference | ✓ |  | 0.417 |  |  |  |  | Table 3, col Beyond 2 (8), row Treatment (High AI literacy) |
| T3 | T1 | C | Share of points achieved | Above-median AI literacy | Beyond 2 | main | ✓ |  |  |  | 0.344*** | 0.029 | *** | Table 3, col Beyond 2 (8), row Treatment (High AI literacy) |
| T3 | T1 | C | Share of points achieved | Above-median AI literacy | Beyond 2 | supporting |  |  |  |  | 0.351*** | 0.035 | *** | Table 3, col Beyond 2 (7), row Treatment (High AI literacy) |
| T3 | C |  | Share of points achieved | Above-median vs below-median AI literacy | Within | reference | ✓ |  |  |  |  |  |  | Table 3, col Within (4), row Difference |
| T3 | T1 | C | Share of points achieved | Above-median vs below-median AI literacy | Within | main | ✓ |  |  |  | 0.142*** | 0.043 | *** | Table 3, col Within (4), row Difference |
| T3 | T1 | C | Share of points achieved | Above-median vs below-median AI literacy | Within | supporting |  |  |  |  | 0.147*** | 0.043 | *** | Table 3, col Within (3), row Difference |
| T3 | C |  | Share of points achieved | Above-median vs below-median AI literacy | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table 3, col Beyond 1 (6), row Difference |
| T3 | T1 | C | Share of points achieved | Above-median vs below-median AI literacy | Beyond 1 | main | ✓ |  |  |  | 0.036 | 0.041 |  | Table 3, col Beyond 1 (6), row Difference |
| T3 | T1 | C | Share of points achieved | Above-median vs below-median AI literacy | Beyond 1 | supporting |  |  |  |  | 0.055 | 0.043 |  | Table 3, col Beyond 1 (5), row Difference |
| T3 | T1 | C | Share of points achieved | Above-median vs below-median AI literacy | Beyond 2 | robustness |  |  |  |  | 0.098** | 0.048 | ** | Table 3, col Beyond 2 (7), row Difference |
| T3 | C |  | Share of points achieved | Above-median vs below-median AI literacy | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table 3, col Beyond 2 (8), row Difference |
| T3 | T1 | C | Share of points achieved | Above-median vs below-median AI literacy | Beyond 2 | main | ✓ |  |  |  | 0.069* | 0.041 | * | Table 3, col Beyond 2 (8), row Difference |
| T3 | C |  | Share of points achieved | Lower pre-apprenticeship education | Within | reference |  |  | 0.188 |  |  |  |  | Table A.17, col Within (3), row Treatment (No university entrance qualification) |
| T3 | T1 | C | Share of points achieved | Lower pre-apprenticeship education | Within | robustness |  |  |  |  | 0.457*** | 0.037 | *** | Table A.17, col Within (3), row Treatment (No university entrance qualification) |
| T3 | T1 | C | Share of points achieved | Lower pre-apprenticeship education | Within | main | ✓ |  |  |  | 0.463*** | 0.038 | *** | Table A.17, col Within (4), row Treatment (No university entrance qualification) |
| T3 | C |  | Share of points achieved | Lower pre-apprenticeship education | Beyond 1 | reference |  |  | 0.363 |  |  |  |  | Table A.17, col Beyond 1 (5), row Treatment (No university entrance qualification) |
| T3 | T1 | C | Share of points achieved | Lower pre-apprenticeship education | Beyond 1 | robustness |  |  |  |  | 0.320*** | 0.037 | *** | Table A.17, col Beyond 1 (5), row Treatment (No university entrance qualification) |
| T3 | T1 | C | Share of points achieved | Lower pre-apprenticeship education | Beyond 1 | main | ✓ |  |  |  | 0.322*** | 0.036 | *** | Table A.17, col Beyond 1 (6), row Treatment (No university entrance qualification) |
| T3 | C |  | Share of points achieved | Lower pre-apprenticeship education | Beyond 2 | reference |  |  | 0.406 |  |  |  |  | Table A.17, col Beyond 2 (7), row Treatment (No university entrance qualification) |
| T3 | T1 | C | Share of points achieved | Lower pre-apprenticeship education | Beyond 2 | robustness |  |  |  |  | 0.340*** | 0.04 | *** | Table A.17, col Beyond 2 (7), row Treatment (No university entrance qualification) |
| T3 | T1 | C | Share of points achieved | Lower pre-apprenticeship education | Beyond 2 | main | ✓ |  |  |  | 0.343*** | 0.036 | *** | Table A.17, col Beyond 2 (8), row Treatment (No university entrance qualification) |
| T3 | C |  | Share of points achieved | Higher pre-apprenticeship education | Within | reference |  |  | 0.233 |  |  |  |  | Table A.17, col Within (3), row Treatment (University entrance qualification) |
| T3 | T1 | C | Share of points achieved | Higher pre-apprenticeship education | Within | robustness |  |  |  |  | 0.434*** | 0.028 | *** | Table A.17, col Within (3), row Treatment (University entrance qualification) |
| T3 | T1 | C | Share of points achieved | Higher pre-apprenticeship education | Within | main | ✓ |  |  |  | 0.429*** | 0.028 | *** | Table A.17, col Within (4), row Treatment (University entrance qualification) |
| T3 | C |  | Share of points achieved | Higher pre-apprenticeship education | Beyond 1 | reference |  |  | 0.414 |  |  |  |  | Table A.17, col Beyond 1 (5), row Treatment (University entrance qualification) |
| T3 | T1 | C | Share of points achieved | Higher pre-apprenticeship education | Beyond 1 | robustness |  |  |  |  | 0.235*** | 0.028 | *** | Table A.17, col Beyond 1 (5), row Treatment (University entrance qualification) |
| T3 | T1 | C | Share of points achieved | Higher pre-apprenticeship education | Beyond 1 | main | ✓ |  |  |  | 0.243*** | 0.027 | *** | Table A.17, col Beyond 1 (6), row Treatment (University entrance qualification) |
| T3 | C |  | Share of points achieved | Higher pre-apprenticeship education | Beyond 2 | reference |  |  | 0.448 |  |  |  |  | Table A.17, col Beyond 2 (7), row Treatment (University entrance qualification) |
| T3 | T1 | C | Share of points achieved | Higher pre-apprenticeship education | Beyond 2 | robustness |  |  |  |  | 0.280*** | 0.032 | *** | Table A.17, col Beyond 2 (7), row Treatment (University entrance qualification) |
| T3 | T1 | C | Share of points achieved | Higher pre-apprenticeship education | Beyond 2 | main | ✓ |  |  |  | 0.288*** | 0.026 | *** | Table A.17, col Beyond 2 (8), row Treatment (University entrance qualification) |
| T3 | T1 | C | Share of points achieved | Higher vs lower pre-apprenticeship education | Within | robustness |  |  |  |  | -0.023 | 0.047 |  | Table A.17, col Within (3), row Difference |
| T3 | C |  | Share of points achieved | Higher vs lower pre-apprenticeship education | Within | reference | ✓ |  |  |  |  |  |  | Table A.17, col Within (4), row Difference |
| T3 | T1 | C | Share of points achieved | Higher vs lower pre-apprenticeship education | Within | main | ✓ |  |  |  | -0.034 | 0.048 |  | Table A.17, col Within (4), row Difference |
| T3 | T1 | C | Share of points achieved | Higher vs lower pre-apprenticeship education | Beyond 1 | robustness |  |  |  |  | -0.085* | 0.047 | * | Table A.17, col Beyond 1 (5), row Difference |
| T3 | C |  | Share of points achieved | Higher vs lower pre-apprenticeship education | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.17, col Beyond 1 (6), row Difference |
| T3 | T1 | C | Share of points achieved | Higher vs lower pre-apprenticeship education | Beyond 1 | main | ✓ |  |  |  | -0.079* | 0.045 | * | Table A.17, col Beyond 1 (6), row Difference |
| T3 | T1 | C | Share of points achieved | Higher vs lower pre-apprenticeship education | Beyond 2 | robustness |  |  |  |  | -0.060 | 0.051 |  | Table A.17, col Beyond 2 (7), row Difference |
| T3 | C |  | Share of points achieved | Higher vs lower pre-apprenticeship education | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.17, col Beyond 2 (8), row Difference |
| T3 | T1 | C | Share of points achieved | Higher vs lower pre-apprenticeship education | Beyond 2 | main | ✓ |  |  |  | -0.055 | 0.045 |  | Table A.17, col Beyond 2 (8), row Difference |
| T3 | C |  | Points per minute | Below-median AI literacy | Within | reference |  |  | 0.71 |  |  |  |  | Table A.15, col Within (3), row Treatment (Low AI literacy) |
| T3 | T1 | C | Points per minute | Below-median AI literacy | Within | robustness |  |  |  |  | 2.268*** | 0.269 | *** | Table A.15, col Within (3), row Treatment (Low AI literacy) |
| T3 | T1 | C | Points per minute | Below-median AI literacy | Within | main | ✓ |  |  |  | 2.120*** | 0.265 | *** | Table A.15, col Within (4), row Treatment (Low AI literacy) |
| T3 | C |  | Points per minute | Below-median AI literacy | Beyond 1 | reference |  |  | 1.615 |  |  |  |  | Table A.15, col Beyond 1 (5), row Treatment (Low AI literacy) |
| T3 | T1 | C | Points per minute | Below-median AI literacy | Beyond 1 | robustness |  |  |  |  | 1.889*** | 0.277 | *** | Table A.15, col Beyond 1 (5), row Treatment (Low AI literacy) |
| T3 | T1 | C | Points per minute | Below-median AI literacy | Beyond 1 | main | ✓ |  |  |  | 1.909*** | 0.267 | *** | Table A.15, col Beyond 1 (6), row Treatment (Low AI literacy) |
| T3 | C |  | Points per minute | Below-median AI literacy | Beyond 2 | reference |  |  | 2.213 |  |  |  |  | Table A.15, col Beyond 2 (7), row Treatment (Low AI literacy) |
| T3 | T1 | C | Points per minute | Below-median AI literacy | Beyond 2 | robustness |  |  |  |  | 2.797*** | 0.378 | *** | Table A.15, col Beyond 2 (7), row Treatment (Low AI literacy) |
| T3 | T1 | C | Points per minute | Below-median AI literacy | Beyond 2 | main | ✓ |  |  |  | 2.913*** | 0.382 | *** | Table A.15, col Beyond 2 (8), row Treatment (Low AI literacy) |
| T3 | C |  | Points per minute | Above-median AI literacy | Within | reference |  |  | 0.704 |  |  |  |  | Table A.15, col Within (3), row Treatment (High AI literacy) |
| T3 | T1 | C | Points per minute | Above-median AI literacy | Within | robustness |  |  |  |  | 3.436*** | 0.328 | *** | Table A.15, col Within (3), row Treatment (High AI literacy) |
| T3 | T1 | C | Points per minute | Above-median AI literacy | Within | main | ✓ |  |  |  | 3.454*** | 0.318 | *** | Table A.15, col Within (4), row Treatment (High AI literacy) |
| T3 | C |  | Points per minute | Above-median AI literacy | Beyond 1 | reference |  |  | 1.743 |  |  |  |  | Table A.15, col Beyond 1 (5), row Treatment (High AI literacy) |
| T3 | T1 | C | Points per minute | Above-median AI literacy | Beyond 1 | robustness |  |  |  |  | 2.937*** | 0.355 | *** | Table A.15, col Beyond 1 (5), row Treatment (High AI literacy) |
| T3 | T1 | C | Points per minute | Above-median AI literacy | Beyond 1 | main | ✓ |  |  |  | 2.891*** | 0.344 | *** | Table A.15, col Beyond 1 (6), row Treatment (High AI literacy) |
| T3 | C |  | Points per minute | Above-median AI literacy | Beyond 2 | reference |  |  | 2.077 |  |  |  |  | Table A.15, col Beyond 2 (7), row Treatment (High AI literacy) |
| T3 | T1 | C | Points per minute | Above-median AI literacy | Beyond 2 | robustness |  |  |  |  | 4.299*** | 0.437 | *** | Table A.15, col Beyond 2 (7), row Treatment (High AI literacy) |
| T3 | T1 | C | Points per minute | Above-median AI literacy | Beyond 2 | main | ✓ |  |  |  | 4.206*** | 0.408 | *** | Table A.15, col Beyond 2 (8), row Treatment (High AI literacy) |
| T3 | T1 | C | Points per minute | Above-median vs below-median AI literacy | Within | robustness |  |  |  |  | 1.168*** | 0.424 | *** | Table A.15, col Within (3), row Difference |
| T3 | C |  | Points per minute | Above-median vs below-median AI literacy | Within | reference | ✓ |  |  |  |  |  |  | Table A.15, col Within (4), row Difference |
| T3 | T1 | C | Points per minute | Above-median vs below-median AI literacy | Within | main | ✓ |  |  |  | 1.335*** | 0.435 | *** | Table A.15, col Within (4), row Difference |
| T3 | T1 | C | Points per minute | Above-median vs below-median AI literacy | Beyond 1 | robustness |  |  |  |  | 1.048** | 0.451 | ** | Table A.15, col Beyond 1 (5), row Difference |
| T3 | C |  | Points per minute | Above-median vs below-median AI literacy | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.15, col Beyond 1 (6), row Difference |
| T3 | T1 | C | Points per minute | Above-median vs below-median AI literacy | Beyond 1 | main | ✓ |  |  |  | 0.982** | 0.437 | ** | Table A.15, col Beyond 1 (6), row Difference |
| T3 | T1 | C | Points per minute | Above-median vs below-median AI literacy | Beyond 2 | robustness |  |  |  |  | 1.502*** | 0.578 | *** | Table A.15, col Beyond 2 (7), row Difference |
| T3 | C |  | Points per minute | Above-median vs below-median AI literacy | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.15, col Beyond 2 (8), row Difference |
| T3 | T1 | C | Points per minute | Above-median vs below-median AI literacy | Beyond 2 | main | ✓ |  |  |  | 1.293** | 0.563 | ** | Table A.15, col Beyond 2 (8), row Difference |
| T3 | C |  | Comprehension questions answered correctly | Below-median AI literacy | Within | reference |  |  | 0.655 |  |  |  |  | Table A.16, col Within (3), row Treatment (Low AI literacy) |
| T3 | T1 | C | Comprehension questions answered correctly | Below-median AI literacy | Within | robustness |  |  |  |  | 0.051 | 0.033 |  | Table A.16, col Within (3), row Treatment (Low AI literacy) |
| T3 | T1 | C | Comprehension questions answered correctly | Below-median AI literacy | Within | main | ✓ |  |  |  | 0.074** | 0.031 | ** | Table A.16, col Within (4), row Treatment (Low AI literacy) |
| T3 | C |  | Comprehension questions answered correctly | Below-median AI literacy | Beyond 1 | reference |  |  | 0.671 |  |  |  |  | Table A.16, col Beyond 1 (5), row Treatment (Low AI literacy) |
| T3 | T1 | C | Comprehension questions answered correctly | Below-median AI literacy | Beyond 1 | robustness |  |  |  |  | 0.057* | 0.03 | * | Table A.16, col Beyond 1 (5), row Treatment (Low AI literacy) |
| T3 | T1 | C | Comprehension questions answered correctly | Below-median AI literacy | Beyond 1 | main | ✓ |  |  |  | 0.072** | 0.028 | ** | Table A.16, col Beyond 1 (6), row Treatment (Low AI literacy) |
| T3 | C |  | Comprehension questions answered correctly | Below-median AI literacy | Beyond 2 | reference |  |  | 0.718 |  |  |  |  | Table A.16, col Beyond 2 (7), row Treatment (Low AI literacy) |
| T3 | T1 | C | Comprehension questions answered correctly | Below-median AI literacy | Beyond 2 | robustness |  |  |  |  | -0.003 | 0.037 |  | Table A.16, col Beyond 2 (7), row Treatment (Low AI literacy) |
| T3 | T1 | C | Comprehension questions answered correctly | Below-median AI literacy | Beyond 2 | main | ✓ |  |  |  | 0.044 | 0.03 |  | Table A.16, col Beyond 2 (8), row Treatment (Low AI literacy) |
| T3 | C |  | Comprehension questions answered correctly | Above-median AI literacy | Within | reference |  |  | 0.652 |  |  |  |  | Table A.16, col Within (3), row Treatment (High AI literacy) |
| T3 | T1 | C | Comprehension questions answered correctly | Above-median AI literacy | Within | robustness |  |  |  |  | 0.069** | 0.032 | ** | Table A.16, col Within (3), row Treatment (High AI literacy) |
| T3 | T1 | C | Comprehension questions answered correctly | Above-median AI literacy | Within | main | ✓ |  |  |  | 0.064** | 0.032 | ** | Table A.16, col Within (4), row Treatment (High AI literacy) |
| T3 | C |  | Comprehension questions answered correctly | Above-median AI literacy | Beyond 1 | reference |  |  | 0.626 |  |  |  |  | Table A.16, col Beyond 1 (5), row Treatment (High AI literacy) |
| T3 | T1 | C | Comprehension questions answered correctly | Above-median AI literacy | Beyond 1 | robustness |  |  |  |  | 0.111*** | 0.032 | *** | Table A.16, col Beyond 1 (5), row Treatment (High AI literacy) |
| T3 | T1 | C | Comprehension questions answered correctly | Above-median AI literacy | Beyond 1 | main | ✓ |  |  |  | 0.111*** | 0.029 | *** | Table A.16, col Beyond 1 (6), row Treatment (High AI literacy) |
| T3 | C |  | Comprehension questions answered correctly | Above-median AI literacy | Beyond 2 | reference |  |  | 0.684 |  |  |  |  | Table A.16, col Beyond 2 (7), row Treatment (High AI literacy) |
| T3 | T1 | C | Comprehension questions answered correctly | Above-median AI literacy | Beyond 2 | robustness |  |  |  |  | 0.064* | 0.037 | * | Table A.16, col Beyond 2 (7), row Treatment (High AI literacy) |
| T3 | T1 | C | Comprehension questions answered correctly | Above-median AI literacy | Beyond 2 | main | ✓ |  |  |  | 0.045 | 0.029 |  | Table A.16, col Beyond 2 (8), row Treatment (High AI literacy) |
| T3 | T1 | C | Comprehension questions answered correctly | Above-median vs below-median AI literacy | Within | robustness |  |  |  |  | 0.018 | 0.046 |  | Table A.16, col Within (3), row Difference |
| T3 | C |  | Comprehension questions answered correctly | Above-median vs below-median AI literacy | Within | reference | ✓ |  |  |  |  |  |  | Table A.16, col Within (4), row Difference |
| T3 | T1 | C | Comprehension questions answered correctly | Above-median vs below-median AI literacy | Within | main | ✓ |  |  |  | -0.010 | 0.044 |  | Table A.16, col Within (4), row Difference |
| T3 | T1 | C | Comprehension questions answered correctly | Above-median vs below-median AI literacy | Beyond 1 | robustness |  |  |  |  | 0.054 | 0.044 |  | Table A.16, col Beyond 1 (5), row Difference |
| T3 | C |  | Comprehension questions answered correctly | Above-median vs below-median AI literacy | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.16, col Beyond 1 (6), row Difference |
| T3 | T1 | C | Comprehension questions answered correctly | Above-median vs below-median AI literacy | Beyond 1 | main | ✓ |  |  |  | 0.039 | 0.04 |  | Table A.16, col Beyond 1 (6), row Difference |
| T3 | T1 | C | Comprehension questions answered correctly | Above-median vs below-median AI literacy | Beyond 2 | robustness |  |  |  |  | 0.067 | 0.053 |  | Table A.16, col Beyond 2 (7), row Difference |
| T3 | C |  | Comprehension questions answered correctly | Above-median vs below-median AI literacy | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.16, col Beyond 2 (8), row Difference |
| T3 | T1 | C | Comprehension questions answered correctly | Above-median vs below-median AI literacy | Beyond 2 | main | ✓ |  |  |  | 0.001 | 0.041 |  | Table A.16, col Beyond 2 (8), row Difference |
| T3 | C |  | Points per minute | Lower pre-apprenticeship education | Within | reference |  |  | 0.651 |  |  |  |  | Table A.19, col Within (3), row Treatment (No university entrance qualification) |
| T3 | T1 | C | Points per minute | Lower pre-apprenticeship education | Within | robustness |  |  |  |  | 2.933*** | 0.373 | *** | Table A.19, col Within (3), row Treatment (No university entrance qualification) |
| T3 | T1 | C | Points per minute | Lower pre-apprenticeship education | Within | main | ✓ |  |  |  | 2.815*** | 0.366 | *** | Table A.19, col Within (4), row Treatment (No university entrance qualification) |
| T3 | C |  | Points per minute | Lower pre-apprenticeship education | Beyond 1 | reference |  |  | 1.666 |  |  |  |  | Table A.19, col Beyond 1 (5), row Treatment (No university entrance qualification) |
| T3 | T1 | C | Points per minute | Lower pre-apprenticeship education | Beyond 1 | robustness |  |  |  |  | 2.750*** | 0.371 | *** | Table A.19, col Beyond 1 (5), row Treatment (No university entrance qualification) |
| T3 | T1 | C | Points per minute | Lower pre-apprenticeship education | Beyond 1 | main | ✓ |  |  |  | 2.656*** | 0.369 | *** | Table A.19, col Beyond 1 (6), row Treatment (No university entrance qualification) |
| T3 | C |  | Points per minute | Lower pre-apprenticeship education | Beyond 2 | reference |  |  | 2.249 |  |  |  |  | Table A.19, col Beyond 2 (7), row Treatment (No university entrance qualification) |
| T3 | T1 | C | Points per minute | Lower pre-apprenticeship education | Beyond 2 | robustness |  |  |  |  | 4.161*** | 0.51 | *** | Table A.19, col Beyond 2 (7), row Treatment (No university entrance qualification) |
| T3 | T1 | C | Points per minute | Lower pre-apprenticeship education | Beyond 2 | main | ✓ |  |  |  | 4.127*** | 0.525 | *** | Table A.19, col Beyond 2 (8), row Treatment (No university entrance qualification) |
| T3 | C |  | Points per minute | Higher pre-apprenticeship education | Within | reference |  |  | 0.731 |  |  |  |  | Table A.19, col Within (3), row Treatment (University entrance qualification) |
| T3 | T1 | C | Points per minute | Higher pre-apprenticeship education | Within | robustness |  |  |  |  | 2.839*** | 0.275 | *** | Table A.19, col Within (3), row Treatment (University entrance qualification) |
| T3 | T1 | C | Points per minute | Higher pre-apprenticeship education | Within | main | ✓ |  |  |  | 2.734*** | 0.261 | *** | Table A.19, col Within (4), row Treatment (University entrance qualification) |
| T3 | C |  | Points per minute | Higher pre-apprenticeship education | Beyond 1 | reference |  |  | 1.703 |  |  |  |  | Table A.19, col Beyond 1 (5), row Treatment (University entrance qualification) |
| T3 | T1 | C | Points per minute | Higher pre-apprenticeship education | Beyond 1 | robustness |  |  |  |  | 2.325*** | 0.306 | *** | Table A.19, col Beyond 1 (5), row Treatment (University entrance qualification) |
| T3 | T1 | C | Points per minute | Higher pre-apprenticeship education | Beyond 1 | main | ✓ |  |  |  | 2.377*** | 0.305 | *** | Table A.19, col Beyond 1 (6), row Treatment (University entrance qualification) |
| T3 | C |  | Points per minute | Higher pre-apprenticeship education | Beyond 2 | reference |  |  | 2.146 |  |  |  |  | Table A.19, col Beyond 2 (7), row Treatment (University entrance qualification) |
| T3 | T1 | C | Points per minute | Higher pre-apprenticeship education | Beyond 2 | robustness |  |  |  |  | 3.295*** | 0.376 | *** | Table A.19, col Beyond 2 (7), row Treatment (University entrance qualification) |
| T3 | T1 | C | Points per minute | Higher pre-apprenticeship education | Beyond 2 | main | ✓ |  |  |  | 3.367*** | 0.376 | *** | Table A.19, col Beyond 2 (8), row Treatment (University entrance qualification) |
| T3 | T1 | C | Points per minute | Higher vs lower pre-apprenticeship education | Within | robustness |  |  |  |  | -0.094 | 0.463 |  | Table A.19, col Within (3), row Difference |
| T3 | C |  | Points per minute | Higher vs lower pre-apprenticeship education | Within | reference | ✓ |  |  |  |  |  |  | Table A.19, col Within (4), row Difference |
| T3 | T1 | C | Points per minute | Higher vs lower pre-apprenticeship education | Within | main | ✓ |  |  |  | -0.081 | 0.47 |  | Table A.19, col Within (4), row Difference |
| T3 | T1 | C | Points per minute | Higher vs lower pre-apprenticeship education | Beyond 1 | robustness |  |  |  |  | -0.426 | 0.481 |  | Table A.19, col Beyond 1 (5), row Difference |
| T3 | C |  | Points per minute | Higher vs lower pre-apprenticeship education | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.19, col Beyond 1 (6), row Difference |
| T3 | T1 | C | Points per minute | Higher vs lower pre-apprenticeship education | Beyond 1 | main | ✓ |  |  |  | -0.279 | 0.49 |  | Table A.19, col Beyond 1 (6), row Difference |
| T3 | T1 | C | Points per minute | Higher vs lower pre-apprenticeship education | Beyond 2 | robustness |  |  |  |  | -0.866 | 0.634 |  | Table A.19, col Beyond 2 (7), row Difference |
| T3 | C |  | Points per minute | Higher vs lower pre-apprenticeship education | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.19, col Beyond 2 (8), row Difference |
| T3 | T1 | C | Points per minute | Higher vs lower pre-apprenticeship education | Beyond 2 | main | ✓ |  |  |  | -0.761 | 0.673 |  | Table A.19, col Beyond 2 (8), row Difference |
| T3 | C |  | Comprehension questions answered correctly | Lower pre-apprenticeship education | Within | reference |  |  | 0.601 |  |  |  |  | Table A.20, col Within (3), row Treatment (No university entrance qualification) |
| T3 | T1 | C | Comprehension questions answered correctly | Lower pre-apprenticeship education | Within | robustness |  |  |  |  | 0.069 | 0.042 |  | Table A.20, col Within (3), row Treatment (No university entrance qualification) |
| T3 | T1 | C | Comprehension questions answered correctly | Lower pre-apprenticeship education | Within | main | ✓ |  |  |  | 0.111*** | 0.042 | *** | Table A.20, col Within (4), row Treatment (No university entrance qualification) |
| T3 | C |  | Comprehension questions answered correctly | Lower pre-apprenticeship education | Beyond 1 | reference |  |  | 0.649 |  |  |  |  | Table A.20, col Beyond 1 (5), row Treatment (No university entrance qualification) |
| T3 | T1 | C | Comprehension questions answered correctly | Lower pre-apprenticeship education | Beyond 1 | robustness |  |  |  |  | 0.093** | 0.037 | ** | Table A.20, col Beyond 1 (5), row Treatment (No university entrance qualification) |
| T3 | T1 | C | Comprehension questions answered correctly | Lower pre-apprenticeship education | Beyond 1 | main | ✓ |  |  |  | 0.103*** | 0.035 | *** | Table A.20, col Beyond 1 (6), row Treatment (No university entrance qualification) |
| T3 | C |  | Comprehension questions answered correctly | Lower pre-apprenticeship education | Beyond 2 | reference |  |  | 0.716 |  |  |  |  | Table A.20, col Beyond 2 (7), row Treatment (No university entrance qualification) |
| T3 | T1 | C | Comprehension questions answered correctly | Lower pre-apprenticeship education | Beyond 2 | robustness |  |  |  |  | 0.005 | 0.043 |  | Table A.20, col Beyond 2 (7), row Treatment (No university entrance qualification) |
| T3 | T1 | C | Comprehension questions answered correctly | Lower pre-apprenticeship education | Beyond 2 | main | ✓ |  |  |  | 0.014 | 0.037 |  | Table A.20, col Beyond 2 (8), row Treatment (No university entrance qualification) |
| T3 | C |  | Comprehension questions answered correctly | Higher pre-apprenticeship education | Within | reference | ✓ |  | 0.668 |  |  |  |  | Table A.20, col Within (4), row Treatment (University entrance qualification) |
| T3 | T1 | C | Comprehension questions answered correctly | Higher pre-apprenticeship education | Within | main | ✓ |  |  |  | 0.060** | 0.028 | ** | Table A.20, col Within (4), row Treatment (University entrance qualification) |
| T3 | T1 | C | Comprehension questions answered correctly | Higher pre-apprenticeship education | Within | supporting |  |  |  |  | 0.063** | 0.028 | ** | Table A.20, col Within (3), row Treatment (University entrance qualification) |
| T3 | C |  | Comprehension questions answered correctly | Higher pre-apprenticeship education | Beyond 1 | reference | ✓ |  | 0.654 |  |  |  |  | Table A.20, col Beyond 1 (6), row Treatment (University entrance qualification) |
| T3 | T1 | C | Comprehension questions answered correctly | Higher pre-apprenticeship education | Beyond 1 | main | ✓ |  |  |  | 0.084*** | 0.027 | *** | Table A.20, col Beyond 1 (6), row Treatment (University entrance qualification) |
| T3 | T1 | C | Comprehension questions answered correctly | Higher pre-apprenticeship education | Beyond 1 | supporting |  |  |  |  | 0.074*** | 0.028 | *** | Table A.20, col Beyond 1 (5), row Treatment (University entrance qualification) |
| T3 | C |  | Comprehension questions answered correctly | Higher pre-apprenticeship education | Beyond 2 | reference | ✓ |  | 0.697 |  |  |  |  | Table A.20, col Beyond 2 (8), row Treatment (University entrance qualification) |
| T3 | T1 | C | Comprehension questions answered correctly | Higher pre-apprenticeship education | Beyond 2 | main | ✓ |  |  |  | 0.055** | 0.027 | ** | Table A.20, col Beyond 2 (8), row Treatment (University entrance qualification) |
| T3 | T1 | C | Comprehension questions answered correctly | Higher pre-apprenticeship education | Beyond 2 | supporting |  |  |  |  | 0.036 | 0.035 |  | Table A.20, col Beyond 2 (7), row Treatment (University entrance qualification) |
| T3 | C |  | Comprehension questions answered correctly | Higher vs lower pre-apprenticeship education | Within | reference | ✓ |  |  |  |  |  |  | Table A.20, col Within (4), row Difference |
| T3 | T1 | C | Comprehension questions answered correctly | Higher vs lower pre-apprenticeship education | Within | main | ✓ |  |  |  | -0.051 | 0.051 |  | Table A.20, col Within (4), row Difference |
| T3 | T1 | C | Comprehension questions answered correctly | Higher vs lower pre-apprenticeship education | Within | supporting |  |  |  |  | -0.006 | 0.051 |  | Table A.20, col Within (3), row Difference |
| T3 | C |  | Comprehension questions answered correctly | Higher vs lower pre-apprenticeship education | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.20, col Beyond 1 (6), row Difference |
| T3 | T1 | C | Comprehension questions answered correctly | Higher vs lower pre-apprenticeship education | Beyond 1 | main | ✓ |  |  |  | -0.019 | 0.044 |  | Table A.20, col Beyond 1 (6), row Difference |
| T3 | T1 | C | Comprehension questions answered correctly | Higher vs lower pre-apprenticeship education | Beyond 1 | supporting |  |  |  |  | -0.019 | 0.046 |  | Table A.20, col Beyond 1 (5), row Difference |
| T3 | C |  | Comprehension questions answered correctly | Higher vs lower pre-apprenticeship education | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.20, col Beyond 2 (8), row Difference |
| T3 | T1 | C | Comprehension questions answered correctly | Higher vs lower pre-apprenticeship education | Beyond 2 | main | ✓ |  |  |  | 0.041 | 0.046 |  | Table A.20, col Beyond 2 (8), row Difference |
| T3 | T1 | C | Comprehension questions answered correctly | Higher vs lower pre-apprenticeship education | Beyond 2 | supporting |  |  |  |  | 0.032 | 0.055 |  | Table A.20, col Beyond 2 (7), row Difference |
| T3 | C |  | Share of points achieved | Below-median: I understand how ChatGPT generates answers | Within | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I understand how ChatGPT generates answers., col Within (4), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I understand how ChatGPT generates answers | Within | main | ✓ |  |  |  | 0.442*** | 0.022 | *** | Table A.14, panel I understand how ChatGPT generates answers., col Within (4), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I understand how ChatGPT generates answers | Within | supporting |  |  |  |  | 0.439*** | 0.022 | *** | Table A.14, panel I understand how ChatGPT generates answers., col Within (3), row Treatment (Below Median) |
| T3 | C |  | Share of points achieved | Below-median: I understand how ChatGPT generates answers | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 1 (6), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I understand how ChatGPT generates answers | Beyond 1 | main | ✓ |  |  |  | 0.269*** | 0.02 | *** | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 1 (6), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I understand how ChatGPT generates answers | Beyond 1 | supporting |  |  |  |  | 0.263*** | 0.022 | *** | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 1 (5), row Treatment (Below Median) |
| T3 | C |  | Share of points achieved | Below-median: I understand how ChatGPT generates answers | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 2 (8), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I understand how ChatGPT generates answers | Beyond 2 | main | ✓ |  |  |  | 0.307*** | 0.02 | *** | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 2 (8), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I understand how ChatGPT generates answers | Beyond 2 | supporting |  |  |  |  | 0.300*** | 0.024 | *** | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 2 (7), row Treatment (Below Median) |
| T3 | C |  | Share of points achieved | Above-median: I understand how ChatGPT generates answers | Within | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I understand how ChatGPT generates answers., col Within (4), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I understand how ChatGPT generates answers | Within | main | ✓ |  |  |  | 0.473*** | 0.029 | *** | Table A.14, panel I understand how ChatGPT generates answers., col Within (4), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I understand how ChatGPT generates answers | Within | supporting |  |  |  |  | 0.474*** | 0.03 | *** | Table A.14, panel I understand how ChatGPT generates answers., col Within (3), row Treatment (Above Median) |
| T3 | C |  | Share of points achieved | Above-median: I understand how ChatGPT generates answers | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 1 (6), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I understand how ChatGPT generates answers | Beyond 1 | main | ✓ |  |  |  | 0.284*** | 0.029 | *** | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 1 (6), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I understand how ChatGPT generates answers | Beyond 1 | supporting |  |  |  |  | 0.278*** | 0.031 | *** | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 1 (5), row Treatment (Above Median) |
| T3 | C |  | Share of points achieved | Above-median: I understand how ChatGPT generates answers | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 2 (8), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I understand how ChatGPT generates answers | Beyond 2 | main | ✓ |  |  |  | 0.310*** | 0.029 | *** | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 2 (8), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I understand how ChatGPT generates answers | Beyond 2 | supporting |  |  |  |  | 0.313*** | 0.035 | *** | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 2 (7), row Treatment (Above Median) |
| T3 | C |  | Share of points achieved | Above vs below median: I understand how ChatGPT generates answers | Within | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I understand how ChatGPT generates answers., col Within (4), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I understand how ChatGPT generates answers | Within | main | ✓ |  |  |  | 0.030 | 0.022 |  | Table A.14, panel I understand how ChatGPT generates answers., col Within (4), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I understand how ChatGPT generates answers | Within | supporting |  |  |  |  | 0.035 | 0.022 |  | Table A.14, panel I understand how ChatGPT generates answers., col Within (3), row Difference |
| T3 | C |  | Share of points achieved | Above vs below median: I understand how ChatGPT generates answers | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 1 (6), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I understand how ChatGPT generates answers | Beyond 1 | main | ✓ |  |  |  | 0.015 | 0.021 |  | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 1 (6), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I understand how ChatGPT generates answers | Beyond 1 | supporting |  |  |  |  | 0.014 | 0.023 |  | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 1 (5), row Difference |
| T3 | C |  | Share of points achieved | Above vs below median: I understand how ChatGPT generates answers | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 2 (8), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I understand how ChatGPT generates answers | Beyond 2 | main | ✓ |  |  |  | 0.003 | 0.021 |  | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 2 (8), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I understand how ChatGPT generates answers | Beyond 2 | supporting |  |  |  |  | 0.013 | 0.023 |  | Table A.14, panel I understand how ChatGPT generates answers., col Beyond 2 (7), row Difference |
| T3 | C |  | Share of points achieved | Below-median: I can identify errors in ChatGPT’s responses | Within | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can identify errors in ChatGPT’s responses., col Within (4), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can identify errors in ChatGPT’s responses | Within | main | ✓ |  |  |  | 0.443*** | 0.022 | *** | Table A.14, panel I can identify errors in ChatGPT’s responses., col Within (4), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can identify errors in ChatGPT’s responses | Within | supporting |  |  |  |  | 0.440*** | 0.022 | *** | Table A.14, panel I can identify errors in ChatGPT’s responses., col Within (3), row Treatment (Below Median) |
| T3 | C |  | Share of points achieved | Below-median: I can identify errors in ChatGPT’s responses | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 1 (6), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can identify errors in ChatGPT’s responses | Beyond 1 | main | ✓ |  |  |  | 0.273*** | 0.02 | *** | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 1 (6), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can identify errors in ChatGPT’s responses | Beyond 1 | supporting |  |  |  |  | 0.265*** | 0.022 | *** | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 1 (5), row Treatment (Below Median) |
| T3 | C |  | Share of points achieved | Below-median: I can identify errors in ChatGPT’s responses | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 2 (8), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can identify errors in ChatGPT’s responses | Beyond 2 | main | ✓ |  |  |  | 0.309*** | 0.02 | *** | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 2 (8), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can identify errors in ChatGPT’s responses | Beyond 2 | supporting |  |  |  |  | 0.301*** | 0.024 | *** | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 2 (7), row Treatment (Below Median) |
| T3 | C |  | Share of points achieved | Above-median: I can identify errors in ChatGPT’s responses | Within | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can identify errors in ChatGPT’s responses., col Within (4), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can identify errors in ChatGPT’s responses | Within | main | ✓ |  |  |  | 0.455*** | 0.031 | *** | Table A.14, panel I can identify errors in ChatGPT’s responses., col Within (4), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can identify errors in ChatGPT’s responses | Within | supporting |  |  |  |  | 0.459*** | 0.031 | *** | Table A.14, panel I can identify errors in ChatGPT’s responses., col Within (3), row Treatment (Above Median) |
| T3 | C |  | Share of points achieved | Above-median: I can identify errors in ChatGPT’s responses | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 1 (6), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can identify errors in ChatGPT’s responses | Beyond 1 | main | ✓ |  |  |  | 0.200*** | 0.029 | *** | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 1 (6), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can identify errors in ChatGPT’s responses | Beyond 1 | supporting |  |  |  |  | 0.205*** | 0.03 | *** | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 1 (5), row Treatment (Above Median) |
| T3 | C |  | Share of points achieved | Above-median: I can identify errors in ChatGPT’s responses | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 2 (8), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can identify errors in ChatGPT’s responses | Beyond 2 | main | ✓ |  |  |  | 0.305*** | 0.03 | *** | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 2 (8), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can identify errors in ChatGPT’s responses | Beyond 2 | supporting |  |  |  |  | 0.316*** | 0.036 | *** | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 2 (7), row Treatment (Above Median) |
| T3 | C |  | Share of points achieved | Above vs below median: I can identify errors in ChatGPT’s responses | Within | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can identify errors in ChatGPT’s responses., col Within (4), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can identify errors in ChatGPT’s responses | Within | main | ✓ |  |  |  | 0.012 | 0.025 |  | Table A.14, panel I can identify errors in ChatGPT’s responses., col Within (4), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can identify errors in ChatGPT’s responses | Within | supporting |  |  |  |  | 0.020 | 0.024 |  | Table A.14, panel I can identify errors in ChatGPT’s responses., col Within (3), row Difference |
| T3 | C |  | Share of points achieved | Above vs below median: I can identify errors in ChatGPT’s responses | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 1 (6), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can identify errors in ChatGPT’s responses | Beyond 1 | main | ✓ |  |  |  | -0.073*** | 0.02 | *** | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 1 (6), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can identify errors in ChatGPT’s responses | Beyond 1 | supporting |  |  |  |  | -0.060*** | 0.021 | *** | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 1 (5), row Difference |
| T3 | C |  | Share of points achieved | Above vs below median: I can identify errors in ChatGPT’s responses | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 2 (8), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can identify errors in ChatGPT’s responses | Beyond 2 | main | ✓ |  |  |  | -0.004 | 0.021 |  | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 2 (8), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can identify errors in ChatGPT’s responses | Beyond 2 | supporting |  |  |  |  | 0.014 | 0.025 |  | Table A.14, panel I can identify errors in ChatGPT’s responses., col Beyond 2 (7), row Difference |
| T3 | C |  | Share of points achieved | Below-median: I can formulate appropriate and effective questions | Within | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Within (4), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can formulate appropriate and effective questions | Within | main | ✓ |  |  |  | 0.443*** | 0.021 | *** | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Within (4), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can formulate appropriate and effective questions | Within | supporting |  |  |  |  | 0.439*** | 0.022 | *** | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Within (3), row Treatment (Below Median) |
| T3 | C |  | Share of points achieved | Below-median: I can formulate appropriate and effective questions | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 1 (6), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can formulate appropriate and effective questions | Beyond 1 | main | ✓ |  |  |  | 0.271*** | 0.02 | *** | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 1 (6), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can formulate appropriate and effective questions | Beyond 1 | supporting |  |  |  |  | 0.264*** | 0.022 | *** | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 1 (5), row Treatment (Below Median) |
| T3 | C |  | Share of points achieved | Below-median: I can formulate appropriate and effective questions | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 2 (8), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can formulate appropriate and effective questions | Beyond 2 | main | ✓ |  |  |  | 0.308*** | 0.02 | *** | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 2 (8), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can formulate appropriate and effective questions | Beyond 2 | supporting |  |  |  |  | 0.301*** | 0.024 | *** | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 2 (7), row Treatment (Below Median) |
| T3 | C |  | Share of points achieved | Above-median: I can formulate appropriate and effective questions | Within | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Within (4), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can formulate appropriate and effective questions | Within | main | ✓ |  |  |  | 0.498*** | 0.03 | *** | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Within (4), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can formulate appropriate and effective questions | Within | supporting |  |  |  |  | 0.500*** | 0.03 | *** | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Within (3), row Treatment (Above Median) |
| T3 | C |  | Share of points achieved | Above-median: I can formulate appropriate and effective questions | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 1 (6), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can formulate appropriate and effective questions | Beyond 1 | main | ✓ |  |  |  | 0.279*** | 0.029 | *** | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 1 (6), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can formulate appropriate and effective questions | Beyond 1 | supporting |  |  |  |  | 0.291*** | 0.03 | *** | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 1 (5), row Treatment (Above Median) |
| T3 | C |  | Share of points achieved | Above-median: I can formulate appropriate and effective questions | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 2 (8), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can formulate appropriate and effective questions | Beyond 2 | main | ✓ |  |  |  | 0.335*** | 0.03 | *** | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 2 (8), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can formulate appropriate and effective questions | Beyond 2 | supporting |  |  |  |  | 0.350*** | 0.035 | *** | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 2 (7), row Treatment (Above Median) |
| T3 | C |  | Share of points achieved | Above vs below median: I can formulate appropriate and effective questions | Within | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Within (4), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can formulate appropriate and effective questions | Within | main | ✓ |  |  |  | 0.055** | 0.023 | ** | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Within (4), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can formulate appropriate and effective questions | Within | supporting |  |  |  |  | 0.061*** | 0.023 | *** | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Within (3), row Difference |
| T3 | C |  | Share of points achieved | Above vs below median: I can formulate appropriate and effective questions | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 1 (6), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can formulate appropriate and effective questions | Beyond 1 | main | ✓ |  |  |  | 0.008 | 0.02 |  | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 1 (6), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can formulate appropriate and effective questions | Beyond 1 | supporting |  |  |  |  | 0.027 | 0.022 |  | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 1 (5), row Difference |
| T3 | C |  | Share of points achieved | Above vs below median: I can formulate appropriate and effective questions | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 2 (8), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can formulate appropriate and effective questions | Beyond 2 | main | ✓ |  |  |  | 0.026 | 0.022 |  | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 2 (8), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can formulate appropriate and effective questions | Beyond 2 | supporting |  |  |  |  | 0.050* | 0.025 | * | Table A.14, panel I can formulate appropriate and effective questions for ChatGPT., col Beyond 2 (7), row Difference |
| T3 | C |  | Share of points achieved | Below-median: I can use ChatGPT to support my decision-making process | Within | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to support my decision-making process., col Within (4), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can use ChatGPT to support my decision-making process | Within | main | ✓ |  |  |  | 0.439*** | 0.022 | *** | Table A.14, panel I can use ChatGPT to support my decision-making process., col Within (4), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can use ChatGPT to support my decision-making process | Within | supporting |  |  |  |  | 0.436*** | 0.022 | *** | Table A.14, panel I can use ChatGPT to support my decision-making process., col Within (3), row Treatment (Below Median) |
| T3 | C |  | Share of points achieved | Below-median: I can use ChatGPT to support my decision-making process | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 1 (6), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can use ChatGPT to support my decision-making process | Beyond 1 | main | ✓ |  |  |  | 0.267*** | 0.02 | *** | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 1 (6), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can use ChatGPT to support my decision-making process | Beyond 1 | supporting |  |  |  |  | 0.262*** | 0.021 | *** | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 1 (5), row Treatment (Below Median) |
| T3 | C |  | Share of points achieved | Below-median: I can use ChatGPT to support my decision-making process | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 2 (8), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can use ChatGPT to support my decision-making process | Beyond 2 | main | ✓ |  |  |  | 0.304*** | 0.02 | *** | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 2 (8), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can use ChatGPT to support my decision-making process | Beyond 2 | supporting |  |  |  |  | 0.298*** | 0.024 | *** | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 2 (7), row Treatment (Below Median) |
| T3 | C |  | Share of points achieved | Above-median: I can use ChatGPT to support my decision-making process | Within | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to support my decision-making process., col Within (4), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can use ChatGPT to support my decision-making process | Within | main | ✓ |  |  |  | 0.509*** | 0.03 | *** | Table A.14, panel I can use ChatGPT to support my decision-making process., col Within (4), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can use ChatGPT to support my decision-making process | Within | supporting |  |  |  |  | 0.508*** | 0.029 | *** | Table A.14, panel I can use ChatGPT to support my decision-making process., col Within (3), row Treatment (Above Median) |
| T3 | C |  | Share of points achieved | Above-median: I can use ChatGPT to support my decision-making process | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 1 (6), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can use ChatGPT to support my decision-making process | Beyond 1 | main | ✓ |  |  |  | 0.307*** | 0.029 | *** | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 1 (6), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can use ChatGPT to support my decision-making process | Beyond 1 | supporting |  |  |  |  | 0.314*** | 0.03 | *** | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 1 (5), row Treatment (Above Median) |
| T3 | C |  | Share of points achieved | Above-median: I can use ChatGPT to support my decision-making process | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 2 (8), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can use ChatGPT to support my decision-making process | Beyond 2 | main | ✓ |  |  |  | 0.361*** | 0.029 | *** | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 2 (8), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can use ChatGPT to support my decision-making process | Beyond 2 | supporting |  |  |  |  | 0.368*** | 0.035 | *** | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 2 (7), row Treatment (Above Median) |
| T3 | C |  | Share of points achieved | Above vs below median: I can use ChatGPT to support my decision-making process | Within | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to support my decision-making process., col Within (4), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can use ChatGPT to support my decision-making process | Within | main | ✓ |  |  |  | 0.070*** | 0.023 | *** | Table A.14, panel I can use ChatGPT to support my decision-making process., col Within (4), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can use ChatGPT to support my decision-making process | Within | supporting |  |  |  |  | 0.072*** | 0.023 | *** | Table A.14, panel I can use ChatGPT to support my decision-making process., col Within (3), row Difference |
| T3 | C |  | Share of points achieved | Above vs below median: I can use ChatGPT to support my decision-making process | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 1 (6), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can use ChatGPT to support my decision-making process | Beyond 1 | main | ✓ |  |  |  | 0.039* | 0.022 | <0.1 | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 1 (6), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can use ChatGPT to support my decision-making process | Beyond 1 | supporting |  |  |  |  | 0.051** | 0.022 | <0.05 | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 1 (5), row Difference |
| T3 | C |  | Share of points achieved | Above vs below median: I can use ChatGPT to support my decision-making process | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 2 (8), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can use ChatGPT to support my decision-making process | Beyond 2 | main | ✓ |  |  |  | 0.057*** | 0.022 | <0.01 | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 2 (8), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can use ChatGPT to support my decision-making process | Beyond 2 | supporting |  |  |  |  | 0.071*** | 0.025 | <0.01 | Table A.14, panel I can use ChatGPT to support my decision-making process., col Beyond 2 (7), row Difference |
| T3 | C |  | Share of points achieved | Below-median: I can use ChatGPT to work more efficiently and productively | Within | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Within (4), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can use ChatGPT to work more efficiently and productively | Within | main | ✓ |  |  |  | 0.443*** | 0.022 | <0.01 | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Within (4), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can use ChatGPT to work more efficiently and productively | Within | supporting |  |  |  |  | 0.440*** | 0.022 | <0.01 | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Within (3), row Treatment (Below Median) |
| T3 | C |  | Share of points achieved | Below-median: I can use ChatGPT to work more efficiently and productively | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 1 (6), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can use ChatGPT to work more efficiently and productively | Beyond 1 | main | ✓ |  |  |  | 0.271*** | 0.02 | <0.01 | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 1 (6), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can use ChatGPT to work more efficiently and productively | Beyond 1 | supporting |  |  |  |  | 0.265*** | 0.021 | <0.01 | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 1 (5), row Treatment (Below Median) |
| T3 | C |  | Share of points achieved | Below-median: I can use ChatGPT to work more efficiently and productively | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 2 (8), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can use ChatGPT to work more efficiently and productively | Beyond 2 | main | ✓ |  |  |  | 0.309*** | 0.02 | <0.01 | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 2 (8), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can use ChatGPT to work more efficiently and productively | Beyond 2 | supporting |  |  |  |  | 0.301*** | 0.024 | <0.01 | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 2 (7), row Treatment (Below Median) |
| T3 | C |  | Share of points achieved | Above-median: I can use ChatGPT to work more efficiently and productively | Within | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Within (4), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can use ChatGPT to work more efficiently and productively | Within | main | ✓ |  |  |  | 0.510*** | 0.03 | <0.01 | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Within (4), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can use ChatGPT to work more efficiently and productively | Within | supporting |  |  |  |  | 0.506*** | 0.03 | <0.01 | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Within (3), row Treatment (Above Median) |
| T3 | C |  | Share of points achieved | Above-median: I can use ChatGPT to work more efficiently and productively | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 1 (6), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can use ChatGPT to work more efficiently and productively | Beyond 1 | main | ✓ |  |  |  | 0.332*** | 0.029 | <0.01 | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 1 (6), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can use ChatGPT to work more efficiently and productively | Beyond 1 | supporting |  |  |  |  | 0.338*** | 0.03 | <0.01 | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 1 (5), row Treatment (Above Median) |
| T3 | C |  | Share of points achieved | Above-median: I can use ChatGPT to work more efficiently and productively | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 2 (8), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can use ChatGPT to work more efficiently and productively | Beyond 2 | main | ✓ |  |  |  | 0.342*** | 0.029 | <0.01 | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 2 (8), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can use ChatGPT to work more efficiently and productively | Beyond 2 | supporting |  |  |  |  | 0.360*** | 0.034 | <0.01 | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 2 (7), row Treatment (Above Median) |
| T3 | C |  | Share of points achieved | Above vs below median: I can use ChatGPT to work more efficiently and productively | Within | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Within (4), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can use ChatGPT to work more efficiently and productively | Within | main | ✓ |  |  |  | 0.067*** | 0.024 | <0.01 | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Within (4), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can use ChatGPT to work more efficiently and productively | Within | supporting |  |  |  |  | 0.066*** | 0.024 | <0.01 | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Within (3), row Difference |
| T3 | C |  | Share of points achieved | Above vs below median: I can use ChatGPT to work more efficiently and productively | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 1 (6), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can use ChatGPT to work more efficiently and productively | Beyond 1 | main | ✓ |  |  |  | 0.060*** | 0.022 | <0.01 | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 1 (6), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can use ChatGPT to work more efficiently and productively | Beyond 1 | supporting |  |  |  |  | 0.072*** | 0.023 | <0.01 | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 1 (5), row Difference |
| T3 | C |  | Share of points achieved | Above vs below median: I can use ChatGPT to work more efficiently and productively | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 2 (8), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can use ChatGPT to work more efficiently and productively | Beyond 2 | main | ✓ |  |  |  | 0.034 | 0.021 |  | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 2 (8), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can use ChatGPT to work more efficiently and productively | Beyond 2 | supporting |  |  |  |  | 0.059** | 0.025 | <0.05 | Table A.14, panel I can use ChatGPT to work more efficiently and productively., col Beyond 2 (7), row Difference |
| T3 | C |  | Share of points achieved | Below-median: I can use ChatGPT to achieve my learning and educational goals | Within | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Within (4), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can use ChatGPT to achieve my learning and educational goals | Within | main | ✓ |  |  |  | 0.442*** | 0.022 | <0.01 | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Within (4), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can use ChatGPT to achieve my learning and educational goals | Within | supporting |  |  |  |  | 0.440*** | 0.022 | <0.01 | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Within (3), row Treatment (Below Median) |
| T3 | C |  | Share of points achieved | Below-median: I can use ChatGPT to achieve my learning and educational goals | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 1 (6), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can use ChatGPT to achieve my learning and educational goals | Beyond 1 | main | ✓ |  |  |  | 0.271*** | 0.02 | <0.01 | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 1 (6), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can use ChatGPT to achieve my learning and educational goals | Beyond 1 | supporting |  |  |  |  | 0.266*** | 0.022 | <0.01 | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 1 (5), row Treatment (Below Median) |
| T3 | C |  | Share of points achieved | Below-median: I can use ChatGPT to achieve my learning and educational goals | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 2 (8), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can use ChatGPT to achieve my learning and educational goals | Beyond 2 | main | ✓ |  |  |  | 0.309*** | 0.02 | <0.01 | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 2 (8), row Treatment (Below Median) |
| T3 | T1 | C | Share of points achieved | Below-median: I can use ChatGPT to achieve my learning and educational goals | Beyond 2 | supporting |  |  |  |  | 0.302*** | 0.024 | <0.01 | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 2 (7), row Treatment (Below Median) |
| T3 | C |  | Share of points achieved | Above-median: I can use ChatGPT to achieve my learning and educational goals | Within | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Within (4), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can use ChatGPT to achieve my learning and educational goals | Within | main | ✓ |  |  |  | 0.505*** | 0.029 | <0.01 | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Within (4), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can use ChatGPT to achieve my learning and educational goals | Within | supporting |  |  |  |  | 0.504*** | 0.03 | <0.01 | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Within (3), row Treatment (Above Median) |
| T3 | C |  | Share of points achieved | Above-median: I can use ChatGPT to achieve my learning and educational goals | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 1 (6), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can use ChatGPT to achieve my learning and educational goals | Beyond 1 | main | ✓ |  |  |  | 0.311*** | 0.029 | <0.01 | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 1 (6), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can use ChatGPT to achieve my learning and educational goals | Beyond 1 | supporting |  |  |  |  | 0.314*** | 0.03 | <0.01 | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 1 (5), row Treatment (Above Median) |
| T3 | C |  | Share of points achieved | Above-median: I can use ChatGPT to achieve my learning and educational goals | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 2 (8), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can use ChatGPT to achieve my learning and educational goals | Beyond 2 | main | ✓ |  |  |  | 0.340*** | 0.028 | <0.01 | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 2 (8), row Treatment (Above Median) |
| T3 | T1 | C | Share of points achieved | Above-median: I can use ChatGPT to achieve my learning and educational goals | Beyond 2 | supporting |  |  |  |  | 0.344*** | 0.034 | <0.01 | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 2 (7), row Treatment (Above Median) |
| T3 | C |  | Share of points achieved | Above vs below median: I can use ChatGPT to achieve my learning and educational goals | Within | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Within (4), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can use ChatGPT to achieve my learning and educational goals | Within | main | ✓ |  |  |  | 0.062*** | 0.023 | <0.01 | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Within (4), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can use ChatGPT to achieve my learning and educational goals | Within | supporting |  |  |  |  | 0.064*** | 0.023 | <0.01 | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Within (3), row Difference |
| T3 | C |  | Share of points achieved | Above vs below median: I can use ChatGPT to achieve my learning and educational goals | Beyond 1 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 1 (6), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can use ChatGPT to achieve my learning and educational goals | Beyond 1 | main | ✓ |  |  |  | 0.039* | 0.021 | <0.1 | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 1 (6), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can use ChatGPT to achieve my learning and educational goals | Beyond 1 | supporting |  |  |  |  | 0.048** | 0.023 | <0.05 | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 1 (5), row Difference |
| T3 | C |  | Share of points achieved | Above vs below median: I can use ChatGPT to achieve my learning and educational goals | Beyond 2 | reference | ✓ |  |  |  |  |  |  | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 2 (8), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can use ChatGPT to achieve my learning and educational goals | Beyond 2 | main | ✓ |  |  |  | 0.032 | 0.02 |  | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 2 (8), row Difference |
| T3 | T1 | C | Share of points achieved | Above vs below median: I can use ChatGPT to achieve my learning and educational goals | Beyond 2 | supporting |  |  |  |  | 0.042* | 0.025 | <0.1 | Table A.14, panel I can use ChatGPT to achieve my learning and educational goals., col Beyond 2 (7), row Difference |

### Checks: 233 failing, 1776 warnings

- **fail** `tasks[1].results[0].stats` quote_not_found: quote not found in the PDF text (p. 37): "0.402*** | The largest effect is observed on the Within task, where AI access raises performance by 40 percentage points"
- **fail** `tasks[1].results[1].stats` quote_not_found: quote not found in the PDF text (p. 37): "0.402*** | The largest effect is observed on the Within task, where AI access raises performance by 40 percentage points"
- **fail** `tasks[1].results[1].effect` quote_not_found: quote not found in the PDF text (p. 37): "0.402*** | The largest effect is observed on the Within task, where AI access raises performance by 40 percentage points"
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 0.204 does not appear in its quote
- **fail** `tasks[0].results[3].effect:se` number_not_in_quote: se = 0.047 does not appear in its quote
- **fail** `tasks[0].results[4].effect:effect_value` number_not_in_quote: effect_value = 0.508 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = 0.275 does not appear in its quote
- **fail** `tasks[0].results[9].stats:mean` number_not_in_quote: mean = 0.036 does not appear in its quote
- **fail** `tasks[0].results[13].stats:mean` number_not_in_quote: mean = 0.547 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 0.955 does not appear in its quote
- **fail** `tasks[0].results[20].stats:mean` number_not_in_quote: mean = 0.199 does not appear in its quote
- **fail** `tasks[0].results[23].stats:mean` number_not_in_quote: mean = 0.837 does not appear in its quote
- **fail** `tasks[0].results[26].stats:mean` number_not_in_quote: mean = 0.87 does not appear in its quote
- **fail** `tasks[0].results[29].stats:mean` number_not_in_quote: mean = 0.728 does not appear in its quote
- **fail** `tasks[0].results[32].stats:mean` number_not_in_quote: mean = 0.244 does not appear in its quote
- **fail** `tasks[0].results[35].stats:mean` number_not_in_quote: mean = 0.316 does not appear in its quote
- **fail** `tasks[0].results[38].stats:mean` number_not_in_quote: mean = 0.049 does not appear in its quote
- **fail** `tasks[0].results[41].stats:mean` number_not_in_quote: mean = 0.647 does not appear in its quote
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = 0.486 does not appear in its quote
- **fail** `tasks[0].results[48].stats:mean` number_not_in_quote: mean = 0.307 does not appear in its quote
- **fail** `tasks[0].results[51].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **fail** `tasks[0].results[54].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **fail** `tasks[0].results[57].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **fail** `tasks[0].results[60].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **fail** `tasks[0].results[63].stats:mean` number_not_in_quote: mean = -0.0 does not appear in its quote
- **fail** `tasks[0].results[66].stats:mean` number_not_in_quote: mean = -0.0 does not appear in its quote
- **fail** `tasks[0].results[70].effect:se` number_not_in_quote: se = 0.174 does not appear in its quote
- **fail** `tasks[0].results[72].effect:se` number_not_in_quote: se = 0.156 does not appear in its quote
- **fail** `tasks[0].results[74].effect:effect_value` number_not_in_quote: effect_value = -0.491 does not appear in its quote
- **fail** `tasks[0].results[75].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **fail** `tasks[0].results[76].effect:se` number_not_in_quote: se = 0.148 does not appear in its quote
- **fail** `tasks[0].results[78].stats:mean` number_not_in_quote: mean = -0.0 does not appear in its quote
- **fail** `tasks[0].results[79].effect:se` number_not_in_quote: se = 0.164 does not appear in its quote
- **fail** `tasks[0].results[80].effect:se` number_not_in_quote: se = 0.145 does not appear in its quote
- **fail** `tasks[0].results[81].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 0.225 does not appear in its quote
- **fail** `tasks[1].results[8].effect:se` number_not_in_quote: se = 0.026 does not appear in its quote
- **fail** `tasks[1].results[10].effect:se` number_not_in_quote: se = 0.025 does not appear in its quote
- **fail** `tasks[1].results[11].effect:se` number_not_in_quote: se = 0.026 does not appear in its quote
- **fail** `tasks[1].results[12].effect:se` number_not_in_quote: se = 0.029 does not appear in its quote
- **fail** `tasks[1].results[13].effect:effect_value` number_not_in_quote: effect_value = 0.402 does not appear in its quote
- **fail** `tasks[1].results[72].stats:mean` number_not_in_quote: mean = 0.859 does not appear in its quote
- **fail** `tasks[1].results[80].stats:mean` number_not_in_quote: mean = 0.966 does not appear in its quote
- **fail** `tasks[1].results[84].effect:se` number_not_in_quote: se = 0.018 does not appear in its quote
- **fail** `tasks[1].results[85].effect:se` number_not_in_quote: se = 0.018 does not appear in its quote
- **fail** `tasks[1].results[86].effect:se` number_not_in_quote: se = 0.018 does not appear in its quote
- **fail** `tasks[1].results[88].stats:mean` number_not_in_quote: mean = 0.962 does not appear in its quote
- **fail** `tasks[1].results[92].effect:se` number_not_in_quote: se = 0.015 does not appear in its quote
- **fail** `tasks[1].results[93].effect:se` number_not_in_quote: se = 0.015 does not appear in its quote
- **fail** `tasks[1].results[94].effect:se` number_not_in_quote: se = 0.016 does not appear in its quote
- **fail** `tasks[1].results[96].stats:mean` number_not_in_quote: mean = 0.262 does not appear in its quote
- **fail** `tasks[1].results[99].stats:mean` number_not_in_quote: mean = 0.456 does not appear in its quote
- **fail** `tasks[1].results[102].stats:mean` number_not_in_quote: mean = 0.598 does not appear in its quote
- **fail** `tasks[1].results[105].stats:mean` number_not_in_quote: mean = 0.658 does not appear in its quote
- **fail** `tasks[1].results[115].effect:se` number_not_in_quote: se = 0.027 does not appear in its quote
- **fail** `tasks[1].results[116].effect:se` number_not_in_quote: se = 0.029 does not appear in its quote
- **fail** `tasks[1].results[118].effect:se` number_not_in_quote: se = 0.027 does not appear in its quote
- **fail** `tasks[1].results[120].stats:mean` number_not_in_quote: mean = 0.709 does not appear in its quote
- **fail** `tasks[1].results[128].effect:p_value` number_not_in_quote: p_value = 0.008 does not appear in its quote
- **fail** `tasks[1].results[131].effect:se` number_not_in_quote: se = 0.025 does not appear in its quote
- **fail** `tasks[1].results[134].effect:se` number_not_in_quote: se = 0.026 does not appear in its quote
- **fail** `tasks[1].results[135].stats:mean` number_not_in_quote: mean = 0.851 does not appear in its quote
- **fail** `tasks[1].results[146].effect:se` number_not_in_quote: se = 0.023 does not appear in its quote
- **fail** `tasks[1].results[148].effect:se` number_not_in_quote: se = 0.022 does not appear in its quote
- **fail** `tasks[1].results[150].stats:mean` number_not_in_quote: mean = -0.004 does not appear in its quote
- **fail** `tasks[1].results[153].effect:p_value` number_not_in_quote: p_value = 0.009 does not appear in its quote
- **fail** `tasks[1].results[156].effect:se` number_not_in_quote: se = 0.099 does not appear in its quote
- **fail** `tasks[1].results[158].effect:se` number_not_in_quote: se = 0.09 does not appear in its quote
- **fail** `tasks[1].results[159].effect:se` number_not_in_quote: se = 0.099 does not appear in its quote
- **fail** `tasks[1].results[160].stats:mean` number_not_in_quote: mean = -0.003 does not appear in its quote
- **fail** `tasks[1].results[163].effect:se` number_not_in_quote: se = 0.092 does not appear in its quote
- **fail** `tasks[1].results[164].effect:se` number_not_in_quote: se = 0.095 does not appear in its quote
- **fail** `tasks[1].results[165].effect:se` number_not_in_quote: se = 0.089 does not appear in its quote
- **fail** `tasks[1].results[166].effect:se` number_not_in_quote: se = 0.092 does not appear in its quote
- **fail** `tasks[1].results[168].effect:effect_value` number_not_in_quote: effect_value = -0.121 does not appear in its quote
- **fail** `tasks[1].results[168].effect:p_value` number_not_in_quote: p_value = 0.158 does not appear in its quote
- **fail** `tasks[1].results[169].effect:effect_value` number_not_in_quote: effect_value = -0.121 does not appear in its quote
- **fail** `tasks[1].results[170].stats:mean` number_not_in_quote: mean = -0.003 does not appear in its quote
- **fail** `tasks[1].results[173].effect:se` number_not_in_quote: se = 0.091 does not appear in its quote
- **fail** `tasks[1].results[174].effect:se` number_not_in_quote: se = 0.098 does not appear in its quote
- **fail** `tasks[1].results[175].effect:se` number_not_in_quote: se = 0.089 does not appear in its quote
- **fail** `tasks[1].results[176].effect:se` number_not_in_quote: se = 0.09 does not appear in its quote
- **fail** `tasks[1].results[178].effect:effect_value` number_not_in_quote: effect_value = 0.073 does not appear in its quote
- **fail** `tasks[1].results[178].effect:p_value` number_not_in_quote: p_value = 0.401 does not appear in its quote
- **fail** `tasks[1].results[179].effect:effect_value` number_not_in_quote: effect_value = 0.073 does not appear in its quote
- **fail** `tasks[1].results[180].stats:mean` number_not_in_quote: mean = 0.001 does not appear in its quote
- **fail** `tasks[1].results[186].effect:se` number_not_in_quote: se = 0.094 does not appear in its quote
- **fail** `tasks[1].results[187].effect:se` number_not_in_quote: se = 0.102 does not appear in its quote
- **fail** `tasks[1].results[190].stats:mean` number_not_in_quote: mean = 0.007 does not appear in its quote
- **fail** `tasks[1].results[198].effect:effect_value` number_not_in_quote: effect_value = -0.098 does not appear in its quote
- **fail** `tasks[1].results[198].effect:p_value` number_not_in_quote: p_value = 0.326 does not appear in its quote
- **fail** `tasks[1].results[199].effect:effect_value` number_not_in_quote: effect_value = -0.098 does not appear in its quote
- **fail** `tasks[1].results[200].stats:mean` number_not_in_quote: mean = 0.007 does not appear in its quote
- **fail** `tasks[1].results[203].effect:se` number_not_in_quote: se = 0.102 does not appear in its quote
- **fail** `tasks[1].results[205].effect:se` number_not_in_quote: se = 0.095 does not appear in its quote
- **fail** `tasks[1].results[206].effect:se` number_not_in_quote: se = 0.097 does not appear in its quote
- **fail** `tasks[1].results[208].effect:effect_value` number_not_in_quote: effect_value = -0.16 does not appear in its quote
- **fail** `tasks[1].results[208].effect:p_value` number_not_in_quote: p_value = 0.087 does not appear in its quote
- **fail** `tasks[1].results[209].effect:effect_value` number_not_in_quote: effect_value = -0.16 does not appear in its quote
- **fail** `tasks[1].results[209].effect:p_value` number_not_in_quote: p_value = 0.78 does not appear in its quote
- **fail** `tasks[1].results[210].stats:mean` number_not_in_quote: mean = 0.001 does not appear in its quote
- **fail** `tasks[1].results[213].stats:mean` number_not_in_quote: mean = 0.002 does not appear in its quote
- **fail** `tasks[2].results[0].stats:mean` number_not_in_quote: mean = 0.219 does not appear in its quote
- **fail** `tasks[2].results[3].effect:effect_value` number_not_in_quote: effect_value = 0.443 does not appear in its quote
- **fail** `tasks[2].results[4].effect:effect_value` number_not_in_quote: effect_value = 0.448 does not appear in its quote
- **fail** `tasks[2].results[5].effect:effect_value` number_not_in_quote: effect_value = 0.452 does not appear in its quote
- **fail** `tasks[2].results[6].effect:effect_value` number_not_in_quote: effect_value = 0.454 does not appear in its quote
- **fail** `tasks[2].results[9].stats:mean` number_not_in_quote: mean = 0.394 does not appear in its quote
- **fail** `tasks[2].results[12].effect:effect_value` number_not_in_quote: effect_value = 0.265 does not appear in its quote
- **fail** `tasks[2].results[13].effect:effect_value` number_not_in_quote: effect_value = 0.282 does not appear in its quote
- **fail** `tasks[2].results[14].effect:effect_value` number_not_in_quote: effect_value = 0.29 does not appear in its quote
- **fail** `tasks[2].results[15].effect:effect_value` number_not_in_quote: effect_value = 0.292 does not appear in its quote
- **fail** `tasks[2].results[18].stats:mean` number_not_in_quote: mean = 0.423 does not appear in its quote
- **fail** `tasks[2].results[21].stats:mean` number_not_in_quote: mean = 0.704 does not appear in its quote
- **fail** `tasks[2].results[26].stats:mean` number_not_in_quote: mean = 1.671 does not appear in its quote
- **fail** `tasks[2].results[31].stats:mean` number_not_in_quote: mean = 2.127 does not appear in its quote
- **fail** `tasks[2].results[36].stats:mean` number_not_in_quote: mean = 0.853 does not appear in its quote
- **fail** `tasks[2].results[39].stats:mean` number_not_in_quote: mean = 0.939 does not appear in its quote
- **fail** `tasks[2].results[42].stats:mean` number_not_in_quote: mean = 0.896 does not appear in its quote
- **fail** `tasks[2].results[45].stats:mean` number_not_in_quote: mean = 0.257 does not appear in its quote
- **fail** `tasks[2].results[48].stats:mean` number_not_in_quote: mean = 0.42 does not appear in its quote
- **fail** `tasks[2].results[51].stats:mean` number_not_in_quote: mean = 0.472 does not appear in its quote
- **fail** `tasks[2].results[54].stats:mean` number_not_in_quote: mean = 0.655 does not appear in its quote
- **fail** `tasks[2].results[58].stats:mean` number_not_in_quote: mean = 0.646 does not appear in its quote
- **fail** `tasks[2].results[62].stats:mean` number_not_in_quote: mean = 0.698 does not appear in its quote
- **fail** `tasks[2].results[66].stats:mean` number_not_in_quote: mean = -0.003 does not appear in its quote
- **fail** `tasks[2].results[69].stats:mean` number_not_in_quote: mean = -0.003 does not appear in its quote
- **fail** `tasks[2].results[72].stats:mean` number_not_in_quote: mean = -0.003 does not appear in its quote
- **fail** `tasks[2].results[75].stats:mean` number_not_in_quote: mean = 0.001 does not appear in its quote
- **fail** `tasks[2].results[78].stats:mean` number_not_in_quote: mean = 0.005 does not appear in its quote
- **fail** `tasks[2].results[81].stats:mean` number_not_in_quote: mean = 0.005 does not appear in its quote
- **fail** `tasks[2].results[84].stats:mean` number_not_in_quote: mean = 0.001 does not appear in its quote
- **fail** `tasks[2].results[87].stats:mean` number_not_in_quote: mean = 0.002 does not appear in its quote
- **fail** `tasks[2].results[90].stats:mean` number_not_in_quote: mean = 0.002 does not appear in its quote
- **fail** `tasks[2].results[93].stats:mean` number_not_in_quote: mean = 0.223 does not appear in its quote
- **fail** `tasks[2].results[96].stats:mean` number_not_in_quote: mean = 0.395 does not appear in its quote
- **fail** `tasks[2].results[99].stats:mean` number_not_in_quote: mean = 0.436 does not appear in its quote
- **fail** `tasks[2].results[102].stats:mean` number_not_in_quote: mean = 0.213 does not appear in its quote
- **fail** `tasks[2].results[105].stats:mean` number_not_in_quote: mean = 0.394 does not appear in its quote
- **fail** `tasks[2].results[108].stats:mean` number_not_in_quote: mean = 0.417 does not appear in its quote
- **fail** `tasks[2].results[120].stats:mean` number_not_in_quote: mean = 0.188 does not appear in its quote
- **fail** `tasks[2].results[123].stats:mean` number_not_in_quote: mean = 0.363 does not appear in its quote
- **fail** `tasks[2].results[124].effect:effect_value` number_not_in_quote: effect_value = 0.32 does not appear in its quote
- **fail** `tasks[2].results[126].stats:mean` number_not_in_quote: mean = 0.406 does not appear in its quote
- **fail** `tasks[2].results[129].stats:mean` number_not_in_quote: mean = 0.233 does not appear in its quote
- **fail** `tasks[2].results[131].effect:effect_value` number_not_in_quote: effect_value = 0.429 does not appear in its quote
- **fail** `tasks[2].results[132].stats:mean` number_not_in_quote: mean = 0.414 does not appear in its quote
- **fail** `tasks[2].results[133].effect:effect_value` number_not_in_quote: effect_value = 0.235 does not appear in its quote
- **fail** `tasks[2].results[135].stats:mean` number_not_in_quote: mean = 0.448 does not appear in its quote
- **fail** `tasks[2].results[147].stats:mean` number_not_in_quote: mean = 0.71 does not appear in its quote
- **fail** `tasks[2].results[149].effect:effect_value` number_not_in_quote: effect_value = 2.12 does not appear in its quote
- **fail** `tasks[2].results[150].stats:mean` number_not_in_quote: mean = 1.615 does not appear in its quote
- **fail** `tasks[2].results[152].effect:effect_value` number_not_in_quote: effect_value = 1.909 does not appear in its quote
- **fail** `tasks[2].results[153].stats:mean` number_not_in_quote: mean = 2.213 does not appear in its quote
- **fail** `tasks[2].results[154].effect:effect_value` number_not_in_quote: effect_value = 2.797 does not appear in its quote
- **fail** `tasks[2].results[154].effect:se` number_not_in_quote: se = 0.378 does not appear in its quote
- **fail** `tasks[2].results[155].effect:effect_value` number_not_in_quote: effect_value = 2.913 does not appear in its quote
- **fail** `tasks[2].results[155].effect:se` number_not_in_quote: se = 0.382 does not appear in its quote
- **fail** `tasks[2].results[156].stats:mean` number_not_in_quote: mean = 0.704 does not appear in its quote
- **fail** `tasks[2].results[158].effect:effect_value` number_not_in_quote: effect_value = 3.454 does not appear in its quote
- **fail** `tasks[2].results[159].stats:mean` number_not_in_quote: mean = 1.743 does not appear in its quote
- **fail** `tasks[2].results[160].effect:effect_value` number_not_in_quote: effect_value = 2.937 does not appear in its quote
- **fail** `tasks[2].results[161].effect:effect_value` number_not_in_quote: effect_value = 2.891 does not appear in its quote
- **fail** `tasks[2].results[162].stats:mean` number_not_in_quote: mean = 2.077 does not appear in its quote
- **fail** `tasks[2].results[163].effect:effect_value` number_not_in_quote: effect_value = 4.299 does not appear in its quote
- **fail** `tasks[2].results[164].effect:effect_value` number_not_in_quote: effect_value = 4.206 does not appear in its quote
- **fail** `tasks[2].results[174].stats:mean` number_not_in_quote: mean = 0.655 does not appear in its quote
- **fail** `tasks[2].results[176].effect:effect_value` number_not_in_quote: effect_value = 0.074 does not appear in its quote
- **fail** `tasks[2].results[177].stats:mean` number_not_in_quote: mean = 0.671 does not appear in its quote
- **fail** `tasks[2].results[179].effect:effect_value` number_not_in_quote: effect_value = 0.072 does not appear in its quote
- **fail** `tasks[2].results[180].stats:mean` number_not_in_quote: mean = 0.718 does not appear in its quote
- **fail** `tasks[2].results[181].effect:effect_value` number_not_in_quote: effect_value = -0.003 does not appear in its quote
- **fail** `tasks[2].results[183].stats:mean` number_not_in_quote: mean = 0.652 does not appear in its quote
- **fail** `tasks[2].results[185].effect:effect_value` number_not_in_quote: effect_value = 0.064 does not appear in its quote
- **fail** `tasks[2].results[186].stats:mean` number_not_in_quote: mean = 0.626 does not appear in its quote
- **fail** `tasks[2].results[187].effect:effect_value` number_not_in_quote: effect_value = 0.111 does not appear in its quote
- **fail** `tasks[2].results[188].effect:effect_value` number_not_in_quote: effect_value = 0.111 does not appear in its quote
- **fail** `tasks[2].results[189].stats:mean` number_not_in_quote: mean = 0.684 does not appear in its quote
- **fail** `tasks[2].results[190].effect:effect_value` number_not_in_quote: effect_value = 0.064 does not appear in its quote
- **fail** `tasks[2].results[191].effect:effect_value` number_not_in_quote: effect_value = 0.045 does not appear in its quote
- **fail** `tasks[2].results[201].stats:mean` number_not_in_quote: mean = 0.651 does not appear in its quote
- **fail** `tasks[2].results[204].stats:mean` number_not_in_quote: mean = 1.666 does not appear in its quote
- **fail** `tasks[2].results[205].effect:effect_value` number_not_in_quote: effect_value = 2.75 does not appear in its quote
- **fail** `tasks[2].results[206].effect:effect_value` number_not_in_quote: effect_value = 2.656 does not appear in its quote
- **fail** `tasks[2].results[207].stats:mean` number_not_in_quote: mean = 2.249 does not appear in its quote
- **fail** `tasks[2].results[208].effect:effect_value` number_not_in_quote: effect_value = 4.161 does not appear in its quote
- **fail** `tasks[2].results[209].effect:effect_value` number_not_in_quote: effect_value = 4.127 does not appear in its quote
- **fail** `tasks[2].results[210].stats:mean` number_not_in_quote: mean = 0.731 does not appear in its quote
- **fail** `tasks[2].results[212].effect:effect_value` number_not_in_quote: effect_value = 2.734 does not appear in its quote
- **fail** `tasks[2].results[213].stats:mean` number_not_in_quote: mean = 1.703 does not appear in its quote
- **fail** `tasks[2].results[214].effect:effect_value` number_not_in_quote: effect_value = 2.325 does not appear in its quote
- **fail** `tasks[2].results[215].effect:effect_value` number_not_in_quote: effect_value = 2.377 does not appear in its quote
- **fail** `tasks[2].results[216].stats:mean` number_not_in_quote: mean = 2.146 does not appear in its quote
- **fail** `tasks[2].results[217].effect:effect_value` number_not_in_quote: effect_value = 3.295 does not appear in its quote
- **fail** `tasks[2].results[228].stats:mean` number_not_in_quote: mean = 0.601 does not appear in its quote
- **fail** `tasks[2].results[230].effect:effect_value` number_not_in_quote: effect_value = 0.111 does not appear in its quote
- **fail** `tasks[2].results[231].stats:mean` number_not_in_quote: mean = 0.649 does not appear in its quote
- **fail** `tasks[2].results[234].stats:mean` number_not_in_quote: mean = 0.716 does not appear in its quote
- **fail** `tasks[2].results[237].stats:mean` number_not_in_quote: mean = 0.668 does not appear in its quote
- **fail** `tasks[2].results[240].stats:mean` number_not_in_quote: mean = 0.654 does not appear in its quote
- **fail** `tasks[2].results[243].stats:mean` number_not_in_quote: mean = 0.697 does not appear in its quote
- **fail** `estimates[E1_rob_mht]` source_cell_mismatch: effect 0.508 is not printed in the cited cell “0.009” (Table D.1, row “Within”, column “Romano-Wolf (5)”)
- **fail** `estimates[E21_8]` source_cell_mismatch: effect -0.491 is not printed in the cited cell “0.024” (Table D.1, row “Beyond 2”, column “Romano-Wolf (5)”)
- **fail** `estimates[E25_3]` source_cell_mismatch: effect 0.402 is not printed in the cited cell “0.448***” (Table A.3, row “GPT-5.4 nano”, column “Within”)
- **fail** `estimates[E25_4]` source_cell_mismatch: effect 0.402 is not printed in the cited cell “0.452***” (Table A.3, row “Gemini 3.5 flash”, column “Within”)
- **fail** `estimates[E25_5]` source_cell_mismatch: effect 0.402 is not printed in the cited cell “0.454***” (Table A.3, row “Gemini 3.5 flash lite”, column “Within”)
- **fail** `estimates[E25_6]` source_cell_mismatch: effect 0.402 is not printed in the cited cell “0.448***” (Table A.3, row “Aggregated (mean)”, column “Within”)
- **fail** `estimates[E25_7]` source_cell_mismatch: effect 0.402 is not printed in the cited cell “0.453***” (Table A.3, row “Aggregated (median)”, column “Within”)
- **fail** `estimates[E25_13]` source_cell_mismatch: effect 0.402 is not printed in the cited cell “0.006” (Table D.1, row “Within”, column “Romano-Wolf (5)”)
- **fail** `estimates[E37_8]` source_cell_mismatch: effect 0.091 is not printed in the cited cell “0.007” (Table D.1, row “Within”, column “Romano-Wolf (5)”)
- **fail** `estimates[E38_8]` source_cell_mismatch: effect 0.11 is not printed in the cited cell “0.008” (Table D.1, row “Beyond 1”, column “Romano-Wolf (5)”)
- **fail** `estimates[E39_8]` source_cell_mismatch: effect -0.009 is not printed in the cited cell “1.000” (Table D.1, row “Beyond 2”, column “Romano-Wolf (5)”)
- **fail** `estimates[E40_3]` source_cell_mismatch: effect 0.312 is not printed in the cited cell “0.009” (Table D.1, row “Within”, column “Romano-Wolf (5)”)
- **fail** `estimates[E41_D1_RI]` source_cell_mismatch: effect -0.121 is not printed in the cited cell “0.158” (Table D.1, row “Beyond 1”, column “Rand. Inference (2)”)
- **fail** `estimates[E41_D1_RW]` source_cell_mismatch: effect -0.121 is not printed in the cited cell “1.000” (Table D.1, row “Beyond 1”, column “Romano-Wolf (5)”)
- **fail** `estimates[E42_D1_RI]` source_cell_mismatch: effect 0.073 is not printed in the cited cell “0.401” (Table D.1, row “Beyond 2”, column “Rand. Inference (2)”)
- **fail** `estimates[E42_D1_RW]` source_cell_mismatch: effect 0.073 is not printed in the cited cell “1.000” (Table D.1, row “Beyond 2”, column “Romano-Wolf (5)”)
- **fail** `estimates[E43_D1_RI]` source_cell_mismatch: effect -0.568 is not printed in the cited cell “<0.001” (Table D.1, row “Within”, column “Rand. Inference (2)”)
- **fail** `estimates[E43_D1_RW]` source_cell_mismatch: effect -0.568 is not printed in the cited cell “0.010” (Table D.1, row “Within”, column “Romano-Wolf (5)”)
- **fail** `estimates[E44_D1_RI]` source_cell_mismatch: effect -0.098 is not printed in the cited cell “0.326” (Table D.1, row “Beyond 1”, column “Rand. Inference (2)”)
- **fail** `estimates[E44_D1_RW]` source_cell_mismatch: effect -0.098 is not printed in the cited cell “1.000” (Table D.1, row “Beyond 1”, column “Romano-Wolf (5)”)
- **fail** `estimates[E45_D1_RI]` source_cell_mismatch: effect -0.16 is not printed in the cited cell “0.087” (Table D.1, row “Beyond 2”, column “Rand. Inference (2)”)
- **fail** `estimates[E45_D1_RW]` source_cell_mismatch: effect -0.16 is not printed in the cited cell “0.780” (Table D.1, row “Beyond 2”, column “Romano-Wolf (5)”)
- **fail** `estimates[E25_3]` duplicate_source_cell: 2 estimates cite the same cell (Table A.3, row 2, column 1): E25_3, E49_A3_GPT54nano
- **fail** `estimates[E25_4]` duplicate_source_cell: 2 estimates cite the same cell (Table A.3, row 4, column 1): E25_4, E49_A3_Gemini_flash
- **fail** `estimates[E25_5]` duplicate_source_cell: 2 estimates cite the same cell (Table A.3, row 6, column 1): E25_5, E49_A3_Gemini_lite
- **fail** `estimates[E25_6]` duplicate_source_cell: 2 estimates cite the same cell (Table A.3, row 8, column 1): E25_6, E49_A3_Agg_mean
- **fail** `estimates[E25_7]` duplicate_source_cell: 2 estimates cite the same cell (Table A.3, row 10, column 1): E25_7, E49_A3_Agg_median
- **fail** `estimates[E25_3]` se_differs_from_table: se 0.025 but the table prints “(0.021)”
- **fail** `estimates[E25_4]` se_differs_from_table: se 0.025 but the table prints “(0.022)”
- **fail** `estimates[E25_5]` se_differs_from_table: se 0.025 but the table prints “(0.021)”
- **fail** `estimates[E25_6]` se_differs_from_table: se 0.025 but the table prints “(0.021)”
- **fail** `estimates[E25_7]` se_differs_from_table: se 0.025 but the table prints “(0.021)”
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.044 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.041 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.038 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.046 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.039 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.037 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.043 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.585 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.561 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.585 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.317 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.303 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.466 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.421 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.053 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.045 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.046 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.044 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.059 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.055 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 178 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.045 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 178 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 178 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.039 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 178 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.037 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 163 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 163 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 0.036 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.041 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 180 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 0.041 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 199 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 0.043 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 2 of 2; outcomes 8 of 8
- estimands: 180 in both runs, 0 only here, 0 only in r2
- estimates: 540 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 9/12, arms 48/48
- design cells over 0 runs and the primary: 69 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'productivity' by 2 of 3 readings; also entry_level (1)
- `study.focus_topic_secondary`: ('entry_level',) by 2 of 3 readings; also ('productivity',) (1)
- `tasks[0].task_label`: None by 2 of 3 readings; also programming (1)
- `tasks[1].task_label`: None by 2 of 3 readings; also analytical_problem_solving (1)
- `tasks[1].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
