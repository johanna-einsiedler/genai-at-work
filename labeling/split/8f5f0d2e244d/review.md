# Split extraction, a trial — AI in Performance Management: AI as a Tool for Instant Assessments and Feedback in the Flow of Employee Transactions (8f5f0d2e244d)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 82,761 input and 58,801 output tokens, about $0.87. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Insurance sales manager tasks | Managers processed requests, concluded insurance contracts, attracted clients, and answered inquiries over a three-month period. | insurance service managers | p. 7 ✓ “received calls/online or offline meetings with clients from the cold and/or hot client base, conducting consultations on available insurance services, etc.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control Group | The control group continued to work as usual. | insurance service managers | 123 | p. 5 ✓ “The respondents were randomly divided into an experimental group (124 individuals) and a control group (123 individuals).” | p. 5 ✓ “The control group continued to work as usual.” |
| C2 | T1 | yes | no_ai_prior | Experimental Group (Pre-program) | The data from the past three working months were taken into account. | insurance service managers | 124 | p. 5 ✓ “The respondents were randomly divided into an experimental group (124 individuals) and a control group (123 individuals).” | p. 4 ✓ “The data from the past three working months were taken into account.” |
| T1 | T1 |  |  | Experimental Group (Post-program) | the intervention of the AI-based chatbot was implemented in the work of the experimental group of managers. | insurance service managers | 124 | p. 5 ✓ “The respondents were randomly divided into an experimental group (124 individuals) and a control group (123 individuals).” | p. 5 ✓ “At the third stage, the intervention of the AI-based chatbot was implemented in the work of the experimental group of managers.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Total number of processed requests | requests | up | performance | output_count | productivity_time | worker | Recording of key quantitative indicators from the company's internal KPI evaluation practices. | p. 7 ✓ “1. A total number of processed requests within a given time unit (k1) – received calls/online or offline meetings with clients from the cold and/or hot client base” |
| O2 | Total number of successfully concluded insurance contracts | contracts | up | performance | output_count | productivity_time | worker | Recording of key quantitative indicators from the company's internal KPI evaluation practices. | p. 7 ✓ “2. A total number of successfully concluded insurance contracts within a given time unit (k2) – signed agreements between the company and the client regarding the provision of any insurance services” |
| O3 | Total number of successfully attracted clients | clients | up | performance | output_count | productivity_time | worker | Recording of key quantitative indicators from the company's internal KPI evaluation practices. | p. 8 ✓ “3. A total number of successfully attracted clients within a given time unit (k3) – individuals (both natural and legal) who entered into an insurance agreement again” |
| O4 | Average duration of processing one insurance request | seconds | down | performance | duration | productivity_time | worker | Recording of key quantitative indicators from the company's internal KPI evaluation practices. | p. 8 ✓ “4. The average duration of processing one insurance request within a given time unit (k4) – the time, in seconds, that an average manager takes to process a single request” |
| O5 | Task Performance | 0-4 scale | up | subjective |  | other | worker | Individual Work Performance Questionnaire (IWPQ) 18-item self-assessment format. | p. 9 ✓ “Questions #1–13 (task performance and contextual performance) (0 – Rarely; 1 – Sometimes; 2 – Regularly; 3 – Often; 4 – Always)” |
| O6 | Contextual Performance | 0-4 scale | up | subjective |  | other | worker | Individual Work Performance Questionnaire (IWPQ) 18-item self-assessment format. | p. 9 ✓ “The primary scale for comparing work productivity was the Individual Work Performance Questionnaire (IWPQ) methodology.” |
| O7 | Counterproductive Work Behavior | 0-4 scale | down | subjective |  | other | worker | Individual Work Performance Questionnaire (IWPQ) 18-item self-assessment format. | p. 9 ✓ “Questions #14–18 (counterproductive work behavior) (0 – Never; 1 – Rarely; 2 – Sometimes; 3 – Regularly; 4 – Often).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | post-program implementation | ai_vs_no_ai |  | Table 5 | In T1, EG versus CG on Total number of processed requests, at post-program implementation | p. 15 ✓ “This allowed for an increase in the total number of applications processed per employee to an average of 481.03 over three measured months, while the CG dynamics showed only a slight organic increase (292.28) ( p =0.001).” |
| E2 | T1 | T1 vs C2 | O1 | full sample | post-program implementation | pre_vs_post |  | Table 5 | In T1, EG versus EG_pre on Total number of processed requests, at post-program implementation | p. 12 ✓ “As a result of the reduction in the average application processing time (to 234.12 s), an optimization of the processing quantity was achieved, with an increase to 481.03 ( p =0.001, within-group).” |
| E3 | T1 | T1 vs C | O2 | full sample | post-program implementation | ai_vs_no_ai |  | Table 5 | In T1, EG versus CG on Total number of successfully concluded insurance contracts, at post-program implementation | p. 12 ✓ “k2 Between groups 197.93 69.381 6.156 110 0.001 0.892” |
| E4 | T1 | T1 vs C2 | O2 | full sample | post-program implementation | pre_vs_post |  | Table 5 | In T1, EG versus EG_pre on Total number of successfully concluded insurance contracts, at post-program implementation | p. 12 ✓ “Within the group 10.527 54 0.000 0.879” |
| E5 | T1 | T1 vs C | O3 | full sample | post-program implementation | ai_vs_no_ai |  | Table 5 | In T1, EG versus CG on Total number of successfully attracted clients, at post-program implementation | p. 15 ✓ “The highest effect, as measured by Cohen’s d, was observed in k3, which refers to the number of effectively engaged customers who recommended the services of the brands.” |
| E6 | T1 | T1 vs C2 | O3 | full sample | post-program implementation | pre_vs_post |  | Table 5 | In T1, EG versus EG_pre on Total number of successfully attracted clients, at post-program implementation | p. 15 ✓ “This number significantly increased due to the EG's interaction with the chatbot (p =0.000), while the values in the CG, conversely, decreased.” |
| E7 | T1 | T1 vs C | O4 | full sample | post-program implementation | ai_vs_no_ai |  | Table 5 | In T1, EG versus CG on Average duration of processing one insurance request, at post-program implementation | p. 12 ✓ “k4 Between groups 234.12 500.45 −5.517 110 0.000 0.899” |
| E8 | T1 | T1 vs C2 | O4 | full sample | post-program implementation | pre_vs_post |  | Table 5 | In T1, EG versus EG_pre on Average duration of processing one insurance request, at post-program implementation | p. 15 ✓ “The most significant impact should be noted in terms of reducing the processing time of applications, with an average reduction of 4.25 min (EG: before (489.01); after (234.12) p =0.003).” |
| E9 | T1 | T1 vs C | O5 | full sample | post-program implementation | ai_vs_no_ai |  | Table 5, Table 6 | In T1, EG versus CG on Task Performance, at post-program implementation | p. 12 ✓ “Task Performance (IWPQ) Between groups 3.6008 2.482 4.989 110 0.004 0.777” |
| E10 | T1 | T1 vs C2 | O5 | full sample | post-program implementation | pre_vs_post |  | Table 5 | In T1, EG versus EG_pre on Task Performance, at post-program implementation | p. 16 ✓ “The subscale "Task Performance" showed a significant internal improvement in the EG, reaching 3.6008 (out of a possible 4) ( p =0.002).” |
| E11 | T1 | T1 vs C | O6 | full sample | post-program implementation | ai_vs_no_ai |  | Table 5, Table 6 | In T1, EG versus CG on Contextual Performance, at post-program implementation | p. 12 ✓ “Contextual Performance (IWPQ) Between groups 3.44175 2.500875 6.468 110 0.003 0.689” |
| E12 | T1 | T1 vs C2 | O6 | full sample | post-program implementation | pre_vs_post |  | Table 5 | In T1, EG versus EG_pre on Contextual Performance, at post-program implementation | p. 16 ✓ “A high score was also achieved in the subscale "Contextual Productivity" (EG: after (3.44175), p =0.003)” |
| E13 | T1 | T1 vs C | O7 | full sample | post-program implementation | ai_vs_no_ai |  | Table 5, Table 6 | In T1, EG versus CG on Counterproductive Work Behavior, at post-program implementation | p. 12 ✓ “Counterproductive Work Behavior (IWPQ) Between groups 0.75 3.478 −7.255 110 0.003 0.808” |
| E14 | T1 | T1 vs C2 | O7 | full sample | post-program implementation | pre_vs_post |  | Table 5 | In T1, EG versus EG_pre on Counterproductive Work Behavior, at post-program implementation | p. 16 ✓ “and a reduction in counterproductive behavior was noted among managers using the "Insured Bot" program (EG: (0.75), p =0.002).” |

