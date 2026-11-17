# Split extraction, a trial — AI in Performance Management: AI as a Tool for Instant Assessments and Feedback in the Flow of Employee Transactions (8f5f0d2e244d)

Four passes run 2026-11-17 05:40 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 95,043 input and 62,036 output tokens, about $0.93. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Insurance sales manager job performance | Insurance sales managers processed client applications, concluded contracts, and managed client relations. Their performance was measured via internal KPIs (processing volume, duration, clients attracted) and self-assessment surveys (Individual Work Performance Questionnaire). | 247 insurance service managers | p. 5 ✓ “The study included a sample of 247 insurance service managers from three multinational networked insurance companies operating in Europe.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | Continued normal work duties without access to the AI chatbot. | Insurance sales managers | 123 | p. 5 ✓ “The respondents were randomly divided into an experimental group (124 individuals) and a control group (123 individuals).” | p. 5 ✓ “The control group continued to work as usual.” |
| C2 | T1 | yes | no_ai_prior | Experimental group (before intervention) | Completed standard work duties in the three months prior to the implementation of the AI chatbot. | Insurance sales managers assigned to the experimental group | 124 | p. 5 ✓ “The respondents were randomly divided into an experimental group (124 individuals) and a control group (123 individuals).” | p. 4 ✓ “At the second stage, participants underwent an initial assessment regarding effectiveness.” |
| T1 | T1 |  |  | Experimental group (post intervention) | Given access to the 'Insured Bot', an AI-powered chatbot with an integrated database for handling client requests. | Insurance sales managers | 124 | p. 5 ✓ “The respondents were randomly divided into an experimental group (124 individuals) and a control group (123 individuals).” | p. 5 ✓ “At the third stage, the intervention of the AI-based chatbot was implemented in the work of the experimental group of managers.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| k1 | Total number of processed requests | requests | up | performance | output_count | productivity_time | worker | Count of received calls, online or offline meetings with clients from the cold and/or hot client base within a three-month period. | p. 7 ✓ “A total number of processed requests within a given time unit (k1) – received calls/online or offline meetings with clients” |
| k2 | Total number of successfully concluded insurance contracts | contracts | up | performance | output_count | productivity_time | worker | Count of signed agreements between the company and the client within a three-month period. | p. 7 ✓ “A total number of successfully concluded insurance contracts within a given time unit (k2) – signed agreements between the company and the client” |
| k3 | Total number of successfully attracted clients | clients | up | performance | output_count | productivity_time | worker | Count of individuals or entities who entered into an insurance agreement again or referred others, within a three-month period. | p. 8 ✓ “A total number of successfully attracted clients within a given time unit (k3) – individuals (both natural and legal) who entered into an insurance agreement again” |
| k4 | Average duration of processing one insurance request | seconds | down | performance | duration | productivity_time | worker | Average time in seconds required to process a single request, calculated by dividing total communication duration by total processed requests. | p. 8 ✓ “The average duration of processing one insurance request within a given time unit (k4) – the time, in seconds, that an average manager takes to process a single request” |
| iwpq_tp | Task Performance (IWPQ) | score | up | subjective |  | productivity_quality | worker | Self-reported measurement through 5 items on the Individual Work Performance Questionnaire, answering on a 0-4 Likert scale. | p. 9 ✓ “The primary scale for comparing work productivity was the Individual Work Performance Questionnaire (IWPQ) methodology. This is an 18-item self-assessment format for employees” |
| iwpq_cp | Contextual Performance (IWPQ) | score | up | subjective |  | productivity_quality | worker | Self-reported measurement through 8 items on the Individual Work Performance Questionnaire, answering on a 0-4 Likert scale. | p. 9 ✓ “The scale was developed in the Netherlands and includes three dimensions of job performance: task performance (5 questions), contextual performance (8 questions), and counterproductive work behavior (5 questions).” |
| iwpq_cwb | Counterproductive Work Behavior (IWPQ) | score | down | subjective |  | productivity_quality | worker | Self-reported measurement through 5 items on the Individual Work Performance Questionnaire, answering on a 0-4 Likert scale. | p. 9 ✓ “The scale was developed in the Netherlands and includes three dimensions of job performance: task performance (5 questions), contextual performance (8 questions), and counterproductive work behavior (5 questions).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | k1 | full sample | post-program implementation | ai_vs_no_ai |  | Table 5 | In task1, Experimental group (post intervention) versus Control group on Total number of processed requests, for full sample, at post-program implementation. | p. 12 ✓ “Table 5 summarizes the post-experimental results, specifically the analysis of the same criteria, but after the implementation of the chatbot.” |
| E2 | T1 | T1 vs C2 | k1 | full sample | post-program implementation | pre_vs_post |  | Table 5 | In task1, Experimental group (post intervention) versus Experimental group (before intervention) on Total number of processed requests, for full sample, at post-program implementation. | p. 12 ✓ “In general, it is worth noting the significant positive dynamics in the experimental group across all factors.” |
| E3 | T1 | T1 vs C | k2 | full sample | post-program implementation | ai_vs_no_ai |  | Table 5 | In task1, Experimental group (post intervention) versus Control group on Total number of successfully concluded insurance contracts, for full sample, at post-program implementation. | p. 12 ✓ “Table 5 summarizes the post-experimental results, specifically the analysis of the same criteria, but after the implementation of the chatbot.” |
| E4 | T1 | T1 vs C2 | k2 | full sample | post-program implementation | pre_vs_post |  | Table 5 | In task1, Experimental group (post intervention) versus Experimental group (before intervention) on Total number of successfully concluded insurance contracts, for full sample, at post-program implementation. | p. 12 ✓ “In general, it is worth noting the significant positive dynamics in the experimental group across all factors.” |
| E5 | T1 | T1 vs C | k3 | full sample | post-program implementation | ai_vs_no_ai |  | Table 5 | In task1, Experimental group (post intervention) versus Control group on Total number of successfully attracted clients, for full sample, at post-program implementation. | p. 12 ✓ “Table 5 summarizes the post-experimental results, specifically the analysis of the same criteria, but after the implementation of the chatbot.” |
| E6 | T1 | T1 vs C2 | k3 | full sample | post-program implementation | pre_vs_post |  | Table 5 | In task1, Experimental group (post intervention) versus Experimental group (before intervention) on Total number of successfully attracted clients, for full sample, at post-program implementation. | p. 12 ✓ “In general, it is worth noting the significant positive dynamics in the experimental group across all factors.” |
| E7 | T1 | T1 vs C | k4 | full sample | post-program implementation | ai_vs_no_ai |  | Table 5 | In task1, Experimental group (post intervention) versus Control group on Average duration of processing one insurance request, for full sample, at post-program implementation. | p. 12 ✓ “Table 5 summarizes the post-experimental results, specifically the analysis of the same criteria, but after the implementation of the chatbot.” |
| E8 | T1 | T1 vs C2 | k4 | full sample | post-program implementation | pre_vs_post |  | Table 5 | In task1, Experimental group (post intervention) versus Experimental group (before intervention) on Average duration of processing one insurance request, for full sample, at post-program implementation. | p. 12 ✓ “In general, it is worth noting the significant positive dynamics in the experimental group across all factors.” |
| E9 | T1 | T1 vs C | iwpq_tp | full sample | post-program implementation | ai_vs_no_ai |  | Table 5, Table 6 | In task1, Experimental group (post intervention) versus Control group on Task Performance (IWPQ), for full sample, at post-program implementation. | p. 12 ✓ “Table 5 summarizes the post-experimental results, specifically the analysis of the same criteria, but after the implementation of the chatbot.” |
| E10 | T1 | T1 vs C2 | iwpq_tp | full sample | post-program implementation | pre_vs_post |  | Table 5 | In task1, Experimental group (post intervention) versus Experimental group (before intervention) on Task Performance (IWPQ), for full sample, at post-program implementation. | p. 12 ✓ “In general, it is worth noting the significant positive dynamics in the experimental group across all factors.” |
| E11 | T1 | T1 vs C | iwpq_cp | full sample | post-program implementation | ai_vs_no_ai |  | Table 5, Table 6 | In task1, Experimental group (post intervention) versus Control group on Contextual Performance (IWPQ), for full sample, at post-program implementation. | p. 12 ✓ “Table 5 summarizes the post-experimental results, specifically the analysis of the same criteria, but after the implementation of the chatbot.” |
| E12 | T1 | T1 vs C2 | iwpq_cp | full sample | post-program implementation | pre_vs_post |  | Table 5 | In task1, Experimental group (post intervention) versus Experimental group (before intervention) on Contextual Performance (IWPQ), for full sample, at post-program implementation. | p. 12 ✓ “In general, it is worth noting the significant positive dynamics in the experimental group across all factors.” |
| E13 | T1 | T1 vs C | iwpq_cwb | full sample | post-program implementation | ai_vs_no_ai |  | Table 5, Table 6 | In task1, Experimental group (post intervention) versus Control group on Counterproductive Work Behavior (IWPQ), for full sample, at post-program implementation. | p. 12 ✓ “Table 5 summarizes the post-experimental results, specifically the analysis of the same criteria, but after the implementation of the chatbot.” |
| E14 | T1 | T1 vs C2 | iwpq_cwb | full sample | post-program implementation | pre_vs_post |  | Table 5 | In task1, Experimental group (post intervention) versus Experimental group (before intervention) on Counterproductive Work Behavior (IWPQ), for full sample, at post-program implementation. | p. 12 ✓ “In general, it is worth noting the significant positive dynamics in the experimental group across all factors.” |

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
| Policy search | Consultative incoming call from a client. Search for a favorable life insurance offer for a retired man | The manager enters a query into the chatbot in real-time, using key details from the conversation (age, gender, insurance policy needs, financial preferences) The system searches for the required offer in the database of available services from the specific company. The AI analyzes the offers, generating the best options and alternatives Time: up to 1 min |
| Weekly report. Document search | Creation of a weekly report on services rendered. Human error factor: absence of a physical document copy in the client's folder | The manager enters the client’s data into the chatbot and requests the specific document The system provides the PDF file of the required contract Time: up to 45 s |
| Dissatisfied customer | Dealing with negative feedback. Communication with a client dissatisfied with the quality of communication with another manager | The manager enters the client’s details and outlines the issue using keywords such as "unsatisfactory communication," "client does not want to continue cooperation," etc The system suggests the most optimal solutions, calculating the steps that are most beneficial for both the client and the company (considering the standard procedure, such as offering a discount and/or proposing an unconventional solution) Time: up to 3 min (possibly requiring a few clarifying queries) |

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

