# Split extraction, a trial — Human + AI in Accounting: Early Evidence from the Field (ab2ef3ef932a)

Four passes run 2026-11-17 23:44 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 182,088 input and 128,026 output tokens, about $1.90. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Survey on GenAI Adoption and Perceptions | Repeated weekly surveys of professional accountants to measure self-reported productivity and time allocation across different tasks depending on their intensity of GenAI usage. | 268 external accountants and 9 internal accountants | p. 8 ✓ “Our sample consists of 268 external accountants recruited through Prolific and Connect, and 9 internal accountants employed by the Partner Firm.” |
| T2 | Partner Firm Internal Accountant Productivity | Observation of internal accountants' client capacity and time allocation to auto-categorization over time using product analytics. | Internal accountants at the Partner Firm | p. 19 ✓ “Table 4 presents within-firm evidence on how these outcomes evolved over time vis-à-vis meaningful productivity gains among the Partner Firm’s internal accountants.” |
| T3 | SME Client Financial Reporting | Measurement of financial reporting quality (chart of accounts granularity and reporting timeliness) for SME clients before and after adopting the GenAI accounting platform. | 79 US private SME clients | p. 18 ✓ “The data span January 2023 through March 2025 and cover 79 firms across ten two-digit GICS industries.” |
| T4 | Transaction-Level Human-AI Interaction | Analysis of whether accountants revise AI-generated transaction categorizations based on the AI's reported confidence score and their own professional experience. | Approximately 200,000 transaction-level records | p. 18 ✓ “The data include approximately 200,000 transaction-level records with AI-generated categorizations, confidence scores, and subsequent human revisions.” |
| T5 | Task-Level AI Utilization | Analysis of the extent to which accountants utilize the AI for specific tasks (categorization, bank transactions, accruals) and how this varies with experience and over time. | Client-month observations of AI task utilization | p. 28 ✓ “In the platform, GenAI utilization is observed at the task level, including transaction categorization, prepaid-expense recognition, and accrued-expense recognition” |
| T6 | Framed Field Experiment | Accountants were randomly assigned to classify transactions with or without AI-generated category recommendations to assess accuracy, duration, and efficiency. | 99 professional accountants | p. 30 ✓ “We recruited 99 professional accountants via the survey provider Connect following prior studies (e.g., Noy and Zhang [2023]) and randomly assigned them to complete transaction-classification tasks with or without AI assistance” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other | Lower GenAI usage | Lower reported intensity of GenAI usage in accounting tasks | Survey respondents |  |  | p. 13 ✓ “Usage of AI in ACCTi,t ranges from 0 to 1 and captures GenAI usage intensity.” |
| T1 | T1 |  |  | Higher GenAI usage | Higher reported intensity of GenAI usage in accounting tasks | Survey respondents |  |  | p. 13 ✓ “Usage of AI in ACCTi,t ranges from 0 to 1 and captures GenAI usage intensity.” |
| C2 | T2 | yes | no_ai_prior | Earlier time period | Earlier period in the platform's deployment with less AI integration/experience | Internal accountants |  |  | p. 19 ✓ “Because the regressor is a month trend rather than a direct adoption indicator, these estimates should be interpreted as documenting increasing client capacity over the period” |
| T2 | T2 |  |  | Later time period | Later period in the platform's deployment with more AI integration/experience | Internal accountants |  |  | p. 19 ✓ “Because the regressor is a month trend rather than a direct adoption indicator, these estimates should be interpreted as documenting increasing client capacity over the period” |
| C3 | T3 | yes | no_ai_prior | Pre-AI Adoption | Months before the client started using the Partner Firm's AI system | 79 US private SME clients |  |  | p. 21 ✓ “The key treatment variable, Post AI in FR, equals 1 starting with the month in which a client first uses the Partner Firm’s system and remains 1 thereafter.” |
| T3 | T3 |  |  | Post-AI Adoption | Months after the client started using the Partner Firm's AI system | 79 US private SME clients |  |  | p. 21 ✓ “The key treatment variable, Post AI in FR, equals 1 starting with the month in which a client first uses the Partner Firm’s system and remains 1 thereafter.” |
| C4 | T4 | yes | other | Low AI Confidence | AI-generated category recommendation with a lower internal confidence score | Transaction-level records |  |  | p. 27 ✓ “We estimate the probability that an accountant revises an AI-generated categorization as a function of the confidence score” |
| T4 | T4 |  |  | High AI Confidence | AI-generated category recommendation with a higher internal confidence score | Transaction-level records |  |  | p. 27 ✓ “We estimate the probability that an accountant revises an AI-generated categorization as a function of the confidence score” |
| C5 | T5 | yes | other | Less Experienced | GenAI platform use by accountants with less experience | Accountants |  |  | p. 28 ✓ “we examine how accountant characteristics relate to AI utilization with respect to three task-level field outcomes.” |
| T5 | T5 |  |  | More Experienced | GenAI platform use by accountants with more experience | Accountants |  |  | p. 28 ✓ “we examine how accountant characteristics relate to AI utilization with respect to three task-level field outcomes.” |
| C6 | T5 | yes | other | Non-CPA | GenAI platform use by non-CPA accountants | Accountants |  |  | p. 28 ✓ “we examine how accountant characteristics relate to AI utilization with respect to three task-level field outcomes.” |
| T6 | T5 |  |  | CPA | GenAI platform use by CPA accountants | Accountants |  |  | p. 28 ✓ “we examine how accountant characteristics relate to AI utilization with respect to three task-level field outcomes.” |
| C7 | T5 | yes | other | Earlier time period | GenAI platform use in earlier months | Accountants |  |  | p. 29 ✓ “we examine how AI utilization evolves over time in two distinct modules: prepaid-expense recognition and accrued-expense recognition.” |
| T7 | T5 |  |  | Later time period | GenAI platform use in later months | Accountants |  |  | p. 29 ✓ “we examine how AI utilization evolves over time in two distinct modules: prepaid-expense recognition and accrued-expense recognition.” |
| C8 | T6 | yes | no_ai_concurrent | Manual Control | completed the tasks manually without automation | Professional accountants | 47 | p. 30 ✓ “while participants in the control group (47 accountants) completed the tasks manually without automa19 Twenty-one” | p. 30 ✓ “Participants in the treatment group (52 accountants) received AIgenerated category recommendations, while participants in the control group (47 accountants) completed the tasks manually without automa19 Twenty-one” |
| T8 | T6 |  |  | AI-Assisted | received AI-generated category recommendations | Professional accountants | 52 | p. 30 ✓ “Participants in the treatment group (52 accountants) received AI-generated category recommendations” | p. 30 ✓ “Participants in the treatment group (52 accountants) received AIgenerated category recommendations, while participants in the control group (47 accountants) completed the tasks manually without automa19 Twenty-one” |
| C9 | T6 | yes | other | Majority AI Suggestion | AI suggestion is the majority category across participants | Transactions classified by treated participants |  |  | p. 32 ✓ “Table 11 tests whether participants are more likely to select a minority category when the AI presents that minority suggestion.” |
| T9 | T6 |  |  | Minority AI Suggestion | AI suggestion is a minority category across participants | Transactions classified by treated participants |  |  | p. 32 ✓ “Table 11 tests whether participants are more likely to select a minority category when the AI presents that minority suggestion.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Total Clients | number | up | performance | output_count | productivity_time | worker | Self-reported total clients managed | p. 13 ✓ “GenAI usage is positively associated with productivity: accountants with higher GenAI usage support more weekly clients and log more billable hours” |
| O2 | Weekly Clients | number | up | performance | output_count | productivity_time | worker | Self-reported weekly clients served or observed in product analytics | p. 13 ✓ “GenAI usage is positively associated with productivity: accountants with higher GenAI usage support more weekly clients and log more billable hours” |
| O3 | Billable Hours | hours | up | performance | duration | productivity_time | worker | Self-reported billable hours | p. 13 ✓ “GenAI usage is positively associated with productivity: accountants with higher GenAI usage support more weekly clients and log more billable hours” |
| O4 | Non-billable Hours | hours | down | performance | duration | productivity_time | worker | Self-reported non-billable hours | p. 15 ✓ “with no corresponding increase in non-billable hours, consistent with a shift from non-billable to billable work” |
| O5 | Time allocated to Data Entry | percentage of time | neutral | behaviour |  | other | worker | Self-reported weekly time allocation | p. 16 ✓ “greater GenAI usage is associated with reduced time spent on routine data entry and increased time allocated to business communication and quality assurance.” |
| O6 | Time allocated to Financial Reporting | percentage of time | neutral | behaviour |  | other | worker | Self-reported weekly time allocation | p. 16 ✓ “GenAI usage is also negatively associated with time allocated to financial reporting” |
| O7 | Time allocated to Financial Analysis | percentage of time | neutral | behaviour |  | other | worker | Self-reported weekly time allocation | p. 16 ✓ “and financial analysis, and positively associated with quality assurance” |
| O8 | Time allocated to Business Communication | percentage of time | neutral | behaviour |  | other | worker | Self-reported weekly time allocation | p. 16 ✓ “and increased time allocated to business communication and quality assurance.” |
| O9 | Time allocated to Quality Assurance | percentage of time | neutral | behaviour |  | other | worker | Self-reported weekly time allocation | p. 16 ✓ “and increased time allocated to business communication and quality assurance.” |
| O10 | Time allocated to Administrative Work | percentage of time | neutral | behaviour |  | other | worker | Self-reported weekly time allocation | p. 16 ✓ “positively associated with quality assurance, administrative work, and advisory services.” |
| O11 | Time allocated to Advisory Services | percentage of time | neutral | behaviour |  | other | worker | Self-reported weekly time allocation | p. 16 ✓ “positively associated with quality assurance, administrative work, and advisory services.” |
| O12 | Time allocated to Learning & Training | percentage of time | neutral | behaviour |  | other | worker | Self-reported weekly time allocation | p. 15 ✓ “Panel B reports regressions of time allocation shares (e.g., data entry, financial reporting, business communication, and quality assurance)” |
| O13 | Weekly Clients (Field Data) | number | up | performance | output_count | productivity_time | worker | Observed client capacity among internal accountants | p. 19 ✓ “Columns 1 and 2 show a positive linear time trend in the average number of weekly clients per internal accountant.” |
| O14 | Auto-Categorization Time Allocation | proportion of pageviews | neutral | behaviour |  | other | worker | Product analytics pageview logs | p. 19 ✓ “Columns 3 and 4 of table 4 examine labor allocation using product analytics’ pageview logs. Results show that the share of pageviews devoted to auto-categorization declines” |
| O15 | Number of Unique Accounts | count | up | performance | other | productivity_quality | output | Count of distinct accounts used in the general ledger per firm-month | p. 22 ✓ “The first is the number of unique accounts in a client’s general ledger, which captures the granularity and complexity of financial reporting” |
| O16 | Average Days to Record Transactions | days | down | performance | duration | productivity_time | output | Lag between transaction date and its entry in the ledger | p. 23 ✓ “The second is reporting timeliness, measured as the lag between a transaction date and its entry in the ledger” |
| O17 | Category Change | indicator | neutral | behaviour |  | adoption_usage | worker | Indicator for whether the human accountant revised the AI's categorization | p. 27 ✓ “Category Change τ(f,t) is an indicator variable equal to 1 if a human accountant revised the categorization of the GenAI and 0 otherwise.” |
| O18 | Auto-Categorization Overall Accuracy | share | up | performance | pass_rate | productivity_quality | worker | Share of AI-generated transaction categorizations finalized without revision | p. 28 ✓ “Column 1 reports auto-categorization overall accuracy, defined as the share of AI-generated bank-transaction categorizations that are finalized without revision.” |
| O19 | Software Utilization (Bank Transaction) | share | up | behaviour |  | adoption_usage | worker | Share of bank-transaction journal entries generated by AI | p. 28 ✓ “Column 2 reports bank-transaction utilization, defined as the share of bank-transaction journal entries in a client–month for which the AI generated the initial entry.” |
| O20 | Prepaid Expense Utilization | share | up | behaviour |  | adoption_usage | worker | Share of prepaid-expense journal entries generated by AI | p. 28 ✓ “Column 3 reports prepaid-expense utilization, deﬁned as the share of prepaid-expense journal entries in a client–month for which the AI generated the initial 18 With a larger” |
| O21 | Accrued Expense Utilization | share | up | behaviour |  | adoption_usage | worker | Share of accrued-expense journal entries generated by AI | p. 29 ✓ “we examine how AI utilization evolves over time in two distinct modules: prepaid-expense recognition and accrued-expense recognition.” |
| O22 | Accuracy | proportion | up | performance | pass_rate | productivity_quality | worker | Proportion of transactions classified correctly | p. 31 ✓ “For each participant, we measure classification accuracy, completion time, and efficiency, defined as task duration divided by accuracy.” |
| O23 | Duration | seconds | down | performance | duration | productivity_time | worker | Total time to complete the task set in seconds | p. 31 ✓ “For each participant, we measure classification accuracy, completion time, and efficiency, defined as task duration divided by accuracy.” |
| O24 | Review time | seconds | down | performance | duration | productivity_time | worker | Time to review categorized transactions | p. 31 ✓ “Column 3 indicates that the review time increased by 173 seconds, although the increase is statistically insignificant.” |
| O25 | Efficiency | seconds per correct classification | down | performance | other | productivity_time | worker | Duration divided by accuracy | p. 31 ✓ “efficiency, defined as task duration divided by accuracy.” |
| O26 | Minority Chosen | indicator | neutral | behaviour |  | adoption_usage | worker | Indicator equal to one if the participant adopts a minority AI suggestion | p. 33 ✓ “The dependent variable is an indicator equal to one if the participant adopts a minority AI suggestion.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample |  | association |  | Table 3 | In T1, T1 versus C1 on O1, for Full sample. | p. 13 ✓ “Table 3, panel A, reports the results. GenAI usage is positively associated with productivity:” |
| E2 | T1 | T1 vs C | O2 | Full sample |  | association |  | Table 3 | In T1, T1 versus C1 on O2, for Full sample. | p. 13 ✓ “Table 3, panel A, reports the results. GenAI usage is positively associated with productivity:” |
| E3 | T1 | T1 vs C | O3 | Full sample |  | association |  | Table 3 | In T1, T1 versus C1 on O3, for Full sample. | p. 13 ✓ “Table 3, panel A, reports the results. GenAI usage is positively associated with productivity:” |
| E4 | T1 | T1 vs C | O4 | Full sample |  | association |  | Table 3 | In T1, T1 versus C1 on O4, for Full sample. | p. 13 ✓ “Table 3, panel A, reports the results. GenAI usage is positively associated with productivity:” |
| E5 | T1 | T1 vs C | O5 | Full sample |  | association |  | Table 3 | In T1, T1 versus C1 on O5, for Full sample. | p. 16 ✓ “Table 3, panel B, shows that greater GenAI usage is associated with reduced time spent on routine data entry” |
| E6 | T1 | T1 vs C | O6 | Full sample |  | association |  | Table 3 | In T1, T1 versus C1 on O6, for Full sample. | p. 16 ✓ “Table 3, panel B, shows that greater GenAI usage is associated with reduced time spent on routine data entry” |
| E7 | T1 | T1 vs C | O7 | Full sample |  | association |  | Table 3 | In T1, T1 versus C1 on O7, for Full sample. | p. 16 ✓ “Table 3, panel B, shows that greater GenAI usage is associated with reduced time spent on routine data entry” |
| E8 | T1 | T1 vs C | O8 | Full sample |  | association |  | Table 3 | In T1, T1 versus C1 on O8, for Full sample. | p. 16 ✓ “Table 3, panel B, shows that greater GenAI usage is associated with reduced time spent on routine data entry” |
| E9 | T1 | T1 vs C | O9 | Full sample |  | association |  | Table 3 | In T1, T1 versus C1 on O9, for Full sample. | p. 16 ✓ “Table 3, panel B, shows that greater GenAI usage is associated with reduced time spent on routine data entry” |
| E10 | T1 | T1 vs C | O10 | Full sample |  | association |  | Table 3 | In T1, T1 versus C1 on O10, for Full sample. | p. 16 ✓ “Table 3, panel B, shows that greater GenAI usage is associated with reduced time spent on routine data entry” |
| E11 | T1 | T1 vs C | O11 | Full sample |  | association |  | Table 3 | In T1, T1 versus C1 on O11, for Full sample. | p. 16 ✓ “Table 3, panel B, shows that greater GenAI usage is associated with reduced time spent on routine data entry” |
| E12 | T1 | T1 vs C | O12 | Full sample |  | association |  | Table 3 | In T1, T1 versus C1 on O12, for Full sample. | p. 16 ✓ “Table 3, panel B, shows that greater GenAI usage is associated with reduced time spent on routine data entry” |
| E13 | T2 | T2 vs C2 | O13 | Full sample |  | ai_vs_no_ai |  | Table 4 | In T2, T2 versus C2 on O13, for Full sample. | p. 19 ✓ “Table 4 presents within-firm evidence on how these outcomes evolved over time vis-à-vis meaningful productivity gains” |
| E14 | T2 | T2 vs C2 | O14 | Full sample |  | ai_vs_no_ai |  | Table 4 | In T2, T2 versus C2 on O14, for Full sample. | p. 19 ✓ “Table 4 presents within-firm evidence on how these outcomes evolved over time vis-à-vis meaningful productivity gains” |
| E15 | T3 | T3 vs C3 | O15 | Full sample | Average post-adoption | pre_vs_post |  | Table 6 | In T3, T3 versus C3 on O15, for Full sample, at Average post-adoption. | p. 23 ✓ “Table 6 presents the evidence on whether GenAI adoption is associated with higher-quality financial reporting.” |
| E16 | T3 | T3 vs C3 | O15 | Full sample | Month t+1 | pre_vs_post |  | Table 6 | In T3, T3 versus C3 on O15, for Full sample, at Month t+1. | p. 23 ✓ “Table 6 presents the evidence on whether GenAI adoption is associated with higher-quality financial reporting.” |
| E17 | T3 | T3 vs C3 | O15 | Full sample | Month t+2 | pre_vs_post |  | Table 6 | In T3, T3 versus C3 on O15, for Full sample, at Month t+2. | p. 23 ✓ “Table 6 presents the evidence on whether GenAI adoption is associated with higher-quality financial reporting.” |
| E18 | T3 | T3 vs C3 | O15 | Full sample | Month t+3 | pre_vs_post |  | Table 6 | In T3, T3 versus C3 on O15, for Full sample, at Month t+3. | p. 23 ✓ “Table 6 presents the evidence on whether GenAI adoption is associated with higher-quality financial reporting.” |
| E19 | T3 | T3 vs C3 | O15 | Full sample | Month t+4 and beyond | pre_vs_post |  | Table 6 | In T3, T3 versus C3 on O15, for Full sample, at Month t+4 and beyond. | p. 23 ✓ “Table 6 presents the evidence on whether GenAI adoption is associated with higher-quality financial reporting.” |
| E20 | T3 | T3 vs C3 | O16 | Full sample | Average post-adoption | pre_vs_post |  | Table 6 | In T3, T3 versus C3 on O16, for Full sample, at Average post-adoption. | p. 23 ✓ “Table 6 presents the evidence on whether GenAI adoption is associated with higher-quality financial reporting.” |
| E21 | T3 | T3 vs C3 | O16 | Full sample | Month t+1 | pre_vs_post |  | Table 6 | In T3, T3 versus C3 on O16, for Full sample, at Month t+1. | p. 23 ✓ “Table 6 presents the evidence on whether GenAI adoption is associated with higher-quality financial reporting.” |
| E22 | T3 | T3 vs C3 | O16 | Full sample | Month t+2 | pre_vs_post |  | Table 6 | In T3, T3 versus C3 on O16, for Full sample, at Month t+2. | p. 23 ✓ “Table 6 presents the evidence on whether GenAI adoption is associated with higher-quality financial reporting.” |
| E23 | T3 | T3 vs C3 | O16 | Full sample | Month t+3 | pre_vs_post |  | Table 6 | In T3, T3 versus C3 on O16, for Full sample, at Month t+3. | p. 23 ✓ “Table 6 presents the evidence on whether GenAI adoption is associated with higher-quality financial reporting.” |
| E24 | T3 | T3 vs C3 | O16 | Full sample | Month t+4 and beyond | pre_vs_post |  | Table 6 | In T3, T3 versus C3 on O16, for Full sample, at Month t+4 and beyond. | p. 23 ✓ “Table 6 presents the evidence on whether GenAI adoption is associated with higher-quality financial reporting.” |
| E25 | T3 | T3 vs C3 | O15 | Early-Stage Funding firms | Average post-adoption | pre_vs_post |  | Table 6 | In T3, T3 versus C3 on O15, for Early-Stage Funding firms, at Average post-adoption. | p. 26 ✓ “Table 6, panel B, shows that the effects of GenAI adoption are concentrated among later-stage SMEs” |
| E26 | T3 | T3 vs C3 | O15 | Late-Stage Funding firms | Average post-adoption | pre_vs_post |  | Table 6 | In T3, T3 versus C3 on O15, for Late-Stage Funding firms, at Average post-adoption. | p. 26 ✓ “Table 6, panel B, shows that the effects of GenAI adoption are concentrated among later-stage SMEs” |
| E27 | T3 | T3 vs C3 | O16 | Early-Stage Funding firms | Average post-adoption | pre_vs_post |  | Table 6 | In T3, T3 versus C3 on O16, for Early-Stage Funding firms, at Average post-adoption. | p. 26 ✓ “Table 6, panel B, shows that the effects of GenAI adoption are concentrated among later-stage SMEs” |
| E28 | T3 | T3 vs C3 | O16 | Late-Stage Funding firms | Average post-adoption | pre_vs_post |  | Table 6 | In T3, T3 versus C3 on O16, for Late-Stage Funding firms, at Average post-adoption. | p. 26 ✓ “Table 6, panel B, shows that the effects of GenAI adoption are concentrated among later-stage SMEs” |
| E29 | T4 | T4 vs C4 | O17 | Full sample |  | ai_variant |  | Table 7 | In T4, T4 versus C4 on O17, for Full sample. | p. 27 ✓ “Table 7, panel B, shows a strong negative relationship between the confidence score and the probability of human revision.” |
| E30 | T4 | T4 vs C4 | O17 | Accountants with more vs less experience |  | interaction |  | Table 7 | In T4, T4 versus C4 on O17, for Accountants with more vs less experience. | p. 28 ✓ “Table 7, panel C, shows that experience significantly moderates intervention behavior.” |
| E31 | T5 | T5 vs C5 | O18 | Full sample |  | other |  | Table 8 | In T5, T5 versus C5 on O18, for Full sample. | p. 28 ✓ “Table 8, panel A, column 1, reports auto-categorization overall accuracy, defined as the share of AI-generated bank-transaction categorizations” |
| E32 | T5 | T5 vs C5 | O19 | Full sample |  | other |  | Table 8 | In T5, T5 versus C5 on O19, for Full sample. | p. 28 ✓ “Table 8, panel A, column 1, reports auto-categorization overall accuracy, defined as the share of AI-generated bank-transaction categorizations” |
| E33 | T5 | T5 vs C5 | O20 | Full sample |  | other |  | Table 8 | In T5, T5 versus C5 on O20, for Full sample. | p. 28 ✓ “Table 8, panel A, column 1, reports auto-categorization overall accuracy, defined as the share of AI-generated bank-transaction categorizations” |
| E34 | T5 | T6 vs C6 | O18 | Full sample |  | other |  | Table 8 | In T5, T6 versus C6 on O18, for Full sample. | p. 28 ✓ “Table 8, panel A, column 1, reports auto-categorization overall accuracy, defined as the share of AI-generated bank-transaction categorizations” |
| E35 | T5 | T6 vs C6 | O19 | Full sample |  | other |  | Table 8 | In T5, T6 versus C6 on O19, for Full sample. | p. 28 ✓ “Table 8, panel A, column 1, reports auto-categorization overall accuracy, defined as the share of AI-generated bank-transaction categorizations” |
| E36 | T5 | T6 vs C6 | O20 | Full sample |  | other |  | Table 8 | In T5, T6 versus C6 on O20, for Full sample. | p. 28 ✓ “Table 8, panel A, column 1, reports auto-categorization overall accuracy, defined as the share of AI-generated bank-transaction categorizations” |
| E37 | T5 | T7 vs C7 | O20 | Full sample |  | other |  | Table 8 | In T5, T7 versus C7 on O20, for Full sample. | p. 29 ✓ “Table 8, panel B, shows a strong positive trend to GenAI utilization, particularly for accrual-related tasks such as prepaid-expense” |
| E38 | T5 | T7 vs C7 | O21 | Full sample |  | other |  | Table 8 | In T5, T7 versus C7 on O21, for Full sample. | p. 29 ✓ “Table 8, panel B, shows a strong positive trend to GenAI utilization, particularly for accrual-related tasks such as prepaid-expense” |
| E39 | T5 | T7 vs C7 | O20 | More vs less experienced accountants |  | interaction |  | Table 8 | In T5, T7 versus C7 on O20, for More vs less experienced accountants. | p. 29 ✓ “Table 8, panel B, shows a strong positive trend to GenAI utilization, particularly for accrual-related tasks such as prepaid-expense” |
| E40 | T5 | T7 vs C7 | O21 | More vs less experienced accountants |  | interaction |  | Table 8 | In T5, T7 versus C7 on O21, for More vs less experienced accountants. | p. 29 ✓ “Table 8, panel B, shows a strong positive trend to GenAI utilization, particularly for accrual-related tasks such as prepaid-expense” |
| E41 | T5 | T7 vs C7 | O20 | CPA vs non-CPA accountants |  | interaction |  | Table 8 | In T5, T7 versus C7 on O20, for CPA vs non-CPA accountants. | p. 29 ✓ “Table 8, panel B, shows a strong positive trend to GenAI utilization, particularly for accrual-related tasks such as prepaid-expense” |
| E42 | T5 | T7 vs C7 | O21 | CPA vs non-CPA accountants |  | interaction |  | Table 8 | In T5, T7 versus C7 on O21, for CPA vs non-CPA accountants. | p. 29 ✓ “Table 8, panel B, shows a strong positive trend to GenAI utilization, particularly for accrual-related tasks such as prepaid-expense” |
| E43 | T6 | T8 vs C8 | O22 | Full sample |  | ai_vs_no_ai |  | Table 10 | In T6, T8 versus C8 on O22, for Full sample. | p. 31 ✓ “Table 10 shows that AI assistance increases classification accuracy by approximately 17.5 percentage points relative to the control group” |
| E44 | T6 | T8 vs C8 | O23 | Full sample |  | ai_vs_no_ai |  | Table 10 | In T6, T8 versus C8 on O23, for Full sample. | p. 31 ✓ “Table 10 shows that AI assistance increases classification accuracy by approximately 17.5 percentage points relative to the control group” |
| E45 | T6 | T8 vs C8 | O24 | Full sample |  | ai_vs_no_ai |  | Table 10 | In T6, T8 versus C8 on O24, for Full sample. | p. 31 ✓ “Table 10 shows that AI assistance increases classification accuracy by approximately 17.5 percentage points relative to the control group” |
| E46 | T6 | T8 vs C8 | O25 | Full sample |  | ai_vs_no_ai |  | Table 10 | In T6, T8 versus C8 on O25, for Full sample. | p. 31 ✓ “Table 10 shows that AI assistance increases classification accuracy by approximately 17.5 percentage points relative to the control group” |
| E47 | T6 | T9 vs C9 | O26 | Full sample |  | ai_variant |  | Table 11 | In T6, T9 versus C9 on O26, for Full sample. | p. 32 ✓ “Table 11 tests whether participants are more likely to select a minority category when the AI presents that minority suggestion.” |