## b. The exhibits as printed

### Table 1 (p. 5) — Table 1 Characteristics of the respondent sample (quantitative)

Cells found on the page: 48/48 (table_cells).

|  | Experimental group | Control group |
|---|---|---|
| Gender | Female | Male | Female | Male |
| Number | 90 | 34 | 81 | 42 |
| Age | 21–31 years | 31– 41 years | 41–55 years | 21–31 years | 31– 41 years | 41–55 years |
| Quantity | 27 | 64 | 33 | 12 | 44 | 67 |
| Total work experience | Up to 1 year | 1–5 years | 5 + years | Up to 1 year | 1–5 years | 5 + years |
| Quantity | 27 | 82 | 15 | 11 | 89 | 23 |
| Work experience at the (studied) enterprises | Up to 1 year | 1–5 years | 5 + years | Up to 1 year | 1–5 years | 5 + years |
| Quantity | 10 | 99 | 15 | 29 | 76 | 18 |
| Presence of higher education in the relevant field | Yes | No | Yes | No |
| Quantity | 73 | 51 | 57 | 66 |
| Experience of interacting with AI at work | Yes | No | Yes | No |
| Quantity | 92 | 32 | 83 | 40 |

### Table 2 (p. 7) — Table 2 Interaction scheme with the Chatbot based on specific queries

Cells found on the page: 3/3 (table_cells).

| Intent | Situation | Principle |
|---|---|---|
| Policy search | Consultative incoming call from a client. Search for a favorable life insurance offer for a retired man | The manager enters a query into the chatbot in real-time, using key details from the conversation (age, gender, insurance policy needs, financial preferences) |
|  |  | The system searches for the required offer in the database of available services from the specific company. The AI analyzes the offers, generating the best options and alternatives |
|  |  | Time: up to 1 min |
| Weekly report. Document search | Creation of a weekly report on services rendered. Human error factor: absence of a physical document copy in the client's folder | The manager enters the client’s data into the chatbot and requests the specific document |
|  |  | The system provides the PDF file of the required contract |
|  |  | Time: up to 45 s |
| Dissatisfied customer | Dealing with negative feed-back. Communication with a client dissatis-fied with the quality of com-munication with another manager | The manager enters the client’s details and outlines the issue using keywords such as "unsatisfactory communication," "client does not want to continue cooperation," etc |
|  |  | The system suggests the most opti-mal solutions, calculating the steps that are most beneficial for both the client and the company (consider-ing the standard procedure, such as offering a discount and/or propos-ing an unconventional solution) |
|  |  | Time: up to 3 min (possibly requir-ing a few clarifying queries) |

### Table 3 (p. 9) — Table 3 Overview of survey results for respondent sample on external factors affecting work efficiency

Cells found on the page: 12/12 (table_cells).

