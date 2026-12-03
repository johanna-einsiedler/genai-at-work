# Split extraction, a trial — Development of AI-Powered Chatbots for Enhancing E-Governance Services: SARTHI (ndbd4a81a3e7)

Four passes run 2026-12-03 01:04 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 47,092 input and 59,793 output tokens, about $0.81. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Performance Comparison of ML Algorithms | Evaluation of different machine learning algorithms (Naive Bayes, SVM, LSTM, BERT) on a dataset of real-time user queries to measure their performance. | 5,000 real-time user queries | p. 4 ✓ “The chatbot was tested with 5,000 real-time user queries.” |
| T2 | Citizen Satisfaction Survey | Citizens who interacted with the SARTHI chatbot were surveyed to rate their satisfaction across multiple parameters. | 300 citizens | p. 4 ✓ “A survey involving 300 citizens was conducted. Table 5: Citizen Satisfaction Survey” |
| T3 | Administrative Efficiency Improvement | Evaluation of the administrative workload and operational efficiency before and after the deployment of the SARTHI chatbot. | Government administrative processes and officers | p. 4 ✓ “Government officers reported a substantial reduction in repetitive query handling.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | Naive Bayes | Naive Bayes algorithm | 5,000 real-time user queries | 5000 | p. 4 ✓ “The chatbot was tested with 5,000 real-time user queries.” | p. 3 ✓ “The following algorithms were implemented: • Naive Bayes • Support Vector Machine (SVM) • Long Short-Term Memory (LSTM) • Bidirectional Encoder Representations from Transformers (BERT)” |
| T1 | T1 |  |  | SVM | Support Vector Machine (SVM) algorithm | 5,000 real-time user queries | 5000 | p. 4 ✓ “The chatbot was tested with 5,000 real-time user queries.” | p. 3 ✓ “The following algorithms were implemented: • Naive Bayes • Support Vector Machine (SVM) • Long Short-Term Memory (LSTM) • Bidirectional Encoder Representations from Transformers (BERT)” |
| T2 | T1 |  |  | LSTM | Long Short-Term Memory (LSTM) algorithm | 5,000 real-time user queries | 5000 | p. 4 ✓ “The chatbot was tested with 5,000 real-time user queries.” | p. 3 ✓ “The following algorithms were implemented: • Naive Bayes • Support Vector Machine (SVM) • Long Short-Term Memory (LSTM) • Bidirectional Encoder Representations from Transformers (BERT)” |
| T3 | T1 |  |  | BERT | Bidirectional Encoder Representations from Transformers (BERT) algorithm | 5,000 real-time user queries | 5000 | p. 4 ✓ “The chatbot was tested with 5,000 real-time user queries.” | p. 4 ✓ “The BERT -based model achieved the highest performance due to contextual understanding and semantic processing capabilities.” |
| C2 | T2 | yes | none | No comparison | No comparison condition | Not applicable |  |  | p. 4 ✓ “Table 5: Citizen Satisfaction Survey Parameter Satisfaction (%) Ease of Use 92” |
| T4 | T2 |  |  | SARTHI Chatbot | Interacted with the SARTHI chatbot | 300 citizens | 300 | p. 4 ✓ “A survey involving 300 citizens was conducted.” | p. 4 ✓ “A survey involving 300 citizens was conducted. Table 5: Citizen Satisfaction Survey” |
| C3 | T3 | yes | no_ai_prior | Before SARTHI | Administrative processes before the deployment of SARTHI | Government administrative processes |  |  | p. 4 ✓ “Table 6: Administrative Efficiency Improvement Parameter Before SARTHI After SARTHI” |
| T5 | T3 |  |  | After SARTHI | Administrative processes with the assistance of the SARTHI chatbot | Government administrative processes |  |  | p. 4 ✓ “The deployment of SARTHI reduced administrative workload by approximately 61%.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1_T1 | Accuracy | % | up | performance | pass_rate | productivity_quality | output | Automated evaluation against true labels in the dataset | p. 4 ✓ “Table 4: Performance Comparison of ML Algorithms Algorithm Accuracy (%) Precision (%) Recall (%) F1-Score (%)” |
| O2_T1 | Precision | % | up | performance | other | productivity_quality | output | Automated evaluation against true labels in the dataset | p. 4 ✓ “Table 4: Performance Comparison of ML Algorithms Algorithm Accuracy (%) Precision (%) Recall (%) F1-Score (%)” |
| O3_T1 | Recall | % | up | performance | other | productivity_quality | output | Automated evaluation against true labels in the dataset | p. 4 ✓ “Table 4: Performance Comparison of ML Algorithms Algorithm Accuracy (%) Precision (%) Recall (%) F1-Score (%)” |
| O4_T1 | F1-Score | % | up | performance | other | productivity_quality | output | Automated evaluation against true labels in the dataset | p. 4 ✓ “Table 4: Performance Comparison of ML Algorithms Algorithm Accuracy (%) Precision (%) Recall (%) F1-Score (%)” |
| O1_T2 | Ease of Use | % | up | subjective |  | secondary_outcome | recipient | Self-reported through a survey | p. 4 ✓ “Table 5: Citizen Satisfaction Survey Parameter Satisfaction (%) Ease of Use 92” |
| O2_T2 | Response Speed | % | up | subjective |  | secondary_outcome | recipient | Self-reported through a survey | p. 4 ✓ “Table 5: Citizen Satisfaction Survey Parameter Satisfaction (%) Response Speed 95” |
| O3_T2 | Information Accuracy | % | up | subjective |  | secondary_outcome | recipient | Self-reported through a survey | p. 4 ✓ “Table 5: Citizen Satisfaction Survey Parameter Satisfaction (%) Information Accuracy 91” |
| O4_T2 | Accessibility | % | up | subjective |  | secondary_outcome | recipient | Self-reported through a survey | p. 4 ✓ “Table 5: Citizen Satisfaction Survey Parameter Satisfaction (%) Ease of Use 92 Response” |
| O5_T2 | Overall Satisfaction | % | up | subjective |  | secondary_outcome | recipient | Self-reported through a survey | p. 4 ✓ “Table 5: Citizen Satisfaction Survey Parameter Satisfaction (%) Overall Satisfaction 93” |
| O1_T3 | Average Response Time | minutes | down | performance | duration | productivity_time | worker | System logs and administrative reporting | p. 4 ✓ “Table 6: Administrative Efficiency Improvement Parameter Before SARTHI After SARTHI Average Response Time” |
| O2_T3 | Daily Manual Queries | queries | down | performance | output_count | productivity_time | worker | System logs and administrative reporting | p. 4 ✓ “Table 6: Administrative Efficiency Improvement Parameter Before SARTHI After SARTHI Average Response” |
| O3_T3 | Citizen Waiting Time | ordinal (High/Low) | down | performance | duration | productivity_time | recipient | System logs and administrative reporting | p. 4 ✓ “Table 6: Administrative Efficiency Improvement Parameter Before SARTHI After SARTHI Average Response Time” |
| O4_T3 | Operational Efficiency | ordinal (Moderate/High) | up | performance | other | other | worker | System logs and administrative reporting | p. 4 ✓ “Table 6: Administrative Efficiency Improvement Parameter Before SARTHI After SARTHI Average Response Time 18 minutes” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1_T1 | T1 | T1 vs C | O1_T1 | full sample |  | ai_vs_ai |  | Table 4 | In Performance Comparison of ML Algorithms, SVM versus Naive Bayes on Accuracy. | p. 4 ✓ “Table 4: Performance Comparison of ML Algorithms Algorithm Accuracy (%) Precision (%) Recall (%) F1-Score (%)” |
| E2_T1 | T1 | T1 vs C | O2_T1 | full sample |  | ai_vs_ai |  | Table 4 | In Performance Comparison of ML Algorithms, SVM versus Naive Bayes on Precision. | p. 4 ✓ “Table 4: Performance Comparison of ML Algorithms Algorithm Accuracy (%) Precision (%) Recall (%) F1-Score (%)” |
| E3_T1 | T1 | T1 vs C | O3_T1 | full sample |  | ai_vs_ai |  | Table 4 | In Performance Comparison of ML Algorithms, SVM versus Naive Bayes on Recall. | p. 4 ✓ “Table 4: Performance Comparison of ML Algorithms Algorithm Accuracy (%) Precision (%) Recall (%) F1-Score (%)” |
| E4_T1 | T1 | T1 vs C | O4_T1 | full sample |  | ai_vs_ai |  | Table 4 | In Performance Comparison of ML Algorithms, SVM versus Naive Bayes on F1-Score. | p. 4 ✓ “Table 4: Performance Comparison of ML Algorithms Algorithm Accuracy (%) Precision (%) Recall (%) F1-Score (%)” |
| E5_T1 | T1 | T2 vs C | O1_T1 | full sample |  | ai_vs_ai |  | Table 4 | In Performance Comparison of ML Algorithms, LSTM versus Naive Bayes on Accuracy. | p. 4 ✓ “Table 4: Performance Comparison of ML Algorithms Algorithm Accuracy (%) Precision (%) Recall (%) F1-Score (%)” |
| E6_T1 | T1 | T2 vs C | O2_T1 | full sample |  | ai_vs_ai |  | Table 4 | In Performance Comparison of ML Algorithms, LSTM versus Naive Bayes on Precision. | p. 4 ✓ “Table 4: Performance Comparison of ML Algorithms Algorithm Accuracy (%) Precision (%) Recall (%) F1-Score (%)” |
| E7_T1 | T1 | T2 vs C | O3_T1 | full sample |  | ai_vs_ai |  | Table 4 | In Performance Comparison of ML Algorithms, LSTM versus Naive Bayes on Recall. | p. 4 ✓ “Table 4: Performance Comparison of ML Algorithms Algorithm Accuracy (%) Precision (%) Recall (%) F1-Score (%)” |
| E8_T1 | T1 | T2 vs C | O4_T1 | full sample |  | ai_vs_ai |  | Table 4 | In Performance Comparison of ML Algorithms, LSTM versus Naive Bayes on F1-Score. | p. 4 ✓ “Table 4: Performance Comparison of ML Algorithms Algorithm Accuracy (%) Precision (%) Recall (%) F1-Score (%)” |
| E9_T1 | T1 | T3 vs C | O1_T1 | full sample |  | ai_vs_ai |  | Table 4 | In Performance Comparison of ML Algorithms, BERT versus Naive Bayes on Accuracy. | p. 4 ✓ “Table 4: Performance Comparison of ML Algorithms Algorithm Accuracy (%) Precision (%) Recall (%) F1-Score (%)” |
| E10_T1 | T1 | T3 vs C | O2_T1 | full sample |  | ai_vs_ai |  | Table 4 | In Performance Comparison of ML Algorithms, BERT versus Naive Bayes on Precision. | p. 4 ✓ “Table 4: Performance Comparison of ML Algorithms Algorithm Accuracy (%) Precision (%) Recall (%) F1-Score (%)” |
| E11_T1 | T1 | T3 vs C | O3_T1 | full sample |  | ai_vs_ai |  | Table 4 | In Performance Comparison of ML Algorithms, BERT versus Naive Bayes on Recall. | p. 4 ✓ “Table 4: Performance Comparison of ML Algorithms Algorithm Accuracy (%) Precision (%) Recall (%) F1-Score (%)” |
| E12_T1 | T1 | T3 vs C | O4_T1 | full sample |  | ai_vs_ai |  | Table 4 | In Performance Comparison of ML Algorithms, BERT versus Naive Bayes on F1-Score. | p. 4 ✓ “Table 4: Performance Comparison of ML Algorithms Algorithm Accuracy (%) Precision (%) Recall (%) F1-Score (%)” |
| E1_T2 | T2 | T4 vs C2 | O1_T2 | full sample |  | other |  | Table 5 | In Citizen Satisfaction Survey, SARTHI Chatbot versus No comparison on Ease of Use. | p. 4 ✓ “Table 5: Citizen Satisfaction Survey Parameter Satisfaction (%) Ease of Use 92” |
| E2_T2 | T2 | T4 vs C2 | O2_T2 | full sample |  | other |  | Table 5 | In Citizen Satisfaction Survey, SARTHI Chatbot versus No comparison on Response Speed. | p. 4 ✓ “Table 5: Citizen Satisfaction Survey Parameter Satisfaction (%) Response Speed 95” |
| E3_T2 | T2 | T4 vs C2 | O3_T2 | full sample |  | other |  | Table 5 | In Citizen Satisfaction Survey, SARTHI Chatbot versus No comparison on Information Accuracy. | p. 4 ✓ “Table 5: Citizen Satisfaction Survey Parameter Satisfaction (%) Information Accuracy 91” |
| E4_T2 | T2 | T4 vs C2 | O4_T2 | full sample |  | other |  | Table 5 | In Citizen Satisfaction Survey, SARTHI Chatbot versus No comparison on Accessibility. | p. 4 ✓ “Table 5: Citizen Satisfaction Survey Parameter Satisfaction (%) Ease of Use 92 Response” |
| E5_T2 | T2 | T4 vs C2 | O5_T2 | full sample |  | other |  | Table 5 | In Citizen Satisfaction Survey, SARTHI Chatbot versus No comparison on Overall Satisfaction. | p. 4 ✓ “Table 5: Citizen Satisfaction Survey Parameter Satisfaction (%) Overall Satisfaction 93” |
| E1_T3 | T3 | T5 vs C3 | O1_T3 | full sample |  | pre_vs_post |  | Table 6 | In Administrative Efficiency Improvement, After SARTHI versus Before SARTHI on Average Response Time. | p. 4 ✓ “Table 6: Administrative Efficiency Improvement Parameter Before SARTHI After SARTHI Average Response Time” |
| E2_T3 | T3 | T5 vs C3 | O2_T3 | full sample |  | pre_vs_post |  | Table 6 | In Administrative Efficiency Improvement, After SARTHI versus Before SARTHI on Daily Manual Queries. | p. 4 ✓ “Table 6: Administrative Efficiency Improvement Parameter Before SARTHI After SARTHI Average Response” |
| E3_T3 | T3 | T5 vs C3 | O3_T3 | full sample |  | pre_vs_post |  | Table 6 | In Administrative Efficiency Improvement, After SARTHI versus Before SARTHI on Citizen Waiting Time. | p. 4 ✓ “Table 6: Administrative Efficiency Improvement Parameter Before SARTHI After SARTHI Average Response Time” |
| E4_T3 | T3 | T5 vs C3 | O4_T3 | full sample |  | pre_vs_post |  | Table 6 | In Administrative Efficiency Improvement, After SARTHI versus Before SARTHI on Operational Efficiency. | p. 4 ✓ “Table 6: Administrative Efficiency Improvement Parameter Before SARTHI After SARTHI Average Response Time 18 minutes” |

