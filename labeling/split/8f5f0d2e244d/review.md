# Split extraction, a trial — AI in Performance Management: AI as a Tool for Instant Assessments and Feedback in the Flow of Employee Transactions (8f5f0d2e244d)

Four passes run 2026-11-04 05:33 with gemini-3.1-pro-preview, prompt version 6c23d30a34+f236623eff; 100,203 input and 65,479 output tokens, about $0.99. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Insurance sales management | Managing insurance sales, including processing requests, concluding contracts, and attracting clients over a three-month period. | 247 insurance service managers from three multinational networked insurance companies | p. 5 ✓ “The study included a sample of 247 insurance service managers from three multinational networked insurance companies operating in Europe.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | Continued to work as usual without the AI chatbot intervention. | Insurance service managers | 123 | p. 5 ✓ “The respondents were randomly divided into an experimental group (124 individuals) and a control group (123 individuals).” | p. 5 ✓ “The respondents were randomly divided into an experimental group (124 individuals) and a control group (123 individuals).” |
| T1 | T1 |  |  | Experimental group | Intervention of an AI-based chatbot ('Insured Bot') in their workflow for three months. | Insurance service managers | 124 | p. 5 ✓ “The respondents were randomly divided into an experimental group (124 individuals) and a control group (123 individuals).” | p. 5 ✓ “The respondents were randomly divided into an experimental group (124 individuals) and a control group (123 individuals).” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| k1 | Total number of processed requests (k1) | requests | up | performance | output_count | productivity_time | worker | calculated from internal KPI evaluation practices over a specified time frame | p. 7 ✓ “A total number of processed requests within a given time unit (k1) – received calls/online or offline meetings with clients from the cold and/or hot client base, conducting consultations on available insurance services, etc.” |
| k2 | Total number of successfully concluded insurance contracts (k2) | contracts | up | performance | output_count | productivity_time | worker | calculated from internal KPI evaluation practices over a specified time frame | p. 7 ✓ “A total number of successfully concluded insurance contracts within a given time unit (k2) – signed agreements between the company and the client regarding the provision of any insurance services (volume, terms, etc., are not considered).” |
| k3 | Total number of successfully attracted clients (k3) | clients | up | performance | output_count | productivity_time | worker | calculated from internal KPI evaluation practices over a specified time frame | p. 8 ✓ “A total number of successfully attracted clients within a given time unit (k3) – individuals (both natural and legal) who entered into an insurance agreement again after signing an initial contract and/or referred friends, relatives, acquaintances, etc., based on recommendations.” |
| k4 | Average duration of processing one insurance request (k4) | seconds | down | performance | duration | productivity_time | worker | calculated by dividing total communication duration by the total number of processed requests | p. 8 ✓ “The average duration of processing one insurance request within a given time unit (k4) – the time, in seconds, that an average manager takes to process a single request from a cold and/or hot client base.” |
| iwpq_task | Task Performance (IWPQ) | score on a 0-4 scale | up | subjective |  | secondary_outcome | worker | Individual Work Performance Questionnaire (IWPQ) 5-item self-assessment scale | p. 9 ✓ “The scale was developed in the Netherlands and includes three dimensions of job performance: task performance (5 questions), contextual performance (8 questions), and counterproductive work behavior (5 questions).” |
| iwpq_contextual | Contextual Performance (IWPQ) | score on a 0-4 scale | up | subjective |  | secondary_outcome | worker | Individual Work Performance Questionnaire (IWPQ) 8-item self-assessment scale | p. 9 ✓ “The scale was developed in the Netherlands and includes three dimensions of job performance: task performance (5 questions), contextual performance (8 questions), and counterproductive work behavior (5 questions).” |
| iwpq_cwb | Counterproductive Work Behavior (IWPQ) | score on a 0-4 scale | down | subjective |  | secondary_outcome | worker | Individual Work Performance Questionnaire (IWPQ) 5-item self-assessment scale | p. 9 ✓ “The scale was developed in the Netherlands and includes three dimensions of job performance: task performance (5 questions), contextual performance (8 questions), and counterproductive work behavior (5 questions).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_k1 | T1 | T1 vs C | k1 | full sample | before program implementation | not_applicable | itt | Table 4 | In T1, Experimental group versus Control group on Total number of processed requests (k1), for full sample, at before program implementation | p. 11 ✓ “Table 4 presents the average values for both groups, reflecting the paradigm of the previous three months of performance evaluation.” |
| est_t4_k2 | T1 | T1 vs C | k2 | full sample | before program implementation | not_applicable | itt | Table 4 | In T1, Experimental group versus Control group on Total number of successfully concluded insurance contracts (k2), for full sample, at before program implementation | p. 11 ✓ “Table 4 presents the average values for both groups, reflecting the paradigm of the previous three months of performance evaluation.” |
| est_t4_k3 | T1 | T1 vs C | k3 | full sample | before program implementation | not_applicable | itt | Table 4 | In T1, Experimental group versus Control group on Total number of successfully attracted clients (k3), for full sample, at before program implementation | p. 11 ✓ “Table 4 presents the average values for both groups, reflecting the paradigm of the previous three months of performance evaluation.” |
| est_t4_k4 | T1 | T1 vs C | k4 | full sample | before program implementation | not_applicable | itt | Table 4 | In T1, Experimental group versus Control group on Average duration of processing one insurance request (k4), for full sample, at before program implementation | p. 11 ✓ “Table 4 presents the average values for both groups, reflecting the paradigm of the previous three months of performance evaluation.” |
| est_t4_task | T1 | T1 vs C | iwpq_task | full sample | before program implementation | not_applicable | itt | Table 4 | In T1, Experimental group versus Control group on Task Performance (IWPQ), for full sample, at before program implementation | p. 11 ✓ “Table 4 presents the average values for both groups, reflecting the paradigm of the previous three months of performance evaluation.” |
| est_t4_contextual | T1 | T1 vs C | iwpq_contextual | full sample | before program implementation | not_applicable | itt | Table 4 | In T1, Experimental group versus Control group on Contextual Performance (IWPQ), for full sample, at before program implementation | p. 11 ✓ “Table 4 presents the average values for both groups, reflecting the paradigm of the previous three months of performance evaluation.” |
| est_t4_cwb | T1 | T1 vs C | iwpq_cwb | full sample | before program implementation | not_applicable | itt | Table 4 | In T1, Experimental group versus Control group on Counterproductive Work Behavior (IWPQ), for full sample, at before program implementation | p. 11 ✓ “Table 4 presents the average values for both groups, reflecting the paradigm of the previous three months of performance evaluation.” |
| est_t5_between_k1 | T1 | T1 vs C | k1 | full sample | post-program implementation | ai_vs_no_ai | itt | Table 5 | In T1, Experimental group versus Control group on Total number of processed requests (k1), for full sample, at post-program implementation | p. 12 ✓ “Table 5 summarizes the post-experimental results, specifically the analysis of the same criteria, but after the implementation of the chatbot.” |
| est_t5_between_k2 | T1 | T1 vs C | k2 | full sample | post-program implementation | ai_vs_no_ai | itt | Table 5 | In T1, Experimental group versus Control group on Total number of successfully concluded insurance contracts (k2), for full sample, at post-program implementation | p. 12 ✓ “Table 5 summarizes the post-experimental results, specifically the analysis of the same criteria, but after the implementation of the chatbot.” |
| est_t5_between_k3 | T1 | T1 vs C | k3 | full sample | post-program implementation | ai_vs_no_ai | itt | Table 5 | In T1, Experimental group versus Control group on Total number of successfully attracted clients (k3), for full sample, at post-program implementation | p. 12 ✓ “Table 5 summarizes the post-experimental results, specifically the analysis of the same criteria, but after the implementation of the chatbot.” |
| est_t5_between_k4 | T1 | T1 vs C | k4 | full sample | post-program implementation | ai_vs_no_ai | itt | Table 5 | In T1, Experimental group versus Control group on Average duration of processing one insurance request (k4), for full sample, at post-program implementation | p. 12 ✓ “Table 5 summarizes the post-experimental results, specifically the analysis of the same criteria, but after the implementation of the chatbot.” |
| est_t5_between_task | T1 | T1 vs C | iwpq_task | full sample | post-program implementation | ai_vs_no_ai | itt | Table 5 | In T1, Experimental group versus Control group on Task Performance (IWPQ), for full sample, at post-program implementation | p. 12 ✓ “Table 5 summarizes the post-experimental results, specifically the analysis of the same criteria, but after the implementation of the chatbot.” |
| est_t5_between_contextual | T1 | T1 vs C | iwpq_contextual | full sample | post-program implementation | ai_vs_no_ai | itt | Table 5 | In T1, Experimental group versus Control group on Contextual Performance (IWPQ), for full sample, at post-program implementation | p. 12 ✓ “Table 5 summarizes the post-experimental results, specifically the analysis of the same criteria, but after the implementation of the chatbot.” |
| est_t5_between_cwb | T1 | T1 vs C | iwpq_cwb | full sample | post-program implementation | ai_vs_no_ai | itt | Table 5 | In T1, Experimental group versus Control group on Counterproductive Work Behavior (IWPQ), for full sample, at post-program implementation | p. 12 ✓ “Table 5 summarizes the post-experimental results, specifically the analysis of the same criteria, but after the implementation of the chatbot.” |
| est_t5_within_k1 | T1 | T1 vs T1 | k1 | full sample | post-program implementation | pre_vs_post | itt | Table 5 | In T1, Experimental group versus Experimental group on Total number of processed requests (k1), for full sample, at post-program implementation | p. 12 ✓ “Table 5 summarizes the post-experimental results, specifically the analysis of the same criteria, but after the implementation of the chatbot.” |
| est_t5_within_k2 | T1 | T1 vs T1 | k2 | full sample | post-program implementation | pre_vs_post | itt | Table 5 | In T1, Experimental group versus Experimental group on Total number of successfully concluded insurance contracts (k2), for full sample, at post-program implementation | p. 12 ✓ “Table 5 summarizes the post-experimental results, specifically the analysis of the same criteria, but after the implementation of the chatbot.” |
| est_t5_within_k3 | T1 | T1 vs T1 | k3 | full sample | post-program implementation | pre_vs_post | itt | Table 5 | In T1, Experimental group versus Experimental group on Total number of successfully attracted clients (k3), for full sample, at post-program implementation | p. 12 ✓ “Table 5 summarizes the post-experimental results, specifically the analysis of the same criteria, but after the implementation of the chatbot.” |
| est_t5_within_k4 | T1 | T1 vs T1 | k4 | full sample | post-program implementation | pre_vs_post | itt | Table 5 | In T1, Experimental group versus Experimental group on Average duration of processing one insurance request (k4), for full sample, at post-program implementation | p. 12 ✓ “Table 5 summarizes the post-experimental results, specifically the analysis of the same criteria, but after the implementation of the chatbot.” |
| est_t5_within_task | T1 | T1 vs T1 | iwpq_task | full sample | post-program implementation | pre_vs_post | itt | Table 5 | In T1, Experimental group versus Experimental group on Task Performance (IWPQ), for full sample, at post-program implementation | p. 12 ✓ “Table 5 summarizes the post-experimental results, specifically the analysis of the same criteria, but after the implementation of the chatbot.” |
| est_t5_within_contextual | T1 | T1 vs T1 | iwpq_contextual | full sample | post-program implementation | pre_vs_post | itt | Table 5 | In T1, Experimental group versus Experimental group on Contextual Performance (IWPQ), for full sample, at post-program implementation | p. 12 ✓ “Table 5 summarizes the post-experimental results, specifically the analysis of the same criteria, but after the implementation of the chatbot.” |
| est_t5_within_cwb | T1 | T1 vs T1 | iwpq_cwb | full sample | post-program implementation | pre_vs_post | itt | Table 5 | In T1, Experimental group versus Experimental group on Counterproductive Work Behavior (IWPQ), for full sample, at post-program implementation | p. 12 ✓ “Table 5 summarizes the post-experimental results, specifically the analysis of the same criteria, but after the implementation of the chatbot.” |
| est_t6_task | T1 | T1 vs C | iwpq_task | full sample | post-program implementation | ai_vs_no_ai | itt | Table 6 | In T1, Experimental group versus Control group on Task Performance (IWPQ), for full sample, at post-program implementation | p. 12 ✓ “Based on the data presented in Table 6, it can be concluded that, compared to the impact of the program on participants' work effectiveness, the external variables Table 5 Comparison of average employee performance” |
| est_t6_contextual | T1 | T1 vs C | iwpq_contextual | full sample | post-program implementation | ai_vs_no_ai | itt | Table 6 | In T1, Experimental group versus Control group on Contextual Performance (IWPQ), for full sample, at post-program implementation | p. 12 ✓ “Based on the data presented in Table 6, it can be concluded that, compared to the impact of the program on participants' work effectiveness, the external variables Table 5 Comparison of average employee performance” |
| est_t6_cwb | T1 | T1 vs C | iwpq_cwb | full sample | post-program implementation | ai_vs_no_ai | itt | Table 6 | In T1, Experimental group versus Control group on Counterproductive Work Behavior (IWPQ), for full sample, at post-program implementation | p. 12 ✓ “Based on the data presented in Table 6, it can be concluded that, compared to the impact of the program on participants' work effectiveness, the external variables Table 5 Comparison of average employee performance” |