|  | Experimental group | Control group |
|---|---|---|
|  | Yes | No | Yes | No |
| Dissatisfaction with the work environment | 41 | 83 | 85 | 38 |
| Chronic stress | 50 | 74 | 54 | 69 |
| Labor demotivation | 26 | 98 | 24 | 99 |

### Table 4 (p. 11) — Table 4 Comparison of mean employee performance scores (before program implementation)

Cells found on the page: 46/46 (table_cells).

|  | Mean (EG) | Mean (CG) | t | df | p-value | d Cohen |
|---|---|---|---|---|---|---|
| k1 Between groups | 234.77 | 279.01 | −1.628 | 110 | 0.173 | 0.276 |
| k2 Between groups | 81.3 | 74.55 | 1.027 | 110 | 0.189 | 0.368 |
| k3 Between groups | 12.37 | 28.02 | −2.675 | 0.299 | 0.279 | 0.157 |
| k4 Between groups | 489.01 | 513.92 | −3.022 | 110 | 0.206 | 0.235 |
| Task Performance (IWPQ) Between groups | 2.508 | 2.266 | −2.873 | 110 | 0.452 | 0.258 |
| Contextual Performance (IWPQ) Between groups | 1.8825 | 2.46 | −3.196 | 110 | 0.508 | 0.323 |
| Counterproductive Work Behavior (IWPQ) Between groups | 2.908 | 3.444 | −3.16 | 110 | 0.555 | 0.281 |

*Notes:* *Significant at p < 0.05

### Table 5 (p. 12) — Table 5 Comparison of average employee performance scores (post-program implementation)

Cells found on the page: 60/60 (table_cells).

|  | Mean (EG) | Mean (CG) | t | df | p-value | d Cohen |
|---|---|---|---|---|---|---|
| k1 Between groups | 481.03 | 292.28 | 6.622 | 110 | 0.001 | 0.818 |
| Within the group |  |  | 9.638 | 54 | 0.001 | 0.829 |
| k2 Between groups | 197.93 | 69.381 | 6.156 | 110 | 0.001 | 0.892 |
| Within the group |  |  | 10.527 | 54 | 0.000 | 0.879 |
| k3 Between groups | 71.05 | 29.83 | 7.18 | 110 | 0.000 | 0.933 |
| Within the group |  |  | 11.772 | 54 | 0.000 | 0.958 |
| k4 Between groups | 234.12 | 500.45 | −5.517 | 110 | 0.000 | 0.899 |
| Within the group |  |  | −7.119 | 54 | 0.000 | 0.964 |
| Task Performance (IWPQ) Between groups | 3.6008 | 2.482 | 4.989 | 110 | 0.004 | 0.777 |
| Within the group |  |  | 5.234 | 54 | 0.002 | 0.741 |
| Contextual Performance (IWPQ) Between groups | 3.44175 | 2.500875 | 6.468 | 110 | 0.003 | 0.689 |
| Within the group |  |  | 5.619 | 54 | 0.003 | 0.718 |
| Counterproductive Work Behavior (IWPQ) Between groups | 0.75 | 3.478 | −7.255 | 110 | 0.003 | 0.808 |
| Within the group |  |  | −6.117 | 54 | 0.002 | 0.796 |

*Notes:* *Significant at p < 0.05

### Table 6 (p. 13) — Table 6 Multiple regression of the influence of external factors and the program on IWPQ of insurance sales managers

Cells found on the page: 60/60 (table_cells).

| Variable | B | Standard error | Beta | t | p |
|---|---|---|---|---|---|
| CONSTANT (Task Performance (IWPQ)) | 3.183 | 0.017 |  |  | 0.000 |
| Program | 0.409 | 0.122 | 0.458 | 4.638 | 0.000 |
| Job Environment Dissatisfaction | −0.134 | 0.032 | −0.156 | −1.278 | 0.001 |
| Chronic Stress | −0.157 | 0.028 | −0.178 | −2.518 | 0.001 |
| Labor Demotivation | −0.188 | 0.033 | −0.194 | −2.479 | 0.091 |
| CONSTANT (Contextual Performance (IWPQ)) | 3.038 | 0.55 |  |  | 0.000 |
| Program | 0.551 | 0.167 | 0.58 | 4.926 | 0.000 |
| Job Environment Dissatisfaction | −0.098 | 0.191 | −0.108 | 1.335 | 0.002 |
| Chronic Stress | −0.188 | 0.136 | −0.196 | 2.528 | 0.001 |
| Labor Demotivation | −0.143 | 0.218 | −0.152 | 2.947 | 0.000 |
| CONSTANT (Counterproductive Work Behavior (IWPQ)) | 0.318 | 0.032 |  |  | 0.000 |
| Program | −0.597 | 0.092 | −0.586 | −5.522 | 0.000 |
| Job Environment Dissatisfaction | 0.128 | 0.086 | 0.137 | 2.368 | 0.002 |
| Chronic Stress | 0.13 | 0.163 | 0.151 | 3.164 | 0.002 |
| Labor Demotivation | 0.099 | 0.176 | 0.114 | 2.936 | 0.001 |

*Notes:* *Significant at p < 0.05

### Fig. 1 (p. 8) — Fig. 1 Operational diagram of the "Insured Bot" program

Flow diagram describing the operational scheme and tools of the chatbot program.

### Numbers stated in the text