## b. The exhibits as printed

### Table 1 (p. 2) — Summary of Previous Research Studies

Cells found on the page: 7/7 (table_cells).

| Author | Year | Research Focus | Key Findings |
|---|---|---|---|
| Weizenbaum | 1966 | ELIZA chatbot | Introduced rule -based conversational systems |
| Luger & Sellen | 2016 | Human-chatbot interaction | Improved user engagement with conversational AI |
| Luo et al. | 2019 | AI in governance | AI improves governance efficiency |
| Adamopoulou & Moussiades | 2020 | Chatbot classification | AI-based chatbots outperform rule -based systems |
| Gupta & Sharma | 2021 | E-governance chatbot | Reduced public service delays |
| Singh et al. | 2022 | NLP in governance | Enhanced multilingual communication |
| Khan et al. | 2023 | Smart governance systems | Improved citizen satisfaction and transparency |

### Table 2 (p. 3) — Dataset Distribution

Cells found on the page: 7/7 (table_cells).

| Category | Number of Queries |
|---|---|
| Certificates | 4,200 |
| Tax Services | 3,100 |
| Welfare Schemes | 2,850 |
| Complaints & Grievances | 3,950 |
| Health Services | 2,100 |
| Education Services | 1,850 |
| Others | 2,450 |

*Notes:* Total dataset size: 20,500 queries.

