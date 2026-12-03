# Split extraction, a trial — THE IMPACT OF AI ADOPTION ON BANKER PRODUCTIVITY AND SERVICE QUALITY (ndede17aa1f1)

Four passes run 2026-12-03 05:35 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 62,234 input and 55,169 output tokens, about $0.79. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Bank operations | Bank operational data for retail and commercial banking operations across six functional areas over 8 quarters. | staff in frontline and back office varying between retail and commercial banking operations from three commercial banks | p. 3 ✓ “The quantitative operational component collects production metrics and service quality indicators over 8 quarters” |
| T2 | Banker survey | Cross-sectional structured survey of banking professionals assessing AI usage intensity, productivity, and perceived impact. | 214 valid questionnaires were returned | p. 3 ✓ “the survey component collects banker perceptions about AI's impact on banker work, providing depth to the production and service quality metrics” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Before AI | Before the implementation of AI-driven process improvements | staff in frontline and back office from three commercial banks |  |  | p. 4 ✓ “the eight quarters preceding and following phased AI rollout.” |
| T1 | T1 |  |  | After AI | Phased rollout of AI across key banking functions | staff in frontline and back office from three commercial banks |  |  | p. 4 ✓ “following the implementation of AI-driven process improvements.” |
| C2 | T2 | yes | none | Survey reference | No comparison group, single arm descriptive and baseline for correlations | surveyed bankers | 214 | p. 3 ✓ “There were 300 questionnaires sent out of which 214 valid questionnaires were returned (71.3%).” | p. 3 ✓ “A structured questionnaire (Likert -scale, 1 = Strongly Disagree to 5 = Strongly Agree) covering” |
| T2 | T2 |  |  | Survey respondents | Respondents using various AI-powered tools | surveyed bankers | 214 | p. 4 ✓ “Table 1: Demographic and Role Profile of Survey Respondents (n = 214)” | p. 5 ✓ “Survey participants indicated that they employ various types of AI-powered tools in their professional life.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_prod | Average tasks completed per day | tasks/day | up | performance | output_count | productivity_time | worker | extracted from bank performance dashboards | p. 2 ✓ “To measure the change in banker productivity associated with AI adoption, using task-completion and efficiency indicators.” |
| O_csat | Customer Satisfaction (CSAT) | percentage | up | performance | rating | productivity_quality | recipient | CSAT survey scores extracted from bank performance dashboards | p. 6 ✓ “Customer Satisfaction (CSAT) and Average Query-Resolution Time figures in Figure 4 plots customer satisfaction and resolution time respectively over a period of eight quarters” |
| O_time | Average Query-Resolution Time | hours | down | performance | duration | productivity_time | worker | extracted from bank performance dashboards | p. 4 ✓ “average query-resolution time, error rates, and customer satisfaction (CSAT) survey scores for the eight quarters preceding and following phased AI rollout.” |
| O_index | Productivity Index | index score | up | performance | other | productivity_time | worker | derived from task-completion self-report and system logging data | p. 5 ✓ “Productivity Index (0-150), derived from a benchmark of task-completion self-report and system logging data.” |
| O_perceived | Perceived Impact of AI on Their Work | Likert scale (1-5) | neutral | subjective |  | secondary_outcome | worker | structured questionnaire | p. 7 ✓ “The mean scores for six perceived-impact statements are presented in Figure 5.” |
| O_usage | Distribution of AI Tools Used | percentage | neutral | behaviour |  | adoption_usage | worker | self-reported in structured questionnaire | p. 5 ✓ “AI chatbots and virtual assistants being the most widely used category, followed by predictive analytics for credit or risk assessment.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_prod | full sample |  | pre_vs_post |  | Table 3 | In Bank operations, After AI versus Before AI on Average tasks completed per day, for full sample. | p. 7 ✓ “AI adoption is associated with a statistically significant and practically meaningful increase in banker productivity across every functional area studied” |
| E2 | T1 | T1 vs C | O_prod | Loan Processing |  | pre_vs_post |  | Table 2, Figure 1 | In Bank operations, After AI versus Before AI on Average tasks completed per day, for Loan Processing. | p. 4 ✓ “The figures in Table 2 and Figure 1 show the average amount of tasks that were completed per day for each functional area both prior to and following the implementation of AI-driven process improvements.” |
| E3 | T1 | T1 vs C | O_prod | Customer Onboarding |  | pre_vs_post |  | Table 2, Figure 1 | In Bank operations, After AI versus Before AI on Average tasks completed per day, for Customer Onboarding. | p. 4 ✓ “The figures in Table 2 and Figure 1 show the average amount of tasks that were completed per day for each functional area both prior to and following the implementation of AI-driven process improvements.” |
| E4 | T1 | T1 vs C | O_prod | Query Resolution |  | pre_vs_post |  | Table 2, Figure 1 | In Bank operations, After AI versus Before AI on Average tasks completed per day, for Query Resolution. | p. 4 ✓ “The figures in Table 2 and Figure 1 show the average amount of tasks that were completed per day for each functional area both prior to and following the implementation of AI-driven process improvements.” |
| E5 | T1 | T1 vs C | O_prod | Transaction Processing |  | pre_vs_post |  | Table 2, Figure 1 | In Bank operations, After AI versus Before AI on Average tasks completed per day, for Transaction Processing. | p. 4 ✓ “The figures in Table 2 and Figure 1 show the average amount of tasks that were completed per day for each functional area both prior to and following the implementation of AI-driven process improvements.” |
| E6 | T1 | T1 vs C | O_prod | Compliance Checks |  | pre_vs_post |  | Table 2, Figure 1 | In Bank operations, After AI versus Before AI on Average tasks completed per day, for Compliance Checks. | p. 4 ✓ “The figures in Table 2 and Figure 1 show the average amount of tasks that were completed per day for each functional area both prior to and following the implementation of AI-driven process improvements.” |
| E7 | T1 | T1 vs C | O_prod | Report Generation |  | pre_vs_post |  | Table 2, Figure 1 | In Bank operations, After AI versus Before AI on Average tasks completed per day, for Report Generation. | p. 4 ✓ “The figures in Table 2 and Figure 1 show the average amount of tasks that were completed per day for each functional area both prior to and following the implementation of AI-driven process improvements.” |
| E8 | T1 | T1 vs C | O_csat | full sample |  | pre_vs_post |  | Table 3, Figure 4 | In Bank operations, After AI versus Before AI on Customer Satisfaction (CSAT), for full sample. | p. 6 ✓ “The CSAT scores have consistently increased from 71% during Q1 2024 to 89% in Q4 2025” |
| E9 | T1 | T1 vs C | O_time | full sample |  | pre_vs_post |  | Table 3, Figure 4 | In Bank operations, After AI versus Before AI on Average Query-Resolution Time, for full sample. | p. 6 ✓ “the average time of query resolution has dropped from 48 hours to 12 hours over the same period.” |
| E10 | T2 | T2 vs C2 | O_index | full sample |  | dose |  | Table 3, Figure 3 | In Banker survey, Survey respondents versus Survey reference on Productivity Index, for full sample. | p. 5 ✓ “The Pearson correlation coefficient r≈0.81 (p<0.001) resulted a strong positive relationship (as shown in Figure 3).” |
| E11 | T2 | T2 vs C2 | O_perceived | full sample |  | other |  | Figure 5 | In Banker survey, Survey respondents versus Survey reference on Perceived Impact of AI on Their Work, for full sample. | p. 7 ✓ “The respondents were most agreed that the use of AI helped to increase the accuracy of the transactions (mean=4.4)” |
| E12 | T2 | T2 vs C2 | O_usage | full sample |  | other |  | Figure 2 | In Banker survey, Survey respondents versus Survey reference on Distribution of AI Tools Used, for full sample. | p. 5 ✓ “Figure 2 details the distribution of the primary use of AI tools among the sample with AI chatbots and virtual assistants being the most widely used category” |