- p. 5 ✓ “The study included a sample of 247 insurance service managers from three multinational networked insurance companies operating in Europe.” — Total sample size.
- p. 5 ✓ “The respondents were randomly divided into an experimental group (124 individuals) and a control group (123 individuals).” — Sample sizes for the experimental and control groups.
- p. 11 ✓ “At present, the control group processes more applications overall (279.01), but requires, on average, more time to do so (513.92).” — Control group pre-implementation baseline scores for applications processed and time required.
- p. 11 ✓ “In contrast, the success rate of processed applications, as a gross share of total applications, is higher when analyzing the experimental group (average time: 489.01, with an average of 234.77 applications processed per participant over the three months; the success rate of implementations stands at 81.3%).” — Experimental group pre-implementation baseline performance metrics.
- p. 11 ✓ “Both groups exhibit a relatively high level of counterproductive behavior according to the reverse scale, with the control group slightly surpassing the experimental group ( p =0.555).” — Baseline level comparison for counterproductive behavior.
- p. 11 ✓ “In all aspects, a low effect size according to Cohen (below 0.4) is observed, indicating the absence of significant distinguishing results at the pre-experimental stage.” — Pre-experimental baseline Cohen's d effect size for differences between groups.
- p. 12 ✓ “As a result of the reduction in the average application processing time (to 234.12 s), an optimization of the processing quantity was achieved, with an increase to 481.03 ( p =0.001, within-group).” — Post-implementation outcome for processing time and total processed applications in the experimental group.
- p. 12 ✓ “The subscale "Task Performance" showed an improvement, reaching 3.6008 (out of 4 possible) ( p = 0.002, within-group), which indicates significant progress in areas such as task prioritization, efficiency, and communication with clients.” — Post-program task performance scores in the experimental group.
- p. 12 ✓ “The subscale "Contextual Performance" also reached high values (3.44175, p = 0.003, within-group), demonstrating a high degree of initiative, creativity, activity, and engagement in work with clients and documents, even considering the auxiliary tool of the chatbot.” — Post-program contextual performance scores in the experimental group.
- p. 12 ✓ “A key indicator of reduced counterproductive behavior in the experimental group (0.75, p =0.002, within-group) suggests the effective implementation of the chatbot in addressing complaints, dissatisfaction, and other negative effects in managers' work.” — Post-program counterproductive behavior scores in the experimental group.
- p. 14 ✓ “In this context, it is worth noting the exceptional dynamics in the responses of the experimental group in the current study to test questions such as "No. 17: I talked with my colleagues about the negative aspects of my work" (p =0.001, within-group) and others.” — Survey response improvement regarding counterproductive discussions.
- p. 15 ✓ “The most significant impact should be noted in terms of reducing the processing time of applications, with an average reduction of 4.25 min (EG: before (489.01); after (234.12) p =0.003).” — Overall reduction in average application processing time for the experimental group.
- p. 15 ✓ “This allowed for an increase in the total number of applications processed per employee to an average of 481.03 over three measured months, while the CG dynamics showed only a slight organic increase (292.28) ( p =0.001).” — Total number of applications processed outcomes comparing EG and CG.
- p. 16 ✓ “The subscale "Task Performance" showed a significant internal improvement in the EG, reaching 3.6008 (out of a possible 4) ( p =0.002).” — Task performance subscale outcome for the experimental group.
- p. 16 ✓ “A high score was also achieved in the subscale "Contextual Productivity" (EG: after (3.44175), p =0.003), and a reduction in counterproductive behavior was noted among managers using the "Insured Bot" program (EG: (0.75), p =0.002).” — Contextual productivity and counterproductive behavior outcome for the experimental group.

## c. The estimates mapped to the estimands

### E1 — In T1, EG versus CG on Total number of processed requests, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | Table 5, col d Cohen, row k1 Between groups | Difference in means (Cohen's d) |  | 292.28 |  |  | 481.03 |  |  | 0.818 | 0.818 | standardized_difference | SDs |  |  | 0.001 |  | 6.622 |  | p. 12 ✓ “0.818” | p. 15 ✓ “This allowed for an increase in the total number of applications processed per employee to an average of 481.03 over three measured months, while the CG dynamics showed only a slight organic increase (292.28) ( p =0.001).” |

*Why est_E1 is the main estimate:* Main table of results without controls.

### E2 — In T1, EG versus EG_pre on Total number of processed requests, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2 | main | Table 5, col d Cohen, row Within the group | Difference in means (Cohen's d), within-group |  | 234.77 |  |  | 481.03 |  |  | 0.829 | 0.829 | standardized_difference | SDs |  |  | 0.001 |  | 9.638 |  | p. 12 ✓ “0.829” | p. 12 ✓ “an optimization of the processing quantity was achieved, with an increase to 481.03 ( p =0.001, within-group).” |

*Why est_E2 is the main estimate:* Main table of results for within-group comparison.

### E3 — In T1, EG versus CG on Total number of successfully concluded insurance contracts, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | Table 5, col d Cohen, row k2 Between groups | Difference in means (Cohen's d) |  | 69.381 |  |  | 197.93 |  |  | 0.892 | 0.892 | standardized_difference | SDs |  |  | 0.001 |  | 6.156 |  | p. 12 ✓ “0.892” |  |

*Why est_E3 is the main estimate:* Main table of results without controls.

### E4 — In T1, EG versus EG_pre on Total number of successfully concluded insurance contracts, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | Table 5, col d Cohen, row Within the group | Difference in means (Cohen's d), within-group |  | 81.3 |  |  | 197.93 |  |  | 0.879 | 0.879 | standardized_difference | SDs |  |  | 0.0 |  | 10.527 |  | p. 12 ✓ “0.879” |  |

*Why est_E4 is the main estimate:* Main table of results for within-group comparison.

### E5 — In T1, EG versus CG on Total number of successfully attracted clients, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | Table 5, col d Cohen, row k3 Between groups | Difference in means (Cohen's d) |  | 29.83 |  |  | 71.05 |  |  | 0.933 | 0.933 | standardized_difference | SDs |  |  | 0.0 |  | 7.18 |  | p. 12 ✓ “0.933” |  |