## b. The exhibits as printed

### Table 1 (p. 10) — Survey Data Descriptive Statistics

Cells found on the page: 60/60 (table_cells).

|  | Number | Mean | Std | 25% | 50% | 75% |
|---|---|---|---|---|---|---|
| U s a g e o f A I i n A C C T | 425 | 0.503 | 0.297 | 0.200 | 0.400 | 0.800 |
| CPA | 425 | 0.513 | 0.452 | 0.000 | 0.500 | 1.000 |
| Education | 425 | 16.122 | 1.581 | 16.000 | 16.000 | 16.000 |
| Experience | 425 | 10.380 | 9.049 | 7.000 | 7.000 | 15.500 |
| T otal Clients | 425 | 45.235 | 104.273 | 5.000 | 15.000 | 40.000 |
| Weekly Clients | 1,038 | 8.247 | 10.202 | 3.000 | 5.000 | 10.000 |
| Billable Hours | 1,038 | 33.646 | 14.272 | 26.000 | 38.000 | 40.000 |
| Non-billable Hours | 1,038 | 9.071 | 10.202 | 2.000 | 5.000 | 11.000 |
| Data Entry | 1,038 | 0.168 | 0.156 | 0.050 | 0.100 | 0.200 |
| Financial Reporting | 1,038 | 0.172 | 0.152 | 0.100 | 0.150 | 0.250 |
| Financial Analysis | 1,038 | 0.154 | 0.142 | 0.050 | 0.100 | 0.200 |
| Business Communication | 1,038 | 0.075 | 0.102 | 0.000 | 0.050 | 0.100 |
| Quality Assurance | 1,038 | 0.098 | 0.091 | 0.000 | 0.100 | 0.150 |
| Administrative Work | 1,038 | 0.057 | 0.081 | 0.000 | 0.050 | 0.100 |
| Advisory Services | 1,038 | 0.130 | 0.112 | 0.050 | 0.100 | 0.200 |
| Learning and Training | 1,038 | 0.125 | 0.106 | 0.050 | 0.100 | 0.200 |

*Notes:* This table presents descriptive statistics for our survey data set. The table reports participant demographics and engagement metrics, including experience, education, the number of clients served per week, and billable hours. The variables, such as Usage of AI in ACCT, Education, CPA, Experience, and T otal Clients, are measured twice during the survey period: once during the November 2024 survey wave and once during the March 2025 survey wave. In contrast, Weekly Clients, Billable Hours, and Non-billable Hours are recorded six times across interim survey weeks as well as Data Entry, Financial Reporting, Financial Analysis, Business Communication, Quality Assurance, Administrative Work, Advisory Services, and Learning and Training. The number of observations for weekly variables (1,038) is less than the theoretical maximum of 1,662 (277 accountants x 6 survey weeks). This difference arises due to respondent attrition and partial survey completion. All reported statistics are based on completed survey responses only. Appendix A provides detailed definitions of all variables.

### Table 2 (p. 12) — Adoption of GenAI in Financial Reporting

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: General concerns pertaining to daily tasks**

**Panel A: General concerns pertaining to daily tasks**
| Answer | Count | Percentage |
|---|---|---|
| Accuracy concerns (avoiding mistakes in calculations and reports) | 154 | 55.60% |
| Time pressures (meeting deadlines, handling busy seasons) | 115 | 41.52% |
| Compliance requirements (following accounting rules and standards) | 79 | 28.52% |
| Work-life balance (managing overtime, work fatigue, setting boundaries) | 78 | 28.16% |
| Data security concerns (protecting sensitive financial information) | 74 | 26.71% |
| Quality control pressures (ensuring consistency across team outputs) | 60 | 21.66% |
| Repetitive tasks (recurring, routine, mundane) | 60 | 21.66% |
| Client relationships (responding to client needs) | 59 | 21.30% |
| Professional growth (gaining certifications, advancing career) | 46 | 16.61% |
| Resource limitations (managing with budget/tool constraints) | 29 | 10.47% |
| Technology challenges (learning new software and tools) | 28 | 10.11% |
| Internal communication (coordinating with colleagues) | 26 | 9.39% |
| Other (please specify): | 2 | 0.72% |

**Panel Panel B: Anticipated benefits of AI**

**Panel B: Anticipated benefits of AI**
| Answer | Count | Percentage |
|---|---|---|
| Automation of routine tasks | 178 | 64.26% |
| Faster completion of work and deadlines | 162 | 58.48% |
| Improved accuracy | 137 | 49.46% |
| Improved work-life balance | 55 | 19.86% |
| Consistent quality | 48 | 17.33% |
| Better client service | 41 | 14.80% |
| Better compliance management | 40 | 14.44% |
| Easier technology adoption | 34 | 12.27% |
| Optimized resource utilization | 29 | 10.47% |
| Enhanced team communication | 28 | 10.11% |
| Stronger data security | 17 | 6.14% |
| Career advancement | 13 | 4.69% |
| Other (please specify) | 1 | 0.36% |

**Panel Panel C: Anticipated costs of AI**

**Panel C: Anticipated costs of AI**
| Answer | Count | Percentage |
|---|---|---|
| AI errors (mistakes in AI-generated outputs) | 172 | 62.09% |
| Data security (sensitive information leakage and system failures) | 120 | 43.32% |
| Job security (adapting to new roles) | 103 | 37.18% |
| Technology dependence (reducing human judgment and practical skill development) | 100 | 36.10% |
| Ethical issues (ensuring fair AI use) | 78 | 28.16% |
| Review time (checking AI work for accuracy) | 75 | 27.08% |
| Integration challenges (connecting AI tools with existing systems) | 68 | 24.55% |
| Learning needs (time to learn and onboard new tools) | 59 | 21.30% |
| Team interactions (changes in collaboration and knowledge sharing) | 21 | 7.58% |

*Notes:* This table summarizes the November 2024 initial survey responses from 277 accountants on their concerns, anticipated benefits, and perceived risks of GenAI tools in accounting. Panel A reports general concerns in daily work. Panel B reports the anticipated benefits of AI adoption. Panel C reports expected costs. Together, these panels provide descriptive evidence on accountants' expectations of AI tools.

### Table 3 (p. 14) — Accounting Labor Productivity and Allocation

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Accounting labor productivity**