## b. The exhibits as printed

### Table 1 (p. 4) — Table 1: Demographic and Role Profile of Survey Respondents (n = 214)

Cells found on the page: 37/37 (table_cells).

| Category | Sub-Group | Frequency | Percentage |
|---|---|---|---|
| Gender | Male | 118 | 55.1% |
|  | Female | 96 | 44.9% |
| Age Group | 21–30 years | 72 | 33.6% |
|  | 31–40 years | 84 | 39.3% |
|  | 41–50 years | 41 | 19.2% |
|  | Above 50 years | 17 | 7.9% |
| Functional Area | Loan Processing | 38 | 17.8% |
|  | Customer Onboarding | 34 | 15.9% |
|  | Query Resolution | 40 | 18.7% |
|  | Transaction Processing | 36 | 16.8% |
|  | Compliance | 32 | 15.0% |
|  | Report Generation | 34 | 15.9% |
| Experience | Less than 3 years | 51 | 23.8% |
|  | 3–7 years | 89 | 41.6% |
|  | More than 7 years | 74 | 34.6% |

### Table 2 (p. 5) — Table 2: Banker Productivity Before and After AI Adoption, by Function

Cells found on the page: 18/18 (table_cells).

| Functional Area | Before AI (avg/day) | After AI (avg/day) | % Change |
|---|---|---|---|
| Loan Processing | 42 | 78 | +85.7% |
| Customer Onboarding | 55 | 82 | +49.1% |
| Query Resolution | 38 | 71 | +86.8% |
| Transaction Processing | 60 | 88 | +46.7% |
| Compliance Checks | 30 | 65 | +116.7% |
| Report Generation | 25 | 70 | +180.0% |