Diagram showing operational workflow of the chatbot program

### Numbers stated in the text

- p. 5 ✓ “The study included a sample of 247 insurance service managers from three multinational networked insurance companies operating in Europe.” — Total sample size
- p. 5 ✓ “The respondents were randomly divided into an experimental group (124 individuals) and a control group (123 individuals).” — Sample sizes for experimental and control groups
- p. 6 ✓ “In the first month of usage, a mentor (author, manager, or programmer) was assigned to every 7 managers to provide guidance on proper communication with the chatbot.” — Mentor assignment ratio
- p. 6 ✓ “In the following 2 months, managers had free access to the chatbot and could use it as needed.” — Duration of free access to the chatbot
- p. 9 ✓ “The primary reliability data comes from an analysis of the scale’s functioning based on a study of 368 employees, which demonstrated its adequacy, reliability, and ease of use (Ramos-Villagrasa et al., 2019).” — Sample size in the original validation study of the scale
- p. 11 ✓ “At present, the control group processes more applications overall (279.01), but requires, on average, more time to do so (513.92).” — Control group application processing metrics
- p. 11 ✓ “In contrast, the success rate of processed applications, as a gross share of total applications, is higher when analyzing the experimental group (average time: 489.01, with an average of 234.77 applications processed per participant over the three months; the success rate of implementations stands at 81.3%).” — Experimental group processing metrics and success rate
- p. 12 ✓ “As a result of the reduction in the average application processing time (to 234.12 s), an optimization of the processing quantity was achieved, with an increase to 481.03 ( p =0.001, within-group).” — Changes in processing time and quantity in the experimental group
- p. 12 ✓ “The subscale "Task Performance" showed an improvement, reaching 3.6008 (out of 4 possible) ( p = 0.002, within-group), which indicates significant progress in areas such as task prioritization, efficiency, and communication with clients.” — Improvement in Task Performance subscale score
- p. 12 ✓ “The subscale "Contextual Performance" also reached high values (3.44175, p = 0.003, within-group), demonstrating a high degree of initiative, creativity, activity, and engagement in work with clients and documents, even considering the auxiliary tool of the chatbot.” — Contextual Performance subscale score
- p. 12 ✓ “A key indicator of reduced counterproductive behavior in the experimental group (0.75, p =0.002, within-group) suggests the effective implementation of the chatbot in addressing complaints, dissatisfaction, and other negative effects in managers' work.” — Reduced counterproductive behavior in the experimental group
- p. 14 ✓ “In this context, it is worth noting the exceptional dynamics in the responses of the experimental group in the current study to test questions such as "No. 17: I talked with my colleagues about the negative aspects of my work" (p =0.001, within-group) and others.” — Significance of responses to test question No. 17 in the experimental group
- p. 15 ✓ “The most significant impact should be noted in terms of reducing the processing time of applications, with an average reduction of 4.25 min (EG: before (489.01); after (234.12) p =0.003).” — Reduction in average application processing time in the experimental group
- p. 15 ✓ “This allowed for an increase in the total number of applications processed per employee to an average of 481.03 over three measured months, while the CG dynamics showed only a slight organic increase (292.28) ( p =0.001).” — Increase in total applications processed per employee for both groups
- p. 16 ✓ “The subscale "Task Performance" showed a significant internal improvement in the EG, reaching 3.6008 (out of a possible 4) ( p =0.002).” — Task Performance subscale improvement in the experimental group
- p. 16 ✓ “A high score was also achieved in the subscale "Contextual Productivity" (EG: after (3.44175), p =0.003), and a reduction in counterproductive behavior was noted among managers using the "Insured Bot" program (EG: (0.75), p =0.002).” — Contextual Productivity and counterproductive behavior scores in the experimental group