### Table 3 (p. 3) — Workflow of SARTHI Chatbot

Cells found on the page: 0/0 (empty).

| Technology | Purpose |
|---|---|
| Python | Backend Development |
| TensorFlow | Deep Learning |
| NLTK | NLP Processing |
| Flask | API Framework |
| MySQL | Database Management |
| Dialogflow | Conversational Interface |
| Cloud Computing | Deployment |

### Table 4 (p. 4) — Performance Comparison of ML Algorithms

Cells found on the page: 16/16 (table_cells).

| Algorithm | Accuracy (%) | Precision (%) | Recall (%) | F1-Score (%) |
|---|---|---|---|---|
| Naive Bayes | 82.4 | 80.2 | 78.9 | 79.5 |
| SVM | 87.6 | 85.4 | 84.1 | 84.7 |
| LSTM | 91.8 | 90.6 | 89.8 | 90.2 |
| BERT | 93.2 | 92.4 | 91.9 | 92.1 |

### Table 5 (p. 4) — Citizen Satisfaction Survey

Cells found on the page: 5/5 (table_cells).

| Parameter | Satisfaction (%) |
|---|---|
| Ease of Use | 92 |
| Response Speed | 95 |
| Information Accuracy | 91 |
| Accessibility | 89 |
| Overall Satisfaction | 93 |