### Table 3 (p. 6) — Table 3: Summary of Hypothesis Testing Results

Cells found on the page: 8/8 (table_cells).

| Hypothesis | Statistical Test | Result | Decision |
|---|---|---|---|
| H1: AI adoption significantly increases banker productivity | Paired-sample t-test | t = 9.42, p < 0.001 | Supported |
| H2: AI adoption significantly improves customer service quality (CSAT) | Paired-sample t-test | t = 7.85, p < 0.001 | Supported |
| H3: AI usage intensity is positively correlated with productivity | Pearson correlation | r = 0.81, p < 0.001 | Supported |
| H4: AI adoption significantly reduces query resolution time | Paired-sample t-test | t = 11.20, p < 0.001 | Supported |

### Figure 1 (p. 5) — Figure 1: Banker Productivity Before and After AI Adoption

Bar chart comparing average tasks completed per day before and after AI adoption across functional areas.

### Figure 2 (p. 5) — Figure 2: Distribution of AI Tools Used by Surveyed Bankers

Chart showing the distribution of various AI tools primarily used by surveyed bankers.

### Figure 3 (p. 6) — Figure 3: Relationship Between AI Usage Intensity and Banker Productivity Index (n = 60 illustrative sample)

Scatter plot showing the relationship between AI usage intensity and the banker productivity index.

### Figure 4 (p. 6) — Figure 4: Service Quality Trend Following Phased AI Rollout (2024–2025)

Line charts showing trends in Customer Satisfaction (CSAT) and Average Query-Resolution Time over eight quarters.

### Figure 5 (p. 7) — Figure 5: Bankers' Perceived Impact of AI Adoption on Their Work (n = 214)

Chart illustrating bankers' mean scores on statements assessing the perceived impact of AI on workload, accuracy, and concerns.

### Numbers stated in the text