## b. The exhibits as printed

### Table 1 (p. 5) — Characteristics of the respondent sample (quantitative)

Cells found on the page: 48/48 (table_cells).

|  | Experimental group | Control group |
|---|---|---|
| Gender | Female | Male | Female | Male |
| Number | 90 | 34 | 81 | 42 |
| Age | 21–31 years | 31–41 years | 41–55 years | 21–31 years | 31–41 years | 41–55 years |
| Quantity | 27 | 64 | 33 | 12 | 44 | 67 |
| Total work experience | Up to 1 year | 1–5 years | 5 + years | Up to 1 year | 1–5 years | 5 + years |
| Quantity | 27 | 82 | 15 | 11 | 89 | 23 |
| Work experience at the (studied) enterprises | Up to 1 year | 1–5 years | 5 + years | Up to 1 year | 1–5 years | 5 + years |
| Quantity | 10 | 99 | 15 | 29 | 76 | 18 |
| Presence of higher education in the relevant field | Yes | No | Yes | No |
| Quantity | 73 | 51 | 57 | 66 |
| Experience of interacting with AI at work | Yes | No | Yes | No |
| Quantity | 92 | 32 | 83 | 40 |

### Table 2 (p. 7) — Interaction scheme with the Chatbot based on specific queries

Cells found on the page: 3/3 (table_cells).