**Panel A: Accounting labor productivity**
|  | (1) T otal Clients | (2) Weekly Clients | (3) Billable Hours | (4) Non-billable Hours |
|---|---|---|---|---|
| U s a g e o f A I i n A C C T | - 0.022 | 0.589 ** | 0.227*** | - 0.241 |
| U s a g e o f A I i n A C C T (SE) | (0.370) | (0.244) | (0.083) | (0.206) |
| CPA | - 0.262 | 0.053 | 0.088 | - 0.121 |
| CPA (SE) | (0.274) | (0.168) | (0.058) | (0.139) |
| Education | 0.086 | 0.013 | - 0.004 | 0.040 |
| Education (SE) | (0.088) | (0.040) | (0.018) | (0.048) |
| Experience | 0.023* | 0.007 | - 0.001 | 0.001 |
| Experience (SE) | (0.013) | (0.007) | (0.003) | (0.007) |
| Observations | 425 | 1,038 | 1,038 | 1,038 |
| Pseudo R-squared | 0.0473 | 0.0409 | 0.0263 | 0.0168 |
| Unit | Accountant-Week | Accountant-Week | Accountant-Week | Accountant-Week |
| Fixed effects | Week | Week | Week | Week |
| Cluster | Accountants | Accountants | Accountants | Accountants |

**Panel Panel B: Accounting labor allocation**

**Panel B: Accounting labor allocation**
|  | (1) Data Entry | (2) Financial Reporting | (3) Financial Analysis | (4) Business Communication |
|---|---|---|---|---|
| U s a g e o f A I i n A C C T | - 0.087*** | - 0.066** | - 0.032 | 0.060 ** |
| U s a g e o f A I i n A C C T (SE) | (0.028) | (0.028) | (0.021) | (0.017) |
| CPA | - 0.057*** | - 0.006 | 0.026 * | 0.024** |
| CPA (SE) | (0.016) | (0.019) | (0.015) | (0.012) |
| Education | - 0.009 | 0.005 | 0.005 | 0.001 |
| Education (SE) | (0.007) | (0.005) | (0.005) | (0.003) |
| Experience | - 0.002** | 0.001 | 0.001 | - 0.000 |
| Experience (SE) | (0.001) | (0.001) | (0.001) | (0.000) |
| Observations | 1,038 | 1,038 | 1,038 | 1,038 |
| R-squared | 0.100 | 0.032 | 0.016 | 0.062 |
| Unit | Accountant-Week | Accountant-Week | Accountant-Week | Accountant-Week |
| Fixed effects | Week | Week | Week | Week |
| Cluster | Accountants | Accountants | Accountants | Accountants |

**Panel Panel B: Accounting labor allocation (continued)**

**Panel B: Accounting labor allocation (continued)**
|  | (5) Quality Assurance | (6) Administrative Work | (7) Advisory Services | (8) Learning & Training |
|---|---|---|---|---|
| U s a g e o f A I i n A C C T | 0.027** | 0.044*** | 0.032* | 0.012 |
| U s a g e o f A I i n A C C T (SE) | (0.013) | (0.016) | (0.017) | (0.019) |
| CPA | 0.018* | 0.022*** | - 0.001 | - 0.018 |
| CPA (SE) | (0.009) | (0.007) | (0.011) | (0.011) |
| Education | 0.004* | - 0.003 | 0.000 | - 0.004 |
| Education (SE) | (0.002) | (0.003) | (0.003) | (0.003) |
| Experience | - 0.000 | 0.000 | - 0.000 | - 0.000 |
| Experience (SE) | (0.000) | (0.000) | (0.000) | (0.001) |
| Observations | 1,038 | 1,038 | 1,038 | 1,038 |
| R-squared | 0.042 | 0.054 | 0.017 | 0.013 |
| Unit | Accountant-Week | Accountant-Week | Accountant-Week | Accountant-Week |
| Fixed effects | Week | Week | Week | Week |
| Cluster | Accountants | Accountants | Accountants | Accountants |

*Notes:* This table examines how AI usage is associated with accountant productivity and the allocation of time across tasks. Panel A reports coefficients from Poisson pseudo-maximum-likelihood (PPML) regressions of four productivity measures, total clients managed, weekly clients served, billable hours, and non-billable hours, on AI usage and accountant characteristics. For panel A, coefficients are on the log scale; implied percentage effects for a change in AI usage of Delta are computed as exp (beta x Delta) - 1. Panel B reports regressions of time allocation shares (e.g., data entry, financial reporting, business communication, and quality assurance) on AI usage, CPA status, education, and experience. Each observation corresponds to a weekly survey response from both the November 2024 and March 2025 survey waves. All specifications include week fixed effects, with standard errors clustered at the accountant level and reported in parentheses. Appendix A provides detailed definitions of all variables.

### Table 4 (p. 15) — Accounting Labor Productivity and Allocation over Time

Cells found on the page: 16/16 (table_cells).

|  | (1) Weekly Clients | (2) Weekly Clients | (3) Auto-Categorization Time Allocation | (4) Auto-Categorization Time Allocation |
|---|---|---|---|---|
| τ | 0.043** | 0.039* | - 2.829*** | - 2.612*** |
| τ (SE) | (0.018) | (0.020) | (0.194) | (0.208) |
| Observations | 525 | 525 | 1,031 | 1,031 |
| R-squared | 0.081 | 0.299 | 0.215 | 0.437 |
| Unit | Accountant-Week | Accountant-Week | Client-Month | Client-Month |
| Fixed effects | No | Accountant | No | Client |
| Cluster | Accountants | Accountants | Client | Client |

*Notes:* This table analyzes how labor productivity and task allocation change over time among internal accountants at the Partner Firm from January 2024 to March 2025. The dependent variables are (1) the average number of weekly clients served (columns 1 and 2), and (2) the proportion of pageviews spent on auto-categorization tasks (columns 3 and 4). Regressions (columns 2 and 4) include either accountant or client fixed effects. Standard errors are clustered by accountant in columns 1-2 and by client in columns 3-4. Variable definitions are provided in appendix A.

### Table 5 (p. 20) — Field Data Descriptive Statistics

Cells found on the page: 58/58 (table_cells).

**Panel Panel A: Firm characteristics**

**Panel A: Firm characteristics**
|  | Number | Mean | Std | 25% | 50% | 75% |
|---|---|---|---|---|---|---|
| Post AI in FR | 1,105 | 0.596 | 0.491 | 0.000 | 1.000 | 1.000 |
| # Unique Accounts | 1,105 | 7.392 | 6.727 | 3.000 | 5.000 | 10.000 |
| Average Days to Record Transactions | 1,105 | 7.638 | 14.786 | - 3.869 | 4.169 | 18.765 |
| Total Assets | 1,105 | 1.324 | 1.872 | 0.182 | 0.640 | 1.852 |
| Number of Employees | 79 | 90.538 | 387.194 | 6.000 | 10.000 | 27.000 |
| Late-Stage Funding | 79 | 0.443 | 0.500 | 0.000 | 0.000 | 1.000 |

**Panel Panel B: Industries**

**Panel B: Industries**
| Category | Number | Percentage |
|---|---|---|
| Information technology | 33 | 41.77% |
| Financials | 12 | 15.19% |
| Industrials | 11 | 13.92% |
| Health care | 8 | 10.13% |
| T elecommunication services | 6 | 7.60% |
| Consumer staples | 3 | 3.80% |
| Utilities | 2 | 2.53% |
| Energy | 2 | 2.53% |
| Real estate | 1 | 1.27% |
| Consumer discretionary | 1 | 1.27% |
| Total | 79 | 100% |

*Notes:* This table summarizes the Partner Firm's client sample used in the field analyses. Panel A reports descriptive statistics for key client-month variables, including Post AI in FR, # Unique Accounts, Average Days to Record Transactions, and T otal Assets, as well as firm-level characteristics such as number of employees and funding stage. Panel B shows the distribution of client firms across industries (GICS 2-digit sectors). These descriptives provide context for the reporting-quality analyses in table 6. Appendix A provides detailed definitions of all variables.

### Table 6 (p. 21) — Financial Reporting Quality

Cells found on the page: 52/52 (table_cells).

**Panel Panel A. Financial reporting quality**

**Panel A. Financial reporting quality**
|  | (1) # Unique Accounts | (2) Average Days to Record Transactions | (3) # Unique Accounts | (4) Average Days to Record Transactions |
|---|---|---|---|---|
| Post AI in FR | 0.855* | - 7.519*** |  |  |
| Post AI in FR (SE) | (0.490) | (2.511) |  |  |
| Post AI in FR t +1 |  |  | 0.669 | - 8.879*** |
| Post AI in FR t +1 (SE) |  |  | (0.415) | (2.238) |
| Post AI in FR t +2 |  |  | 0.475 | - 7.465*** |
| Post AI in FR t +2 (SE) |  |  | (0.431) | (2.281) |
| Post AI in FR t +3 |  |  | 0.525 | - 5.680** |
| Post AI in FR t +3 (SE) |  |  | (0.421) | (2.195) |
| Post AI in FR t +4 |  |  | 0.685 | - 5.300* |
| Post AI in FR t +4 (SE) |  |  | (0.492) | (3.094) |
| Observations | 1,105 | 1,105 | 1,105 | 1,105 |
| R-squared | 0.903 | 0.610 | 0.902 | 0.609 |
| Unit | Client-Month | Client-Month | Client-Month | Client-Month |
| Fixed effects | Client & Month | Client & Month | Client & Month | Client & Month |
| Cluster | Client | Client | Client | Client |

**Panel Panel B. Cross-sectional analysis**

**Panel B. Cross-sectional analysis**
|  | (1) Early-Stage Funding: # Unique Accounts | (2) Early-Stage Funding: Average Days to Record Transactions | (3) Late-Stage Funding: # Unique Accounts | (4) Late-Stage Funding: Average Days to Record Transactions |
|---|---|---|---|---|
| Post AI in FR | - 0.407 | - 7.418* | 1.059*** | - 12.110*** |
| Post AI in FR (SE) | (0.681) | (3.876) | (0.373) | (3.159) |
| Observations | 357 | 357 | 510 | 510 |
| R-squared | 0.938 | 0.547 | 0.912 | 0.650 |
| Unit | Client-Month | Client-Month | Client-Month | Client-Month |
| Fixed effects | Client & Month | Client & Month | Client & Month | Client & Month |
| Cluster | Client | Client | Client | Client |

*Notes:* This table evaluates how adoption of the Partner Firm's AI system affects financial reporting quality, measured by the number of unique accounts in the general ledger (# Unique Accounts) and the timeliness of transaction recording (Average Days to Record Transactions). Panel A examines the average effect of AI adoption on financial reporting quality. The key treatment variable, Post AI in FR, equals 1 starting with the month in which a client first uses the Partner Firm's system and remains 1 thereafter. Columns 1 and 2 include this single post-adoption indicator, whereas columns 3 and 4 replace it with a set of mutually exclusive dummy variables capturing the first through third post-implementation months (t +1 to t +3) and the fourth month and later (t +4 and beyond). Panel B analyzes heterogeneity in the effects of AI adoption across firms at different funding stages. The early-stage subsample (columns 1-2) comprises clients whose latest funding is from an accelerator, crowdfunding, pre-seed, or seed round, while the late-stage subsample (columns 3-4) includes clients last funded through early-stage venture capital, Series A/B, private equity, buyout/LBO, secondary-private, or debt financing. Clients without funding information are excluded. Regressions are estimated separately for early-stage and late-stage funding firms using the same specification as in panel A. The analysis is conducted at the client-month level using ordinary least squares regressions with client and month fixed effects; standard errors are clustered by client. Appendix A provides detailed definitions of all variables.

### Table 7 (p. 24) — Transaction-level Analysis on Within-task Time Allocation

Cells found on the page: 56/56 (table_cells).

**Panel Panel A: Conﬁdence score validation**

**Panel A: Conﬁdence score validation**
|  | (1) Conﬁdence Score | (2) Conﬁdence Score | (3) Conﬁdence Score |
|---|---|---|---|
| Matched | 0.074*** | 0.113*** | 0.113*** |
| Matched (SE) | (0.004) | (0.011) | (0.021) |
| Long Description | - 0.003 | - 0.010 | - 0.012* |
| Long Description (SE) | (0.004) | (0.006) | (0.007) |
| Payee Frequency | 0.003 | 0.005 *** | 0.005*** |
| Payee Frequency (SE) | (0.002) | (0.001) | (0.001) |
| Observations | 16,567 | 16,567 | 16,567 |
| R-squared | 0.069 | 0.130 | 0.186 |
| Unit | Transaction | Transaction | Transaction |
| Fixed effects | No | Client & Month | Client x Month |
| Cluster | Client | Client | Client |

**Panel Panel B: Conﬁdence score and human intervention**

**Panel B: Conﬁdence score and human intervention**
|  | (1) Category Change | (2) Category Change | (3) Category Change |
|---|---|---|---|
| Conﬁdence Score | - 0.342*** | - 0.362*** | - 0.368*** |
| Conﬁdence Score (SE) | (0.108) | (0.106) | (0.114) |
| Observations | 16,567 | 16,567 | 16,567 |
| R-squared | 0.045 | 0.147 | 0.211 |
| Unit | Transaction | Transaction | Transaction |
| Fixed effects | No | Client & Month | Client x Month |
| Cluster | Client | Client | Client |

**Panel Panel C: Cross-sectional analysis**

**Panel C: Cross-sectional analysis**
|  | (1) Category Change | (2) Category Change | (3) Category Change |
|---|---|---|---|
| Conﬁdence Score | - 0.021 | - 0.009 | - 0.007 |
| Conﬁdence Score (SE) | (0.016) | (0.011) | (0.005) |
| Experience |  | 0.049*** |  |
| Experience (SE) |  | (0.016) |  |
| Experience x Conﬁdence Score | - 0.047*** | - 0.053*** | - 0.054*** |
| Experience x Conﬁdence Score (SE) | (0.016) | (0.016) | (0.017) |
| Observations | 16,456 | 16,456 | 16,456 |
| R-squared | 0.047 | 0.149 | 0.212 |
| Unit | Transaction | Transaction | Transaction |
| Fixed effects | No | Client & Month | Client x Month |
| Cluster | Client | Client | Client |

*Notes:* This table examines how AI-generated confidence scores relate to human intervention at the transaction level. Panel A validates the determinants of the platform's confidence score (ranging from 0 to 1) using three transaction features: (1) whether a transaction is automatically "matched" (the payee has appeared in at least two prior months and the amount falls below the system's auto-sync threshold), (2) whether its description length exceeds the sample mean, and (3) the payee's frequency for the client (log of one plus cumulative count). Panel B relates confidence scores to human intervention, where the dependent variable is an indicator for whether the accountant subsequently modified the general ledger category. Panel C examines whether accountant experience moderates the relationship between confidence scores and intervention, interacting continuous years of accountant experience with the confidence score. All regressions are estimated via ordinary least squares at the transaction level, with columns 1-3 progressively adding client fixed effects, month fixed effects, and client x month interactions. Standard errors are clustered by client. Appendix A provides detailed definitions of all variables.

### Table 8 (p. 25) — AI Utilization over Time and Across Accountants

Cells found on the page: 42/42 (table_cells).

**Panel Panel A: AI utilization and accountant characteristics**

**Panel A: AI utilization and accountant characteristics**
|  | (1) Auto-Categorization Overall Accuracy | (2) Software Utilization (Bank Transaction) | (3) Prepaid Expense Utilization |
|---|---|---|---|
| Experience | 0.032** | 0.024*** | - 0.015** |
| Experience (SE) | (0.011) | (0.004) | (0.006) |
| CPA | - 0.073* | - 0.032 | - 0.029 |
| CPA (SE) | (0.035) | (0.048) | (0.057) |
| Observations | 749 | 352 | 511 |
| R-squared | 0.084 | 0.191 | 0.578 |
| Unit | Client-Month | Client-Month | Client-Month |
| Cluster | Accountant | Accountant | Accountant |

**Panel Panel B: AI utilization over time**

**Panel B: AI utilization over time**
|  | (1) Prepaid-Expense Utilization | (2) Accrued Expense Utilization | (3) Prepaid-Expense Utilization | (4) Accrued Expense Utilization |
|---|---|---|---|---|
| τ | 0.045*** | 0.045** | 0.068*** | 0.060*** |
| τ (SE) | (0.005) | (0.014) | (0.012) | (0.012) |
| τ x Experience |  |  | - 0.002** | - 0.004 |
| τ x Experience (SE) |  |  | (0.001) | (0.002) |
| τ x CPA |  |  | - 0.003 | 0.024 |
| τ x CPA (SE) |  |  | (0.008) | (0.029) |
| Observations | 511 | 175 | 511 | 175 |
| R-square | 0.604 | 0.517 | 0.613 | 0.523 |
| Unit | Client-Month | Client-Month | Client-Month | Client-Month |
| Fixed effects | Client | Client | Client | Client |
| Cluster | Accountant | Accountant | Accountant | Accountant |

