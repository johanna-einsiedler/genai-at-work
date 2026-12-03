# Split extraction, a trial — AI-Enhanced Campus Recruitment Portal for Direct Student-Recruiter Interaction and Smart Resume Enhancement (ndd2b4130153)

Four passes run 2026-12-03 05:53 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 24,349 input and 15,109 output tokens, about $0.23. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Students' recruitment process | Students participated in the recruitment process using the AI-enhanced platform or traditional methods. | 500 students in five Indian institutions | p. 6 ✓ “A 6-month pilot experiment with 500 students and 50 recruiters in five Indian institutions- IIT. Amity, KIET Ghaziabad, NIT Kurukshetra, Delhi. University, and Sharda University” |
| T2 | Recruiters' screening process | Recruiters participated in the recruitment process using the AI-enhanced platform or traditional methods to screen and match candidates. | 50 recruiters | p. 6 ✓ “A 6-month pilot experiment with 500 students and 50 recruiters in five Indian institutions... rated. performance, usability, and correspondence accuracy.” |
| T3 | System technical evaluation | Technical evaluation of the AI-enhanced recruitment platform's performance, such as parsing accuracy and response times. | Platform system metrics | p. 9 ✓ “The site supported more than 2500 simultaneous visitors. having response times of less than 1.5 seconds.” |
| T4 | Pooled users' feedback | Pooled over T_students and T_recruiters, assessing general perceptions such as fairness. | users (students and recruiters) | p. 9 ✓ “85% of users accepted the system as less biased, reflecting practices too.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Traditional methods (Students) | traditional methods of hiring | students |  |  | p. 6 ✓ “the control group was still using it. conventional methods of hiring. This study design reflects the evaluation strategies” |
| T1 | T1 |  |  | AI-enhanced platform (Students) | AI-Enhanced Campus Recruitment Platform | students |  |  | p. 6 ✓ “The subjects were trained on the use of the. platform, and the control group was still using it.” |
| C2 | T1 | yes | none | Descriptive (Students) | No comparison | students |  |  | p. 9 ✓ “According to the survey, there was high acceptance, with 89% of recruiters and 91% of students expressing satisfaction with the program.” |
| C3 | T2 | yes | no_ai_concurrent | Traditional methods (Recruiters) | traditional methods of hiring | recruiters |  |  | p. 7 ✓ “The outcomes of satisfaction could be compared since the traditional control groups continued to use traditional methods. recruitment techniques.” |
| T2 | T2 |  |  | AI-enhanced platform (Recruiters) | AI-Enhanced Campus Recruitment Platform | recruiters |  |  | p. 6 ✓ “The subjects were trained on the use of the. platform, and the control group was still using it. conventional methods of hiring.” |
| C4 | T2 | yes | none | Descriptive (Recruiters) | No comparison | recruiters |  |  | p. 9 ✓ “According to the survey, there was high acceptance, with 89% of recruiters” |
| C5 | T3 | yes | none | Descriptive (System) | No comparison | system metrics |  |  | p. 9 ✓ “These metrics align with modern NLP and ML developments in recruitment automation” |
| C6 | T3 | yes | external_norm | Target values (System) | Target values | target metrics |  |  | p. 7 ✓ “Graphical overview of system performance showing target vs achieved values across key metrics.” |
| T3 | T3 |  |  | AI-enhanced platform (System) | AI-Enhanced Campus Recruitment Platform | system metrics |  |  | p. 9 ✓ “The site supported more than 2500 simultaneous visitors. having response times of less than 1.5 seconds.” |
| C7 | T4 | yes | none | Descriptive (Users) | No comparison | users |  |  | p. 9 ✓ “Perceptions of fairness: 85% of users accepted the system as less biased, reflecting practices too.” |
| T4 | T4 |  |  | AI-enhanced platform (Users) | AI-Enhanced Campus Recruitment Platform | users |  |  | p. 9 ✓ “Prejudice-diluting processes helped to ameliorate. Perceptions of fairness: 85% of users accepted the system as less biased, reflecting practices too.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Screening efficiency |  | up | performance | throughput | productivity_time | worker | pilot study evaluation | p. 8 ✓ “The high increase in screening efficiency and matching accuracy goes in line with previous results in ML-based hiring systems” |
| O2 | Matching accuracy |  | up | performance | pass_rate | productivity_quality | worker | pilot study evaluation | p. 8 ✓ “The high increase in screening efficiency and matching accuracy goes in line with previous results in ML-based hiring systems” |
| O3 | Key recruitment metrics |  | up | performance |  | other | worker | pilot study evaluation | p. 8 ✓ “Comparative performance of traditional hiring methods versus the AI-enhanced platform across key recruitment metrics.” |
| O4 | Satisfaction with the program | percent | up | subjective |  | secondary_outcome | worker | survey | p. 9 ✓ “According to the survey, there was high acceptance, with 89% of recruiters and 91% of students expressing satisfaction with the program.” |
| O6 | Satisfaction with AI-based resume improvement | percent | up | subjective |  | secondary_outcome | worker | survey | p. 9 ✓ “Students particularly appreciated AI -based resume improvement (94%) and real-time application tracking (92%), in line with current UX research on recruitment systems” |
| O7 | Satisfaction with real-time application tracking | percent | up | subjective |  | secondary_outcome | worker | survey | p. 9 ✓ “Students particularly appreciated AI -based resume improvement (94%) and real-time application tracking (92%)” |
| O8 | Satisfaction with analytics dashboards | percent | up | subjective |  | secondary_outcome | worker | survey | p. 9 ✓ “Recruiters highlighted satisfaction with analytics dashboards (90%) and intelligent candidate matching (88%), which is consistent with industry expectations for AI HR tools.” |
| O9 | Satisfaction with intelligent candidate matching | percent | up | subjective |  | secondary_outcome | worker | survey | p. 9 ✓ “Recruiters highlighted satisfaction with analytics dashboards (90%) and intelligent candidate matching (88%)” |
| O10 | Accepted the system as less biased | percent | up | subjective |  | secondary_outcome | worker | survey | p. 9 ✓ “85% of users accepted the system as less biased, reflecting practices too. fairness research in AI recruitment” |
| O11 | Resume parsing Accuracy | percent | up | performance | pass_rate | productivity_quality | output | system evaluation | p. 9 ✓ “Resume parsing Accuracy was 94, and a corresponding precision of. 87% and false positives under 8%.” |
| O12 | Resume parsing precision | percent | up | performance | pass_rate | productivity_quality | output | system evaluation | p. 9 ✓ “Resume parsing Accuracy was 94, and a corresponding precision of. 87% and false positives under 8%.” |
| O13 | Resume parsing false positives | percent | down | performance | error_count | productivity_quality | output | system evaluation | p. 9 ✓ “Resume parsing Accuracy was 94, and a corresponding precision of. 87% and false positives under 8%.” |
| O14 | Comparative User satisfaction |  | up | subjective |  | secondary_outcome | worker | survey | p. 7 ✓ “The outcomes of satisfaction could be compared since the traditional control groups continued to use traditional methods. recruitment techniques.” |
| O15 | Performance against target values |  | up | performance |  | other | output | system metrics | p. 7 ✓ “Graphical overview of system performance showing target vs achieved values across key metrics.” |
| O16 | Response time | seconds | down | performance | duration | productivity_time | output | system evaluation | p. 9 ✓ “having response times of less than 1.5 seconds.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T2 | T2 vs C3 | O1 | full sample |  | ai_vs_no_ai |  | Table 3, Fig. 5 | In Recruiters' screening process, AI-enhanced platform (Recruiters) versus Traditional methods (Recruiters) on Screening efficiency. | p. 8 ✓ “The high increase in screening efficiency and matching accuracy goes in line with previous results in ML-based hiring systems” |
| E2 | T2 | T2 vs C3 | O2 | full sample |  | ai_vs_no_ai |  | Table 3, Fig. 5 | In Recruiters' screening process, AI-enhanced platform (Recruiters) versus Traditional methods (Recruiters) on Matching accuracy. | p. 8 ✓ “The high increase in screening efficiency and matching accuracy goes in line with previous results in ML-based hiring systems” |
| E3 | T2 | T2 vs C3 | O3 | full sample |  | ai_vs_no_ai |  | Table 3, Fig. 5 | In Recruiters' screening process, AI-enhanced platform (Recruiters) versus Traditional methods (Recruiters) on Key recruitment metrics. | p. 8 ✓ “Comparative performance of traditional hiring methods versus the AI-enhanced platform across key recruitment metrics.” |
| E4_rec | T2 | T2 vs C4 | O4 | full sample |  | other |  |  | In Recruiters' screening process, AI-enhanced platform (Recruiters) versus Descriptive (Recruiters) on Satisfaction with the program. | p. 9 ✓ “According to the survey, there was high acceptance, with 89% of recruiters and 91% of students expressing satisfaction with the program.” |
| E8 | T2 | T2 vs C4 | O8 | full sample |  | other |  |  | In Recruiters' screening process, AI-enhanced platform (Recruiters) versus Descriptive (Recruiters) on Satisfaction with analytics dashboards. | p. 9 ✓ “Recruiters highlighted satisfaction with analytics dashboards (90%) and intelligent candidate matching (88%), which is consistent with industry expectations for AI HR tools.” |
| E9 | T2 | T2 vs C4 | O9 | full sample |  | other |  |  | In Recruiters' screening process, AI-enhanced platform (Recruiters) versus Descriptive (Recruiters) on Satisfaction with intelligent candidate matching. | p. 9 ✓ “Recruiters highlighted satisfaction with analytics dashboards (90%) and intelligent candidate matching (88%)” |
| E14_rec | T2 | T2 vs C3 | O14 | full sample |  | ai_vs_no_ai |  |  | In Recruiters' screening process, AI-enhanced platform (Recruiters) versus Traditional methods (Recruiters) on Comparative User satisfaction. | p. 7 ✓ “The outcomes of satisfaction could be compared since the traditional control groups continued to use traditional methods. recruitment techniques.” |
| E4_stu | T1 | T1 vs C2 | O4 | full sample |  | other |  |  | In Students' recruitment process, AI-enhanced platform (Students) versus Descriptive (Students) on Satisfaction with the program. | p. 9 ✓ “According to the survey, there was high acceptance, with 89% of recruiters and 91% of students expressing satisfaction with the program.” |
| E6 | T1 | T1 vs C2 | O6 | full sample |  | other |  |  | In Students' recruitment process, AI-enhanced platform (Students) versus Descriptive (Students) on Satisfaction with AI-based resume improvement. | p. 9 ✓ “Students particularly appreciated AI -based resume improvement (94%) and real-time application tracking (92%), in line with current UX research on recruitment systems” |
| E7 | T1 | T1 vs C2 | O7 | full sample |  | other |  |  | In Students' recruitment process, AI-enhanced platform (Students) versus Descriptive (Students) on Satisfaction with real-time application tracking. | p. 9 ✓ “Students particularly appreciated AI -based resume improvement (94%) and real-time application tracking (92%)” |
| E14_stu | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai |  |  | In Students' recruitment process, AI-enhanced platform (Students) versus Traditional methods (Students) on Comparative User satisfaction. | p. 7 ✓ “The outcomes of satisfaction could be compared since the traditional control groups continued to use traditional methods. recruitment techniques.” |
| E10 | T4 | T4 vs C7 | O10 | full sample |  | other |  |  | In Pooled users' feedback, AI-enhanced platform (Users) versus Descriptive (Users) on Accepted the system as less biased. | p. 9 ✓ “85% of users accepted the system as less biased, reflecting practices too. fairness research in AI recruitment” |
| E11 | T3 | T3 vs C5 | O11 | full sample |  | other |  |  | In System technical evaluation, AI-enhanced platform (System) versus Descriptive (System) on Resume parsing Accuracy. | p. 9 ✓ “Resume parsing Accuracy was 94, and a corresponding precision of. 87% and false positives under 8%.” |
| E12 | T3 | T3 vs C5 | O12 | full sample |  | other |  |  | In System technical evaluation, AI-enhanced platform (System) versus Descriptive (System) on Resume parsing precision. | p. 9 ✓ “Resume parsing Accuracy was 94, and a corresponding precision of. 87% and false positives under 8%.” |
| E13 | T3 | T3 vs C5 | O13 | full sample |  | other |  |  | In System technical evaluation, AI-enhanced platform (System) versus Descriptive (System) on Resume parsing false positives. | p. 9 ✓ “Resume parsing Accuracy was 94, and a corresponding precision of. 87% and false positives under 8%.” |
| E15 | T3 | T3 vs C6 | O15 | full sample |  | vs_benchmark |  | Table 2, Fig. 4 | In System technical evaluation, AI-enhanced platform (System) versus Target values (System) on Performance against target values. | p. 7 ✓ “Graphical overview of system performance showing target vs achieved values across key metrics.” |
| E16 | T3 | T3 vs C5 | O16 | full sample |  | other |  |  | In System technical evaluation, AI-enhanced platform (System) versus Descriptive (System) on Response time. | p. 9 ✓ “The site supported more than 2500 simultaneous visitors. having response times of less than 1.5 seconds.” |