| Intent | Situation | Principle |
|---|---|---|
| Policy search | Consultative incoming call from a client. Search for a favorable life insurance offer for a retired man | The manager enters a query into the chatbot in real-time, using key details from the conversation (age, gender, insurance policy needs, financial preferences) |
|  |  | The system searches for the required offer in the database of available services from the specific company. The AI analyzes the offers, generating the best options and alternatives |
|  |  | Time: up to 1 min |
| Weekly report. Document search | Creation of a weekly report on services rendered. Human error factor: absence of a physical document copy in the client's folder | The manager enters the client’s data into the chatbot and requests the specific document |
|  |  | The system provides the PDF file of the required contract |
|  |  | Time: up to 45 s |
| Dissatisfied customer | Dealing with negative feedback. Communication with a client dissatisfied with the quality of communication with another manager | The manager enters the client’s details and outlines the issue using keywords such as "unsatisfactory communication," "client does not want to continue cooperation," etc |
|  |  | The system suggests the most optimal solutions, calculating the steps that are most beneficial for both the client and the company (considering the standard procedure, such as offering a discount and/or proposing an unconventional solution) |
|  |  | Time: up to 3 min (possibly requiring a few clarifying queries) |

### Table 3 (p. 9) — Overview of survey results for respondent sample on external factors affecting work efficiency

Cells found on the page: 12/12 (table_cells).

|  | Experimental group | Control group |
|---|---|---|
|  | Yes | No | Yes | No |
| Dissatisfaction with the work environment | 41 | 83 | 85 | 38 |
| Chronic stress | 50 | 74 | 54 | 69 |
| Labor demotivation | 26 | 98 | 24 | 99 |

### Table 4 (p. 11) — Comparison of mean employee performance scores (before program implementation)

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

### Table 5 (p. 12) — Comparison of average employee performance scores (post-program implementation)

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

### Table 6 (p. 13) — Multiple regression of the influence of external factors and the program on IWPQ of insurance sales managers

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

### Fig. 1 (p. 8) — Operational diagram of the "Insured Bot" program

Operational diagram of the 'Insured Bot' program

### Numbers stated in the text

- p. 5 ✓ “The study included a sample of 247 insurance service managers from three multinational networked insurance companies operating in Europe.” — Total sample size
- p. 5 ✓ “The respondents were randomly divided into an experimental group (124 individuals) and a control group (123 individuals).” — Sample size of experimental and control groups
- p. 6 ✓ “The program was implemented over a three-month period and covered the work spectrum of the participants.” — Duration of the program implementation
- p. 6 ✓ “In the first month of usage, a mentor (author, manager, or programmer) was assigned to every 7 managers to provide guidance on proper communication with the chatbot.” — Ratio of mentors to managers in the first month
- p. 6 ✓ “In the following 2 months, managers had free access to the chatbot and could use it as needed.” — Duration of autonomous chatbot usage
- p. 9 ✓ “This is an 18-item self-assessment format for employees, with the latest English-language implementation by Koopmans (2015).” — Number of items in the IWPQ
- p. 9 ✓ “The scale was developed in the Netherlands and includes three dimensions of job performance: task performance (5 questions), contextual performance (8 questions), and counterproductive work behavior (5 questions).” — Distribution of questions across IWPQ subscales
- p. 11 ✓ “At present, the control group processes more applications overall (279.01), but requires, on average, more time to do so (513.92).” — Control group baseline application processing and time
- p. 11 ✓ “In contrast, the success rate of processed applications, as a gross share of total applications, is higher when analyzing the experimental group (average time: 489.01, with an average of 234.77 applications processed per participant over the three months; the success rate of implementations stands at 81.3%).” — Experimental group baseline processing metrics and success rate
- p. 12 ✓ “As a result of the reduction in the average application processing time (to 234.12 s), an optimization of the processing quantity was achieved, with an increase to 481.03 ( p =0.001, within-group).” — Reduction in processing time and increase in applications processed
- p. 12 ✓ “The subscale "Task Performance" showed an improvement, reaching 3.6008 (out of 4 possible) ( p = 0.002, within-group), which indicates significant progress in areas such as task prioritization, efficiency, and communication with clients.” — Improvement in task performance score
- p. 12 ✓ “The subscale "Contextual Performance" also reached high values (3.44175, p = 0.003, within-group), demonstrating a high degree of initiative, creativity, activity, and engagement in work with clients and documents, even considering the auxiliary tool of the chatbot.” — Improvement in contextual performance score
- p. 12 ✓ “A key indicator of reduced counterproductive behavior in the experimental group (0.75, p =0.002, within-group) suggests the effective implementation of the chatbot in addressing complaints, dissatisfaction, and other negative effects in managers' work.” — Reduction in counterproductive work behavior
- p. 14 ✓ “In this context, it is worth noting the exceptional dynamics in the responses of the experimental group in the current study to test questions such as "No. 17: I talked with my colleagues about the negative aspects of my work" (p =0.001, within-group) and others.” — Significant improvement in a specific counterproductive behavior question
- p. 15 ✓ “The most significant impact should be noted in terms of reducing the processing time of applications, with an average reduction of 4.25 min (EG: before (489.01); after (234.12) p =0.003).” — Average reduction in application processing time
- p. 15 ✓ “This allowed for an increase in the total number of applications processed per employee to an average of 481.03 over three measured months, while the CG dynamics showed only a slight organic increase (292.28) ( p =0.001).” — Increase in total number of applications processed
- p. 16 ✓ “The subscale "Task Performance" showed a significant internal improvement in the EG, reaching 3.6008 (out of a possible 4) ( p =0.002).” — Significant improvement in experimental group's task performance
- p. 16 ✓ “A high score was also achieved in the subscale "Contextual Productivity" (EG: after (3.44175), p =0.003), and a reduction in counterproductive behavior was noted among managers using the "Insured Bot" program (EG: (0.75), p =0.002).” — Improvements in contextual productivity and reduced counterproductive behavior