- p. 2 ✓ “The sample for the study includes banking professionals from 214 retail banks and commercial banks across three mid to large commercial banks in a two -year observation period (2024 – 2025).” — Sample size and study duration.
- p. 3 ✓ “There were 300 questionnaires sent out of which 214 valid questionnaires were returned (71.3%).” — Survey response rate and final sample size.
- p. 3 ✓ “The quantitative operational component collects production metrics and service quality indicators over 8 quarters (Q1 2024 to Q4 2025) and the survey component collects banker perceptions about AI's impact on banker work, providing depth to the production and service quality metrics captured in the quantitative component.” — Duration of operational data collection.
- p. 4 ✓ “Internal consistency of the survey instrument was evaluated with Cronbach's Alpha with the result of 0.87 in perceived -impact item set which was good.” — Reliability test result of the survey instrument.
- p. 4 ✓ “The content validity was done with 15 respondents with a pilot test as well as expert validation with two academic experts who have worked in the banking-operations industry before final application.” — Pilot test sample size for content validity.
- p. 4 ✓ “On each of the six functions, average completion task rose, with the highest ratio of improvement in completion tasks for tasks that were rules -based/dominant document intensive (report generation up 180%, compliance checks up 117%).” — Productivity percentage improvements in document-intensive functions.
- p. 5 ✓ “The Pearson correlation coefficient r≈0.81 (p<0.001) resulted a strong positive relationship (as shown in Figure 3).” — Correlation between AI usage intensity and productivity.
- p. 6 ✓ “The CSAT scores have consistently increased from 71% during Q1 2024 to 89% in Q4 2025, and the average time of query resolution has dropped from 48 hours to 12 hours over the same period.” — Changes in customer satisfaction and query resolution time.
- p. 7 ✓ “The respondents were most agreed that the use of AI helped to increase the accuracy of the transactions (mean=4.4), accelerate the resolution process of customer queries (mean=4.1) and improve fraud detection (mean=4.2) and then reduce the time taken for manual work (mean=4.3).” — Mean scores of bankers' perceptions regarding AI impact.
- p. 7 ✓ “The perceptions that cross -selling/recommending capabilities were enhanced were moderately positive (mean = 3.8).” — Mean score on enhanced cross-selling capabilities due to AI.
- p. 7 ✓ “Interestingly, job -role anxiety and conc erns also yielded one of the lowest (albeit still moderate) mean scores (3.1), suggesting that while the majority of bankers have a positive overall perspective on AI, there is some length of group where job role security and the pace of changes are sources of concern.” — Mean score of employee anxiety regarding job role security.
- p. 7 ✓ “A strong positive correlation (r ≈ 0.81) exists between individual AI usage intensity and productivity outcomes, suggesting that deeper, more consistent engagement with AI tools — not merely their availability — drives performance gains.” — Correlation effect size between individual AI usage intensity and productivity.
- p. 7 ✓ “This study aimed to investigate how AI adoption affects banker time efficiency and customer satisfaction with bank services through a mixed -methods design involving 214 banking professionals through a structured survey and two years of operational data from three commercial banks.” — Summary of final sample size and operational data span.
- p. 8 ✓ “The rate of completion of market tasks increased on every of the functions measured, customer satisfaction increased from 71% to 89% and query-resolution time dropped 3/4 during the observation period.” — Final outcome effects of AI on satisfaction and resolution time.

## c. The estimates mapped to the estimands

### E1 — In Bank operations, After AI versus Before AI on Average tasks completed per day, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Table 3, col Result, row H1: AI adoption significantly increases banker productivity | Paired-sample t-test |  |  |  |  |  |  |  |  |  |  |  |  |  |  | < 0.001 | t = 9.42 |  | p. 6 ✓ “H1: AI adoption significantly increases banker productivity \| Paired-sample t-test \| t = 9.42, p < 0.001 \| Supported” |  |

*Why E1_1 is the main estimate:* Main table summarizing hypothesis tests for the full sample.

### E2 — In Bank operations, After AI versus Before AI on Average tasks completed per day, for Loan Processing.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table 2, col % Change, row Loan Processing | Percentage change before and after AI |  | 42 |  |  | 78 |  |  | +85.7% | 85.7 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “Loan Processing \| 42 \| 78 \| +85.7%” |  |

*Why E2_1 is the main estimate:* Main table reporting productivity changes by function.