## c. The estimates mapped to the estimands

### E1 — In task1, Experimental group (post intervention) versus Control group on Total number of processed requests, for full sample, at post-program implementation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 5, col d Cohen, row k1 Between groups | Unadjusted mean comparison |  | 292.28 |  |  | 481.03 |  |  | 0.818 | 0.818 | standardized_difference | SDs |  |  | 0.001 | 0.001 | 6.622 |  | p. 12 ✓ “k1 Between groups \| 481.03 \| 292.28 \| 6.622 \| 110 \| 0.001 \| 0.818” | p. 15 ✓ “This allowed for an increase in the total number of applications processed per employee to an average of 481.03 over three measured months, while the CG dynamics showed only a slight organic increase (292.28) ( p =0.001).” |

*Why est_1 is the main estimate:* Main table presenting the core results

### E2 — In task1, Experimental group (post intervention) versus Experimental group (before intervention) on Total number of processed requests, for full sample, at post-program implementation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Table 5, col d Cohen, row Within the group | Within-subject comparison |  |  |  |  |  |  |  | 0.829 | 0.829 | standardized_difference | SDs |  |  | 0.001 | 0.001 | 9.638 |  | p. 12 ✓ “Within the group \|  \|  \| 9.638 \| 54 \| 0.001 \| 0.829” | p. 12 ✓ “As a result of the reduction in the average application processing time (to 234.12 s), an optimization of the processing quantity was achieved, with an increase to 481.03 ( p =0.001, within-group).” |