*Why est_E5 is the main estimate:* Main table of results without controls.

### E6 — In T1, EG versus EG_pre on Total number of successfully attracted clients, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6 | main | Table 5, col d Cohen, row Within the group | Difference in means (Cohen's d), within-group |  | 12.37 |  |  | 71.05 |  |  | 0.958 | 0.958 | standardized_difference | SDs |  |  | 0.0 |  | 11.772 |  | p. 12 ✓ “0.958” |  |

*Why est_E6 is the main estimate:* Main table of results for within-group comparison.

### E7 — In T1, EG versus CG on Average duration of processing one insurance request, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7 | main | Table 5, col d Cohen, row k4 Between groups | Difference in means (Cohen's d) |  | 500.45 |  |  | 234.12 |  |  | 0.899 | 0.899 | standardized_difference | SDs |  |  | 0.0 |  | -5.517 |  | p. 12 ✓ “0.899” |  |

*Why est_E7 is the main estimate:* Main table of results without controls.

### E8 — In T1, EG versus EG_pre on Average duration of processing one insurance request, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_T5 | main | Table 5, col d Cohen, row Within the group | Difference in means (Cohen's d), within-group |  | 489.01 |  |  | 234.12 |  |  | 0.964 | 0.964 | standardized_difference | SDs |  |  | 0.0 |  | -7.119 |  | p. 12 ✓ “0.964” |  |
| est_E8_text | supporting | text | Difference in means, reported in minutes while means are in seconds. |  | 489.01 |  |  | 234.12 |  |  | 4.25 | 4.25 | mean_difference | minutes |  |  | 0.003 |  |  |  | p. 15 ✓ “The most significant impact should be noted in terms of reducing the processing time of applications, with an average reduction of 4.25 min (EG: before (489.01); after (234.12) p =0.003).” |  |

*Why est_E8_T5 is the main estimate:* Main table of results for within-group comparison.

### E9 — In T1, EG versus CG on Task Performance, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_T5 | main | Table 5, col d Cohen, row Task Performance (IWPQ) Between groups | Difference in means (Cohen's d) |  | 2.482 |  |  | 3.6008 |  |  | 0.777 | 0.777 | standardized_difference | SDs |  |  | 0.004 |  | 4.989 |  | p. 12 ✓ “0.777” |  |
| est_E9_T6 | robustness | Table 6, panel CONSTANT (Task Performance (IWPQ)), col B, row Program | Multiple regression controlling for Job Environment Dissatisfaction, Chronic Stress, and Labor Demotivation. |  | 2.482 |  |  |  |  |  | 0.409 | 0.409 | regression_coefficient | points | 0.122 |  | 0.0 |  | 4.638 |  | p. 13 ✓ “0.409” |  |

*Why est_E9_T5 is the main estimate:* Main table of results without controls.

### E10 — In T1, EG versus EG_pre on Task Performance, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | Table 5, col d Cohen, row Within the group | Difference in means (Cohen's d), within-group |  | 2.508 |  |  | 3.6008 |  |  | 0.741 | 0.741 | standardized_difference | SDs |  |  | 0.002 |  | 5.234 |  | p. 12 ✓ “0.741” | p. 12 ✓ “The subscale "Task Performance" showed an improvement, reaching 3.6008 (out of 4 possible) ( p = 0.002, within-group)” |

*Why est_E10 is the main estimate:* Main table of results for within-group comparison.

### E11 — In T1, EG versus CG on Contextual Performance, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_T5 | main | Table 5, col d Cohen, row Contextual Performance (IWPQ) Between groups | Difference in means (Cohen's d) |  | 2.500875 |  |  | 3.44175 |  |  | 0.689 | 0.689 | standardized_difference | SDs |  |  | 0.003 |  | 6.468 |  | p. 12 ✓ “0.689” |  |
| est_E11_T6 | robustness | Table 6, panel CONSTANT (Contextual Performance (IWPQ)), col B, row Program | Multiple regression controlling for Job Environment Dissatisfaction, Chronic Stress, and Labor Demotivation. |  | 2.500875 |  |  |  |  |  | 0.551 | 0.551 | regression_coefficient | points | 0.167 |  | 0.0 |  | 4.926 |  | p. 13 ✓ “0.551” |  |

*Why est_E11_T5 is the main estimate:* Main table of results without controls.

### E12 — In T1, EG versus EG_pre on Contextual Performance, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12 | main | Table 5, col d Cohen, row Within the group | Difference in means (Cohen's d), within-group |  | 1.8825 |  |  | 3.44175 |  |  | 0.718 | 0.718 | standardized_difference | SDs |  |  | 0.003 |  | 5.619 |  | p. 12 ✓ “0.718” | p. 12 ✓ “The subscale "Contextual Performance" also reached high values (3.44175, p = 0.003, within-group)” |

*Why est_E12 is the main estimate:* Main table of results for within-group comparison.

### E13 — In T1, EG versus CG on Counterproductive Work Behavior, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_T5 | main | Table 5, col d Cohen, row Counterproductive Work Behavior (IWPQ) Between groups | Difference in means (Cohen's d) |  | 3.478 |  |  | 0.75 |  |  | 0.808 | 0.808 | standardized_difference | SDs |  |  | 0.003 |  | -7.255 |  | p. 12 ✓ “0.808” |  |
| est_E13_T6 | robustness | Table 6, panel CONSTANT (Counterproductive Work Behavior (IWPQ)), col B, row Program | Multiple regression controlling for Job Environment Dissatisfaction, Chronic Stress, and Labor Demotivation. |  | 3.478 |  |  |  |  |  | -0.597 | -0.597 | regression_coefficient | points | 0.092 |  | 0.0 |  | -5.522 |  | p. 13 ✓ “-0.597” |  |