## b. The exhibits as printed

### Table 1 (p. 5) — TECHNOLOGY STACK COMPONENTS

Cells found on the page: 0/0 (empty).



### Table 2 (p. 7) — Performance Metrics

Cells found on the page: 0/0 (empty).



### Table 3 (p. 8) — Comparative Performance Analysis

Cells found on the page: 0/0 (empty).



### Fig. 1 (p. 3) — System Architecture Overview

Shows the system architecture. No numbers are printed.

### Fig. 2 (p. 4) — Algorithm of the model

Shows the matching algorithm. No numbers are printed.

### Fig. 3 (p. 6) — Workflow

Shows the system workflow. No numbers are printed.

### Fig. 4 (p. 7) — Graphical overview of system performance showing target vs achieved values across key metrics.

The figure illustrates system performance, but no numeric data from the chart is available in the text layer.

### Fig. 5 (p. 8) — Comparative performance of traditional hiring methods versus the AI-enhanced platform across key recruitment metrics.

The figure illustrates comparative performance, but no numeric data from the chart is available in the text layer.

### Numbers stated in the text

- p. 2 ✓ “Over 85% of accuracy is achieved with Machine Learning applications used to identify candidate -skill matching.” — Accuracy rate of machine learning models in matching candidates to skills.
- p. 6 ✓ “A 6-month pilot experiment with 500 students and 50 recruiters in five Indian institutions- IIT. Amity, KIET Ghaziabad, NIT Kurukshetra, Delhi. University, and Sharda University – rated. performance, usability, and correspondence accuracy.” — Sample size and duration of the pilot study.
- p. 9 ✓ “According to the survey, there was high acceptance, with 89% of recruiters and 91% of students expressing satisfaction with the program.” — Percentage of recruiters and students satisfied with the recruitment platform.
- p. 9 ✓ “Students particularly appreciated AI -based resume improvement (94%) and real-time application tracking (92%), in line with current UX research on recruitment systems [6].” — Percentage of students who appreciated the resume improvement and application tracking features.
- p. 9 ✓ “Recruiters highlighted satisfaction with analytics dashboards (90%) and intelligent candidate matching (88%), which is consistent with industry expectations for AI HR tools.” — Percentage of recruiters satisfied with the analytics dashboards and candidate matching features.
- p. 9 ✓ “Perceptions of fairness: 85% of users accepted the system as less biased, reflecting  practices too. fairness research in AI recruitment [4].” — Percentage of users who perceived the AI system as less biased.
- p. 9 ✓ “The site supported more than 2500 simultaneous visitors. having response times of less than 1.5 seconds.” — The platform's load capacity and response time.
- p. 9 ✓ “Resume parsing Accuracy was 94, and a corresponding precision of. 87% and false positives under 8%.” — Accuracy, precision, and false positive metrics for the resume parsing function.