### Table 6 (p. 4) — Administrative Efficiency Improvement

Cells found on the page: 4/4 (table_cells).

| Parameter | Before SARTHI | After SARTHI |
|---|---|---|
| Average Response Time | 18 minutes | 2.5 minutes |
| Daily Manual Queries | 1,200 | 470 |
| Citizen Waiting Time | High | Low |
| Operational Efficiency | Moderate | High |

### Numbers stated in the text

- p. 2 ✓ “SARTHI aims to simplify interactions between citizens and government departments by offering real -time information, multilingual support, automated grievance handling, and 24×7 service availability.” — Chatbot service availability features
- p. 4 ✓ “The chatbot was tested with 5,000 real-time user queries.” — Number of testing sample queries
- p. 4 ✓ “The deployment of SARTHI reduced administrative workload by approximately 61%.” — Reduction in administrative workload effect
- p. 5 ✓ “The BERT-based NLP model achieved the highest response accuracy of 93.2%.” — Model response accuracy outcome

## c. The estimates mapped to the estimands

### E1_T1 — In Performance Comparison of ML Algorithms, SVM versus Naive Bayes on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_T1 | main | Table 4, col Accuracy (%), row SVM | Performance comparison on real-time user queries |  | 82.4 |  |  | 87.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “SVM \| 87.6 \| 85.4 \| 84.1 \| 84.7” |  |

*Why est_E1_T1 is the main estimate:* The text identifies BERT as the best performing model, making its results the main estimates.

### E2_T1 — In Performance Comparison of ML Algorithms, SVM versus Naive Bayes on Precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_T1 | main | Table 4, col Precision (%), row SVM | Performance comparison on real-time user queries |  | 80.2 |  |  | 85.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “SVM \| 87.6 \| 85.4 \| 84.1 \| 84.7” |  |

*Why est_E2_T1 is the main estimate:* The text identifies BERT as the best performing model, making its results the main estimates.

### E3_T1 — In Performance Comparison of ML Algorithms, SVM versus Naive Bayes on Recall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_T1 | main | Table 4, col Recall (%), row SVM | Performance comparison on real-time user queries |  | 78.9 |  |  | 84.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “SVM \| 87.6 \| 85.4 \| 84.1 \| 84.7” |  |

*Why est_E3_T1 is the main estimate:* The text identifies BERT as the best performing model, making its results the main estimates.