*Why est_E13_T5 is the main estimate:* Main table of results without controls.

### E14 — In T1, EG versus EG_pre on Counterproductive Work Behavior, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | Table 5, col d Cohen, row Within the group | Difference in means (Cohen's d), within-group |  | 2.908 |  |  | 0.75 |  |  | 0.796 | 0.796 | standardized_difference | SDs |  |  | 0.002 |  | -6.117 |  | p. 12 ✓ “0.796” | p. 12 ✓ “A key indicator of reduced counterproductive behavior in the experimental group (0.75, p =0.002, within-group)” |

*Why est_E14 is the main estimate:* Main table of results for within-group comparison.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "field_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data", "private_admin_data"] (p. 4 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 247 (p. 5 ✓) |
| preregistered | "not_stated" (p. 18 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "no" (p. 10 ✓) |
| focus_topic | "productivity" (p. 4 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "Field RCT evaluating the impact of an AI chatbot on insurance sales managers' performance using internal KPIs and survey data. Features both within-person and across-person comparisons." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "insurance sales manager tasks" |
| task_label | null (p. 7 ✓) |
| soc_major_group | "41" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "co_present" (p. 7 ✓) |
| task_notes | "The task represents the managers' general day-to-day work activities over a three-month period." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control Group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "insurance service managers from three multinational networked insurance companies" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Europe"] (p. 5 ✓) |
| n_arm | 123 (p. 5 ✓) |
| arm_description | "The control group continued to work as usual." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Experimental Group (Pre-program)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "insurance service managers from three multinational networked insurance companies" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Europe"] (p. 5 ✓) |
| n_arm | 124 (p. 5 ✓) |
| arm_description | "The data from the past three working months were taken into account." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Experimental Group (Post-program)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "insurance service managers from three multinational networked insurance companies" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Europe"] (p. 5 ✓) |
| n_arm | 124 (p. 5 ✓) |
| arm_description | "the intervention of the AI-based chatbot was implemented in the work of the experimental group of managers." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "Insured Bot" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 32 result row(s) (14 reference-arm rows, 28 marked main). Quotes found: 100/100.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Total number of processed requests | full sample | post-program implementation | reference | ✓ |  | 292.28 |  |  |  |  | Table 5, col d Cohen, row k1 Between groups |
| T1 | T1 | C | Total number of processed requests | full sample | post-program implementation | main | ✓ |  | 481.03 |  | 0.818 |  | 0.001 | Table 5, col d Cohen, row k1 Between groups |
| T1 | C2 |  | Total number of processed requests | full sample | post-program implementation | reference | ✓ |  | 234.77 |  |  |  |  | Table 5, col d Cohen, row Within the group |
| T1 | T1 | C2 | Total number of processed requests | full sample | post-program implementation | main | ✓ |  | 481.03 |  | 0.829 |  | 0.001 | Table 5, col d Cohen, row Within the group |
| T1 | C |  | Total number of successfully concluded insurance contracts | full sample | post-program implementation | reference | ✓ |  | 69.381 |  |  |  |  | Table 5, col d Cohen, row k2 Between groups |
| T1 | T1 | C | Total number of successfully concluded insurance contracts | full sample | post-program implementation | main | ✓ |  | 197.93 |  | 0.892 |  | 0.001 | Table 5, col d Cohen, row k2 Between groups |
| T1 | C2 |  | Total number of successfully concluded insurance contracts | full sample | post-program implementation | reference | ✓ |  | 81.3 |  |  |  |  | Table 5, col d Cohen, row Within the group |
| T1 | T1 | C2 | Total number of successfully concluded insurance contracts | full sample | post-program implementation | main | ✓ |  | 197.93 |  | 0.879 |  | 0.0 | Table 5, col d Cohen, row Within the group |
| T1 | C |  | Total number of successfully attracted clients | full sample | post-program implementation | reference | ✓ |  | 29.83 |  |  |  |  | Table 5, col d Cohen, row k3 Between groups |
| T1 | T1 | C | Total number of successfully attracted clients | full sample | post-program implementation | main | ✓ |  | 71.05 |  | 0.933 |  | 0.0 | Table 5, col d Cohen, row k3 Between groups |
| T1 | C2 |  | Total number of successfully attracted clients | full sample | post-program implementation | reference | ✓ |  | 12.37 |  |  |  |  | Table 5, col d Cohen, row Within the group |
| T1 | T1 | C2 | Total number of successfully attracted clients | full sample | post-program implementation | main | ✓ |  | 71.05 |  | 0.958 |  | 0.0 | Table 5, col d Cohen, row Within the group |
| T1 | C |  | Average duration of processing one insurance request | full sample | post-program implementation | reference | ✓ |  | 500.45 |  |  |  |  | Table 5, col d Cohen, row k4 Between groups |
| T1 | T1 | C | Average duration of processing one insurance request | full sample | post-program implementation | main | ✓ |  | 234.12 |  | 0.899 |  | 0.0 | Table 5, col d Cohen, row k4 Between groups |
| T1 | C2 |  | Average duration of processing one insurance request | full sample | post-program implementation | reference | ✓ |  | 489.01 |  |  |  |  | Table 5, col d Cohen, row Within the group |
| T1 | T1 | C2 | Average duration of processing one insurance request | full sample | post-program implementation | main | ✓ |  | 234.12 |  | 0.964 |  | 0.0 | Table 5, col d Cohen, row Within the group |
| T1 | T1 | C2 | Average duration of processing one insurance request | full sample | post-program implementation | supporting |  |  | 234.12 |  | 4.25 |  | 0.003 | text |
| T1 | C |  | Task Performance | full sample | post-program implementation | reference | ✓ |  | 2.482 |  |  |  |  | Table 5, col d Cohen, row Task Performance (IWPQ) Between groups |
| T1 | T1 | C | Task Performance | full sample | post-program implementation | main | ✓ |  | 3.6008 |  | 0.777 |  | 0.004 | Table 5, col d Cohen, row Task Performance (IWPQ) Between groups |
| T1 | T1 | C | Task Performance | full sample | post-program implementation | robustness |  |  |  |  | 0.409 | 0.122 | 0.0 | Table 6, panel CONSTANT (Task Performance (IWPQ)), col B, row Program |
| T1 | C2 |  | Task Performance | full sample | post-program implementation | reference | ✓ |  | 2.508 |  |  |  |  | Table 5, col d Cohen, row Within the group |
| T1 | T1 | C2 | Task Performance | full sample | post-program implementation | main | ✓ |  | 3.6008 |  | 0.741 |  | 0.002 | Table 5, col d Cohen, row Within the group |
| T1 | C |  | Contextual Performance | full sample | post-program implementation | reference | ✓ |  | 2.500875 |  |  |  |  | Table 5, col d Cohen, row Contextual Performance (IWPQ) Between groups |
| T1 | T1 | C | Contextual Performance | full sample | post-program implementation | main | ✓ |  | 3.44175 |  | 0.689 |  | 0.003 | Table 5, col d Cohen, row Contextual Performance (IWPQ) Between groups |
| T1 | T1 | C | Contextual Performance | full sample | post-program implementation | robustness |  |  |  |  | 0.551 | 0.167 | 0.0 | Table 6, panel CONSTANT (Contextual Performance (IWPQ)), col B, row Program |
| T1 | C2 |  | Contextual Performance | full sample | post-program implementation | reference | ✓ |  | 1.8825 |  |  |  |  | Table 5, col d Cohen, row Within the group |
| T1 | T1 | C2 | Contextual Performance | full sample | post-program implementation | main | ✓ |  | 3.44175 |  | 0.718 |  | 0.003 | Table 5, col d Cohen, row Within the group |
| T1 | C |  | Counterproductive Work Behavior | full sample | post-program implementation | reference | ✓ |  | 3.478 |  |  |  |  | Table 5, col d Cohen, row Counterproductive Work Behavior (IWPQ) Between groups |
| T1 | T1 | C | Counterproductive Work Behavior | full sample | post-program implementation | main | ✓ |  | 0.75 |  | 0.808 |  | 0.003 | Table 5, col d Cohen, row Counterproductive Work Behavior (IWPQ) Between groups |
| T1 | T1 | C | Counterproductive Work Behavior | full sample | post-program implementation | robustness |  |  |  |  | -0.597 | 0.092 | 0.0 | Table 6, panel CONSTANT (Counterproductive Work Behavior (IWPQ)), col B, row Program |
| T1 | C2 |  | Counterproductive Work Behavior | full sample | post-program implementation | reference | ✓ |  | 2.908 |  |  |  |  | Table 5, col d Cohen, row Within the group |
| T1 | T1 | C2 | Counterproductive Work Behavior | full sample | post-program implementation | main | ✓ |  | 0.75 |  | 0.796 |  | 0.002 | Table 5, col d Cohen, row Within the group |

### Checks: 34 failing, 91 warnings

- **fail** `tasks[0].results[2].stats:mean` number_not_in_quote: mean = 234.77 does not appear in its quote
- **fail** `tasks[0].results[4].stats:mean` number_not_in_quote: mean = 69.381 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = 197.93 does not appear in its quote
- **fail** `tasks[0].results[6].stats:mean` number_not_in_quote: mean = 81.3 does not appear in its quote
- **fail** `tasks[0].results[7].stats:mean` number_not_in_quote: mean = 197.93 does not appear in its quote
- **fail** `tasks[0].results[8].stats:mean` number_not_in_quote: mean = 29.83 does not appear in its quote
- **fail** `tasks[0].results[9].stats:mean` number_not_in_quote: mean = 71.05 does not appear in its quote
- **fail** `tasks[0].results[10].stats:mean` number_not_in_quote: mean = 12.37 does not appear in its quote
- **fail** `tasks[0].results[11].stats:mean` number_not_in_quote: mean = 71.05 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = 500.45 does not appear in its quote
- **fail** `tasks[0].results[13].stats:mean` number_not_in_quote: mean = 234.12 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 489.01 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 234.12 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 2.482 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = 3.6008 does not appear in its quote
- **fail** `tasks[0].results[20].stats:mean` number_not_in_quote: mean = 2.508 does not appear in its quote
- **fail** `tasks[0].results[22].stats:mean` number_not_in_quote: mean = 2.500875 does not appear in its quote
- **fail** `tasks[0].results[23].stats:mean` number_not_in_quote: mean = 3.44175 does not appear in its quote
- **fail** `tasks[0].results[25].stats:mean` number_not_in_quote: mean = 1.8825 does not appear in its quote
- **fail** `tasks[0].results[27].stats:mean` number_not_in_quote: mean = 3.478 does not appear in its quote
- **fail** `tasks[0].results[28].stats:mean` number_not_in_quote: mean = 0.75 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 2.908 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 371 exceeds sample_size 247
- **fail** `tasks[0].results[16]` sign_disagrees: effect_value 4.25 has the opposite sign of mean difference -254.89
- **fail** `estimates[est_E4]` source_cell_mismatch: effect 0.879 is not printed in the cited cell “0.829” (Table 5, row “Within the group”, column “d Cohen”)
- **fail** `estimates[est_E6]` source_cell_mismatch: effect 0.958 is not printed in the cited cell “0.829” (Table 5, row “Within the group”, column “d Cohen”)
- **fail** `estimates[est_E8_T5]` source_cell_mismatch: effect 0.964 is not printed in the cited cell “0.829” (Table 5, row “Within the group”, column “d Cohen”)
- **fail** `estimates[est_E10]` source_cell_mismatch: effect 0.741 is not printed in the cited cell “0.829” (Table 5, row “Within the group”, column “d Cohen”)
- **fail** `estimates[est_E11_T6]` source_cell_mismatch: effect 0.551 is not printed in the cited cell “0.409” (Table 6, row “Program”, column “B”)
- **fail** `estimates[est_E12]` source_cell_mismatch: effect 0.718 is not printed in the cited cell “0.829” (Table 5, row “Within the group”, column “d Cohen”)
- **fail** `estimates[est_E13_T6]` source_cell_mismatch: effect -0.597 is not printed in the cited cell “0.409” (Table 6, row “Program”, column “B”)
- **fail** `estimates[est_E14]` source_cell_mismatch: effect 0.796 is not printed in the cited cell “0.829” (Table 5, row “Within the group”, column “d Cohen”)
- **fail** `estimates[est_E2]` duplicate_source_cell: 7 estimates cite the same cell (Table 5, row 1, column 6): est_E2, est_E4, est_E6, est_E8_T5, est_E10, est_E12, est_E14
- **fail** `estimates[est_E9_T6]` duplicate_source_cell: 3 estimates cite the same cell (Table 6, row 1, column 1): est_E9_T6, est_E11_T6, est_E13_T6
- **warn** `tasks[0].results[5].effect:p_value` number_on_page_not_in_quote: p_value = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:p_value` number_on_page_not_in_quote: p_value = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.122 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:p_value` number_on_page_not_in_quote: p_value = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.167 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:p_value` number_on_page_not_in_quote: p_value = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.092 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect_value` effect_vs_means: a raw difference of 4.25 but the means 234.12 vs 489.01 differ by -254.89
- **warn** `estimates[est_E2]` number_not_in_source_row: mean_ref = 234.77 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_E2]` number_not_in_source_row: mean_treat = 481.03 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_E4]` number_not_in_source_row: p_value = 0.0 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_E4]` number_not_in_source_row: mean_ref = 81.3 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_E4]` number_not_in_source_row: mean_treat = 197.93 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_E6]` number_not_in_source_row: p_value = 0.0 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_E6]` number_not_in_source_row: mean_ref = 12.37 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_E6]` number_not_in_source_row: mean_treat = 71.05 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_E8_T5]` number_not_in_source_row: p_value = 0.0 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_E8_T5]` number_not_in_source_row: mean_ref = 489.01 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_E8_T5]` number_not_in_source_row: mean_treat = 234.12 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_E9_T6]` number_not_in_source_row: mean_ref = 2.482 is not in the cited row “Program” nor its SE row
- **warn** `estimates[est_E10]` number_not_in_source_row: p_value = 0.002 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_E10]` number_not_in_source_row: mean_ref = 2.508 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_E10]` number_not_in_source_row: mean_treat = 3.6008 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_E11_T6]` number_not_in_source_row: se = 0.167 is not in the cited row “Program” nor its SE row
- **warn** `estimates[est_E11_T6]` number_not_in_source_row: mean_ref = 2.500875 is not in the cited row “Program” nor its SE row
- **warn** `estimates[est_E12]` number_not_in_source_row: p_value = 0.003 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_E12]` number_not_in_source_row: mean_ref = 1.8825 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_E12]` number_not_in_source_row: mean_treat = 3.44175 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_E13_T6]` number_not_in_source_row: se = 0.092 is not in the cited row “Program” nor its SE row
- **warn** `estimates[est_E13_T6]` number_not_in_source_row: mean_ref = 3.478 is not in the cited row “Program” nor its SE row
- **warn** `estimates[est_E14]` number_not_in_source_row: p_value = 0.002 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_E14]` number_not_in_source_row: mean_ref = 2.908 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_E14]` number_not_in_source_row: mean_treat = 0.75 is not in the cited row “Within the group” nor its SE row
- **warn** `exhibits[Table 5].panels[0].rows[3]` exhibit_row_unreferenced: row “Within the group” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[5]` exhibit_row_unreferenced: row “Within the group” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[7]` exhibit_row_unreferenced: row “Within the group” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[9]` exhibit_row_unreferenced: row “Within the group” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[11]` exhibit_row_unreferenced: row “Within the group” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[13]` exhibit_row_unreferenced: row “Within the group” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].header[1]` exhibit_column_unreferenced: column “Mean (EG)” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[2]` exhibit_column_unreferenced: column “Mean (CG)” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].rows[2]` exhibit_row_unreferenced: row “Job Environment Dissatisfaction” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[3]` exhibit_row_unreferenced: row “Chronic Stress” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[4]` exhibit_row_unreferenced: row “Labor Demotivation” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[6]` exhibit_row_unreferenced: row “Program” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[7]` exhibit_row_unreferenced: row “Job Environment Dissatisfaction” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[8]` exhibit_row_unreferenced: row “Chronic Stress” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[9]` exhibit_row_unreferenced: row “Labor Demotivation” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[11]` exhibit_row_unreferenced: row “Program” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[12]` exhibit_row_unreferenced: row “Job Environment Dissatisfaction” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[13]` exhibit_row_unreferenced: row “Chronic Stress” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[14]` exhibit_row_unreferenced: row “Labor Demotivation” of Table 6 carries coefficients but no estimate cites it
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 7 of 7
- estimands: 14 in both runs, 0 only here, 0 only in r2
- estimates: 18 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 3/4, arms 24/24
- design cells over 0 runs and the primary: 40 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('experimental_data', 'private_admin_data') by 2 of 3 readings; also ('experimental_data',) (1)
- `tasks[0].task_label`: 'customer_interaction' by 2 of 3 readings; also None (1)