## c. The estimates mapped to the estimands

### E1 — In Recruiters' screening process, AI-enhanced platform (Recruiters) versus Traditional methods (Recruiters) on Screening efficiency.

*No estimate mapped.*

### E2 — In Recruiters' screening process, AI-enhanced platform (Recruiters) versus Traditional methods (Recruiters) on Matching accuracy.

*No estimate mapped.*

### E3 — In Recruiters' screening process, AI-enhanced platform (Recruiters) versus Traditional methods (Recruiters) on Key recruitment metrics.

*No estimate mapped.*

### E4_rec — In Recruiters' screening process, AI-enhanced platform (Recruiters) versus Descriptive (Recruiters) on Satisfaction with the program.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est1 | main | text | Descriptive survey result |  |  |  |  | 89 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “According to the survey, there was high acceptance, with 89% of recruiters and 91% of students expressing satisfaction with the program.” |  |

*Why est1 is the main estimate:* The only estimate reported for this outcome.

### E8 — In Recruiters' screening process, AI-enhanced platform (Recruiters) versus Descriptive (Recruiters) on Satisfaction with analytics dashboards.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est5 | main | text | Descriptive survey result |  |  |  |  | 90 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Recruiters highlighted satisfaction with analytics dashboards (90%) and intelligent candidate matching (88%), which is consistent with industry expectations for AI HR tools.” |  |