*Notes:* This table examines how AI utilization and accuracy vary with accountant characteristics and over time. Panel A relates outcomes such as auto-categorization accuracy, software utilization, and prepaid-expense utilization to accountant characteristics measured in the November 2024 initial survey. AI utilization measures the share of task-specific journal entries in a client-month for which the GenAI system generated the initial entry that was subsequently reviewed and finalized by the accountant. Auto-categorization accuracy measures the share of AI-generated transaction categorizations that are finalized without revision. Panel B examines within-client dynamics in AI utilization by regressing prepaid and accrued-expense utilization outcomes on a linear time trend (τ) and its interactions with CPA status and experience, with client fixed effects included. CPA status is coded as 0 ("no"), 0.5 ("in progress"), and 1 ("yes"), and Experience is expressed in years. All regressions are estimated via ordinary least squares at the client-month level and standard errors are clustered by accountant. Appendix A provides detailed definitions of all variables.

### Table 9 (p. 30) — Framed Field Experiment Sample Description

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Sample description**

**Panel A: Sample description**
|  | Number | Mean | Std | 25% | 50% | 75% |
|---|---|---|---|---|---|---|
| AI in Platform | 99 | 0.525 | 0.502 | 0.000 | 1.000 | 1.000 |
| Accuracy | 99 | 0.747 | 0.146 | 0.674 | 0.791 | 0.837 |
| Duration | 99 | 2,685 | 1,550 | 1,710 | 2,385 | 3,581 |
| Efﬁciency | 99 | 37.996 | 25.660 | 23.513 | 29.855 | 48.825 |
| Review | 99 | 712.121 | 544.785 | 450 | 450 | 900 |
| CPA | 99 | 0.298 | 0.416 | 0.000 | 0.000 | 0.500 |
| Education | 99 | 15.818 | 1.693 | 16.000 | 16.000 | 16.000 |
| Experience | 99 | 8.626 | 8.689 | 1.500 | 7.000 | 15.500 |

**Panel Panel B: Covariance balance**

**Panel B: Covariance balance**
|  | (1) CPA | (2) Education | (3) Experience |
|---|---|---|---|
| AI in Platform | - 0.0808 | - 0.103 | - 0.408 |
| AI in Platform (SE) | (0.959) | (0.307) | (0.234) |
| Observations | 99 | 99 | 99 |
| R-squared | 0.010 | 0.001 | 0.001 |
| Unit | Accountant | Accountant | Accountant |
| Standard Errors | Robust | Robust | Robust |

*Notes:* This table provides sample characteristics and balance tests for the framed field experiment, in which participants completed a transaction-classification task with or without AI assistance. A total of 99 individuals completed the assignment, with 52 participants assigned to the treatment group (AI-enabled) and 47 to the control group. Panel A summarizes participant characteristics, including task outcomes (Accuracy, Duration, Efficiency, and Review) and demographics (CPA status, education, and experience). Panel B reports the covariate balance between treatment and control groups to assess the comparability of observable characteristics at baseline. Robust standard errors are reported in parentheses. All variables are defined in appendix A.

### Table 10 (p. 32) — Framed Field Experiment of AI-assisted Accounting

Cells found on the page: 40/40 (table_cells).

|  | (1) Accuracy | (2) Duration | (3) Review | (4) Efﬁciency |
|---|---|---|---|---|
| AI in Platform | 0.175*** | 92.36 | 172.8 | - 10.20** |
| AI in Platform (SE) | (0.024) | (320.3) | (109.6) | (5.073) |
| CPA | - 0.042 | 383.6 | 86.08 | 12.20 |
| CPA (SE) | (0.035) | (395.8) | (158.2) | (7.737) |
| Education | 0.014** | 42.34 | 36.37 | - 0.923 |
| Education (SE) | (0.006) | (87.19) | (35.99) | (1.303) |
| Experience | 0.002* | - 9.841 | - 6.827 | - 0.319 |
| Experience (SE) | (0.001) | (17.26) | (7.064) | (0.261) |
| Observations | 99 | 99 | 99 | 99 |
| R-squared | 0.408 | 0.016 | 0.051 | 0.082 |
| Unit | Accountant | Accountant | Accountant | Accountant |
| Standard errors | Robust | Robust | Robust | Robust |

*Notes:* This table reports the treatment effects of AI assistance in the framed field experiment. Participants (n = 99) completed 43 transaction-categorization tasks either with or without the AI platform. The dependent variables are: (1) Accuracy, the proportion of transactions classified correctly; (2) Duration, the total time to complete the task set (in seconds); (3) Review, defined as the time to review categorized transactions; and (4) Efficiency, defined as duration divided by accuracy x 100. AI in Platform is 1 if AI assistance is enabled in the platform for an accountant. We control for education, CPA status, and experience. Robust standard errors are reported in parentheses. All variable definitions are provided in appendix A.

### Table 11 (p. 33) — Framed Field Experiment of AI-assisted Accounting with AI Errors

Cells found on the page: 8/8 (table_cells).

|  | (1) Minority Chosen | (2) Minority Chosen |
|---|---|---|
| Minority | 0.750*** | 0.611*** |
| Minority (SE) | (0.0324) | (0.0491) |
| Observations | 2,113 | 2,113 |
| R-squared | 0.402 | 0.472 |
| Unit | Accountant-Transaction | Accountant-Transaction |
| Fixed effects | No | Transaction |
| Cluster | Accountant | Accountant |

*Notes:* This table examines how accountants responded to AI-suggested categories in the framed field experiment. The sample consists of 52 participants in the treatment group, each of whom categorized 43 transactions with AI assistance (2,113 accountant-transaction observations without missing values). For each transaction, the AI provides a single category suggestion to each participant. In some cases, the AI suggests different categories across participants for the same transactions. For each transaction, we define the Majority category as the most frequently suggested category across the 52 participants. All other suggested categories for that transaction are classified as Minority categories. The dependent variable is an indicator equal to one if the participant adopts a minority AI suggestion. The independent variable is an indicator of whether the AI suggestion received by the participant is a minority suggestion. Column 2 includes transaction fixed effects; clustered standard errors by accountant are reported in parentheses. Variable definitions are provided in appendix A.

### Fig. 1 (p. 9) — Data sources.

Flowchart depicting data sources and timelines; no numerical estimates or effects are printed in the figure.

### Fig. 2 (p. 22) — Partner Firm's system architecture.

Architecture diagram illustrating the workflow of the AI-enabled accounting system; no numerical estimates or effects are printed.

### Numbers stated in the text

- p. 3 ✓ “As of late 2024, over one-third of accountants report partial integration of GenAI tools, with use concentrated in routine and text-heavy tasks such as data entry, administrative work, and business communication, and much less frequent use for tasks that are value-added primarily through professional judgment and oversight, such as complex quality assurance and advisory services.” — Share of accountants reporting partial integration of GenAI tools.
- p. 4 ✓ “Specifically, in the survey data, a one standard deviation increase in AI use is associated with an approximately 19% increase in the number of clients an accountant supports in a given week; at the sample median of five clients per week, this corresponds to roughly one additional client.” — Increase in clients supported per week from a one SD increase in AI use.
- p. 4 ✓ “Moving from the lowest to the highest observed level of AI usage is associated with an approximately 80% increase in weekly clients supported.” — Increase in weekly clients supported associated with moving from lowest to highest AI usage level.
- p. 4 ✓ “Specifically, we find that adoption of GenAI corresponds to an increase of approximately 0.9 additional unique general ledger accounts per firm-month, representing about a 12% increase relative to a baseline of roughly seven accounts per firm-month.” — Increase in unique general ledger accounts per firm-month following GenAI adoption.
- p. 4 ✓ “We also find that GenAI adoption is associated with a reduction in the time firms require to close monthly books by an average of 7.5 days.” — Reduction in time to close monthly books associated with GenAI adoption.
- p. 5 ✓ “On average, AI assistance improves classification accuracy by 18 percentage points.” — Average improvement in classification accuracy with AI assistance.
- p. 8 ✓ “Our sample consists of 268 external accountants recruited through Prolific and Connect, and 9 internal accountants employed by the Partner Firm.” — Sample sizes of external and internal accountants.
- p. 11 ✓ “In November 2024, 38% of respondents had at least partially integrated GenAI into their workflows.” — Percentage of survey respondents partially integrating GenAI.
- p. 11 ✓ “GenAI was most commonly used for data entry (44%), administrative work (44%), and business communication (43%).” — Common task usages of GenAI by percentage of respondents.
- p. 11 ✓ “By contrast, fewer accountants used GenAI for quality assurance (27%) or advisory services (15%), consistent with its greater effectiveness in routine, text-based tasks.” — Percentage of accountants using GenAI for quality assurance or advisory services.
- p. 11 ✓ “About 40% of accountants report concerns related to data security and job security, reflecting uncertainty about how GenAI adoption may reshape professional roles and the returns to human capital investments in financial reporting.” — Percentage of accountants reporting security concerns regarding GenAI.
- p. 13 ✓ “Because the PPML coefficients are on the log scale, a full-unit increase in GenAI usage, corresponding to the difference between the lowest and highest observed usage levels, is associated with an approximately 80% increase in weekly clients supported.” — Effect of a full-unit increase in GenAI usage on weekly clients supported.
- p. 15 ✓ “A more conservative interpretation based on a one standard deviation increase in GenAI usage corresponds to a 2.6 percentage point reduction in data-entry time, or about 1.0 hour per week.” — Reduction in data-entry time associated with a one standard deviation increase in GenAI usage.
- p. 15 ✓ “Accountants using GenAI also report approximately 25% more billable hours, with no corresponding increase in non-billable hours, consistent with a shift from non-billable to billable work (Baudot, Kelly, and McCullough [2022]).” — Increase in billable hours for accountants using GenAI.
- p. 16 ✓ “For example, moving from the lowest to the highest observed level of GenAI usage is associated with an 8.7 percentage point reduction in the share of time spent on data entry.” — Reduction in time share spent on data entry for maximum AI usage.
- p. 16 ✓ “In a 40-hour workweek, this corresponds to about 3.5 fewer hours devoted to data entry.” — Hours saved on data entry per week from moving to maximum AI usage.
- p. 16 ✓ “Consistent with this interpretation, moving from the lowest to the highest observed level of GenAI usage is associated with a 6.0 percentage point increase in the share of time allocated to business communication.” — Increase in business communication time share from maximum AI usage.
- p. 16 ✓ “This finding is consistent with survey responses, where 64% of respondents indicate using GenAI to automate routine tasks.” — Percentage of respondents indicating GenAI use for automating routine tasks.
- p. 18 ✓ “The data span January 2023 through March 2025 and cover 79 firms across ten two-digit GICS industries.” — Field data time span and firm sample size.
- p. 18 ✓ “The data include approximately 200,000 transaction-level records with AI-generated categorizations, confidence scores, and subsequent human revisions.” — Number of transaction-level records in the field data.
- p. 19 ✓ “Results show that the share of pageviews devoted to auto-categorization declines over time, by 2.6-2.8 percentage points per month.” — Monthly decline in pageviews devoted to auto-categorization.
- p. 20 ✓ “line, internal accountants devoted roughly 31% of their time to bookkeeping, 13% to ﬁxed assets, 18% to working capital accruals, 15% to closingbook analysis, and 23% to other tasks” — Baseline time allocation percentages for internal accountants.
- p. 22 ✓ “This concern is reflected in the survey evidence: 62% of accountants report reservations about the quality of financial reporting that relies on GenAI (table 2, panel C).” — Percentage of accountants with reservations about financial reporting quality using GenAI.
- p. 23 ✓ “The median firm employs 10 people, with information technology, financials, and industrials representing the largest sectors.” — Median number of employees at firms in the sample.
- p. 23 ✓ “In 60% of firm-months, accountants used the GenAI platform, providing sufficient within-firm variation to examine reporting outcomes.” — Percentage of firm-months with GenAI platform usage.
- p. 23 ✓ “We find that adoption of GenAI is associated with an increase of approximately 0.9 additional unique accounts per firm-month, or about a 12% increase relative to the sample mean of 7.4 accounts.” — Increase in unique accounts per firm-month after GenAI adoption.
- p. 23 ✓ “In our sample, firms typically close their books an average of 7.6 additional days after month-end, assuming no within-month transaction recording.” — Average additional days firms need to close books after month-end.
- p. 23 ✓ “Table 6, panel A, shows that GenAI adoption reduces this lag by approximately 7.5 days, effectively enabling firms to close their books immediately after the end of the reporting period and/or allowing firms to record and analyze transactions within the month, rather than waiting until month-end.” — Reduction in days required to close books linked to GenAI adoption.
- p. 26 ✓ “Similarly, the reduction in reporting lag is much larger for later-stage firms: while both subsamples show faster closes, the effect for later-stage firms is about 60% larger than that for early-stage firms.” — Difference in reporting lag reduction between late-stage and early-stage firms.
- p. 27 ✓ “When the confidence score is 1, revisions are rare, whereas a decline in confidence score from 1.0 to 0.7 is associated with an approximately 10 percentage point increase in the likelihood of override.” — Increase in human override likelihood from a decline in AI confidence score.
- p. 29 ✓ “A one standard deviation increase in accounting experience (i.e., two years among sample accountants in table 8) is associated with a 6% increase in AI use for transaction categorization and a 3% decrease in its use for accruals.” — Effect of increased accounting experience on AI usage for categorizations and accruals.
- p. 30 ✓ “We recruited 99 professional accountants via the survey provider Connect following prior studies (e.g., Noy and Zhang [2023]) and randomly assigned them to complete transaction-classification tasks with or without AI assistance provided by the Partner Firm's platform.” — Number of accountants recruited for the framed field experiment.
- p. 30 ✓ “Participants in the treatment group (52 accountants) received AIgenerated category recommendations, while participants in the control group (47 accountants) completed the tasks manually without automa19 Twenty-one” — Sample size in the treatment and control arms for the experiment.
- p. 31 ✓ “All participants classified the same set of 43 anonymized transactions, comprising 34 credit card transactions and 9 bank transactions, mapped into a standardized chart of accounts with 153 categories.” — Number of transactions and categories used in the classification task experiment.
- p. 31 ✓ “Compensation included a $20 base payment and up to a $20 performance-based bonus, prorated at $20/43 per correct classification.” — Experiment compensation structure and amounts.
- p. 31 ✓ “On average, participants have 8.6 years of accounting experience, 15.8 years of education, and 30% hold a CPA.” — Participant demographics in the field experiment.
- p. 31 ✓ “Baseline accuracy averages 74.7%, and the mean task duration is 2,685 seconds (approximately 45 minutes).” — Baseline average accuracy and task duration in the experiment.
- p. 31 ✓ “The median review time is 450 seconds.” — Median duration of review time in the experiment.
- p. 31 ✓ “Efficiency scores average 38.0 with wide dispersion.” — Average baseline efficiency score in the experiment.
- p. 31 ✓ “Table 10 shows that AI assistance increases classification accuracy by approximately 17.5 percentage points relative to the control group, an economically large effect relative to the baseline mean of 74.7%.” — Increase in classification accuracy from AI assistance in the experiment.
- p. 31 ✓ “Column 3 indicates that the review time increased by 173 seconds, although the increase is statistically insignificant.” — Increase in review time associated with AI assistance in the experiment.
- p. 31 ✓ “However, column 4 shows that, when efficiency is measured as seconds per correct classification, AI-assisted participants complete the task more efficiently, requiring approximately 10.2 fewer seconds per correct transaction-equivalent to saving roughly 13 minutes to reach a 75% accuracy benchmark.” — Improvement in task efficiency and estimated time savings from AI assistance.

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C1 on O1, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 3, panel Panel A: Accounting labor productivity, col (1) T otal Clients, row U s a g e o f A I i n A C C T | Poisson pseudo-maximum-likelihood (PPML) regression on log scale with week fixed effects |  |  |  |  |  |  | 425 | - 0.022 | -0.022 | regression_coefficient | log points | 0.37 |  |  |  |  | Accountants | p. 14 ✓ “U s a g e o f A I i n A C C T \| - 0.022” |  |

*Why est_1 is the main estimate:* Primary specification reported in the main text table.

### E2 — In T1, T1 versus C1 on O2, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Table 3, panel Panel A: Accounting labor productivity, col (2) Weekly Clients, row U s a g e o f A I i n A C C T | Poisson pseudo-maximum-likelihood (PPML) regression on log scale with week fixed effects |  |  |  |  |  |  | 1038 | 0.589 ** | 0.589 | regression_coefficient | log points | 0.244 |  |  | ** |  | Accountants | p. 14 ✓ “U s a g e o f A I i n A C C T \| 0.589 **” |  |

*Why est_2 is the main estimate:* Primary specification reported in the main text table.

### E3 — In T1, T1 versus C1 on O3, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table 3, panel Panel A: Accounting labor productivity, col (3) Billable Hours, row U s a g e o f A I i n A C C T | Poisson pseudo-maximum-likelihood (PPML) regression on log scale with week fixed effects |  |  |  |  |  |  | 1038 | 0.227*** | 0.227 | regression_coefficient | log points | 0.083 |  |  | *** |  | Accountants | p. 14 ✓ “U s a g e o f A I i n A C C T \| 0.227***” |  |

*Why est_3 is the main estimate:* Primary specification reported in the main text table.