## c. The estimates mapped to the estimands

### est_t4_k1 — In T1, Experimental group versus Control group on Total number of processed requests (k1), for full sample, at before program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_k1_main | main | Table 4, row k1 Between groups | T-test between experimental and control groups before program implementation |  | 279.01 |  |  | 234.77 |  |  | 0.276 | 0.276 | standardized_difference |  |  |  | 0.173 | 0.173 | −1.628 |  | p. 11 ✓ “k1 Between groups \| 234.77 \| 279.01 \| −1.628 \| 110 \| 0.173 \| 0.276” | p. 11 ✓ “At present, the control group processes more applications overall (279.01), but requires, on average, more time to do so (513.92).” |

*Why est_t4_k1_main is the main estimate:* Sole estimate for the before-program between-groups comparison.

### est_t4_k2 — In T1, Experimental group versus Control group on Total number of successfully concluded insurance contracts (k2), for full sample, at before program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_k2_main | main | Table 4, row k2 Between groups | T-test between experimental and control groups before program implementation |  | 74.55 |  |  | 81.3 |  |  | 0.368 | 0.368 | standardized_difference |  |  |  | 0.189 | 0.189 | 1.027 |  | p. 11 ✓ “k2 Between groups \| 81.3 \| 74.55 \| 1.027 \| 110 \| 0.189 \| 0.368” |  |

*Why est_t4_k2_main is the main estimate:* Sole estimate for the before-program between-groups comparison.

### est_t4_k3 — In T1, Experimental group versus Control group on Total number of successfully attracted clients (k3), for full sample, at before program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_k3_main | main | Table 4, row k3 Between groups | T-test between experimental and control groups before program implementation |  | 28.02 |  |  | 12.37 |  |  | 0.157 | 0.157 | standardized_difference |  |  |  | 0.279 | 0.279 | −2.675 |  | p. 11 ✓ “k3 Between groups \| 12.37 \| 28.02 \| −2.675 \| 0.299 \| 0.279 \| 0.157” |  |

*Why est_t4_k3_main is the main estimate:* Sole estimate for the before-program between-groups comparison.

### est_t4_k4 — In T1, Experimental group versus Control group on Average duration of processing one insurance request (k4), for full sample, at before program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_k4_main | main | Table 4, row k4 Between groups | T-test between experimental and control groups before program implementation |  | 513.92 |  |  | 489.01 |  |  | 0.235 | 0.235 | standardized_difference |  |  |  | 0.206 | 0.206 | −3.022 |  | p. 11 ✓ “k4 Between groups \| 489.01 \| 513.92 \| −3.022 \| 110 \| 0.206 \| 0.235” | p. 11 ✓ “In contrast, the success rate of processed applications, as a gross share of total applications, is higher when analyzing the experimental group (average time: 489.01, with an average of 234.77 applications processed per participant over the three months; the success rate of implementations stands at 81.3%).” |

*Why est_t4_k4_main is the main estimate:* Sole estimate for the before-program between-groups comparison.

### est_t4_task — In T1, Experimental group versus Control group on Task Performance (IWPQ), for full sample, at before program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_task_main | main | Table 4, row Task Performance (IWPQ) Between groups | T-test between experimental and control groups before program implementation |  | 2.266 |  |  | 2.508 |  |  | 0.258 | 0.258 | standardized_difference |  |  |  | 0.452 | 0.452 | −2.873 |  | p. 11 ✓ “Task Performance (IWPQ) Between groups \| 2.508 \| 2.266 \| −2.873 \| 110 \| 0.452 \| 0.258” |  |

*Why est_t4_task_main is the main estimate:* Sole estimate for the before-program between-groups comparison.

### est_t4_contextual — In T1, Experimental group versus Control group on Contextual Performance (IWPQ), for full sample, at before program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_contextual_main | main | Table 4, row Contextual Performance (IWPQ) Between groups | T-test between experimental and control groups before program implementation |  | 2.46 |  |  | 1.8825 |  |  | 0.323 | 0.323 | standardized_difference |  |  |  | 0.508 | 0.508 | −3.196 |  | p. 11 ✓ “Contextual Performance (IWPQ) Between groups \| 1.8825 \| 2.46 \| −3.196 \| 110 \| 0.508 \| 0.323” |  |

*Why est_t4_contextual_main is the main estimate:* Sole estimate for the before-program between-groups comparison.

### est_t4_cwb — In T1, Experimental group versus Control group on Counterproductive Work Behavior (IWPQ), for full sample, at before program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_cwb_main | main | Table 4, row Counterproductive Work Behavior (IWPQ) Between groups | T-test between experimental and control groups before program implementation |  | 3.444 |  |  | 2.908 |  |  | 0.281 | 0.281 | standardized_difference |  |  |  | 0.555 | 0.555 | −3.16 |  | p. 11 ✓ “Counterproductive Work Behavior (IWPQ) Between groups \| 2.908 \| 3.444 \| −3.16 \| 110 \| 0.555 \| 0.281” |  |

*Why est_t4_cwb_main is the main estimate:* Sole estimate for the before-program between-groups comparison.

### est_t5_between_k1 — In T1, Experimental group versus Control group on Total number of processed requests (k1), for full sample, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_between_k1_main | main | Table 5, row k1 Between groups | T-test between experimental and control groups post-program implementation |  | 292.28 |  |  | 481.03 |  |  | 0.818 | 0.818 | standardized_difference |  |  |  | 0.001 | 0.001 | 6.622 |  | p. 12 ✓ “k1 Between groups \| 481.03 \| 292.28 \| 6.622 \| 110 \| 0.001 \| 0.818” | p. 15 ✓ “This allowed for an increase in the total number of applications processed per employee to an average of 481.03 over three measured months, while the CG dynamics showed only a slight organic increase (292.28) ( p =0.001).” |

*Why est_t5_between_k1_main is the main estimate:* Sole estimate for the post-program between-groups comparison.