*Why est_2 is the main estimate:* Main table presenting the core results

### E3 — In task1, Experimental group (post intervention) versus Control group on Total number of successfully concluded insurance contracts, for full sample, at post-program implementation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table 5, col d Cohen, row k2 Between groups | Unadjusted mean comparison |  | 69.381 |  |  | 197.93 |  |  | 0.892 | 0.892 | standardized_difference | SDs |  |  | 0.001 | 0.001 | 6.156 |  | p. 12 ✓ “k2 Between groups \| 197.93 \| 69.381 \| 6.156 \| 110 \| 0.001 \| 0.892” |  |

*Why est_3 is the main estimate:* Main table presenting the core results

### E4 — In task1, Experimental group (post intervention) versus Experimental group (before intervention) on Total number of successfully concluded insurance contracts, for full sample, at post-program implementation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table 5, col d Cohen, row Within the group | Within-subject comparison |  |  |  |  |  |  |  | 0.879 | 0.879 | standardized_difference | SDs |  |  | 0.0 | 0.000 | 10.527 |  | p. 12 ✓ “Within the group \|  \|  \| 10.527 \| 54 \| 0.000 \| 0.879” |  |

*Why est_4 is the main estimate:* Main table presenting the core results

### E5 — In task1, Experimental group (post intervention) versus Control group on Total number of successfully attracted clients, for full sample, at post-program implementation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table 5, col d Cohen, row k3 Between groups | Unadjusted mean comparison |  | 29.83 |  |  | 71.05 |  |  | 0.933 | 0.933 | standardized_difference | SDs |  |  | 0.0 | 0.000 | 7.18 |  | p. 12 ✓ “k3 Between groups \| 71.05 \| 29.83 \| 7.18 \| 110 \| 0.000 \| 0.933” |  |

*Why est_5 is the main estimate:* Main table presenting the core results

### E6 — In task1, Experimental group (post intervention) versus Experimental group (before intervention) on Total number of successfully attracted clients, for full sample, at post-program implementation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table 5, col d Cohen, row Within the group | Within-subject comparison |  |  |  |  |  |  |  | 0.958 | 0.958 | standardized_difference | SDs |  |  | 0.0 | 0.000 | 11.772 |  | p. 12 ✓ “Within the group \|  \|  \| 11.772 \| 54 \| 0.000 \| 0.958” |  |

*Why est_6 is the main estimate:* Main table presenting the core results