### E4 — In T1, T1 versus C1 on O4, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table 3, panel Panel A: Accounting labor productivity, col (4) Non-billable Hours, row U s a g e o f A I i n A C C T | Poisson pseudo-maximum-likelihood (PPML) regression on log scale with week fixed effects |  |  |  |  |  |  | 1038 | - 0.241 | -0.241 | regression_coefficient | log points | 0.206 |  |  |  |  | Accountants | p. 14 ✓ “U s a g e o f A I i n A C C T \| - 0.241” |  |

*Why est_4 is the main estimate:* Primary specification reported in the main text table.

### E5 — In T1, T1 versus C1 on O5, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table 3, panel Panel B: Accounting labor allocation, col (1) Data Entry, row U s a g e o f A I i n A C C T | OLS regression of time allocation shares with week fixed effects |  |  |  |  |  |  | 1038 | - 0.087*** | -0.087 | regression_coefficient | proportion | 0.028 |  |  | *** |  | Accountants | p. 14 ✓ “U s a g e o f A I i n A C C T \| - 0.087***” | p. 16 ✓ “For example, moving from the lowest to the highest observed level of GenAI usage is associated with an 8.7 percentage point reduction in the share of time spent on data entry.” |

*Why est_5 is the main estimate:* Primary specification reported in the main text table.

### E6 — In T1, T1 versus C1 on O6, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table 3, panel Panel B: Accounting labor allocation, col (2) Financial Reporting, row U s a g e o f A I i n A C C T | OLS regression of time allocation shares with week fixed effects |  |  |  |  |  |  | 1038 | - 0.066** | -0.066 | regression_coefficient | proportion | 0.028 |  |  | ** |  | Accountants | p. 14 ✓ “U s a g e o f A I i n A C C T \| - 0.066**” |  |

*Why est_6 is the main estimate:* Primary specification reported in the main text table.

### E7 — In T1, T1 versus C1 on O7, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 3, panel Panel B: Accounting labor allocation, col (3) Financial Analysis, row U s a g e o f A I i n A C C T | OLS regression of time allocation shares with week fixed effects |  |  |  |  |  |  | 1038 | - 0.032 | -0.032 | regression_coefficient | proportion | 0.021 |  |  |  |  | Accountants | p. 14 ✓ “U s a g e o f A I i n A C C T \| - 0.032” |  |

*Why est_7 is the main estimate:* Primary specification reported in the main text table.

### E8 — In T1, T1 versus C1 on O8, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 3, panel Panel B: Accounting labor allocation, col (4) Business Communication, row U s a g e o f A I i n A C C T | OLS regression of time allocation shares with week fixed effects |  |  |  |  |  |  | 1038 | 0.060 ** | 0.06 | regression_coefficient | proportion | 0.017 |  |  | ** |  | Accountants | p. 14 ✓ “U s a g e o f A I i n A C C T \| 0.060 **” | p. 16 ✓ “Consistent with this interpretation, moving from the lowest to the highest observed level of GenAI usage is associated with a 6.0 percentage point increase in the share of time allocated to business communication.” |

*Why est_8 is the main estimate:* Primary specification reported in the main text table.

### E9 — In T1, T1 versus C1 on O9, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 3, panel Panel B: Accounting labor allocation (continued), col (5) Quality Assurance, row U s a g e o f A I i n A C C T | OLS regression of time allocation shares with week fixed effects |  |  |  |  |  |  | 1038 | 0.027** | 0.027 | regression_coefficient | proportion | 0.013 |  |  | ** |  | Accountants | p. 15 ✓ “U s a g e o f A I i n A C C T \| 0.027**” |  |

*Why est_9 is the main estimate:* Primary specification reported in the main text table.

### E10 — In T1, T1 versus C1 on O10, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 3, panel Panel B: Accounting labor allocation (continued), col (6) Administrative Work, row U s a g e o f A I i n A C C T | OLS regression of time allocation shares with week fixed effects |  |  |  |  |  |  | 1038 | 0.044*** | 0.044 | regression_coefficient | proportion | 0.016 |  |  | *** |  | Accountants | p. 14 ✓ “U s a g e o f A I i n A C C T \| 0.044***” |  |

*Why est_10 is the main estimate:* Primary specification reported in the main text table.

### E11 — In T1, T1 versus C1 on O11, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 3, panel Panel B: Accounting labor allocation (continued), col (7) Advisory Services, row U s a g e o f A I i n A C C T | OLS regression of time allocation shares with week fixed effects |  |  |  |  |  |  | 1038 | 0.032* | 0.032 | regression_coefficient | proportion | 0.017 |  |  | * |  | Accountants | p. 14 ✓ “U s a g e o f A I i n A C C T \| 0.032*” |  |

*Why est_11 is the main estimate:* Primary specification reported in the main text table.

### E12 — In T1, T1 versus C1 on O12, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 3, panel Panel B: Accounting labor allocation (continued), col (8) Learning & Training, row U s a g e o f A I i n A C C T | OLS regression of time allocation shares with week fixed effects |  |  |  |  |  |  | 1038 | 0.012 | 0.012 | regression_coefficient | proportion | 0.019 |  |  |  |  | Accountants | p. 14 ✓ “U s a g e o f A I i n A C C T \| 0.012” |  |

*Why est_12 is the main estimate:* Primary specification reported in the main text table.

### E13 — In T2, T2 versus C2 on O13, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | supporting | Table 4, col (1) Weekly Clients, row τ | OLS regression on linear time trend without fixed effects |  |  |  |  |  |  | 525 | 0.043** | 0.043 | regression_coefficient | count | 0.018 |  |  | ** |  | Accountants | p. 15 ✗ “τ \| 0.043**” |  |
| est_14 | main | Table 4, col (2) Weekly Clients, row τ | OLS regression on linear time trend with accountant fixed effects |  |  |  |  |  |  | 525 | 0.039* | 0.039 | regression_coefficient | count | 0.02 |  |  | * |  | Accountants | p. 15 ✗ “τ \| 0.039*” |  |

*Why est_14 is the main estimate:* Includes preferred accountant fixed effects.

### E14 — In T2, T2 versus C2 on O14, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | supporting | Table 4, col (3) Auto-Categorization Time Allocation, row τ | OLS regression on linear time trend without fixed effects |  |  |  |  |  |  | 1031 | - 2.829*** | -2.829 | regression_coefficient | percentage points | 0.194 |  |  | *** |  | Client | p. 15 ✗ “τ \| - 2.829***” |  |
| est_16 | main | Table 4, col (4) Auto-Categorization Time Allocation, row τ | OLS regression on linear time trend with client fixed effects |  |  |  |  |  |  | 1031 | - 2.612*** | -2.612 | regression_coefficient | percentage points | 0.208 |  |  | *** |  | Client | p. 15 ✗ “τ \| - 2.612***” | p. 19 ✓ “Results show that the share of pageviews devoted to auto-categorization declines over time, by 2.6-2.8 percentage points per month.” |

*Why est_16 is the main estimate:* Includes preferred client fixed effects.

### E15 — In T3, T3 versus C3 on O15, for Full sample, at Average post-adoption.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 6, panel Panel A. Financial reporting quality, col (1) # Unique Accounts, row Post AI in FR | OLS regression with client and month fixed effects |  |  |  |  |  |  | 1105 | 0.855* | 0.855 | regression_coefficient | count | 0.49 |  |  | * |  | Client | p. 21 ✓ “Post AI in FR \| 0.855*” | p. 23 ✓ “We find that adoption of GenAI is associated with an increase of approximately 0.9 additional unique accounts per firm-month, or about a 12% increase relative to the sample mean of 7.4 accounts.” |

*Why est_17 is the main estimate:* Primary estimate of the average post-adoption effect on this outcome.

### E16 — In T3, T3 versus C3 on O15, for Full sample, at Month t+1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table 6, panel Panel A. Financial reporting quality, col (3) # Unique Accounts, row Post AI in FR t +1 | OLS regression with client and month fixed effects evaluating dynamic impacts |  |  |  |  |  |  | 1105 | 0.669 | 0.669 | regression_coefficient | count | 0.415 |  |  |  |  | Client | p. 21 ✓ “Post AI in FR t +1 \| 0.669” |  |

*Why est_18 is the main estimate:* Primary estimate of the effect at month t+1.

### E17 — In T3, T3 versus C3 on O15, for Full sample, at Month t+2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Table 6, panel Panel A. Financial reporting quality, col (3) # Unique Accounts, row Post AI in FR t +2 | OLS regression with client and month fixed effects evaluating dynamic impacts |  |  |  |  |  |  | 1105 | 0.475 | 0.475 | regression_coefficient | count | 0.431 |  |  |  |  | Client | p. 21 ✓ “Post AI in FR t +2 \| 0.475” |  |

*Why est_19 is the main estimate:* Primary estimate of the effect at month t+2.

### E18 — In T3, T3 versus C3 on O15, for Full sample, at Month t+3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Table 6, panel Panel A. Financial reporting quality, col (3) # Unique Accounts, row Post AI in FR t +3 | OLS regression with client and month fixed effects evaluating dynamic impacts |  |  |  |  |  |  | 1105 | 0.525 | 0.525 | regression_coefficient | count | 0.421 |  |  |  |  | Client | p. 21 ✓ “Post AI in FR t +3 \| 0.525” |  |

*Why est_20 is the main estimate:* Primary estimate of the effect at month t+3.

### E19 — In T3, T3 versus C3 on O15, for Full sample, at Month t+4 and beyond.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Table 6, panel Panel A. Financial reporting quality, col (3) # Unique Accounts, row Post AI in FR t +4 | OLS regression with client and month fixed effects evaluating dynamic impacts |  |  |  |  |  |  | 1105 | 0.685 | 0.685 | regression_coefficient | count | 0.492 |  |  |  |  | Client | p. 21 ✓ “Post AI in FR t +4 \| 0.685” |  |

*Why est_21 is the main estimate:* Primary estimate of the effect at month t+4 and beyond.

### E20 — In T3, T3 versus C3 on O16, for Full sample, at Average post-adoption.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Table 6, panel Panel A. Financial reporting quality, col (2) Average Days to Record Transactions, row Post AI in FR | OLS regression with client and month fixed effects |  |  |  |  |  |  | 1105 | - 7.519*** | -7.519 | regression_coefficient | days | 2.511 |  |  | *** |  | Client | p. 21 ✓ “Post AI in FR \| - 7.519***” | p. 23 ✓ “Table 6, panel A, shows that GenAI adoption reduces this lag by approximately 7.5 days, effectively enabling firms to close their books immediately after the end of the reporting period...” |

*Why est_22 is the main estimate:* Primary estimate of the average post-adoption effect on this outcome.

### E21 — In T3, T3 versus C3 on O16, for Full sample, at Month t+1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | Table 6, panel Panel A. Financial reporting quality, col (4) Average Days to Record Transactions, row Post AI in FR t +1 | OLS regression with client and month fixed effects evaluating dynamic impacts |  |  |  |  |  |  | 1105 | - 8.879*** | -8.879 | regression_coefficient | days | 2.238 |  |  | *** |  | Client | p. 21 ✓ “Post AI in FR t +1 \| - 8.879***” |  |

*Why est_23 is the main estimate:* Primary estimate of the effect at month t+1.

### E22 — In T3, T3 versus C3 on O16, for Full sample, at Month t+2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Table 6, panel Panel A. Financial reporting quality, col (4) Average Days to Record Transactions, row Post AI in FR t +2 | OLS regression with client and month fixed effects evaluating dynamic impacts |  |  |  |  |  |  | 1105 | - 7.465*** | -7.465 | regression_coefficient | days | 2.281 |  |  | *** |  | Client | p. 21 ✓ “Post AI in FR t +2 \| - 7.465***” |  |

*Why est_24 is the main estimate:* Primary estimate of the effect at month t+2.

### E23 — In T3, T3 versus C3 on O16, for Full sample, at Month t+3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | Table 6, panel Panel A. Financial reporting quality, col (4) Average Days to Record Transactions, row Post AI in FR t +3 | OLS regression with client and month fixed effects evaluating dynamic impacts |  |  |  |  |  |  | 1105 | - 5.680** | -5.68 | regression_coefficient | days | 2.195 |  |  | ** |  | Client | p. 21 ✓ “Post AI in FR t +3 \| - 5.680**” |  |

*Why est_25 is the main estimate:* Primary estimate of the effect at month t+3.

### E24 — In T3, T3 versus C3 on O16, for Full sample, at Month t+4 and beyond.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table 6, panel Panel A. Financial reporting quality, col (4) Average Days to Record Transactions, row Post AI in FR t +4 | OLS regression with client and month fixed effects evaluating dynamic impacts |  |  |  |  |  |  | 1105 | - 5.300* | -5.3 | regression_coefficient | days | 3.094 |  |  | * |  | Client | p. 21 ✓ “Post AI in FR t +4 \| - 5.300*” |  |

*Why est_26 is the main estimate:* Primary estimate of the effect at month t+4 and beyond.

### E25 — In T3, T3 versus C3 on O15, for Early-Stage Funding firms, at Average post-adoption.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | Table 6, panel Panel B. Cross-sectional analysis, col (1) Early-Stage Funding: # Unique Accounts, row Post AI in FR | OLS regression with client and month fixed effects evaluated on Early-Stage subsample |  |  |  |  |  |  | 357 | - 0.407 | -0.407 | regression_coefficient | count | 0.681 |  |  |  |  | Client | p. 21 ✓ “Post AI in FR \| - 0.407” |  |

*Why est_27 is the main estimate:* Primary cross-sectional specification for Early-Stage firms.

### E26 — In T3, T3 versus C3 on O15, for Late-Stage Funding firms, at Average post-adoption.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | Table 6, panel Panel B. Cross-sectional analysis, col (3) Late-Stage Funding: # Unique Accounts, row Post AI in FR | OLS regression with client and month fixed effects evaluated on Late-Stage subsample |  |  |  |  |  |  | 510 | 1.059*** | 1.059 | regression_coefficient | count | 0.373 |  |  | *** |  | Client | p. 21 ✓ “Post AI in FR \| 1.059***” |  |

*Why est_28 is the main estimate:* Primary cross-sectional specification for Late-Stage firms.

### E27 — In T3, T3 versus C3 on O16, for Early-Stage Funding firms, at Average post-adoption.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | Table 6, panel Panel B. Cross-sectional analysis, col (2) Early-Stage Funding: Average Days to Record Transactions, row Post AI in FR | OLS regression with client and month fixed effects evaluated on Early-Stage subsample |  |  |  |  |  |  | 357 | - 7.418* | -7.418 | regression_coefficient | days | 3.876 |  |  | * |  | Client | p. 21 ✓ “Post AI in FR \| - 7.418*” |  |

*Why est_29 is the main estimate:* Primary cross-sectional specification for Early-Stage firms.

### E28 — In T3, T3 versus C3 on O16, for Late-Stage Funding firms, at Average post-adoption.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | Table 6, panel Panel B. Cross-sectional analysis, col (4) Late-Stage Funding: Average Days to Record Transactions, row Post AI in FR | OLS regression with client and month fixed effects evaluated on Late-Stage subsample |  |  |  |  |  |  | 510 | - 12.110*** | -12.11 | regression_coefficient | days | 3.159 |  |  | *** |  | Client | p. 21 ✓ “Post AI in FR \| - 12.110***” |  |

*Why est_30 is the main estimate:* Primary cross-sectional specification for Late-Stage firms.

### E29 — In T4, T4 versus C4 on O17, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31 | supporting | Table 7, panel Panel B: Conﬁdence score and human intervention, col (1) Category Change, row Conﬁdence Score | OLS regression at transaction level without fixed effects |  |  |  |  |  |  | 16567 | - 0.342*** | -0.342 | regression_coefficient | proportion | 0.108 |  |  | *** |  | Client | p. 24 ✓ “Conﬁdence Score \| - 0.342***” |  |
| est_32 | supporting | Table 7, panel Panel B: Conﬁdence score and human intervention, col (2) Category Change, row Conﬁdence Score | OLS regression at transaction level with separate Client and Month fixed effects |  |  |  |  |  |  | 16567 | - 0.362*** | -0.362 | regression_coefficient | proportion | 0.106 |  |  | *** |  | Client | p. 24 ✓ “Conﬁdence Score \| - 0.362***” |  |
| est_33 | main | Table 7, panel Panel B: Conﬁdence score and human intervention, col (3) Category Change, row Conﬁdence Score | OLS regression at transaction level with Client x Month interaction fixed effects |  |  |  |  |  |  | 16567 | - 0.368*** | -0.368 | regression_coefficient | proportion | 0.114 |  |  | *** |  | Client | p. 24 ✓ “Conﬁdence Score \| - 0.368***” |  |

*Why est_33 is the main estimate:* Preferred specification adding client x month interaction fixed effects.