### E3 — In Bank operations, After AI versus Before AI on Average tasks completed per day, for Customer Onboarding.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Table 2, col % Change, row Customer Onboarding | Percentage change before and after AI |  | 55 |  |  | 82 |  |  | +49.1% | 49.1 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “Customer Onboarding \| 55 \| 82 \| +49.1%” |  |

*Why E3_1 is the main estimate:* Main table reporting productivity changes by function.

### E4 — In Bank operations, After AI versus Before AI on Average tasks completed per day, for Query Resolution.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table 2, col % Change, row Query Resolution | Percentage change before and after AI |  | 38 |  |  | 71 |  |  | +86.8% | 86.8 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “Query Resolution \| 38 \| 71 \| +86.8%” |  |

*Why E4_1 is the main estimate:* Main table reporting productivity changes by function.

### E5 — In Bank operations, After AI versus Before AI on Average tasks completed per day, for Transaction Processing.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 2, col % Change, row Transaction Processing | Percentage change before and after AI |  | 60 |  |  | 88 |  |  | +46.7% | 46.7 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “Transaction Processing \| 60 \| 88 \| +46.7%” |  |

*Why E5_1 is the main estimate:* Main table reporting productivity changes by function.

### E6 — In Bank operations, After AI versus Before AI on Average tasks completed per day, for Compliance Checks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table 2, col % Change, row Compliance Checks | Percentage change before and after AI |  | 30 |  |  | 65 |  |  | +116.7% | 116.7 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “Compliance Checks \| 30 \| 65 \| +116.7%” | p. 4 ✓ “On each of the six functions, average completion task rose, with the highest ratio of improvement in completion tasks for tasks that were rules -based/dominant document intensive (report generation up 180%, compliance checks up 117%).” |

*Why E6_1 is the main estimate:* Main table reporting productivity changes by function.

### E7 — In Bank operations, After AI versus Before AI on Average tasks completed per day, for Report Generation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 2, col % Change, row Report Generation | Percentage change before and after AI |  | 25 |  |  | 70 |  |  | +180.0% | 180.0 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “Report Generation \| 25 \| 70 \| +180.0%” | p. 4 ✓ “On each of the six functions, average completion task rose, with the highest ratio of improvement in completion tasks for tasks that were rules -based/dominant document intensive (report generation up 180%, compliance checks up 117%).” |

*Why E7_1 is the main estimate:* Main table reporting productivity changes by function.

### E8 — In Bank operations, After AI versus Before AI on Customer Satisfaction (CSAT), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table 3, col Result, row H2: AI adoption significantly improves customer service quality (CSAT) | Paired-sample t-test |  | 71 |  |  | 89 |  |  |  |  |  |  |  |  |  | < 0.001 | t = 7.85 |  | p. 6 ✓ “H2: AI adoption significantly improves customer service quality (CSAT) \| Paired-sample t-test \| t = 7.85, p < 0.001 \| Supported” |  |

*Why E8_1 is the main estimate:* Main table summarizing hypothesis tests for CSAT.

### E9 — In Bank operations, After AI versus Before AI on Average Query-Resolution Time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table 3, col Result, row H4: AI adoption significantly reduces query resolution time | Paired-sample t-test |  | 48 |  |  | 12 |  |  |  |  |  |  |  |  |  | < 0.001 | t = 11.20 |  | p. 6 ✓ “H4: AI adoption significantly reduces query resolution time \| Paired-sample t-test \| t = 11.20, p < 0.001 \| Supported” |  |

*Why E9_1 is the main estimate:* Main table summarizing hypothesis tests for resolution time.

### E10 — In Banker survey, Survey respondents versus Survey reference on Productivity Index, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | Table 3, col Result, row H3: AI usage intensity is positively correlated with productivity | Pearson correlation |  |  |  |  |  |  |  | r = 0.81 | 0.81 | other | correlation |  |  |  | < 0.001 |  |  | p. 6 ✓ “H3: AI usage intensity is positively correlated with productivity \| Pearson correlation \| r = 0.81, p < 0.001 \| Supported” | p. 5 ✓ “The Pearson correlation coefficient r≈0.81 (p<0.001) resulted a strong positive relationship (as shown in Figure 3).” |