### est_t5_between_k2 — In T1, Experimental group versus Control group on Total number of successfully concluded insurance contracts (k2), for full sample, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_between_k2_main | main | Table 5, row k2 Between groups | T-test between experimental and control groups post-program implementation |  | 69.381 |  |  | 197.93 |  |  | 0.892 | 0.892 | standardized_difference |  |  |  | 0.001 | 0.001 | 6.156 |  | p. 12 ✓ “k2 Between groups \| 197.93 \| 69.381 \| 6.156 \| 110 \| 0.001 \| 0.892” |  |

*Why est_t5_between_k2_main is the main estimate:* Sole estimate for the post-program between-groups comparison.

### est_t5_between_k3 — In T1, Experimental group versus Control group on Total number of successfully attracted clients (k3), for full sample, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_between_k3_main | main | Table 5, row k3 Between groups | T-test between experimental and control groups post-program implementation |  | 29.83 |  |  | 71.05 |  |  | 0.933 | 0.933 | standardized_difference |  |  |  | 0.0 | 0.000 | 7.18 |  | p. 12 ✓ “k3 Between groups \| 71.05 \| 29.83 \| 7.18 \| 110 \| 0.000 \| 0.933” |  |

*Why est_t5_between_k3_main is the main estimate:* Sole estimate for the post-program between-groups comparison.

### est_t5_between_k4 — In T1, Experimental group versus Control group on Average duration of processing one insurance request (k4), for full sample, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_between_k4_main | main | Table 5, row k4 Between groups | T-test between experimental and control groups post-program implementation |  | 500.45 |  |  | 234.12 |  |  | 0.899 | 0.899 | standardized_difference |  |  |  | 0.0 | 0.000 | −5.517 |  | p. 12 ✓ “k4 Between groups \| 234.12 \| 500.45 \| −5.517 \| 110 \| 0.000 \| 0.899” |  |

*Why est_t5_between_k4_main is the main estimate:* Sole estimate for the post-program between-groups comparison.

### est_t5_between_task — In T1, Experimental group versus Control group on Task Performance (IWPQ), for full sample, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_between_task_main | main | Table 5, row Task Performance (IWPQ) Between groups | T-test between experimental and control groups post-program implementation |  | 2.482 |  |  | 3.6008 |  |  | 0.777 | 0.777 | standardized_difference |  |  |  | 0.004 | 0.004 | 4.989 |  | p. 12 ✓ “Task Performance (IWPQ) Between groups \| 3.6008 \| 2.482 \| 4.989 \| 110 \| 0.004 \| 0.777” |  |

*Why est_t5_between_task_main is the main estimate:* Sole estimate for the post-program between-groups comparison.

### est_t5_between_contextual — In T1, Experimental group versus Control group on Contextual Performance (IWPQ), for full sample, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_between_contextual_main | main | Table 5, row Contextual Performance (IWPQ) Between groups | T-test between experimental and control groups post-program implementation |  | 2.500875 |  |  | 3.44175 |  |  | 0.689 | 0.689 | standardized_difference |  |  |  | 0.003 | 0.003 | 6.468 |  | p. 12 ✓ “Contextual Performance (IWPQ) Between groups \| 3.44175 \| 2.500875 \| 6.468 \| 110 \| 0.003 \| 0.689” |  |

*Why est_t5_between_contextual_main is the main estimate:* Sole estimate for the post-program between-groups comparison.

### est_t5_between_cwb — In T1, Experimental group versus Control group on Counterproductive Work Behavior (IWPQ), for full sample, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_between_cwb_main | main | Table 5, row Counterproductive Work Behavior (IWPQ) Between groups | T-test between experimental and control groups post-program implementation |  | 3.478 |  |  | 0.75 |  |  | 0.808 | 0.808 | standardized_difference |  |  |  | 0.003 | 0.003 | −7.255 |  | p. 12 ✓ “Counterproductive Work Behavior (IWPQ) Between groups \| 0.75 \| 3.478 \| −7.255 \| 110 \| 0.003 \| 0.808” |  |

*Why est_t5_between_cwb_main is the main estimate:* Sole estimate for the post-program between-groups comparison.

### est_t5_within_k1 — In T1, Experimental group versus Experimental group on Total number of processed requests (k1), for full sample, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_within_k1_main | main | Table 5, row Within the group | T-test within experimental group before and after program implementation |  |  |  |  |  |  |  | 0.829 | 0.829 | standardized_difference |  |  |  | 0.001 | 0.001 | 9.638 |  | p. 12 ✓ “Within the group \|  \|  \| 9.638 \| 54 \| 0.001 \| 0.829” | p. 12 ✓ “As a result of the reduction in the average application processing time (to 234.12 s), an optimization of the processing quantity was achieved, with an increase to 481.03 ( p =0.001, within-group).” |

*Why est_t5_within_k1_main is the main estimate:* Sole estimate for the post-program within-group comparison.

### est_t5_within_k2 — In T1, Experimental group versus Experimental group on Total number of successfully concluded insurance contracts (k2), for full sample, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_within_k2_main | main | Table 5, row Within the group | T-test within experimental group before and after program implementation |  |  |  |  |  |  |  | 0.879 | 0.879 | standardized_difference |  |  |  | 0.0 | 0.000 | 10.527 |  | p. 12 ✓ “Within the group \|  \|  \| 10.527 \| 54 \| 0.000 \| 0.879” |  |

*Why est_t5_within_k2_main is the main estimate:* Sole estimate for the post-program within-group comparison.

### est_t5_within_k3 — In T1, Experimental group versus Experimental group on Total number of successfully attracted clients (k3), for full sample, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_within_k3_main | main | Table 5, row Within the group | T-test within experimental group before and after program implementation |  |  |  |  |  |  |  | 0.958 | 0.958 | standardized_difference |  |  |  | 0.0 | 0.000 | 11.772 |  | p. 12 ✓ “Within the group \|  \|  \| 11.772 \| 54 \| 0.000 \| 0.958” |  |

*Why est_t5_within_k3_main is the main estimate:* Sole estimate for the post-program within-group comparison.

### est_t5_within_k4 — In T1, Experimental group versus Experimental group on Average duration of processing one insurance request (k4), for full sample, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_within_k4_main | main | Table 5, row Within the group | T-test within experimental group before and after program implementation |  |  |  |  |  |  |  | 0.964 | 0.964 | standardized_difference |  |  |  | 0.0 | 0.000 | −7.119 |  | p. 12 ✓ “Within the group \|  \|  \| −7.119 \| 54 \| 0.000 \| 0.964” | p. 15 ✓ “The most significant impact should be noted in terms of reducing the processing time of applications, with an average reduction of 4.25 min (EG: before (489.01); after (234.12) p =0.003).” |

*Why est_t5_within_k4_main is the main estimate:* Sole estimate for the post-program within-group comparison.