### E30 — In T4, T4 versus C4 on O17, for Accountants with more vs less experience.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34 | supporting | Table 7, panel Panel C: Cross-sectional analysis, col (1) Category Change, row Experience x Conﬁdence Score | OLS regression at transaction level without fixed effects |  |  |  |  |  |  | 16456 | - 0.047*** | -0.047 | interaction | proportion | 0.016 |  |  | *** |  | Client | p. 24 ✓ “Experience x Conﬁdence Score \| - 0.047***” |  |
| est_35 | supporting | Table 7, panel Panel C: Cross-sectional analysis, col (2) Category Change, row Experience x Conﬁdence Score | OLS regression at transaction level with separate Client and Month fixed effects |  |  |  |  |  |  | 16456 | - 0.053*** | -0.053 | interaction | proportion | 0.016 |  |  | *** |  | Client | p. 24 ✓ “Experience x Conﬁdence Score \| - 0.053***” |  |
| est_36 | main | Table 7, panel Panel C: Cross-sectional analysis, col (3) Category Change, row Experience x Conﬁdence Score | OLS regression at transaction level with Client x Month interaction fixed effects |  |  |  |  |  |  | 16456 | - 0.054*** | -0.054 | interaction | proportion | 0.017 |  |  | *** |  | Client | p. 24 ✓ “Experience x Conﬁdence Score \| - 0.054***” |  |

*Why est_36 is the main estimate:* Preferred specification adding client x month interaction fixed effects.

### E31 — In T5, T5 versus C5 on O18, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37 | main | Table 8, panel Panel A: AI utilization and accountant characteristics, col (1) Auto-Categorization Overall Accuracy, row Experience | OLS regression of AI utilization on characteristics without fixed effects |  |  |  |  |  |  | 749 | 0.032** | 0.032 | regression_coefficient | proportion | 0.011 |  |  | ** |  | Accountant | p. 25 ✓ “Experience \| 0.032**” |  |

*Why est_37 is the main estimate:* Primary estimate reported in the main text table.

### E32 — In T5, T5 versus C5 on O19, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38 | main | Table 8, panel Panel A: AI utilization and accountant characteristics, col (2) Software Utilization (Bank Transaction), row Experience | OLS regression of AI utilization on characteristics without fixed effects |  |  |  |  |  |  | 352 | 0.024*** | 0.024 | regression_coefficient | proportion | 0.004 |  |  | *** |  | Accountant | p. 25 ✓ “Experience \| 0.024***” |  |

*Why est_38 is the main estimate:* Primary estimate reported in the main text table.

### E33 — In T5, T5 versus C5 on O20, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_39 | main | Table 8, panel Panel A: AI utilization and accountant characteristics, col (3) Prepaid Expense Utilization, row Experience | OLS regression of AI utilization on characteristics without fixed effects |  |  |  |  |  |  | 511 | - 0.015** | -0.015 | regression_coefficient | proportion | 0.006 |  |  | ** |  | Accountant | p. 25 ✓ “Experience \| - 0.015**” |  |

*Why est_39 is the main estimate:* Primary estimate reported in the main text table.

### E34 — In T5, T6 versus C6 on O18, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_40 | main | Table 8, panel Panel A: AI utilization and accountant characteristics, col (1) Auto-Categorization Overall Accuracy, row CPA | OLS regression of AI utilization on characteristics without fixed effects |  |  |  |  |  |  | 749 | - 0.073* | -0.073 | regression_coefficient | proportion | 0.035 |  |  | * |  | Accountant | p. 25 ✗ “CPA \| - 0.073*” |  |

*Why est_40 is the main estimate:* Primary estimate reported in the main text table.

### E35 — In T5, T6 versus C6 on O19, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41 | main | Table 8, panel Panel A: AI utilization and accountant characteristics, col (2) Software Utilization (Bank Transaction), row CPA | OLS regression of AI utilization on characteristics without fixed effects |  |  |  |  |  |  | 352 | - 0.032 | -0.032 | regression_coefficient | proportion | 0.048 |  |  |  |  | Accountant | p. 25 ✗ “CPA \| - 0.032” |  |

*Why est_41 is the main estimate:* Primary estimate reported in the main text table.

### E36 — In T5, T6 versus C6 on O20, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_42 | main | Table 8, panel Panel A: AI utilization and accountant characteristics, col (3) Prepaid Expense Utilization, row CPA | OLS regression of AI utilization on characteristics without fixed effects |  |  |  |  |  |  | 511 | - 0.029 | -0.029 | regression_coefficient | proportion | 0.057 |  |  |  |  | Accountant | p. 25 ✗ “CPA \| - 0.029” |  |

*Why est_42 is the main estimate:* Primary estimate reported in the main text table.

### E37 — In T5, T7 versus C7 on O20, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_43 | main | Table 8, panel Panel B: AI utilization over time, col (1) Prepaid-Expense Utilization, row τ | OLS regression of utilization on time trend with client fixed effects |  |  |  |  |  |  | 511 | 0.045*** | 0.045 | regression_coefficient | proportion | 0.005 |  |  | *** |  | Accountant | p. 25 ✗ “τ \| 0.045***” |  |
| est_44 | supporting | Table 8, panel Panel B: AI utilization over time, col (3) Prepaid-Expense Utilization, row τ | OLS regression of utilization on time trend and interactions with client fixed effects |  |  |  |  |  |  | 511 | 0.068*** | 0.068 | regression_coefficient | proportion | 0.012 |  |  | *** |  | Accountant | p. 25 ✗ “τ \| 0.068***” |  |

*Why est_43 is the main estimate:* Preferred specification for unconditional average time trend.

### E38 — In T5, T7 versus C7 on O21, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_45 | main | Table 8, panel Panel B: AI utilization over time, col (2) Accrued Expense Utilization, row τ | OLS regression of utilization on time trend with client fixed effects |  |  |  |  |  |  | 175 | 0.045** | 0.045 | regression_coefficient | proportion | 0.014 |  |  | ** |  | Accountant | p. 25 ✗ “τ \| 0.045**” |  |
| est_46 | supporting | Table 8, panel Panel B: AI utilization over time, col (4) Accrued Expense Utilization, row τ | OLS regression of utilization on time trend and interactions with client fixed effects |  |  |  |  |  |  | 175 | 0.060*** | 0.06 | regression_coefficient | proportion | 0.012 |  |  | *** |  | Accountant | p. 25 ✗ “τ \| 0.060***” |  |

*Why est_45 is the main estimate:* Preferred specification for unconditional average time trend.

### E39 — In T5, T7 versus C7 on O20, for More vs less experienced accountants.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_47 | main | Table 8, panel Panel B: AI utilization over time, col (3) Prepaid-Expense Utilization, row τ x Experience | OLS regression of utilization on time trend and interactions with client fixed effects |  |  |  |  |  |  | 511 | - 0.002** | -0.002 | interaction | proportion | 0.001 |  |  | ** |  | Accountant | p. 25 ✓ “τ x Experience \| - 0.002**” |  |

*Why est_47 is the main estimate:* Primary estimate of the interaction effect.

### E40 — In T5, T7 versus C7 on O21, for More vs less experienced accountants.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_48 | main | Table 8, panel Panel B: AI utilization over time, col (4) Accrued Expense Utilization, row τ x Experience | OLS regression of utilization on time trend and interactions with client fixed effects |  |  |  |  |  |  | 175 | - 0.004 | -0.004 | interaction | proportion | 0.002 |  |  |  |  | Accountant | p. 25 ✓ “τ x Experience \| - 0.004” |  |

*Why est_48 is the main estimate:* Primary estimate of the interaction effect.

### E41 — In T5, T7 versus C7 on O20, for CPA vs non-CPA accountants.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_49 | main | Table 8, panel Panel B: AI utilization over time, col (3) Prepaid-Expense Utilization, row τ x CPA | OLS regression of utilization on time trend and interactions with client fixed effects |  |  |  |  |  |  | 511 | - 0.003 | -0.003 | interaction | proportion | 0.008 |  |  |  |  | Accountant | p. 25 ✓ “τ x CPA \| - 0.003” |  |

*Why est_49 is the main estimate:* Primary estimate of the interaction effect.

### E42 — In T5, T7 versus C7 on O21, for CPA vs non-CPA accountants.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_50 | main | Table 8, panel Panel B: AI utilization over time, col (4) Accrued Expense Utilization, row τ x CPA | OLS regression of utilization on time trend and interactions with client fixed effects |  |  |  |  |  |  | 175 | 0.024 | 0.024 | interaction | proportion | 0.029 |  |  |  |  | Accountant | p. 25 ✓ “τ x CPA \| 0.024” |  |

*Why est_50 is the main estimate:* Primary estimate of the interaction effect.

### E43 — In T6, T8 versus C8 on O22, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_51 | main | Table 10, col (1) Accuracy, row AI in Platform | OLS regression with controls for covariates |  |  |  |  |  |  | 99 | 0.175*** | 0.175 | regression_coefficient | proportion | 0.024 |  |  | *** |  |  | p. 32 ✓ “AI in Platform \| 0.175***” | p. 31 ✓ “Table 10 shows that AI assistance increases classification accuracy by approximately 17.5 percentage points relative to the control group, an economically large effect relative to the baseline mean of 74.7%.” |

*Why est_51 is the main estimate:* Primary specification reported in the main text table for the experiment.

### E44 — In T6, T8 versus C8 on O23, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_52 | main | Table 10, col (2) Duration, row AI in Platform | OLS regression with controls for covariates |  |  |  |  |  |  | 99 | 92.36 | 92.36 | regression_coefficient | seconds | 320.3 |  |  |  |  |  | p. 32 ✓ “AI in Platform \| 92.36” |  |

*Why est_52 is the main estimate:* Primary specification reported in the main text table for the experiment.

### E45 — In T6, T8 versus C8 on O24, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_53 | main | Table 10, col (3) Review, row AI in Platform | OLS regression with controls for covariates |  |  |  |  |  |  | 99 | 172.8 | 172.8 | regression_coefficient | seconds | 109.6 |  |  |  |  |  | p. 32 ✓ “AI in Platform \| 172.8” | p. 31 ✓ “Column 3 indicates that the review time increased by 173 seconds, although the increase is statistically insignificant.” |

*Why est_53 is the main estimate:* Primary specification reported in the main text table for the experiment.

### E46 — In T6, T8 versus C8 on O25, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_54 | main | Table 10, col (4) Efﬁciency, row AI in Platform | OLS regression with controls for covariates |  |  |  |  |  |  | 99 | - 10.20** | -10.2 | regression_coefficient | seconds per correct classification | 5.073 |  |  | ** |  |  | p. 32 ✓ “AI in Platform \| - 10.20**” | p. 31 ✓ “However, column 4 shows that, when efficiency is measured as seconds per correct classification, AI-assisted participants complete the task more efficiently, requiring approximately 10.2 fewer seconds per correct transaction-equivalent to saving roughly 13 minutes to reach a 75% accuracy benchmark.” |

*Why est_54 is the main estimate:* Primary specification reported in the main text table for the experiment.

### E47 — In T6, T9 versus C9 on O26, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_55 | supporting | Table 11, col (1) Minority Chosen, row Minority | OLS regression at transaction level without fixed effects |  |  |  |  |  |  | 2113 | 0.750*** | 0.75 | regression_coefficient | proportion | 0.0324 |  |  | *** |  | Accountant | p. 33 ✓ “Minority \| 0.750***” |  |
| est_56 | main | Table 11, col (2) Minority Chosen, row Minority | OLS regression at transaction level with transaction fixed effects |  |  |  |  |  |  | 2113 | 0.611*** | 0.611 | regression_coefficient | proportion | 0.0491 |  |  | *** |  | Accountant | p. 33 ✓ “Minority \| 0.611***” |  |