### E4_T1 — In Performance Comparison of ML Algorithms, SVM versus Naive Bayes on F1-Score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_T1 | main | Table 4, col F1-Score (%), row SVM | Performance comparison on real-time user queries |  | 79.5 |  |  | 84.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “SVM \| 87.6 \| 85.4 \| 84.1 \| 84.7” |  |

*Why est_E4_T1 is the main estimate:* The text identifies BERT as the best performing model, making its results the main estimates.

### E5_T1 — In Performance Comparison of ML Algorithms, LSTM versus Naive Bayes on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_T1 | main | Table 4, col Accuracy (%), row LSTM | Performance comparison on real-time user queries |  | 82.4 |  |  | 91.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “LSTM \| 91.8 \| 90.6 \| 89.8 \| 90.2” |  |

*Why est_E5_T1 is the main estimate:* The text identifies BERT as the best performing model, making its results the main estimates.

### E6_T1 — In Performance Comparison of ML Algorithms, LSTM versus Naive Bayes on Precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_T1 | main | Table 4, col Precision (%), row LSTM | Performance comparison on real-time user queries |  | 80.2 |  |  | 90.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “LSTM \| 91.8 \| 90.6 \| 89.8 \| 90.2” |  |

*Why est_E6_T1 is the main estimate:* The text identifies BERT as the best performing model, making its results the main estimates.

### E7_T1 — In Performance Comparison of ML Algorithms, LSTM versus Naive Bayes on Recall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_T1 | main | Table 4, col Recall (%), row LSTM | Performance comparison on real-time user queries |  | 78.9 |  |  | 89.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “LSTM \| 91.8 \| 90.6 \| 89.8 \| 90.2” |  |

*Why est_E7_T1 is the main estimate:* The text identifies BERT as the best performing model, making its results the main estimates.

### E8_T1 — In Performance Comparison of ML Algorithms, LSTM versus Naive Bayes on F1-Score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_T1 | main | Table 4, col F1-Score (%), row LSTM | Performance comparison on real-time user queries |  | 79.5 |  |  | 90.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “LSTM \| 91.8 \| 90.6 \| 89.8 \| 90.2” |  |

*Why est_E8_T1 is the main estimate:* The text identifies BERT as the best performing model, making its results the main estimates.

### E9_T1 — In Performance Comparison of ML Algorithms, BERT versus Naive Bayes on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_T1 | main | Table 4, col Accuracy (%), row BERT | Performance comparison on real-time user queries |  | 82.4 |  |  | 93.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “BERT \| 93.2 \| 92.4 \| 91.9 \| 92.1” |  |

*Why est_E9_T1 is the main estimate:* The text highlights BERT as the best model with the highest response accuracy, making it the primary finding for Task 1.

### E10_T1 — In Performance Comparison of ML Algorithms, BERT versus Naive Bayes on Precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_T1 | main | Table 4, col Precision (%), row BERT | Performance comparison on real-time user queries |  | 80.2 |  |  | 92.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “BERT \| 93.2 \| 92.4 \| 91.9 \| 92.1” |  |

*Why est_E10_T1 is the main estimate:* The text highlights BERT as the best model, making its metrics the main findings.

### E11_T1 — In Performance Comparison of ML Algorithms, BERT versus Naive Bayes on Recall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_T1 | main | Table 4, col Recall (%), row BERT | Performance comparison on real-time user queries |  | 78.9 |  |  | 91.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “BERT \| 93.2 \| 92.4 \| 91.9 \| 92.1” |  |

*Why est_E11_T1 is the main estimate:* The text highlights BERT as the best model, making its metrics the main findings.

### E12_T1 — In Performance Comparison of ML Algorithms, BERT versus Naive Bayes on F1-Score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_T1 | main | Table 4, col F1-Score (%), row BERT | Performance comparison on real-time user queries |  | 79.5 |  |  | 92.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “BERT \| 93.2 \| 92.4 \| 91.9 \| 92.1” |  |

*Why est_E12_T1 is the main estimate:* The text highlights BERT as the best model, making its metrics the main findings.

### E1_T2 — In Citizen Satisfaction Survey, SARTHI Chatbot versus No comparison on Ease of Use.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_T2 | main | Table 5, col Satisfaction (%), row Ease of Use | Survey of citizens who interacted with the chatbot |  |  |  |  | 92.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “Ease of Use \| 92” |  |

*Why est_E1_T2 is the main estimate:* Descriptive survey results are presented as the main findings for citizen satisfaction.

### E2_T2 — In Citizen Satisfaction Survey, SARTHI Chatbot versus No comparison on Response Speed.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_T2 | main | Table 5, col Satisfaction (%), row Response Speed | Survey of citizens who interacted with the chatbot |  |  |  |  | 95.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “Response Speed \| 95” |  |

*Why est_E2_T2 is the main estimate:* Descriptive survey results are presented as the main findings for citizen satisfaction.