### est_t5_within_task — In T1, Experimental group versus Experimental group on Task Performance (IWPQ), for full sample, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_within_task_main | main | Table 5, row Within the group | T-test within experimental group before and after program implementation |  |  |  |  |  |  |  | 0.741 | 0.741 | standardized_difference |  |  |  | 0.002 | 0.002 | 5.234 |  | p. 12 ✓ “Within the group \|  \|  \| 5.234 \| 54 \| 0.002 \| 0.741” | p. 12 ✓ “The subscale "Task Performance" showed an improvement, reaching 3.6008 (out of 4 possible) ( p = 0.002, within-group), which indicates significant progress in areas such as task prioritization, efficiency, and communication with clients.” |

*Why est_t5_within_task_main is the main estimate:* Sole estimate for the post-program within-group comparison.

### est_t5_within_contextual — In T1, Experimental group versus Experimental group on Contextual Performance (IWPQ), for full sample, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_within_contextual_main | main | Table 5, row Within the group | T-test within experimental group before and after program implementation |  |  |  |  |  |  |  | 0.718 | 0.718 | standardized_difference |  |  |  | 0.003 | 0.003 | 5.619 |  | p. 12 ✓ “Within the group \|  \|  \| 5.619 \| 54 \| 0.003 \| 0.718” | p. 12 ✓ “The subscale "Contextual Performance" also reached high values (3.44175, p = 0.003, within-group), demonstrating a high degree of initiative, creativity, activity, and engagement in work with clients and documents, even considering the auxiliary tool of the chatbot.” |

*Why est_t5_within_contextual_main is the main estimate:* Sole estimate for the post-program within-group comparison.

### est_t5_within_cwb — In T1, Experimental group versus Experimental group on Counterproductive Work Behavior (IWPQ), for full sample, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_within_cwb_main | main | Table 5, row Within the group | T-test within experimental group before and after program implementation |  |  |  |  |  |  |  | 0.796 | 0.796 | standardized_difference |  |  |  | 0.002 | 0.002 | −6.117 |  | p. 12 ✓ “Within the group \|  \|  \| −6.117 \| 54 \| 0.002 \| 0.796” | p. 12 ✓ “A key indicator of reduced counterproductive behavior in the experimental group (0.75, p =0.002, within-group) suggests the effective implementation of the chatbot in addressing complaints, dissatisfaction, and other negative effects in managers' work.” |

*Why est_t5_within_cwb_main is the main estimate:* Sole estimate for the post-program within-group comparison.

### est_t6_task — In T1, Experimental group versus Control group on Task Performance (IWPQ), for full sample, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t6_task_main | main | Table 6, row Program | Multiple regression of Task Performance on Program and external factors |  |  |  |  |  |  |  | 0.409 | 0.409 | regression_coefficient |  | 0.122 |  | 0.0 | 0.000 | 4.638 |  | p. 13 ✓ “Program \| 0.409 \| 0.122 \| 0.458 \| 4.638 \| 0.000” |  |

*Why est_t6_task_main is the main estimate:* Sole estimate for the post-program regression adjusted for external factors.

### est_t6_contextual — In T1, Experimental group versus Control group on Contextual Performance (IWPQ), for full sample, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t6_contextual_main | main | Table 6, row Program | Multiple regression of Contextual Performance on Program and external factors |  |  |  |  |  |  |  | 0.551 | 0.551 | regression_coefficient |  | 0.167 |  | 0.0 | 0.000 | 4.926 |  | p. 13 ✓ “Program \| 0.551 \| 0.167 \| 0.58 \| 4.926 \| 0.000” |  |

*Why est_t6_contextual_main is the main estimate:* Sole estimate for the post-program regression adjusted for external factors.

### est_t6_cwb — In T1, Experimental group versus Control group on Counterproductive Work Behavior (IWPQ), for full sample, at post-program implementation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t6_cwb_main | main | Table 6, row Program | Multiple regression of Counterproductive Work Behavior on Program and external factors |  |  |  |  |  |  |  | −0.597 | -0.597 | regression_coefficient |  | 0.092 |  | 0.0 | 0.000 | −5.522 |  | p. 13 ✓ “Program \| −0.597 \| 0.092 \| −0.586 \| −5.522 \| 0.000” |  |

*Why est_t6_cwb_main is the main estimate:* Sole estimate for the post-program regression adjusted for external factors.

### Effect estimates in the exhibits that belong to no estimand