*Why est5 is the main estimate:* The only estimate reported for this outcome.

### E9 — In Recruiters' screening process, AI-enhanced platform (Recruiters) versus Descriptive (Recruiters) on Satisfaction with intelligent candidate matching.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est6 | main | text | Descriptive survey result |  |  |  |  | 88 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Recruiters highlighted satisfaction with analytics dashboards (90%) and intelligent candidate matching (88%), which is consistent with industry expectations for AI HR tools.” |  |

*Why est6 is the main estimate:* The only estimate reported for this outcome.

### E14_rec — In Recruiters' screening process, AI-enhanced platform (Recruiters) versus Traditional methods (Recruiters) on Comparative User satisfaction.

*No estimate mapped.*

### E4_stu — In Students' recruitment process, AI-enhanced platform (Students) versus Descriptive (Students) on Satisfaction with the program.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est2 | main | text | Descriptive survey result |  |  |  |  | 91 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “According to the survey, there was high acceptance, with 89% of recruiters and 91% of students expressing satisfaction with the program.” |  |

*Why est2 is the main estimate:* The only estimate reported for this outcome.

### E6 — In Students' recruitment process, AI-enhanced platform (Students) versus Descriptive (Students) on Satisfaction with AI-based resume improvement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est3 | main | text | Descriptive survey result |  |  |  |  | 94 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Students particularly appreciated AI -based resume improvement (94%) and real-time application tracking (92%), in line with current UX research on recruitment systems [6].” |  |