### E3_T2 — In Citizen Satisfaction Survey, SARTHI Chatbot versus No comparison on Information Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_T2 | main | Table 5, col Satisfaction (%), row Information Accuracy | Survey of citizens who interacted with the chatbot |  |  |  |  | 91.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “Information Accuracy \| 91” |  |

*Why est_E3_T2 is the main estimate:* Descriptive survey results are presented as the main findings for citizen satisfaction.

### E4_T2 — In Citizen Satisfaction Survey, SARTHI Chatbot versus No comparison on Accessibility.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_T2 | main | Table 5, col Satisfaction (%), row Accessibility | Survey of citizens who interacted with the chatbot |  |  |  |  | 89.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “Accessibility \| 89” |  |

*Why est_E4_T2 is the main estimate:* Descriptive survey results are presented as the main findings for citizen satisfaction.

### E5_T2 — In Citizen Satisfaction Survey, SARTHI Chatbot versus No comparison on Overall Satisfaction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_T2 | main | Table 5, col Satisfaction (%), row Overall Satisfaction | Survey of citizens who interacted with the chatbot |  |  |  |  | 93.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “Overall Satisfaction \| 93” |  |

*Why est_E5_T2 is the main estimate:* Descriptive survey results are presented as the main findings for citizen satisfaction.

### E1_T3 — In Administrative Efficiency Improvement, After SARTHI versus Before SARTHI on Average Response Time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_T3 | main | Table 6, col After SARTHI, row Average Response Time | Comparison of administrative metrics before and after deployment |  | 18.0 |  |  | 2.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “Average Response Time \| 18 minutes \| 2.5 minutes” |  |

*Why est_E1_T3 is the main estimate:* Main results for the evaluation of administrative efficiency improvement.

### E2_T3 — In Administrative Efficiency Improvement, After SARTHI versus Before SARTHI on Daily Manual Queries.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_T3 | main | Table 6, col After SARTHI, row Daily Manual Queries | Comparison of administrative metrics before and after deployment |  | 1200.0 |  |  | 470.0 |  |  | 61% | 61.0 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “Daily Manual Queries \| 1,200 \| 470” | p. 4 ✓ “The deployment of SARTHI reduced administrative workload by approximately 61%.” |

*Why est_E2_T3 is the main estimate:* Main results for the evaluation of administrative efficiency improvement, with effect magnitude explicitly summarized in the text.

### E3_T3 — In Administrative Efficiency Improvement, After SARTHI versus Before SARTHI on Citizen Waiting Time.

*No estimate mapped.*

### E4_T3 — In Administrative Efficiency Improvement, After SARTHI versus Before SARTHI on Operational Efficiency.

*No estimate mapped.*

### Estimands without a number