*Why E10_1 is the main estimate:* Main table summarizing hypothesis tests for usage intensity correlation.

### E11 — In Banker survey, Survey respondents versus Survey reference on Perceived Impact of AI on Their Work, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | text | Mean score for perceived impact on accuracy |  |  |  |  | 4.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The respondents were most agreed that the use of AI helped to increase the accuracy of the transactions (mean=4.4), accelerate the resolution process of customer queries (mean=4.1) and improve fraud detection (mean=4.2) and then reduce the time taken for manual work (mean=4.3).” |  |

*Why E11_1 is the main estimate:* Main text reporting perceived impact scores.

### E12 — In Banker survey, Survey respondents versus Survey reference on Distribution of AI Tools Used, for full sample.

*No estimate mapped.*

### Estimands without a number

- E12: Figure 2 shows the distribution of tools used but prints no exact numbers.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "observational" (p. 4 ✓) |
| identification_strategy | "pre_post" (p. 4 ✓) |
| experimental_design | "within_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["private_admin_data", "worker_household_survey"] (p. 3 ✓) |
| period_start_year | 2024 (p. 3 ✓) |
| period_start_month | 1 |
| period_end_year | 2025 (p. 3 ✓) |
| period_end_month | 12 |
| sample_size | 214 (p. 3 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study collects secondary operational data at the functional area level over time and a cross-sectional primary survey among banking professionals." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Bank operations" |
| task_label | null |
| soc_major_group | "13" (p. 3 ✓) |
| task_structure | null |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "General work combining several banking activities." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Before AI" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "staff in frontline and back office varying between retail and commercial banking operations from three commercial banks" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Before the implementation of AI-driven process improvements" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "After AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "staff in frontline and back office varying between retail and commercial banking operations from three commercial banks" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Phased rollout of AI across key banking functions" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: various AI tools] (p. 5 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "adoption" (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Banker survey" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 3 ✓) |
| task_structure | null |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "This is a survey measurement among participants." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Survey reference" |
| is_baseline | true |
| control_type | "none" (p. 3 ✓) |
| sample_population | "banking professionals from retail banks and commercial banks" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 214 (p. 3 ✓) |
| arm_description | "No comparison group, single arm descriptive and baseline for correlations" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Survey respondents" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "banking professionals from retail banks and commercial banks" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 214 (p. 4 ✓) |
| arm_description | "Respondents using various AI-powered tools" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: various AI tools] (p. 5 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 22 result row(s) (11 reference-arm rows, 22 marked main). Quotes found: 94/94.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Average tasks completed per day | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Result, row H1: AI adoption significantly increases banker productivity |
| T1 | T1 | C | Average tasks completed per day | full sample |  | main | ✓ |  |  |  |  |  | < 0.001 | Table 3, col Result, row H1: AI adoption significantly increases banker productivity |
| T1 | C |  | Average tasks completed per day | Loan Processing |  | reference | ✓ |  | 42 |  |  |  |  | Table 2, col % Change, row Loan Processing |
| T1 | T1 | C | Average tasks completed per day | Loan Processing |  | main | ✓ |  | 78 |  | +85.7% |  |  | Table 2, col % Change, row Loan Processing |
| T1 | C |  | Average tasks completed per day | Customer Onboarding |  | reference | ✓ |  | 55 |  |  |  |  | Table 2, col % Change, row Customer Onboarding |
| T1 | T1 | C | Average tasks completed per day | Customer Onboarding |  | main | ✓ |  | 82 |  | +49.1% |  |  | Table 2, col % Change, row Customer Onboarding |
| T1 | C |  | Average tasks completed per day | Query Resolution |  | reference | ✓ |  | 38 |  |  |  |  | Table 2, col % Change, row Query Resolution |
| T1 | T1 | C | Average tasks completed per day | Query Resolution |  | main | ✓ |  | 71 |  | +86.8% |  |  | Table 2, col % Change, row Query Resolution |
| T1 | C |  | Average tasks completed per day | Transaction Processing |  | reference | ✓ |  | 60 |  |  |  |  | Table 2, col % Change, row Transaction Processing |
| T1 | T1 | C | Average tasks completed per day | Transaction Processing |  | main | ✓ |  | 88 |  | +46.7% |  |  | Table 2, col % Change, row Transaction Processing |
| T1 | C |  | Average tasks completed per day | Compliance Checks |  | reference | ✓ |  | 30 |  |  |  |  | Table 2, col % Change, row Compliance Checks |
| T1 | T1 | C | Average tasks completed per day | Compliance Checks |  | main | ✓ |  | 65 |  | +116.7% |  |  | Table 2, col % Change, row Compliance Checks |
| T1 | C |  | Average tasks completed per day | Report Generation |  | reference | ✓ |  | 25 |  |  |  |  | Table 2, col % Change, row Report Generation |
| T1 | T1 | C | Average tasks completed per day | Report Generation |  | main | ✓ |  | 70 |  | +180.0% |  |  | Table 2, col % Change, row Report Generation |
| T1 | C |  | Customer Satisfaction (CSAT) | full sample |  | reference | ✓ |  | 71 |  |  |  |  | Table 3, col Result, row H2: AI adoption significantly improves customer service quality (CSAT) |
| T1 | T1 | C | Customer Satisfaction (CSAT) | full sample |  | main | ✓ |  | 89 |  |  |  | < 0.001 | Table 3, col Result, row H2: AI adoption significantly improves customer service quality (CSAT) |
| T1 | C |  | Average Query-Resolution Time | full sample |  | reference | ✓ |  | 48 |  |  |  |  | Table 3, col Result, row H4: AI adoption significantly reduces query resolution time |
| T1 | T1 | C | Average Query-Resolution Time | full sample |  | main | ✓ |  | 12 |  |  |  | < 0.001 | Table 3, col Result, row H4: AI adoption significantly reduces query resolution time |
| T2 | C2 |  | Productivity Index | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Result, row H3: AI usage intensity is positively correlated with productivity |
| T2 | T2 | C2 | Productivity Index | full sample |  | main | ✓ |  |  |  | r = 0.81 |  | < 0.001 | Table 3, col Result, row H3: AI usage intensity is positively correlated with productivity |
| T2 | C2 |  | Perceived Impact of AI on Their Work | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Perceived Impact of AI on Their Work | full sample |  | main | ✓ |  | 4.4 |  |  |  |  | text |

### Checks: 2 failing, 12 warnings

- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 89 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 12 does not appear in its quote
- **warn** `estimates[E8_1]` number_not_in_source_row: mean_ref = 71 is not in the cited row “H2: AI adoption significantly improves customer service quality (CSAT)” nor its SE row
- **warn** `estimates[E8_1]` number_not_in_source_row: mean_treat = 89 is not in the cited row “H2: AI adoption significantly improves customer service quality (CSAT)” nor its SE row
- **warn** `estimates[E9_1]` number_not_in_source_row: mean_ref = 48 is not in the cited row “H4: AI adoption significantly reduces query resolution time” nor its SE row
- **warn** `estimates[E9_1]` number_not_in_source_row: mean_treat = 12 is not in the cited row “H4: AI adoption significantly reduces query resolution time” nor its SE row
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “Before AI (avg/day)” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “After AI (avg/day)” of Table 2 is never cited although the panel is in use
- **info** `estimates[E2_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E3_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E4_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E5_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E6_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E7_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 4 of 4; outcomes 6 of 6
- estimands: 12 in both runs, 0 only here, 0 only in r2
- estimates: 11 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 7/8, arms 32/32
- design cells over 0 runs and the primary: 49 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'observational' by 2 of 3 readings; also natural_experiment (1)
- `study.experimental_design`: 'within_person' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[1].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 13 (1)
- `tasks[1].arms[1].is_agentic`: False by 2 of 3 readings; also None (1)