*Why est3 is the main estimate:* The only estimate reported for this outcome.

### E7 — In Students' recruitment process, AI-enhanced platform (Students) versus Descriptive (Students) on Satisfaction with real-time application tracking.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est4 | main | text | Descriptive survey result |  |  |  |  | 92 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Students particularly appreciated AI -based resume improvement (94%) and real-time application tracking (92%), in line with current UX research on recruitment systems [6].” |  |

*Why est4 is the main estimate:* The only estimate reported for this outcome.

### E14_stu — In Students' recruitment process, AI-enhanced platform (Students) versus Traditional methods (Students) on Comparative User satisfaction.

*No estimate mapped.*

### E10 — In Pooled users' feedback, AI-enhanced platform (Users) versus Descriptive (Users) on Accepted the system as less biased.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est7 | main | text | Descriptive survey result |  |  |  |  | 85 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Perceptions of fairness: 85% of users accepted the system as less biased, reflecting  practices too. fairness research in AI recruitment [4].” |  |

*Why est7 is the main estimate:* The only estimate reported for this outcome.

### E11 — In System technical evaluation, AI-enhanced platform (System) versus Descriptive (System) on Resume parsing Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est9 | main | text | System performance evaluation |  |  |  |  | 94 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Resume parsing Accuracy was 94, and a corresponding precision of. 87% and false positives under 8%.” |  |

*Why est9 is the main estimate:* The only estimate reported for this outcome.

### E12 — In System technical evaluation, AI-enhanced platform (System) versus Descriptive (System) on Resume parsing precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est10 | main | text | System performance evaluation |  |  |  |  | 87 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Resume parsing Accuracy was 94, and a corresponding precision of. 87% and false positives under 8%.” |  |

*Why est10 is the main estimate:* The only estimate reported for this outcome.