- E3_T3: The table reports the result as ordinal strings ('High' and 'Low') instead of numerical values.
- E4_T3: The table reports the result as ordinal strings ('Moderate' and 'High') instead of numerical values.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "meso" (p. 4 ✓) |
| research_design | "quasi_experiment" (p. 4 ✓) |
| identification_strategy | "pre_post" (p. 4 ✓) |
| experimental_design | "not_applicable" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["public_admin_data", "worker_household_survey"] (p. 3 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 300 (p. 4 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 4 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "The paper includes a ML algorithm comparison, a citizen satisfaction survey, and a before/after administrative efficiency comparison." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Performance Comparison of ML Algorithms" |
| task_label | null (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "closed" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Evaluation of ML algorithms on user queries." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Naive Bayes" |
| is_baseline | true |
| control_type | "other_ai" (p. 3 ✓) |
| sample_population | "real-time user queries" (p. 4 ✓) |
| sample_population_type | "ai_alone" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 5000 (p. 4 ✓) |
| arm_description | "Naive Bayes algorithm" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "Naive Bayes" (p. 4 ✓) |
| ai_role | "ai_only" (p. 4 ✓) |
| ai_use_required | "not_stated" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "SVM" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "real-time user queries" (p. 4 ✓) |
| sample_population_type | "ai_alone" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 5000 (p. 4 ✓) |
| arm_description | "Support Vector Machine (SVM) algorithm" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "SVM" (p. 4 ✓) |
| ai_role | "ai_only" (p. 4 ✓) |
| ai_use_required | "not_stated" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "LSTM" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "real-time user queries" (p. 4 ✓) |
| sample_population_type | "ai_alone" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 5000 (p. 4 ✓) |
| arm_description | "Long Short-Term Memory (LSTM) algorithm" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "LSTM" (p. 4 ✓) |
| ai_role | "ai_only" (p. 4 ✓) |
| ai_use_required | "not_stated" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "BERT" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "real-time user queries" (p. 4 ✓) |
| sample_population_type | "ai_alone" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 5000 (p. 4 ✓) |
| arm_description | "Bidirectional Encoder Representations from Transformers (BERT) algorithm" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "BERT" (p. 4 ✓) |
| ai_role | "ai_only" (p. 4 ✓) |
| ai_use_required | "not_stated" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Citizen Satisfaction Survey" |
| task_label | null (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Survey of citizens who interacted with the chatbot." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "No comparison" |
| is_baseline | true |
| control_type | "none" (p. 4 ✓) |
| sample_population | "citizens" (p. 4 ✓) |
| sample_population_type | "general_population" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "No comparison condition" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "SARTHI Chatbot" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "citizens" (p. 4 ✓) |
| sample_population_type | "general_population" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 300 (p. 4 ✓) |
| arm_description | "Interacted with the SARTHI chatbot" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "SARTHI" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Administrative Efficiency Improvement" |
| task_label | null (p. 4 ✓) |
| soc_major_group | "43" (p. 4 ✓) |
| task_structure | "closed" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Evaluation of administrative workload before and after AI." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Before SARTHI" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "Government officers" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Administrative processes before the deployment of SARTHI" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "After SARTHI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Government officers" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Administrative processes with the assistance of the SARTHI chatbot" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "SARTHI" (p. 4 ✓) |
| ai_role | "ai_acts_human_oversees" (p. 4 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "adoption" (p. 4 ✓) |

## The assembled record and its checks

3 task(s), 8 arm(s), 30 result row(s) (11 reference-arm rows, 30 marked main). Quotes found: 178/178.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Accuracy | full sample |  | reference | ✓ |  | 82.4 |  |  |  |  | Table 4, col Accuracy (%), row SVM |
| T1 | T1 | C | Accuracy | full sample |  | main | ✓ |  | 87.6 |  |  |  |  | Table 4, col Accuracy (%), row SVM |
| T1 | C |  | Precision | full sample |  | reference | ✓ |  | 80.2 |  |  |  |  | Table 4, col Precision (%), row SVM |
| T1 | T1 | C | Precision | full sample |  | main | ✓ |  | 85.4 |  |  |  |  | Table 4, col Precision (%), row SVM |
| T1 | C |  | Recall | full sample |  | reference | ✓ |  | 78.9 |  |  |  |  | Table 4, col Recall (%), row SVM |
| T1 | T1 | C | Recall | full sample |  | main | ✓ |  | 84.1 |  |  |  |  | Table 4, col Recall (%), row SVM |
| T1 | C |  | F1-Score | full sample |  | reference | ✓ |  | 79.5 |  |  |  |  | Table 4, col F1-Score (%), row SVM |
| T1 | T1 | C | F1-Score | full sample |  | main | ✓ |  | 84.7 |  |  |  |  | Table 4, col F1-Score (%), row SVM |
| T1 | T2 | C | Accuracy | full sample |  | main | ✓ |  | 91.8 |  |  |  |  | Table 4, col Accuracy (%), row LSTM |
| T1 | T2 | C | Precision | full sample |  | main | ✓ |  | 90.6 |  |  |  |  | Table 4, col Precision (%), row LSTM |
| T1 | T2 | C | Recall | full sample |  | main | ✓ |  | 89.8 |  |  |  |  | Table 4, col Recall (%), row LSTM |
| T1 | T2 | C | F1-Score | full sample |  | main | ✓ |  | 90.2 |  |  |  |  | Table 4, col F1-Score (%), row LSTM |
| T1 | T3 | C | Accuracy | full sample |  | main | ✓ |  | 93.2 |  |  |  |  | Table 4, col Accuracy (%), row BERT |
| T1 | T3 | C | Precision | full sample |  | main | ✓ |  | 92.4 |  |  |  |  | Table 4, col Precision (%), row BERT |
| T1 | T3 | C | Recall | full sample |  | main | ✓ |  | 91.9 |  |  |  |  | Table 4, col Recall (%), row BERT |
| T1 | T3 | C | F1-Score | full sample |  | main | ✓ |  | 92.1 |  |  |  |  | Table 4, col F1-Score (%), row BERT |
| T2 | C2 |  | Ease of Use | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Satisfaction (%), row Ease of Use |
| T2 | T4 | C2 | Ease of Use | full sample |  | main | ✓ |  | 92.0 |  |  |  |  | Table 5, col Satisfaction (%), row Ease of Use |
| T2 | C2 |  | Response Speed | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Satisfaction (%), row Response Speed |
| T2 | T4 | C2 | Response Speed | full sample |  | main | ✓ |  | 95.0 |  |  |  |  | Table 5, col Satisfaction (%), row Response Speed |
| T2 | C2 |  | Information Accuracy | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Satisfaction (%), row Information Accuracy |
| T2 | T4 | C2 | Information Accuracy | full sample |  | main | ✓ |  | 91.0 |  |  |  |  | Table 5, col Satisfaction (%), row Information Accuracy |
| T2 | C2 |  | Accessibility | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Satisfaction (%), row Accessibility |
| T2 | T4 | C2 | Accessibility | full sample |  | main | ✓ |  | 89.0 |  |  |  |  | Table 5, col Satisfaction (%), row Accessibility |
| T2 | C2 |  | Overall Satisfaction | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Satisfaction (%), row Overall Satisfaction |
| T2 | T4 | C2 | Overall Satisfaction | full sample |  | main | ✓ |  | 93.0 |  |  |  |  | Table 5, col Satisfaction (%), row Overall Satisfaction |
| T3 | C3 |  | Average Response Time | full sample |  | reference | ✓ |  | 18.0 |  |  |  |  | Table 6, col After SARTHI, row Average Response Time |
| T3 | T5 | C3 | Average Response Time | full sample |  | main | ✓ |  | 2.5 |  |  |  |  | Table 6, col After SARTHI, row Average Response Time |
| T3 | C3 |  | Daily Manual Queries | full sample |  | reference | ✓ |  | 1200.0 |  |  |  |  | Table 6, col After SARTHI, row Daily Manual Queries |
| T3 | T5 | C3 | Daily Manual Queries | full sample |  | main | ✓ |  | 470.0 |  | 61% |  |  | Table 6, col After SARTHI, row Daily Manual Queries |

### Checks: 1 failing, 15 warnings

- **fail** `estimates[est_E2_T3]` source_cell_mismatch: effect 61.0 is not printed in the cited cell “470” (Table 6, row “Daily Manual Queries”, column “After SARTHI”)
- **info** `tasks[2].results[3].effect_value` sign_corrected: the sign of the percent change was corrected from the two arms' means (see result_notes)
- **warn** `estimates[est_E1_T1]` number_not_in_source_row: mean_ref = 82.4 is not in the cited row “SVM” nor its SE row
- **warn** `estimates[est_E2_T1]` number_not_in_source_row: mean_ref = 80.2 is not in the cited row “SVM” nor its SE row
- **warn** `estimates[est_E3_T1]` number_not_in_source_row: mean_ref = 78.9 is not in the cited row “SVM” nor its SE row
- **warn** `estimates[est_E4_T1]` number_not_in_source_row: mean_ref = 79.5 is not in the cited row “SVM” nor its SE row
- **warn** `estimates[est_E5_T1]` number_not_in_source_row: mean_ref = 82.4 is not in the cited row “LSTM” nor its SE row
- **warn** `estimates[est_E6_T1]` number_not_in_source_row: mean_ref = 80.2 is not in the cited row “LSTM” nor its SE row
- **warn** `estimates[est_E7_T1]` number_not_in_source_row: mean_ref = 78.9 is not in the cited row “LSTM” nor its SE row
- **warn** `estimates[est_E8_T1]` number_not_in_source_row: mean_ref = 79.5 is not in the cited row “LSTM” nor its SE row
- **warn** `estimates[est_E9_T1]` number_not_in_source_row: mean_ref = 82.4 is not in the cited row “BERT” nor its SE row
- **warn** `estimates[est_E10_T1]` number_not_in_source_row: mean_ref = 80.2 is not in the cited row “BERT” nor its SE row
- **warn** `estimates[est_E11_T1]` number_not_in_source_row: mean_ref = 78.9 is not in the cited row “BERT” nor its SE row
- **warn** `estimates[est_E12_T1]` number_not_in_source_row: mean_ref = 79.5 is not in the cited row “BERT” nor its SE row
- **warn** `exhibits[Table 4].panels[0].rows[0]` exhibit_row_unreferenced: row “Naive Bayes” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].header[1]` exhibit_column_unreferenced: column “Before SARTHI” of Table 6 is never cited although the panel is in use

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 8 of 8; outcomes 13 of 13
- estimands: 21 in both runs, 0 only here, 0 only in r2
- estimates: 19 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 9/12, arms 63/64
- design cells over 0 runs and the primary: 74 agree, 16 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.experimental_design`: 'within_person' by 2 of 3 readings; also not_applicable (1)
- `study.unit_of_analysis`: 'other' by 2 of 3 readings; also individual (1)
- `study.data_source`: ('public_admin_data', 'worker_household_survey') by 2 of 3 readings; also ('experimental_data', 'private_admin_data', 'worker_household_survey') (1)
- `study.sample_size`: 300 by 2 of 3 readings; also -1 (1)
- `tasks[0].task_label`: None by 2 of 3 readings; also evaluating_classifying (1)
- `tasks[0].task_structure`: 'closed' by 2 of 3 readings; also None (1)
- `tasks[0].task_embodiment`: 'remote' by 2 of 3 readings; also None (1)
- `tasks[1].task_label`: None by 2 of 3 readings; also finding_information (1)
- `tasks[1].task_structure`: 'open_ended' by 2 of 3 readings; also None (1)
- `tasks[1].task_embodiment`: 'remote' by 2 of 3 readings; also None (1)
- `tasks[1].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also ai_as_counterpart (1)
- `tasks[1].arms[1].ai_measure`: 'observed_usage' by 2 of 3 readings; also experimental_access (1)
- `tasks[2].task_label`: None by 2 of 3 readings; also customer_interaction (1)
- `tasks[2].task_structure`: 'closed' by 2 of 3 readings; also None (1)
- `tasks[2].task_embodiment`: 'remote' by 2 of 3 readings; also None (1)
- `tasks[2].arms[1].is_agentic`: True by 2 of 3 readings; also False (1)