*Why est_56 is the main estimate:* Preferred specification adding transaction fixed effects.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "observational" (p. 3 ✓) |
| identification_strategy | "regression_adjustment" (p. 11 ✓) |
| experimental_design | "across_person" (p. 3 ✗) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["worker_household_survey", "private_admin_data", "experimental_data"] (p. 3 ✓) |
| period_start_year | 2023 (p. 18 ✓) |
| period_start_month | 1 |
| period_end_year | 2025 (p. 18 ✓) |
| period_end_month | 3 |
| sample_size | 277 (p. 8 ✓) |
| preregistered | "yes" (p. 1 ✓) |
| incentivized | "yes" (p. 32 ✓) |
| focus_topic | "productivity" (p. 19 ✓) |
| focus_topic_secondary | ["substitute_complement"] (p. 2 ✗) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study uses a mixed-methods design, combining observational survey data, private administrative data (within-firm and within-person analyses), and a framed field experiment (across-person RCT). The largest sample of accountants is from the survey (277)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Survey on GenAI Adoption and Perceptions" |
| task_label | "other" [proposed: survey] (p. 8 ✓) |
| soc_major_group | "13" (p. 8 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Observational survey design." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Lower GenAI usage" |
| is_baseline | true |
| control_type | "other" (p. 13 ✓) |
| sample_population | "external accountants recruited through Prolific and Connect, and 9 internal accountants employed by the Partner Firm" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["US"] (p. 9 ✗) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Lower reported intensity of GenAI usage in accounting tasks" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: varying usage] (p. 10 ✓) |
| is_agentic | null |
| ai_measure | "observed_usage" (p. 13 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Higher GenAI usage" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "external accountants recruited through Prolific and Connect, and 9 internal accountants employed by the Partner Firm" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["US"] (p. 9 ✗) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Higher reported intensity of GenAI usage in accounting tasks" (p. 13 ✓) |
| arm_notes | null |
| ai_model | "GenAI" (p. 11 ✓) |
| ai_role | "open_ended_assistance" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "observed_usage" (p. 13 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Partner Firm Internal Accountant Productivity" |
| task_label | "classification_detection" (p. 19 ✓) |
| soc_major_group | "13" (p. 8 ✓) |
| task_structure | "open_ended" (p. 18 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | "Observational product analytics data over time." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Earlier time period" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 19 ✓) |
| sample_population | "internal accountants employed by the Partner Firm" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["US"] (p. 18 ✓) |
| n_arm | null (p. 19 ✓) |
| arm_description | "Earlier period in the platform's deployment with less AI integration/experience" (p. 19 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 19 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Later time period" |
| is_baseline | false |
| control_type | null (p. 19 ✓) |
| sample_population | "internal accountants employed by the Partner Firm" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["US"] (p. 18 ✓) |
| n_arm | null (p. 19 ✓) |
| arm_description | "Later period in the platform's deployment with more AI integration/experience" (p. 19 ✓) |
| arm_notes | null |
| ai_model | "Partner Firm’s GenAI technology" (p. 17 ✓) |
| ai_role | "ai_advice" (p. 18 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "observed_usage" (p. 19 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "SME Client Financial Reporting" |
| task_label | "other" [proposed: financial reporting] (p. 22 ✓) |
| soc_major_group | "13" (p. 23 ✓) |
| task_structure | "open_ended" (p. 22 ✓) |
| task_embodiment | "remote" (p. 18 ✓) |
| task_notes | "Firm-month level analysis." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Pre-AI Adoption" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 21 ✓) |
| sample_population | "US private firms served by boutique accounting teams" (p. 18 ✓) |
| sample_population_type | "recipients" (p. 18 ✓) |
| sample_expertise | "not_applicable" (p. 18 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["US"] (p. 18 ✓) |
| n_arm | null (p. 21 ✓) |
| arm_description | "Months before the client started using the Partner Firm's AI system" (p. 21 ✓) |
| arm_notes | "Measurements taken at the firm level." |
| ai_model | null |
| ai_role | "none" (p. 23 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Post-AI Adoption" |
| is_baseline | false |
| control_type | null (p. 21 ✓) |
| sample_population | "US private firms served by boutique accounting teams" (p. 18 ✓) |
| sample_population_type | "recipients" (p. 18 ✓) |
| sample_expertise | "not_applicable" (p. 18 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["US"] (p. 18 ✓) |
| n_arm | null (p. 21 ✓) |
| arm_description | "Months after the client started using the Partner Firm's AI system" (p. 21 ✓) |
| arm_notes | null |
| ai_model | "Partner Firm’s AI system" (p. 21 ✓) |
| ai_role | "ai_advice" (p. 18 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "adoption" (p. 23 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Transaction-Level Human-AI Interaction" |
| task_label | "classification_detection" (p. 27 ✓) |
| soc_major_group | "13" (p. 8 ✓) |
| task_structure | "closed" (p. 27 ✓) |
| task_embodiment | "remote" (p. 18 ✓) |
| task_notes | "Analysis at the transaction level." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Low AI Confidence" |
| is_baseline | true |
| control_type | "other" (p. 27 ✓) |
| sample_population | "internal accountants employed by the Partner Firm" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["US"] (p. 18 ✓) |
| n_arm | null (p. 27 ✓) |
| arm_description | "AI-generated category recommendation with a lower internal confidence score" (p. 27 ✓) |
| arm_notes | null |
| ai_model | "Partner Firm’s AI system" (p. 26 ✓) |
| ai_role | "ai_advice" (p. 18 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "observed_usage" (p. 18 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "High AI Confidence" |
| is_baseline | false |
| control_type | null (p. 27 ✓) |
| sample_population | "internal accountants employed by the Partner Firm" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["US"] (p. 18 ✓) |
| n_arm | null (p. 27 ✓) |
| arm_description | "AI-generated category recommendation with a higher internal confidence score" (p. 27 ✓) |
| arm_notes | null |
| ai_model | "Partner Firm’s AI system" (p. 26 ✓) |
| ai_role | "ai_advice" (p. 18 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "observed_usage" (p. 18 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Task-Level AI Utilization" |
| task_label | "classification_detection" (p. 28 ✓) |
| soc_major_group | "13" (p. 8 ✓) |
| task_structure | "closed" (p. 28 ✓) |
| task_embodiment | "remote" (p. 18 ✓) |
| task_notes | "Analysis of AI utilization by experience and over time." |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Less Experienced" |
| is_baseline | true |
| control_type | "other" (p. 28 ✓) |
| sample_population | "internal accountants employed by the Partner Firm" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["US"] (p. 18 ✓) |
| n_arm | null (p. 28 ✓) |
| arm_description | "GenAI platform use by accountants with less experience" (p. 28 ✓) |
| arm_notes | null |
| ai_model | "Partner Firm’s AI system" (p. 28 ✓) |
| ai_role | "ai_advice" (p. 18 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "observed_usage" (p. 28 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "More Experienced" |
| is_baseline | false |
| control_type | null (p. 28 ✓) |
| sample_population | "internal accountants employed by the Partner Firm" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["US"] (p. 18 ✓) |
| n_arm | null (p. 28 ✓) |
| arm_description | "GenAI platform use by accountants with more experience" (p. 28 ✓) |
| arm_notes | null |
| ai_model | "Partner Firm’s AI system" (p. 28 ✓) |
| ai_role | "ai_advice" (p. 18 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "observed_usage" (p. 28 ✓) |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Non-CPA" |
| is_baseline | true |
| control_type | "other" (p. 28 ✓) |
| sample_population | "internal accountants employed by the Partner Firm" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["US"] (p. 18 ✓) |
| n_arm | null (p. 28 ✓) |
| arm_description | "GenAI platform use by non-CPA accountants" (p. 28 ✓) |
| arm_notes | null |
| ai_model | "Partner Firm’s AI system" (p. 28 ✓) |
| ai_role | "ai_advice" (p. 18 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "observed_usage" (p. 28 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "CPA" |
| is_baseline | false |
| control_type | null (p. 28 ✓) |
| sample_population | "internal accountants employed by the Partner Firm" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["US"] (p. 18 ✓) |
| n_arm | null (p. 28 ✓) |
| arm_description | "GenAI platform use by CPA accountants" (p. 28 ✓) |
| arm_notes | null |
| ai_model | "Partner Firm’s AI system" (p. 28 ✓) |
| ai_role | "ai_advice" (p. 18 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "observed_usage" (p. 28 ✓) |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Earlier time period" |
| is_baseline | true |
| control_type | "other" (p. 29 ✓) |
| sample_population | "internal accountants employed by the Partner Firm" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["US"] (p. 18 ✓) |
| n_arm | null (p. 29 ✓) |
| arm_description | "GenAI platform use in earlier months" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "Partner Firm’s AI system" (p. 28 ✓) |
| ai_role | "ai_advice" (p. 18 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "observed_usage" (p. 28 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Later time period" |
| is_baseline | false |
| control_type | null (p. 29 ✓) |
| sample_population | "internal accountants employed by the Partner Firm" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["US"] (p. 18 ✓) |
| n_arm | null (p. 29 ✓) |
| arm_description | "GenAI platform use in later months" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "Partner Firm’s AI system" (p. 28 ✓) |
| ai_role | "ai_advice" (p. 18 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "observed_usage" (p. 28 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "Framed Field Experiment" |
| task_label | "classification_detection" (p. 30 ✓) |
| soc_major_group | "13" (p. 30 ✓) |
| task_structure | "closed" (p. 31 ✓) |
| task_embodiment | "remote" (p. 30 ✓) |
| task_notes | "Framed field experiment measuring accuracy, speed, and AI reliance." |

**Arm C8**

| field | value |
|---|---|
| arm_id | "C8" |
| arm_label | "Manual Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 30 ✓) |
| sample_population | "professional accountants via the survey provider Connect" (p. 30 ✓) |
| sample_population_type | "professionals_in_domain" (p. 30 ✓) |
| sample_expertise | "expert" (p. 30 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["US"] (p. 30 ✓) |
| n_arm | 47 (p. 30 ✓) |
| arm_description | "completed the tasks manually without automation" (p. 30 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 30 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "AI-Assisted" |
| is_baseline | false |
| control_type | null (p. 30 ✓) |
| sample_population | "professional accountants via the survey provider Connect" (p. 30 ✓) |
| sample_population_type | "professionals_in_domain" (p. 30 ✓) |
| sample_expertise | "expert" (p. 30 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["US"] (p. 30 ✓) |
| n_arm | 52 (p. 30 ✓) |
| arm_description | "received AI-generated category recommendations" (p. 30 ✓) |
| arm_notes | null |
| ai_model | "Partner Firm’s platform" (p. 30 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm C9**

| field | value |
|---|---|
| arm_id | "C9" |
| arm_label | "Majority AI Suggestion" |
| is_baseline | true |
| control_type | "other" (p. 32 ✓) |
| sample_population | "transactions classified by treated participants" (p. 32 ✓) |
| sample_population_type | "professionals_in_domain" (p. 33 ✓) |
| sample_expertise | "expert" (p. 33 ✓) |
| sample_representativeness | "non_representative_sample" (p. 33 ✓) |
| countries | ["US"] (p. 33 ✓) |
| n_arm | null (p. 32 ✓) |
| arm_description | "AI suggestion is the majority category across participants" (p. 32 ✓) |
| arm_notes | "This is a within-subject comparison of transactions." |
| ai_model | "Partner Firm’s platform" (p. 30 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T9**

| field | value |
|---|---|
| arm_id | "T9" |
| arm_label | "Minority AI Suggestion" |
| is_baseline | false |
| control_type | null (p. 32 ✓) |
| sample_population | "transactions classified by treated participants" (p. 32 ✓) |
| sample_population_type | "professionals_in_domain" (p. 33 ✓) |
| sample_expertise | "expert" (p. 33 ✓) |
| sample_representativeness | "non_representative_sample" (p. 33 ✓) |
| countries | ["US"] (p. 33 ✓) |
| n_arm | null (p. 32 ✓) |
| arm_description | "AI suggestion is a minority category across participants" (p. 32 ✓) |
| arm_notes | null |
| ai_model | "Partner Firm’s platform" (p. 30 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

## The assembled record and its checks

6 task(s), 18 arm(s), 103 result row(s) (47 reference-arm rows, 94 marked main). Quotes found: 422/426.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Total Clients | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Panel A: Accounting labor productivity, col (1) T otal Clients, row U s a g e o f A I i n A C C T |
| T1 | T1 | C | Total Clients | Full sample |  | main | ✓ |  |  |  | - 0.022 | 0.37 |  | Table 3, panel Panel A: Accounting labor productivity, col (1) T otal Clients, row U s a g e o f A I i n A C C T |
| T1 | C |  | Weekly Clients | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Panel A: Accounting labor productivity, col (2) Weekly Clients, row U s a g e o f A I i n A C C T |
| T1 | T1 | C | Weekly Clients | Full sample |  | main | ✓ |  |  |  | 0.589 ** | 0.244 | ** | Table 3, panel Panel A: Accounting labor productivity, col (2) Weekly Clients, row U s a g e o f A I i n A C C T |
| T1 | C |  | Billable Hours | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Panel A: Accounting labor productivity, col (3) Billable Hours, row U s a g e o f A I i n A C C T |
| T1 | T1 | C | Billable Hours | Full sample |  | main | ✓ |  |  |  | 0.227*** | 0.083 | *** | Table 3, panel Panel A: Accounting labor productivity, col (3) Billable Hours, row U s a g e o f A I i n A C C T |
| T1 | C |  | Non-billable Hours | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Panel A: Accounting labor productivity, col (4) Non-billable Hours, row U s a g e o f A I i n A C C T |
| T1 | T1 | C | Non-billable Hours | Full sample |  | main | ✓ |  |  |  | - 0.241 | 0.206 |  | Table 3, panel Panel A: Accounting labor productivity, col (4) Non-billable Hours, row U s a g e o f A I i n A C C T |
| T1 | C |  | Time allocated to Data Entry | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Panel B: Accounting labor allocation, col (1) Data Entry, row U s a g e o f A I i n A C C T |
| T1 | T1 | C | Time allocated to Data Entry | Full sample |  | main | ✓ |  |  |  | - 0.087*** | 0.028 | *** | Table 3, panel Panel B: Accounting labor allocation, col (1) Data Entry, row U s a g e o f A I i n A C C T |
| T1 | C |  | Time allocated to Financial Reporting | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Panel B: Accounting labor allocation, col (2) Financial Reporting, row U s a g e o f A I i n A C C T |
| T1 | T1 | C | Time allocated to Financial Reporting | Full sample |  | main | ✓ |  |  |  | - 0.066** | 0.028 | ** | Table 3, panel Panel B: Accounting labor allocation, col (2) Financial Reporting, row U s a g e o f A I i n A C C T |
| T1 | C |  | Time allocated to Financial Analysis | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Panel B: Accounting labor allocation, col (3) Financial Analysis, row U s a g e o f A I i n A C C T |
| T1 | T1 | C | Time allocated to Financial Analysis | Full sample |  | main | ✓ |  |  |  | - 0.032 | 0.021 |  | Table 3, panel Panel B: Accounting labor allocation, col (3) Financial Analysis, row U s a g e o f A I i n A C C T |
| T1 | C |  | Time allocated to Business Communication | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Panel B: Accounting labor allocation, col (4) Business Communication, row U s a g e o f A I i n A C C T |
| T1 | T1 | C | Time allocated to Business Communication | Full sample |  | main | ✓ |  |  |  | 0.060 ** | 0.017 | ** | Table 3, panel Panel B: Accounting labor allocation, col (4) Business Communication, row U s a g e o f A I i n A C C T |
| T1 | C |  | Time allocated to Quality Assurance | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Panel B: Accounting labor allocation (continued), col (5) Quality Assurance, row U s a g e o f A I i n A C C T |
| T1 | T1 | C | Time allocated to Quality Assurance | Full sample |  | main | ✓ |  |  |  | 0.027** | 0.013 | ** | Table 3, panel Panel B: Accounting labor allocation (continued), col (5) Quality Assurance, row U s a g e o f A I i n A C C T |
| T1 | C |  | Time allocated to Administrative Work | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Panel B: Accounting labor allocation (continued), col (6) Administrative Work, row U s a g e o f A I i n A C C T |
| T1 | T1 | C | Time allocated to Administrative Work | Full sample |  | main | ✓ |  |  |  | 0.044*** | 0.016 | *** | Table 3, panel Panel B: Accounting labor allocation (continued), col (6) Administrative Work, row U s a g e o f A I i n A C C T |
| T1 | C |  | Time allocated to Advisory Services | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Panel B: Accounting labor allocation (continued), col (7) Advisory Services, row U s a g e o f A I i n A C C T |
| T1 | T1 | C | Time allocated to Advisory Services | Full sample |  | main | ✓ |  |  |  | 0.032* | 0.017 | * | Table 3, panel Panel B: Accounting labor allocation (continued), col (7) Advisory Services, row U s a g e o f A I i n A C C T |
| T1 | C |  | Time allocated to Learning & Training | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Panel B: Accounting labor allocation (continued), col (8) Learning & Training, row U s a g e o f A I i n A C C T |
| T1 | T1 | C | Time allocated to Learning & Training | Full sample |  | main | ✓ |  |  |  | 0.012 | 0.019 |  | Table 3, panel Panel B: Accounting labor allocation (continued), col (8) Learning & Training, row U s a g e o f A I i n A C C T |
| T2 | T2 | C2 | Weekly Clients (Field Data) | Full sample |  | supporting |  |  |  |  | 0.043** | 0.018 | ** | Table 4, col (1) Weekly Clients, row τ |
| T2 | C2 |  | Weekly Clients (Field Data) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (2) Weekly Clients, row τ |
| T2 | T2 | C2 | Weekly Clients (Field Data) | Full sample |  | main | ✓ |  |  |  | 0.039* | 0.02 | * | Table 4, col (2) Weekly Clients, row τ |
| T2 | T2 | C2 | Auto-Categorization Time Allocation | Full sample |  | supporting |  |  |  |  | - 2.829*** | 0.194 | *** | Table 4, col (3) Auto-Categorization Time Allocation, row τ |
| T2 | C2 |  | Auto-Categorization Time Allocation | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (4) Auto-Categorization Time Allocation, row τ |
| T2 | T2 | C2 | Auto-Categorization Time Allocation | Full sample |  | main | ✓ |  |  |  | - 2.612*** | 0.208 | *** | Table 4, col (4) Auto-Categorization Time Allocation, row τ |
| T3 | C3 |  | Number of Unique Accounts | Full sample | Average post-adoption | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A. Financial reporting quality, col (1) # Unique Accounts, row Post AI in FR |
| T3 | T3 | C3 | Number of Unique Accounts | Full sample | Average post-adoption | main | ✓ |  |  |  | 0.855* | 0.49 | * | Table 6, panel Panel A. Financial reporting quality, col (1) # Unique Accounts, row Post AI in FR |
| T3 | C3 |  | Number of Unique Accounts | Full sample | Month t+1 | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A. Financial reporting quality, col (3) # Unique Accounts, row Post AI in FR t +1 |
| T3 | T3 | C3 | Number of Unique Accounts | Full sample | Month t+1 | main | ✓ |  |  |  | 0.669 | 0.415 |  | Table 6, panel Panel A. Financial reporting quality, col (3) # Unique Accounts, row Post AI in FR t +1 |
| T3 | C3 |  | Number of Unique Accounts | Full sample | Month t+2 | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A. Financial reporting quality, col (3) # Unique Accounts, row Post AI in FR t +2 |
| T3 | T3 | C3 | Number of Unique Accounts | Full sample | Month t+2 | main | ✓ |  |  |  | 0.475 | 0.431 |  | Table 6, panel Panel A. Financial reporting quality, col (3) # Unique Accounts, row Post AI in FR t +2 |
| T3 | C3 |  | Number of Unique Accounts | Full sample | Month t+3 | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A. Financial reporting quality, col (3) # Unique Accounts, row Post AI in FR t +3 |
| T3 | T3 | C3 | Number of Unique Accounts | Full sample | Month t+3 | main | ✓ |  |  |  | 0.525 | 0.421 |  | Table 6, panel Panel A. Financial reporting quality, col (3) # Unique Accounts, row Post AI in FR t +3 |
| T3 | C3 |  | Number of Unique Accounts | Full sample | Month t+4 and beyond | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A. Financial reporting quality, col (3) # Unique Accounts, row Post AI in FR t +4 |
| T3 | T3 | C3 | Number of Unique Accounts | Full sample | Month t+4 and beyond | main | ✓ |  |  |  | 0.685 | 0.492 |  | Table 6, panel Panel A. Financial reporting quality, col (3) # Unique Accounts, row Post AI in FR t +4 |
| T3 | C3 |  | Average Days to Record Transactions | Full sample | Average post-adoption | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A. Financial reporting quality, col (2) Average Days to Record Transactions, row Post AI in FR |
| T3 | T3 | C3 | Average Days to Record Transactions | Full sample | Average post-adoption | main | ✓ |  |  |  | - 7.519*** | 2.511 | *** | Table 6, panel Panel A. Financial reporting quality, col (2) Average Days to Record Transactions, row Post AI in FR |
| T3 | C3 |  | Average Days to Record Transactions | Full sample | Month t+1 | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A. Financial reporting quality, col (4) Average Days to Record Transactions, row Post AI in FR t +1 |
| T3 | T3 | C3 | Average Days to Record Transactions | Full sample | Month t+1 | main | ✓ |  |  |  | - 8.879*** | 2.238 | *** | Table 6, panel Panel A. Financial reporting quality, col (4) Average Days to Record Transactions, row Post AI in FR t +1 |
| T3 | C3 |  | Average Days to Record Transactions | Full sample | Month t+2 | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A. Financial reporting quality, col (4) Average Days to Record Transactions, row Post AI in FR t +2 |
| T3 | T3 | C3 | Average Days to Record Transactions | Full sample | Month t+2 | main | ✓ |  |  |  | - 7.465*** | 2.281 | *** | Table 6, panel Panel A. Financial reporting quality, col (4) Average Days to Record Transactions, row Post AI in FR t +2 |
| T3 | C3 |  | Average Days to Record Transactions | Full sample | Month t+3 | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A. Financial reporting quality, col (4) Average Days to Record Transactions, row Post AI in FR t +3 |
| T3 | T3 | C3 | Average Days to Record Transactions | Full sample | Month t+3 | main | ✓ |  |  |  | - 5.680** | 2.195 | ** | Table 6, panel Panel A. Financial reporting quality, col (4) Average Days to Record Transactions, row Post AI in FR t +3 |
| T3 | C3 |  | Average Days to Record Transactions | Full sample | Month t+4 and beyond | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A. Financial reporting quality, col (4) Average Days to Record Transactions, row Post AI in FR t +4 |
| T3 | T3 | C3 | Average Days to Record Transactions | Full sample | Month t+4 and beyond | main | ✓ |  |  |  | - 5.300* | 3.094 | * | Table 6, panel Panel A. Financial reporting quality, col (4) Average Days to Record Transactions, row Post AI in FR t +4 |
| T3 | C3 |  | Number of Unique Accounts | Early-Stage Funding firms | Average post-adoption | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B. Cross-sectional analysis, col (1) Early-Stage Funding: # Unique Accounts, row Post AI in FR |
| T3 | T3 | C3 | Number of Unique Accounts | Early-Stage Funding firms | Average post-adoption | main | ✓ |  |  |  | - 0.407 | 0.681 |  | Table 6, panel Panel B. Cross-sectional analysis, col (1) Early-Stage Funding: # Unique Accounts, row Post AI in FR |
| T3 | C3 |  | Number of Unique Accounts | Late-Stage Funding firms | Average post-adoption | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B. Cross-sectional analysis, col (3) Late-Stage Funding: # Unique Accounts, row Post AI in FR |
| T3 | T3 | C3 | Number of Unique Accounts | Late-Stage Funding firms | Average post-adoption | main | ✓ |  |  |  | 1.059*** | 0.373 | *** | Table 6, panel Panel B. Cross-sectional analysis, col (3) Late-Stage Funding: # Unique Accounts, row Post AI in FR |
| T3 | C3 |  | Average Days to Record Transactions | Early-Stage Funding firms | Average post-adoption | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B. Cross-sectional analysis, col (2) Early-Stage Funding: Average Days to Record Transactions, row Post AI in FR |
| T3 | T3 | C3 | Average Days to Record Transactions | Early-Stage Funding firms | Average post-adoption | main | ✓ |  |  |  | - 7.418* | 3.876 | * | Table 6, panel Panel B. Cross-sectional analysis, col (2) Early-Stage Funding: Average Days to Record Transactions, row Post AI in FR |
| T3 | C3 |  | Average Days to Record Transactions | Late-Stage Funding firms | Average post-adoption | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B. Cross-sectional analysis, col (4) Late-Stage Funding: Average Days to Record Transactions, row Post AI in FR |
| T3 | T3 | C3 | Average Days to Record Transactions | Late-Stage Funding firms | Average post-adoption | main | ✓ |  |  |  | - 12.110*** | 3.159 | *** | Table 6, panel Panel B. Cross-sectional analysis, col (4) Late-Stage Funding: Average Days to Record Transactions, row Post AI in FR |
| T4 | T4 | C4 | Category Change | Full sample |  | supporting |  |  |  |  | - 0.342*** | 0.108 | *** | Table 7, panel Panel B: Conﬁdence score and human intervention, col (1) Category Change, row Conﬁdence Score |
| T4 | T4 | C4 | Category Change | Full sample |  | supporting |  |  |  |  | - 0.362*** | 0.106 | *** | Table 7, panel Panel B: Conﬁdence score and human intervention, col (2) Category Change, row Conﬁdence Score |
| T4 | C4 |  | Category Change | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, panel Panel B: Conﬁdence score and human intervention, col (3) Category Change, row Conﬁdence Score |
| T4 | T4 | C4 | Category Change | Full sample |  | main | ✓ |  |  |  | - 0.368*** | 0.114 | *** | Table 7, panel Panel B: Conﬁdence score and human intervention, col (3) Category Change, row Conﬁdence Score |
| T4 | T4 | C4 | Category Change | Accountants with more vs less experience |  | supporting |  |  |  |  | - 0.047*** | 0.016 | *** | Table 7, panel Panel C: Cross-sectional analysis, col (1) Category Change, row Experience x Conﬁdence Score |
| T4 | T4 | C4 | Category Change | Accountants with more vs less experience |  | supporting |  |  |  |  | - 0.053*** | 0.016 | *** | Table 7, panel Panel C: Cross-sectional analysis, col (2) Category Change, row Experience x Conﬁdence Score |
| T4 | C4 |  | Category Change | Accountants with more vs less experience |  | reference | ✓ |  |  |  |  |  |  | Table 7, panel Panel C: Cross-sectional analysis, col (3) Category Change, row Experience x Conﬁdence Score |
| T4 | T4 | C4 | Category Change | Accountants with more vs less experience |  | main | ✓ |  |  |  | - 0.054*** | 0.017 | *** | Table 7, panel Panel C: Cross-sectional analysis, col (3) Category Change, row Experience x Conﬁdence Score |
| T5 | C5 |  | Auto-Categorization Overall Accuracy | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Panel A: AI utilization and accountant characteristics, col (1) Auto-Categorization Overall Accuracy, row Experience |
| T5 | T5 | C5 | Auto-Categorization Overall Accuracy | Full sample |  | main | ✓ |  |  |  | 0.032** | 0.011 | ** | Table 8, panel Panel A: AI utilization and accountant characteristics, col (1) Auto-Categorization Overall Accuracy, row Experience |
| T5 | C5 |  | Software Utilization (Bank Transaction) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Panel A: AI utilization and accountant characteristics, col (2) Software Utilization (Bank Transaction), row Experience |
| T5 | T5 | C5 | Software Utilization (Bank Transaction) | Full sample |  | main | ✓ |  |  |  | 0.024*** | 0.004 | *** | Table 8, panel Panel A: AI utilization and accountant characteristics, col (2) Software Utilization (Bank Transaction), row Experience |
| T5 | C5 |  | Prepaid Expense Utilization | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Panel A: AI utilization and accountant characteristics, col (3) Prepaid Expense Utilization, row Experience |
| T5 | T5 | C5 | Prepaid Expense Utilization | Full sample |  | main | ✓ |  |  |  | - 0.015** | 0.006 | ** | Table 8, panel Panel A: AI utilization and accountant characteristics, col (3) Prepaid Expense Utilization, row Experience |
| T5 | C6 |  | Auto-Categorization Overall Accuracy | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Panel A: AI utilization and accountant characteristics, col (1) Auto-Categorization Overall Accuracy, row CPA |
| T5 | T6 | C6 | Auto-Categorization Overall Accuracy | Full sample |  | main | ✓ |  |  |  | - 0.073* | 0.035 | * | Table 8, panel Panel A: AI utilization and accountant characteristics, col (1) Auto-Categorization Overall Accuracy, row CPA |
| T5 | C6 |  | Software Utilization (Bank Transaction) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Panel A: AI utilization and accountant characteristics, col (2) Software Utilization (Bank Transaction), row CPA |
| T5 | T6 | C6 | Software Utilization (Bank Transaction) | Full sample |  | main | ✓ |  |  |  | - 0.032 | 0.048 |  | Table 8, panel Panel A: AI utilization and accountant characteristics, col (2) Software Utilization (Bank Transaction), row CPA |
| T5 | C6 |  | Prepaid Expense Utilization | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Panel A: AI utilization and accountant characteristics, col (3) Prepaid Expense Utilization, row CPA |
| T5 | T6 | C6 | Prepaid Expense Utilization | Full sample |  | main | ✓ |  |  |  | - 0.029 | 0.057 |  | Table 8, panel Panel A: AI utilization and accountant characteristics, col (3) Prepaid Expense Utilization, row CPA |
| T5 | C7 |  | Prepaid Expense Utilization | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Panel B: AI utilization over time, col (1) Prepaid-Expense Utilization, row τ |
| T5 | T7 | C7 | Prepaid Expense Utilization | Full sample |  | main | ✓ |  |  |  | 0.045*** | 0.005 | *** | Table 8, panel Panel B: AI utilization over time, col (1) Prepaid-Expense Utilization, row τ |
| T5 | T7 | C7 | Prepaid Expense Utilization | Full sample |  | supporting |  |  |  |  | 0.068*** | 0.012 | *** | Table 8, panel Panel B: AI utilization over time, col (3) Prepaid-Expense Utilization, row τ |
| T5 | C7 |  | Accrued Expense Utilization | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Panel B: AI utilization over time, col (2) Accrued Expense Utilization, row τ |
| T5 | T7 | C7 | Accrued Expense Utilization | Full sample |  | main | ✓ |  |  |  | 0.045** | 0.014 | ** | Table 8, panel Panel B: AI utilization over time, col (2) Accrued Expense Utilization, row τ |
| T5 | T7 | C7 | Accrued Expense Utilization | Full sample |  | supporting |  |  |  |  | 0.060*** | 0.012 | *** | Table 8, panel Panel B: AI utilization over time, col (4) Accrued Expense Utilization, row τ |
| T5 | C7 |  | Prepaid Expense Utilization | More vs less experienced accountants |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Panel B: AI utilization over time, col (3) Prepaid-Expense Utilization, row τ x Experience |
| T5 | T7 | C7 | Prepaid Expense Utilization | More vs less experienced accountants |  | main | ✓ |  |  |  | - 0.002** | 0.001 | ** | Table 8, panel Panel B: AI utilization over time, col (3) Prepaid-Expense Utilization, row τ x Experience |
| T5 | C7 |  | Accrued Expense Utilization | More vs less experienced accountants |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Panel B: AI utilization over time, col (4) Accrued Expense Utilization, row τ x Experience |
| T5 | T7 | C7 | Accrued Expense Utilization | More vs less experienced accountants |  | main | ✓ |  |  |  | - 0.004 | 0.002 |  | Table 8, panel Panel B: AI utilization over time, col (4) Accrued Expense Utilization, row τ x Experience |
| T5 | C7 |  | Prepaid Expense Utilization | CPA vs non-CPA accountants |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Panel B: AI utilization over time, col (3) Prepaid-Expense Utilization, row τ x CPA |
| T5 | T7 | C7 | Prepaid Expense Utilization | CPA vs non-CPA accountants |  | main | ✓ |  |  |  | - 0.003 | 0.008 |  | Table 8, panel Panel B: AI utilization over time, col (3) Prepaid-Expense Utilization, row τ x CPA |
| T5 | C7 |  | Accrued Expense Utilization | CPA vs non-CPA accountants |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Panel B: AI utilization over time, col (4) Accrued Expense Utilization, row τ x CPA |
| T5 | T7 | C7 | Accrued Expense Utilization | CPA vs non-CPA accountants |  | main | ✓ |  |  |  | 0.024 | 0.029 |  | Table 8, panel Panel B: AI utilization over time, col (4) Accrued Expense Utilization, row τ x CPA |
| T6 | C8 |  | Accuracy | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 10, col (1) Accuracy, row AI in Platform |
| T6 | T8 | C8 | Accuracy | Full sample |  | main | ✓ |  |  |  | 0.175*** | 0.024 | *** | Table 10, col (1) Accuracy, row AI in Platform |
| T6 | C8 |  | Duration | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 10, col (2) Duration, row AI in Platform |
| T6 | T8 | C8 | Duration | Full sample |  | main | ✓ |  |  |  | 92.36 | 320.3 |  | Table 10, col (2) Duration, row AI in Platform |
| T6 | C8 |  | Review time | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 10, col (3) Review, row AI in Platform |
| T6 | T8 | C8 | Review time | Full sample |  | main | ✓ |  |  |  | 172.8 | 109.6 |  | Table 10, col (3) Review, row AI in Platform |
| T6 | C8 |  | Efficiency | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 10, col (4) Efﬁciency, row AI in Platform |
| T6 | T8 | C8 | Efficiency | Full sample |  | main | ✓ |  |  |  | - 10.20** | 5.073 | ** | Table 10, col (4) Efﬁciency, row AI in Platform |
| T6 | T9 | C9 | Minority Chosen | Full sample |  | supporting |  |  |  |  | 0.750*** | 0.0324 | *** | Table 11, col (1) Minority Chosen, row Minority |
| T6 | C9 |  | Minority Chosen | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 11, col (2) Minority Chosen, row Minority |
| T6 | T9 | C9 | Minority Chosen | Full sample |  | main | ✓ |  |  |  | 0.611*** | 0.0491 | *** | Table 11, col (2) Minority Chosen, row Minority |

### Checks: 5 failing, 175 warnings

- **fail** `study.experimental_design` quote_not_found: quote not found in the PDF text (p. 3): "accountants were randomly assigned to classify transactions with or without AI-generated category recommendations"
- **fail** `study.focus_topic_secondary` quote_not_found: quote not found in the PDF text (p. 2): "understanding not just whether GenAI affects accounting, but how it does so through changes in task allocation, producti"
- **fail** `tasks[0].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 9): "broader population of US accountants."
- **fail** `tasks[0].arms[1].countries` quote_not_found: quote not found in the PDF text (p. 9): "broader population of US accountants."
- **fail** `study.sample_size` number_not_in_quote: sample_size = 277 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 425 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.37 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 1038 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.244 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 1038 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.083 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 1038 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.206 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 1038 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.028 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 1038 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.028 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 1038 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1038 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.017 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 1038 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.013 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 1038 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.016 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 1038 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.017 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 1038 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.019 is on the cited page but not in the quote
- **warn** `tasks[1].results[0].effect:n_obs` number_on_page_not_in_quote: n_obs = 525 is on the cited page but not in the quote
- **warn** `tasks[1].results[0].effect:se` number_on_page_not_in_quote: se = 0.018 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 525 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 1031 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:se` number_on_page_not_in_quote: se = 0.194 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:n_obs` n_not_in_quote: n_obs = 1031 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[5].effect:se` number_on_page_not_in_quote: se = 0.208 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:n_obs` n_not_in_quote: n_obs = 1105 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[1].effect:se` number_on_page_not_in_quote: se = 0.49 is on the cited page but not in the quote
- **warn** `tasks[2].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 1105 is on the cited page but not in the quote
- **warn** `tasks[2].results[3].effect:se` number_on_page_not_in_quote: se = 0.415 is on the cited page but not in the quote
- **warn** `tasks[2].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 1105 is on the cited page but not in the quote
- **warn** `tasks[2].results[5].effect:se` number_on_page_not_in_quote: se = 0.431 is on the cited page but not in the quote
- **warn** `tasks[2].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 1105 is on the cited page but not in the quote
- **warn** `tasks[2].results[7].effect:se` number_on_page_not_in_quote: se = 0.421 is on the cited page but not in the quote
- **warn** `tasks[2].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 1105 is on the cited page but not in the quote
- **warn** `tasks[2].results[9].effect:se` number_on_page_not_in_quote: se = 0.492 is on the cited page but not in the quote
- **warn** `tasks[2].results[11].effect:n_obs` n_not_in_quote: n_obs = 1105 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[11].effect:se` number_on_page_not_in_quote: se = 2.511 is on the cited page but not in the quote
- **warn** `tasks[2].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 1105 is on the cited page but not in the quote
- **warn** `tasks[2].results[13].effect:se` number_on_page_not_in_quote: se = 2.238 is on the cited page but not in the quote
- **warn** `tasks[2].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1105 is on the cited page but not in the quote
- **warn** `tasks[2].results[15].effect:se` number_on_page_not_in_quote: se = 2.281 is on the cited page but not in the quote
- **warn** `tasks[2].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 1105 is on the cited page but not in the quote
- **warn** `tasks[2].results[17].effect:se` number_on_page_not_in_quote: se = 2.195 is on the cited page but not in the quote
- **warn** `tasks[2].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 1105 is on the cited page but not in the quote
- **warn** `tasks[2].results[19].effect:se` number_on_page_not_in_quote: se = 3.094 is on the cited page but not in the quote
- **warn** `tasks[2].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 357 is on the cited page but not in the quote
- **warn** `tasks[2].results[21].effect:se` number_on_page_not_in_quote: se = 0.681 is on the cited page but not in the quote
- **warn** `tasks[2].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 510 is on the cited page but not in the quote
- **warn** `tasks[2].results[23].effect:se` number_on_page_not_in_quote: se = 0.373 is on the cited page but not in the quote
- **warn** `tasks[2].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 357 is on the cited page but not in the quote
- **warn** `tasks[2].results[25].effect:se` number_on_page_not_in_quote: se = 3.876 is on the cited page but not in the quote
- **warn** `tasks[2].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 510 is on the cited page but not in the quote
- **warn** `tasks[2].results[27].effect:se` number_on_page_not_in_quote: se = 3.159 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 6 of 6 aligned (6 in r2); arms 18 of 18; outcomes 26 of 26
- estimands: 47 in both runs, 0 only here, 0 only in r2
- estimates: 56 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 21/24, arms 127/144
- design cells over 0 runs and the primary: 160 agree, 8 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.experimental_design`: 'within_person' by 2 of 3 readings; also across_person (1)
- `tasks[0].task_structure`: 'open_ended' by 2 of 3 readings; also None (1)
- `tasks[0].arms[0].ai_role`: 3 readings, no majority: other (1), open_ended_assistance (1), none (1)
- `tasks[0].arms[0].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[0].arms[0].ai_measure`: 'observed_usage' by 2 of 3 readings; also None (1)
- `tasks[1].task_label`: 'other' by 2 of 3 readings; also classification_detection (1)
- `tasks[1].arms[1].ai_measure`: 'observed_usage' by 2 of 3 readings; also adoption (1)
- `tasks[4].task_label`: 'other' by 2 of 3 readings; also classification_detection (1)
- `tasks[4].task_structure`: 'closed' by 2 of 3 readings; also open_ended (1)