### E13 — In System technical evaluation, AI-enhanced platform (System) versus Descriptive (System) on Resume parsing false positives.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est11 | main | text | System performance evaluation |  |  |  |  | 8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Resume parsing Accuracy was 94, and a corresponding precision of. 87% and false positives under 8%.” |  |

*Why est11 is the main estimate:* The only estimate reported for this outcome.

### E15 — In System technical evaluation, AI-enhanced platform (System) versus Target values (System) on Performance against target values.

*No estimate mapped.*

### E16 — In System technical evaluation, AI-enhanced platform (System) versus Descriptive (System) on Response time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est8 | main | text | System performance evaluation |  |  |  |  | 1.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “The site supported more than 2500 simultaneous visitors. having response times of less than 1.5 seconds.” |  |

*Why est8 is the main estimate:* The only estimate reported for this outcome.

### Estimands without a number

- E1: Table 3 is empty in the transcribed text, which should contain the comparative performance analysis numbers.
- E2: Table 3 is empty in the transcribed text, which should contain the comparative performance analysis numbers.
- E3: Table 3 is empty in the transcribed text, which should contain the comparative performance analysis numbers.
- E14_rec: The text states that traditional and AI user satisfaction outcomes could be compared, but no number is printed for this comparison.
- E14_stu: The text states that traditional and AI user satisfaction outcomes could be compared, but no number is printed for this comparison.
- E15: Table 2, which contains the target vs achieved values, is empty in the transcribed text.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 6 ✓) |
| research_design | "quasi_experiment" (p. 6 ✓) |
| identification_strategy | "none" (p. 7 ✓) |
| experimental_design | "across_person" (p. 6 ✓) |
| unit_of_analysis | "individual" (p. 6 ✓) |
| data_source | ["experimental_data"] (p. 6 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 550 (p. 6 ✓) |
| preregistered | "not_stated" (p. 6 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" (p. 6 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply", "demand"] (p. 6 ✓) |
| study_notes | "The study evaluates an AI-enhanced recruitment portal on both students (candidates) and recruiters." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Students' recruitment process" |
| task_label | null (p. 3 ✓) |
| soc_major_group | "not_applicable" (p. 3 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "Students using the platform to apply for positions and optimize their resumes (general work)." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Traditional methods (Students)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["India"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "traditional methods of hiring" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI-enhanced platform (Students)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["India"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "AI-Enhanced Campus Recruitment Platform" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "AI-Enhanced Campus Recruitment Portal" (p. 2 ✓) |
| ai_role | "ai_review" (p. 3 ✓) |
| ai_use_required | "required" (p. 6 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Descriptive (Students)" |
| is_baseline | true |
| control_type | "none" (p. 9 ✓) |
| sample_population | "students" (p. 9 ✓) |
| sample_population_type | "students" (p. 9 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["India"] (p. 6 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "No comparison" (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 9 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Recruiters' screening process" |
| task_label | "evaluating_classifying" (p. 3 ✓) |
| soc_major_group | "13" (p. 3 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "Recruiters evaluate and screen candidates based on AI matching." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Traditional methods (Recruiters)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "recruiters" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["India"] (p. 6 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "traditional methods of hiring" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI-enhanced platform (Recruiters)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "recruiters" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["India"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "AI-Enhanced Campus Recruitment Platform" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "AI-Enhanced Campus Recruitment Portal" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 3 ✓) |
| ai_use_required | "required" (p. 6 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Descriptive (Recruiters)" |
| is_baseline | true |
| control_type | "none" (p. 9 ✓) |
| sample_population | "recruiters" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["India"] (p. 6 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "No comparison" (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 9 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "System technical evaluation" |
| task_label | null (p. 9 ✓) |
| soc_major_group | "not_applicable" (p. 9 ✓) |
| task_structure | "closed" (p. 9 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Technical evaluation of system performance without active user work tasks (AI only output / market result)." |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Descriptive (System)" |
| is_baseline | true |
| control_type | "none" (p. 9 ✓) |
| sample_population | "system metrics" (p. 9 ✓) |
| sample_population_type | "ai_alone" (p. 9 ✓) |
| sample_expertise | "not_applicable" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["India"] (p. 9 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "No comparison" (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 9 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Target values (System)" |
| is_baseline | true |
| control_type | "external_norm" (p. 7 ✓) |
| sample_population | "target metrics" (p. 7 ✓) |
| sample_population_type | "ai_alone" (p. 7 ✓) |
| sample_expertise | "not_applicable" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["India"] (p. 7 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "Target values" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI-enhanced platform (System)" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "system metrics" (p. 7 ✓) |
| sample_population_type | "ai_alone" (p. 7 ✓) |
| sample_expertise | "not_applicable" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["India"] (p. 7 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "AI-Enhanced Campus Recruitment Platform" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "AI-Enhanced Campus Recruitment Portal" (p. 2 ✓) |
| ai_role | "ai_only" (p. 9 ✓) |
| ai_use_required | "required" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Pooled users' feedback" |
| task_label | null (p. 9 ✓) |
| soc_major_group | "not_applicable" (p. 9 ✓) |
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Pooled survey results evaluating perception of fairness." |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Descriptive (Users)" |
| is_baseline | true |
| control_type | "none" (p. 9 ✓) |
| sample_population | "users" (p. 9 ✓) |
| sample_population_type | "general_population" (p. 9 ✓) |
| sample_expertise | "mixed" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["India"] (p. 6 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "No comparison" (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 9 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "AI-enhanced platform (Users)" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "users" (p. 9 ✓) |
| sample_population_type | "general_population" (p. 9 ✓) |
| sample_expertise | "mixed" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["India"] (p. 6 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "AI-Enhanced Campus Recruitment Platform" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "AI-Enhanced Campus Recruitment Portal" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| ai_use_required | "required" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

## The assembled record and its checks

4 task(s), 11 arm(s), 22 result row(s) (11 reference-arm rows, 22 marked main). Quotes found: 191/191.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C2 |  | Satisfaction with the program | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Satisfaction with the program | full sample |  | main | ✓ |  | 91 |  |  |  |  | text |
| T1 | C2 |  | Satisfaction with AI-based resume improvement | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Satisfaction with AI-based resume improvement | full sample |  | main | ✓ |  | 94 |  |  |  |  | text |
| T1 | C2 |  | Satisfaction with real-time application tracking | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Satisfaction with real-time application tracking | full sample |  | main | ✓ |  | 92 |  |  |  |  | text |
| T2 | C4 |  | Satisfaction with the program | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C4 | Satisfaction with the program | full sample |  | main | ✓ |  | 89 |  |  |  |  | text |
| T2 | C4 |  | Satisfaction with analytics dashboards | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C4 | Satisfaction with analytics dashboards | full sample |  | main | ✓ |  | 90 |  |  |  |  | text |
| T2 | C4 |  | Satisfaction with intelligent candidate matching | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C4 | Satisfaction with intelligent candidate matching | full sample |  | main | ✓ |  | 88 |  |  |  |  | text |
| T3 | C5 |  | Response time | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T3 | C5 | Response time | full sample |  | main | ✓ |  | 1.5 |  |  |  |  | text |
| T3 | C5 |  | Resume parsing Accuracy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T3 | C5 | Resume parsing Accuracy | full sample |  | main | ✓ |  | 94 |  |  |  |  | text |
| T3 | C5 |  | Resume parsing precision | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T3 | C5 | Resume parsing precision | full sample |  | main | ✓ |  | 87 |  |  |  |  | text |
| T3 | C5 |  | Resume parsing false positives | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T3 | C5 | Resume parsing false positives | full sample |  | main | ✓ |  | 8 |  |  |  |  | text |
| T4 | C7 |  | Accepted the system as less biased | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T4 | C7 | Accepted the system as less biased | full sample |  | main | ✓ |  | 85 |  |  |  |  | text |

### Checks: 1 failing, 16 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 550 does not appear in its quote
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O14
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C3 on O4
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C3 on O8
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C3 on O9
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C4 on O1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C4 on O14
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C4 on O3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C4 on O2
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T3 vs C5 on O15
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T3 vs C6 on O13
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T3 vs C6 on O12
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T3 vs C6 on O11
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T3 vs C6 on O16