### E7 — In task1, Experimental group (post intervention) versus Control group on Average duration of processing one insurance request, for full sample, at post-program implementation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 5, col d Cohen, row k4 Between groups | Unadjusted mean comparison |  | 500.45 |  |  | 234.12 |  |  | 0.899 | 0.899 | standardized_difference | SDs |  |  | 0.0 | 0.000 | -5.517 |  | p. 12 ✓ “k4 Between groups \| 234.12 \| 500.45 \| −5.517 \| 110 \| 0.000 \| 0.899” |  |

*Why est_7 is the main estimate:* Main table presenting the core results

### E8 — In task1, Experimental group (post intervention) versus Experimental group (before intervention) on Average duration of processing one insurance request, for full sample, at post-program implementation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 5, col d Cohen, row Within the group | Within-subject comparison |  |  |  |  |  |  |  | 0.964 | 0.964 | standardized_difference | SDs |  |  | 0.0 | 0.000 | -7.119 |  | p. 12 ✓ “Within the group \|  \|  \| −7.119 \| 54 \| 0.000 \| 0.964” | p. 15 ✓ “The most significant impact should be noted in terms of reducing the processing time of applications, with an average reduction of 4.25 min (EG: before (489.01); after (234.12) p =0.003).” |

*Why est_8 is the main estimate:* Main table presenting the core results

### E9 — In task1, Experimental group (post intervention) versus Control group on Task Performance (IWPQ), for full sample, at post-program implementation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 5, col d Cohen, row Task Performance (IWPQ) Between groups | Unadjusted mean comparison |  | 2.482 |  |  | 3.6008 |  |  | 0.777 | 0.777 | standardized_difference | SDs |  |  | 0.004 | 0.004 | 4.989 |  | p. 12 ✓ “Task Performance (IWPQ) Between groups \| 3.6008 \| 2.482 \| 4.989 \| 110 \| 0.004 \| 0.777” |  |
| est_10 | robustness | Table 6, col B, row Program | Multiple regression with controls |  |  |  |  |  |  |  | 0.409 | 0.409 | regression_coefficient |  | 0.122 |  | 0.0 | 0.000 | 4.638 |  | p. 13 ✓ “Program \| 0.409 \| 0.122 \| 0.458 \| 4.638 \| 0.000” |  |

*Why est_9 is the main estimate:* Main table presenting the core results

### E10 — In task1, Experimental group (post intervention) versus Experimental group (before intervention) on Task Performance (IWPQ), for full sample, at post-program implementation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 5, col d Cohen, row Within the group | Within-subject comparison |  |  |  |  |  |  |  | 0.741 | 0.741 | standardized_difference | SDs |  |  | 0.002 | 0.002 | 5.234 |  | p. 12 ✓ “Within the group \|  \|  \| 5.234 \| 54 \| 0.002 \| 0.741” | p. 12 ✓ “The subscale "Task Performance" showed an improvement, reaching 3.6008 (out of 4 possible) ( p = 0.002, within-group), which indicates significant progress in areas such as task prioritization, efficiency, and communication with clients.” |

*Why est_11 is the main estimate:* Main table presenting the core results

### E11 — In task1, Experimental group (post intervention) versus Control group on Contextual Performance (IWPQ), for full sample, at post-program implementation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 5, col d Cohen, row Contextual Performance (IWPQ) Between groups | Unadjusted mean comparison |  | 2.500875 |  |  | 3.44175 |  |  | 0.689 | 0.689 | standardized_difference | SDs |  |  | 0.003 | 0.003 | 6.468 |  | p. 12 ✓ “Contextual Performance (IWPQ) Between groups \| 3.44175 \| 2.500875 \| 6.468 \| 110 \| 0.003 \| 0.689” |  |
| est_13 | robustness | Table 6, col B, row Program | Multiple regression with controls |  |  |  |  |  |  |  | 0.551 | 0.551 | regression_coefficient |  | 0.167 |  | 0.0 | 0.000 | 4.926 |  | p. 13 ✓ “Program \| 0.551 \| 0.167 \| 0.58 \| 4.926 \| 0.000” |  |

*Why est_12 is the main estimate:* Main table presenting the core results

### E12 — In task1, Experimental group (post intervention) versus Experimental group (before intervention) on Contextual Performance (IWPQ), for full sample, at post-program implementation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table 5, col d Cohen, row Within the group | Within-subject comparison |  |  |  |  |  |  |  | 0.718 | 0.718 | standardized_difference | SDs |  |  | 0.003 | 0.003 | 5.619 |  | p. 12 ✓ “Within the group \|  \|  \| 5.619 \| 54 \| 0.003 \| 0.718” | p. 12 ✓ “The subscale "Contextual Performance" also reached high values (3.44175, p = 0.003, within-group), demonstrating a high degree of initiative, creativity, activity, and engagement in work with clients and documents, even considering the auxiliary tool of the chatbot.” |