- Table 6, row 'Job Environment Dissatisfaction': Effect of Job Environment Dissatisfaction on Task Performance
- text, page 14: Within-group change on specific survey item No. 17
- text, page 15: Pre-post reduction in application processing time in minutes (different unit than seconds used in Table 5)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "field_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data", "private_admin_data"] (p. 7 ✓) |
| period_start_year | null (p. 4 ✓) |
| period_start_month | null |
| period_end_year | null (p. 4 ✓) |
| period_end_month | null |
| sample_size | 247 (p. 5 ✓) |
| preregistered | "not_stated" (p. 4 ✓) |
| incentivized | "no" (p. 10 ✓) |
| focus_topic | "productivity" (p. 4 ✓) |
| focus_topic_secondary | [] (p. 4 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "Field RCT evaluating the 3-month impact of an AI-based chatbot intervention on insurance service managers across 3 firms." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Insurance sales management" |
| task_label | "customer_interaction" (p. 7 ✓) |
| soc_major_group | "41" (p. 5 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "co_present" (p. 7 ✓) |
| task_notes | "Managers handled incoming and outbound client interactions for insurance policies." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "insurance service managers from three multinational networked insurance companies" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Europe, unspecified"] (p. 5 ✓) |
| n_arm | 123 (p. 5 ✓) |
| arm_description | "Continued to work as usual without the AI chatbot intervention." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Experimental group" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "insurance service managers from three multinational networked insurance companies" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Europe, unspecified"] (p. 5 ✓) |
| n_arm | 124 (p. 5 ✓) |
| arm_description | "Intervention of an AI-based chatbot ('Insured Bot') in their workflow for three months." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "Insured Bot" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 45 result row(s) (21 reference-arm rows, 45 marked main). Quotes found: 115/115.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Total number of processed requests (k1) | full sample | before program implementation | reference | ✓ |  | 279.01 |  |  |  |  | Table 4, row k1 Between groups |
| T1 | T1 | C | Total number of processed requests (k1) | full sample | before program implementation | main | ✓ |  | 234.77 |  | 0.276 |  | 0.173 | Table 4, row k1 Between groups |
| T1 | C |  | Total number of successfully concluded insurance contracts (k2) | full sample | before program implementation | reference | ✓ |  | 74.55 |  |  |  |  | Table 4, row k2 Between groups |
| T1 | T1 | C | Total number of successfully concluded insurance contracts (k2) | full sample | before program implementation | main | ✓ |  | 81.3 |  | 0.368 |  | 0.189 | Table 4, row k2 Between groups |
| T1 | C |  | Total number of successfully attracted clients (k3) | full sample | before program implementation | reference | ✓ |  | 28.02 |  |  |  |  | Table 4, row k3 Between groups |
| T1 | T1 | C | Total number of successfully attracted clients (k3) | full sample | before program implementation | main | ✓ |  | 12.37 |  | 0.157 |  | 0.279 | Table 4, row k3 Between groups |
| T1 | C |  | Average duration of processing one insurance request (k4) | full sample | before program implementation | reference | ✓ |  | 513.92 |  |  |  |  | Table 4, row k4 Between groups |
| T1 | T1 | C | Average duration of processing one insurance request (k4) | full sample | before program implementation | main | ✓ |  | 489.01 |  | 0.235 |  | 0.206 | Table 4, row k4 Between groups |
| T1 | C |  | Task Performance (IWPQ) | full sample | before program implementation | reference | ✓ |  | 2.266 |  |  |  |  | Table 4, row Task Performance (IWPQ) Between groups |
| T1 | T1 | C | Task Performance (IWPQ) | full sample | before program implementation | main | ✓ |  | 2.508 |  | 0.258 |  | 0.452 | Table 4, row Task Performance (IWPQ) Between groups |
| T1 | C |  | Contextual Performance (IWPQ) | full sample | before program implementation | reference | ✓ |  | 2.46 |  |  |  |  | Table 4, row Contextual Performance (IWPQ) Between groups |
| T1 | T1 | C | Contextual Performance (IWPQ) | full sample | before program implementation | main | ✓ |  | 1.8825 |  | 0.323 |  | 0.508 | Table 4, row Contextual Performance (IWPQ) Between groups |
| T1 | C |  | Counterproductive Work Behavior (IWPQ) | full sample | before program implementation | reference | ✓ |  | 3.444 |  |  |  |  | Table 4, row Counterproductive Work Behavior (IWPQ) Between groups |
| T1 | T1 | C | Counterproductive Work Behavior (IWPQ) | full sample | before program implementation | main | ✓ |  | 2.908 |  | 0.281 |  | 0.555 | Table 4, row Counterproductive Work Behavior (IWPQ) Between groups |
| T1 | C |  | Total number of processed requests (k1) | full sample | post-program implementation | reference | ✓ |  | 292.28 |  |  |  |  | Table 5, row k1 Between groups |
| T1 | T1 | C | Total number of processed requests (k1) | full sample | post-program implementation | main | ✓ |  | 481.03 |  | 0.818 |  | 0.001 | Table 5, row k1 Between groups |
| T1 | C |  | Total number of successfully concluded insurance contracts (k2) | full sample | post-program implementation | reference | ✓ |  | 69.381 |  |  |  |  | Table 5, row k2 Between groups |
| T1 | T1 | C | Total number of successfully concluded insurance contracts (k2) | full sample | post-program implementation | main | ✓ |  | 197.93 |  | 0.892 |  | 0.001 | Table 5, row k2 Between groups |
| T1 | C |  | Total number of successfully attracted clients (k3) | full sample | post-program implementation | reference | ✓ |  | 29.83 |  |  |  |  | Table 5, row k3 Between groups |
| T1 | T1 | C | Total number of successfully attracted clients (k3) | full sample | post-program implementation | main | ✓ |  | 71.05 |  | 0.933 |  | 0.0 | Table 5, row k3 Between groups |
| T1 | C |  | Average duration of processing one insurance request (k4) | full sample | post-program implementation | reference | ✓ |  | 500.45 |  |  |  |  | Table 5, row k4 Between groups |
| T1 | T1 | C | Average duration of processing one insurance request (k4) | full sample | post-program implementation | main | ✓ |  | 234.12 |  | 0.899 |  | 0.0 | Table 5, row k4 Between groups |
| T1 | C |  | Task Performance (IWPQ) | full sample | post-program implementation | reference | ✓ |  | 2.482 |  |  |  |  | Table 5, row Task Performance (IWPQ) Between groups |
| T1 | T1 | C | Task Performance (IWPQ) | full sample | post-program implementation | main | ✓ |  | 3.6008 |  | 0.777 |  | 0.004 | Table 5, row Task Performance (IWPQ) Between groups |
| T1 | C |  | Contextual Performance (IWPQ) | full sample | post-program implementation | reference | ✓ |  | 2.500875 |  |  |  |  | Table 5, row Contextual Performance (IWPQ) Between groups |
| T1 | T1 | C | Contextual Performance (IWPQ) | full sample | post-program implementation | main | ✓ |  | 3.44175 |  | 0.689 |  | 0.003 | Table 5, row Contextual Performance (IWPQ) Between groups |
| T1 | C |  | Counterproductive Work Behavior (IWPQ) | full sample | post-program implementation | reference | ✓ |  | 3.478 |  |  |  |  | Table 5, row Counterproductive Work Behavior (IWPQ) Between groups |
| T1 | T1 | C | Counterproductive Work Behavior (IWPQ) | full sample | post-program implementation | main | ✓ |  | 0.75 |  | 0.808 |  | 0.003 | Table 5, row Counterproductive Work Behavior (IWPQ) Between groups |
| T1 | T1 |  | Total number of processed requests (k1) | full sample | post-program implementation | reference | ✓ |  |  |  |  |  |  | Table 5, row Within the group |
| T1 | T1 | T1 | Total number of processed requests (k1) | full sample | post-program implementation | main | ✓ |  |  |  | 0.829 |  | 0.001 | Table 5, row Within the group |
| T1 | T1 |  | Total number of successfully concluded insurance contracts (k2) | full sample | post-program implementation | reference | ✓ |  |  |  |  |  |  | Table 5, row Within the group |
| T1 | T1 | T1 | Total number of successfully concluded insurance contracts (k2) | full sample | post-program implementation | main | ✓ |  |  |  | 0.879 |  | 0.0 | Table 5, row Within the group |
| T1 | T1 |  | Total number of successfully attracted clients (k3) | full sample | post-program implementation | reference | ✓ |  |  |  |  |  |  | Table 5, row Within the group |
| T1 | T1 | T1 | Total number of successfully attracted clients (k3) | full sample | post-program implementation | main | ✓ |  |  |  | 0.958 |  | 0.0 | Table 5, row Within the group |
| T1 | T1 |  | Average duration of processing one insurance request (k4) | full sample | post-program implementation | reference | ✓ |  |  |  |  |  |  | Table 5, row Within the group |
| T1 | T1 | T1 | Average duration of processing one insurance request (k4) | full sample | post-program implementation | main | ✓ |  |  |  | 0.964 |  | 0.0 | Table 5, row Within the group |
| T1 | T1 |  | Task Performance (IWPQ) | full sample | post-program implementation | reference | ✓ |  |  |  |  |  |  | Table 5, row Within the group |
| T1 | T1 | T1 | Task Performance (IWPQ) | full sample | post-program implementation | main | ✓ |  |  |  | 0.741 |  | 0.002 | Table 5, row Within the group |
| T1 | T1 |  | Contextual Performance (IWPQ) | full sample | post-program implementation | reference | ✓ |  |  |  |  |  |  | Table 5, row Within the group |
| T1 | T1 | T1 | Contextual Performance (IWPQ) | full sample | post-program implementation | main | ✓ |  |  |  | 0.718 |  | 0.003 | Table 5, row Within the group |
| T1 | T1 |  | Counterproductive Work Behavior (IWPQ) | full sample | post-program implementation | reference | ✓ |  |  |  |  |  |  | Table 5, row Within the group |
| T1 | T1 | T1 | Counterproductive Work Behavior (IWPQ) | full sample | post-program implementation | main | ✓ |  |  |  | 0.796 |  | 0.002 | Table 5, row Within the group |
| T1 | T1 | C | Task Performance (IWPQ) | full sample | post-program implementation | main | ✓ |  |  |  | 0.409 | 0.122 | 0.0 | Table 6, row Program |
| T1 | T1 | C | Contextual Performance (IWPQ) | full sample | post-program implementation | main | ✓ |  |  |  | 0.551 | 0.167 | 0.0 | Table 6, row Program |
| T1 | T1 | C | Counterproductive Work Behavior (IWPQ) | full sample | post-program implementation | main | ✓ |  |  |  | −0.597 | 0.092 | 0.0 | Table 6, row Program |

### Checks: 17 failing, 37 warnings

- **fail** `tasks[0].results[29]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[31]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[33]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[35]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[37]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[39]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[41]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[42]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[43]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[44]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[1].contrast_type` not_in_options: 'not_applicable' is not a category of contrast_type
- **fail** `tasks[0].results[3].contrast_type` not_in_options: 'not_applicable' is not a category of contrast_type
- **fail** `tasks[0].results[5].contrast_type` not_in_options: 'not_applicable' is not a category of contrast_type
- **fail** `tasks[0].results[7].contrast_type` not_in_options: 'not_applicable' is not a category of contrast_type
- **fail** `tasks[0].results[9].contrast_type` not_in_options: 'not_applicable' is not a category of contrast_type
- **fail** `tasks[0].results[11].contrast_type` not_in_options: 'not_applicable' is not a category of contrast_type
- **fail** `tasks[0].results[13].contrast_type` not_in_options: 'not_applicable' is not a category of contrast_type
- **warn** `tasks[0].results[1]` contrast_mismatch: contrast_type 'not_applicable' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[3]` contrast_mismatch: contrast_type 'not_applicable' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[5]` contrast_mismatch: contrast_type 'not_applicable' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[7]` contrast_mismatch: contrast_type 'not_applicable' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[9]` contrast_mismatch: contrast_type 'not_applicable' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[11]` contrast_mismatch: contrast_type 'not_applicable' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[13]` contrast_mismatch: contrast_type 'not_applicable' against a reference arm of type 'no_ai_concurrent'
- **warn** `estimates[est_t5_within_task_main]` number_not_in_source_row: p_value = 0.002 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_t5_within_contextual_main]` number_not_in_source_row: p_value = 0.003 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_t5_within_cwb_main]` number_not_in_source_row: p_value = 0.002 is not in the cited row “Within the group” nor its SE row
- **warn** `estimates[est_t6_contextual_main]` number_not_in_source_row: se = 0.167 is not in the cited row “Program” nor its SE row
- **warn** `estimates[est_t6_cwb_main]` number_not_in_source_row: se = 0.092 is not in the cited row “Program” nor its SE row
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “Mean (EG)” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[2]` exhibit_column_unreferenced: column “Mean (CG)” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[6]` exhibit_column_unreferenced: column “d Cohen” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].rows[3]` exhibit_row_unreferenced: row “Within the group” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[5]` exhibit_row_unreferenced: row “Within the group” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[7]` exhibit_row_unreferenced: row “Within the group” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[9]` exhibit_row_unreferenced: row “Within the group” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[11]` exhibit_row_unreferenced: row “Within the group” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[13]` exhibit_row_unreferenced: row “Within the group” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].header[1]` exhibit_column_unreferenced: column “Mean (EG)” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[2]` exhibit_column_unreferenced: column “Mean (CG)” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[6]` exhibit_column_unreferenced: column “d Cohen” of Table 5 is never cited although the panel is in use
- **info** `exhibits[Table 6].panels[0].rows[2]` exhibit_row_unreferenced: row “Job Environment Dissatisfaction” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[3]` exhibit_row_unreferenced: row “Chronic Stress” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[4]` exhibit_row_unreferenced: row “Labor Demotivation” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[6]` exhibit_row_unreferenced: row “Program” of Table 6 carries coefficients but no estimate cites it
- **info** `exhibits[Table 6].panels[0].rows[7]` exhibit_row_unreferenced: row “Job Environment Dissatisfaction” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[8]` exhibit_row_unreferenced: row “Chronic Stress” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[9]` exhibit_row_unreferenced: row “Labor Demotivation” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[11]` exhibit_row_unreferenced: row “Program” of Table 6 carries coefficients but no estimate cites it
- **info** `exhibits[Table 6].panels[0].rows[12]` exhibit_row_unreferenced: row “Job Environment Dissatisfaction” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[13]` exhibit_row_unreferenced: row “Chronic Stress” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[14]` exhibit_row_unreferenced: row “Labor Demotivation” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].header[1]` exhibit_column_unreferenced: column “B” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[3]` exhibit_column_unreferenced: column “Beta” of Table 6 is never cited although the panel is in use

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 7 of 7
- estimands: 21 in both runs, 3 only here, 0 only in r2
- estimates: 21 stable, 3 with a differing field, 0 without a counterpart in r2, 0 extra in r2 (3 matched by their cell under another estimand)
- design cells equal: study 13/14, tasks 3/4, arms 16/16
- design cells over 0 runs and the primary: 32 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[42]`: estimate est_t6_task_main: run r2 gives role=robustness
- `tasks[0].results[43]`: estimate est_t6_contextual_main: run r2 gives role=robustness
- `tasks[0].results[44]`: estimate est_t6_cwb_main: run r2 gives role=robustness
- `study.data_source`: ('experimental_data', 'private_admin_data') by 2 of 3 readings; also ('experimental_data',) (1)
- `tasks[0].task_label`: 'customer_interaction' by 2 of 3 readings; also persuasion_negotiation (1)