*Why est_14 is the main estimate:* Main table presenting the core results

### E13 — In task1, Experimental group (post intervention) versus Control group on Counterproductive Work Behavior (IWPQ), for full sample, at post-program implementation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 5, col d Cohen, row Counterproductive Work Behavior (IWPQ) Between groups | Unadjusted mean comparison |  | 3.478 |  |  | 0.75 |  |  | 0.808 | 0.808 | standardized_difference | SDs |  |  | 0.003 | 0.003 | -7.255 |  | p. 12 ✓ “Counterproductive Work Behavior (IWPQ) Between groups \| 0.75 \| 3.478 \| −7.255 \| 110 \| 0.003 \| 0.808” |  |
| est_16 | robustness | Table 6, col B, row Program | Multiple regression with controls |  |  |  |  |  |  |  | -0.597 | -0.597 | regression_coefficient |  | 0.092 |  | 0.0 | 0.000 | -5.522 |  | p. 13 ✓ “Program \| −0.597 \| 0.092 \| −0.586 \| −5.522 \| 0.000” |  |

*Why est_15 is the main estimate:* Main table presenting the core results

### E14 — In task1, Experimental group (post intervention) versus Experimental group (before intervention) on Counterproductive Work Behavior (IWPQ), for full sample, at post-program implementation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 5, col d Cohen, row Within the group | Within-subject comparison |  |  |  |  |  |  |  | 0.796 | 0.796 | standardized_difference | SDs |  |  | 0.002 | 0.002 | -6.117 |  | p. 12 ✓ “Within the group \|  \|  \| −6.117 \| 54 \| 0.002 \| 0.796” | p. 12 ✓ “A key indicator of reduced counterproductive behavior in the experimental group (0.75, p =0.002, within-group) suggests the effective implementation of the chatbot in addressing complaints, dissatisfaction, and other negative effects in managers' work.” |

*Why est_17 is the main estimate:* Main table presenting the core results

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "field_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["private_admin_data", "worker_household_survey"] (p. 4 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 247 (p. 5 ✓) |
| preregistered | "not_stated" |
| incentivized | "no" (p. 10 ✓) |
| focus_topic | "productivity" (p. 4 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "Field RCT in three European insurance companies measuring internal KPIs and self-reported performance." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Insurance sales manager job performance" |
| task_label | "customer_interaction" (p. 7 ✓) |
| soc_major_group | "41" (p. 7 ✓) |
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Managers handled real client requests and used the AI to retrieve policies and suggested responses." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "insurance service managers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Europe"] (p. 5 ✓) |
| n_arm | 123 (p. 5 ✓) |
| arm_description | "Continued normal work duties without access to the AI chatbot." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Experimental group (before intervention)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "insurance service managers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Europe"] (p. 5 ✓) |
| n_arm | 124 (p. 5 ✓) |
| arm_description | "Completed standard work duties in the three months prior to the implementation of the AI chatbot." (p. 4 ✓) |
| arm_notes | "Pre-intervention state of the experimental group." |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Experimental group (post intervention)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "insurance service managers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Europe"] (p. 5 ✓) |
| n_arm | 124 (p. 5 ✓) |
| arm_description | "Given access to the 'Insured Bot', an AI-powered chatbot with an integrated database for handling client requests." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "Insured Bot" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 31 result row(s) (14 reference-arm rows, 28 marked main). Quotes found: 94/94.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Total number of processed requests | full sample | post-program implementation | reference | ✓ |  | 292.28 |  |  |  |  | Table 5, col d Cohen, row k1 Between groups |
| T1 | T1 | C | Total number of processed requests | full sample | post-program implementation | main | ✓ |  | 481.03 |  | 0.818 |  | 0.001 | Table 5, col d Cohen, row k1 Between groups |
| T1 | C2 |  | Total number of processed requests | full sample | post-program implementation | reference | ✓ |  |  |  |  |  |  | Table 5, col d Cohen, row Within the group |
| T1 | T1 | C2 | Total number of processed requests | full sample | post-program implementation | main | ✓ |  |  |  | 0.829 |  | 0.001 | Table 5, col d Cohen, row Within the group |
| T1 | C |  | Total number of successfully concluded insurance contracts | full sample | post-program implementation | reference | ✓ |  | 69.381 |  |  |  |  | Table 5, col d Cohen, row k2 Between groups |
| T1 | T1 | C | Total number of successfully concluded insurance contracts | full sample | post-program implementation | main | ✓ |  | 197.93 |  | 0.892 |  | 0.001 | Table 5, col d Cohen, row k2 Between groups |
| T1 | C2 |  | Total number of successfully concluded insurance contracts | full sample | post-program implementation | reference | ✓ |  |  |  |  |  |  | Table 5, col d Cohen, row Within the group |
| T1 | T1 | C2 | Total number of successfully concluded insurance contracts | full sample | post-program implementation | main | ✓ |  |  |  | 0.879 |  | 0.0 | Table 5, col d Cohen, row Within the group |
| T1 | C |  | Total number of successfully attracted clients | full sample | post-program implementation | reference | ✓ |  | 29.83 |  |  |  |  | Table 5, col d Cohen, row k3 Between groups |
| T1 | T1 | C | Total number of successfully attracted clients | full sample | post-program implementation | main | ✓ |  | 71.05 |  | 0.933 |  | 0.0 | Table 5, col d Cohen, row k3 Between groups |
| T1 | C2 |  | Total number of successfully attracted clients | full sample | post-program implementation | reference | ✓ |  |  |  |  |  |  | Table 5, col d Cohen, row Within the group |
| T1 | T1 | C2 | Total number of successfully attracted clients | full sample | post-program implementation | main | ✓ |  |  |  | 0.958 |  | 0.0 | Table 5, col d Cohen, row Within the group |
| T1 | C |  | Average duration of processing one insurance request | full sample | post-program implementation | reference | ✓ |  | 500.45 |  |  |  |  | Table 5, col d Cohen, row k4 Between groups |
| T1 | T1 | C | Average duration of processing one insurance request | full sample | post-program implementation | main | ✓ |  | 234.12 |  | 0.899 |  | 0.0 | Table 5, col d Cohen, row k4 Between groups |
| T1 | C2 |  | Average duration of processing one insurance request | full sample | post-program implementation | reference | ✓ |  |  |  |  |  |  | Table 5, col d Cohen, row Within the group |
| T1 | T1 | C2 | Average duration of processing one insurance request | full sample | post-program implementation | main | ✓ |  |  |  | 0.964 |  | 0.0 | Table 5, col d Cohen, row Within the group |
| T1 | C |  | Task Performance (IWPQ) | full sample | post-program implementation | reference | ✓ |  | 2.482 |  |  |  |  | Table 5, col d Cohen, row Task Performance (IWPQ) Between groups |
| T1 | T1 | C | Task Performance (IWPQ) | full sample | post-program implementation | main | ✓ |  | 3.6008 |  | 0.777 |  | 0.004 | Table 5, col d Cohen, row Task Performance (IWPQ) Between groups |
| T1 | T1 | C | Task Performance (IWPQ) | full sample | post-program implementation | robustness |  |  |  |  | 0.409 | 0.122 | 0.0 | Table 6, col B, row Program |
| T1 | C2 |  | Task Performance (IWPQ) | full sample | post-program implementation | reference | ✓ |  |  |  |  |  |  | Table 5, col d Cohen, row Within the group |
| T1 | T1 | C2 | Task Performance (IWPQ) | full sample | post-program implementation | main | ✓ |  |  |  | 0.741 |  | 0.002 | Table 5, col d Cohen, row Within the group |
| T1 | C |  | Contextual Performance (IWPQ) | full sample | post-program implementation | reference | ✓ |  | 2.500875 |  |  |  |  | Table 5, col d Cohen, row Contextual Performance (IWPQ) Between groups |
| T1 | T1 | C | Contextual Performance (IWPQ) | full sample | post-program implementation | main | ✓ |  | 3.44175 |  | 0.689 |  | 0.003 | Table 5, col d Cohen, row Contextual Performance (IWPQ) Between groups |
| T1 | T1 | C | Contextual Performance (IWPQ) | full sample | post-program implementation | robustness |  |  |  |  | 0.551 | 0.167 | 0.0 | Table 6, col B, row Program |
| T1 | C2 |  | Contextual Performance (IWPQ) | full sample | post-program implementation | reference | ✓ |  |  |  |  |  |  | Table 5, col d Cohen, row Within the group |
| T1 | T1 | C2 | Contextual Performance (IWPQ) | full sample | post-program implementation | main | ✓ |  |  |  | 0.718 |  | 0.003 | Table 5, col d Cohen, row Within the group |
| T1 | C |  | Counterproductive Work Behavior (IWPQ) | full sample | post-program implementation | reference | ✓ |  | 3.478 |  |  |  |  | Table 5, col d Cohen, row Counterproductive Work Behavior (IWPQ) Between groups |
| T1 | T1 | C | Counterproductive Work Behavior (IWPQ) | full sample | post-program implementation | main | ✓ |  | 0.75 |  | 0.808 |  | 0.003 | Table 5, col d Cohen, row Counterproductive Work Behavior (IWPQ) Between groups |
| T1 | T1 | C | Counterproductive Work Behavior (IWPQ) | full sample | post-program implementation | robustness |  |  |  |  | -0.597 | 0.092 | 0.0 | Table 6, col B, row Program |
| T1 | C2 |  | Counterproductive Work Behavior (IWPQ) | full sample | post-program implementation | reference | ✓ |  |  |  |  |  |  | Table 5, col d Cohen, row Within the group |
| T1 | T1 | C2 | Counterproductive Work Behavior (IWPQ) | full sample | post-program implementation | main | ✓ |  |  |  | 0.796 |  | 0.002 | Table 5, col d Cohen, row Within the group |

### Checks: 11 failing, 33 warnings

- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 371 exceeds sample_size 247
- **fail** `estimates[est_4]` source_cell_mismatch: effect 0.879 is not printed in the cited cell “0.829” (Table 5, row “Within the group”, column “d Cohen”)
- **fail** `estimates[est_6]` source_cell_mismatch: effect 0.958 is not printed in the cited cell “0.829” (Table 5, row “Within the group”, column “d Cohen”)
- **fail** `estimates[est_8]` source_cell_mismatch: effect 0.964 is not printed in the cited cell “0.829” (Table 5, row “Within the group”, column “d Cohen”)
- **fail** `estimates[est_11]` source_cell_mismatch: effect 0.741 is not printed in the cited cell “0.829” (Table 5, row “Within the group”, column “d Cohen”)
- **fail** `estimates[est_13]` source_cell_mismatch: effect 0.551 is not printed in the cited cell “0.409” (Table 6, row “Program”, column “B”)
- **fail** `estimates[est_14]` source_cell_mismatch: effect 0.718 is not printed in the cited cell “0.829” (Table 5, row “Within the group”, column “d Cohen”)
- **fail** `estimates[est_16]` source_cell_mismatch: effect -0.597 is not printed in the cited cell “0.409” (Table 6, row “Program”, column “B”)
- **fail** `estimates[est_17]` source_cell_mismatch: effect 0.796 is not printed in the cited cell “0.829” (Table 5, row “Within the group”, column “d Cohen”)
- **fail** `estimates[est_2]` duplicate_source_cell: 7 estimates cite the same cell (Table 5, row 1, column 6): est_2, est_4, est_6, est_8, est_11, est_14, est_17
- **fail** `estimates[est_10]` duplicate_source_cell: 3 estimates cite the same cell (Table 6, row 1, column 1): est_10, est_13, est_16
- **warn** `estimates[est_11]` number_not_in_source_row: p_value = 0.002 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_13]` number_not_in_source_row: se = 0.167 is not in the cited row “Program” nor its SE row
- **warn** `estimates[est_14]` number_not_in_source_row: p_value = 0.003 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_16]` number_not_in_source_row: se = 0.092 is not in the cited row “Program” nor its SE row
- **warn** `estimates[est_17]` number_not_in_source_row: p_value = 0.002 is not in the cited row “Within the group” nor its SE row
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
- **warn** `exhibits[Table 6].panels[0].header[3]` exhibit_column_unreferenced: column “Beta” of Table 6 is never cited although the panel is in use
- **warn** `estimates[3]` cell_text_mismatch: cell_as_printed '0.879' differs from the transcribed cell '0.829'
- **warn** `estimates[5]` cell_text_mismatch: cell_as_printed '0.958' differs from the transcribed cell '0.829'
- **warn** `estimates[7]` cell_text_mismatch: cell_as_printed '0.964' differs from the transcribed cell '0.829'
- **warn** `estimates[10]` cell_text_mismatch: cell_as_printed '0.741' differs from the transcribed cell '0.829'
- **warn** `estimates[12]` cell_text_mismatch: cell_as_printed '0.551' differs from the transcribed cell '0.409'
- **warn** `estimates[13]` cell_text_mismatch: cell_as_printed '0.718' differs from the transcribed cell '0.829'
- **warn** `estimates[15]` cell_text_mismatch: cell_as_printed '-0.597' differs from the transcribed cell '0.409'
- **warn** `estimates[16]` cell_text_mismatch: cell_as_printed '0.796' differs from the transcribed cell '0.829'
