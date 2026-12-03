# Split extraction, a trial — A Novel Approach in AI-powered IoT-Chatbot Integration: For Real-Time Monitoring and Control of Smart Environment (nd6228c5776a)

Four passes run 2026-12-03 01:03 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 77,762 input and 39,469 output tokens, about $0.63. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Simulated smart environment evaluation | Participants interacted with an AI-powered IoT-chatbot system in simulated smart environments to measure user satisfaction, and the system's performance was evaluated against targets and a traditional IoT system. | users in simulated environments | p. 7 ✓ “The usability and efficiency of the system were measured by questionnaires conducted with participants in simulated environments.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | external_norm | Target Value | Predetermined target values acting as performance benchmarks. | system target |  |  | p. 5 ✓ “The system was evaluated on four major performance metrics of the system:” |
| C2 | T1 | yes | placebo_tool | Traditional System | Traditional IoT systems using a command-based interface. | users in simulated environments |  |  | p. 8 ✓ “Further validation of the results has been done by comparing its performance with traditional IoT systems that lacked integration with AI-powered chatbots.” |
| T1 | T1 |  |  | Proposed System | An AI-powered IoT-Chatbot integrated framework. | users in simulated environments |  |  | p. 5 ✓ “The results confirm that the suggested AI-powered IoT-Chatbot integrated framework was indeed effective with regard to a variety of performance dimensions” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Response Time | seconds | down | performance | duration | productivity_time | output | Time taken per query to respond to the user. | p. 5 ✓ “This covers the time difference between a user query and the response of the system, including data retrieval from IoT devices” |
| O2 | Accuracy | % | up | performance | pass_rate | productivity_quality | output | Percentage of correct responses matched against the ground truth data provided by IoT devices. | p. 6 ✓ “In terms of accuracy, the chatbot was checked to see how well it interprets user queries and performs appropriate actions.” |
| O3 | User Satisfaction | score | up | subjective |  | secondary_outcome | worker | Questionnaires completed by participants on a 1 to 10 scale. | p. 7 ✓ “Users rated the system on a scale of 1 to 10 for various criteria such as ease of use, relevance of response, and quality of interaction.” |
| O4 | Scalability | devices/users | up | performance | throughput | productivity_time | output | Number of devices and simultaneous user queries supported without significant performance degradation. | p. 6 ✓ “scaling tests have been done to assess the system performance as the number of connected devices rises and users interact more at a time.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | vs_benchmark |  | Table 1 | In Simulated smart environment evaluation, Proposed System versus Target Value on Response Time. | p. 5 ✓ “The average response time is 1.85 seconds, which is within the target of ≤ 2 seconds.” |
| E2 | T1 | T1 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 3 | In Simulated smart environment evaluation, Proposed System versus Traditional System on Response Time. | p. 8 ✓ “Results, tabulated in Table 3, show quite extensive advantages of the proposed framework related to response time, scalability, and user satisfaction.” |
| E3 | T1 | T1 vs C | O2 | full sample |  | vs_benchmark |  | Table 1 | In Simulated smart environment evaluation, Proposed System versus Target Value on Accuracy. | p. 6 ✓ “It reached an overall accuracy of 96.7%, which is well above the target accuracy of 95%.” |
| E4 | T1 | T1 vs C | O3 | full sample |  | vs_benchmark |  | Table 1 | In Simulated smart environment evaluation, Proposed System versus Target Value on User Satisfaction. | p. 5 ✓ “Surveys were also conducted with the end users to gather feedback, which demonstrated a very high level of satisfaction, averaging 8.9 out of a score of 10.” |
| E5 | T1 | T1 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Table 3 | In Simulated smart environment evaluation, Proposed System versus Traditional System on User Satisfaction. | p. 8 ✓ “User Experience: Positive user feedback has also demonstrated the usability of the system, with participants expressing an intuitive interface and quick responses to the system.” |
| E6 | T1 | T1 vs C | O4 | full sample |  | vs_benchmark |  | Table 1 | In Simulated smart environment evaluation, Proposed System versus Target Value on Scalability. | p. 5 ✓ “The system supported up to 150 IoT devices and 50 simultaneous user queries without any significant performance degradation” |
| E7 | T1 | T1 vs C2 | O4 | full sample |  | ai_vs_no_ai |  | Table 3 | In Simulated smart environment evaluation, Proposed System versus Traditional System on Scalability. | p. 8 ✓ “Scalability: It can handle large-scale deployment, thus proving its applicability in domains as large as smart homes and industries for automation.” |

## b. The exhibits as printed

### Table 1 (p. 5) — Evaluation metrics

Cells found on the page: 5/5 (table_cells).

| Metric | Measurement | Target Value |
|---|---|---|
| Response Time | Time taken per query (in seconds) | ≤ 2 seconds |
| Accuracy | % of correct responses | ≥ 95% |
| User Satisfaction | Survey score (1-10 scale) | ≥ 8.0 |
| Scalability | Number of devices/users supported | 100+ devices/users |

### Table 2 (p. 8) — User satisfaction survey results

Cells found on the page: 8/8 (table_cells).

| Evaluation Criteria | Average Score (Out of 10) | Standard Deviation |
|---|---|---|
| Ease of Use | 9.2 | 0.6 |
| Response Relevance | 8.7 | 0.7 |
| Interaction Quality | 8.8 | 0.8 |
| Overall Satisfaction | 8.9 | 0.7 |

### Table 3 (p. 8) — Comparison between traditional and proposed systems

Cells found on the page: 6/6 (table_cells).

| Parameter | Traditional System | Proposed System |
|---|---|---|
| Response Time | 3–5 seconds | 1.85 seconds |
| Interaction Interface | Command-based | Natural language-based |
| Scalability | Limited to 50 devices | Supports 150+ devices |
| User Satisfaction | 6.5/10 | 8.9/10 |

### Fig. 1 (p. 3) — System Architecture for AI-Powered IoT-Chatbot Integration

Diagram showing system architecture without estimated effects or arm counts.

### Fig. 2 (p. 6) — Response time across query types

Bar chart displaying response time in seconds across different query types.

| label | value |
|---|---|
| Standard Queries | 1.5s |
| Anomaly Alerts | 2s |
| Control Commands | 1.8s |

Numbers found on the page: 3/3.

### Fig. 3 (p. 7) — Scalability performance under increasing load

Line chart showing scalability performance; no numbers are visibly transcribed in the text layer for the graph itself.

### Fig. 4 (p. 9) — Chatbot interaction in a smart home scenario

Flow diagram showing chatbot states with no numeric values reported.

### Numbers stated in the text

- p. 4 ✓ “The following data with respect to temperature, humidity, and light intensity were  recorded minute -wise over 30 days from sensors deployed in the simulated smart home environment.” — Duration of sensor data collection.
- p. 5 ✓ “The chatbot was trained on a dataset of over 1,000 queries, covering typical use cases of smart environments, such as checking the status of devices and notification of anomalies.” — Size of the chatbot training dataset.
- p. 5 ✓ “The system was able to respond within 1.85 seconds consistently, thus always within the threshold of ≤ 2 seconds.” — System response time performance.
- p. 5 ✓ “The chatbot understanding of the user query and the appropriateness of the responses w ere observed to be 96.7%, hence more than the threshold target accuracy of 95% , as mentioned by Lalwani et al. (2018).” — Chatbot accuracy level.
- p. 5 ✓ “The system supported up to 150 IoT devices and 50 simultaneous user queries without any significant performance degradation (Paliwal et al., 2020).” — System scalability capacity.
- p. 5 ✓ “Surveys were also conducted with the end users to gather feedback, which demonstrated a very high level of satisfaction, averaging 8.9 out of a score of 10.” — Average user satisfaction score.
- p. 5 ✓ “The average response time is 1.85 seconds, which is within the target of ≤ 2 seconds.” — Average response time.
- p. 6 ✓ “It reached an overall accuracy of 96.7%, which is well above the target accuracy of 95%.” — Overall system accuracy.
- p. 6 ✓ “In a query like, “What is the current humidity in the greenhouse?” the chatbot accurately retrieved data from IoT sensors and responded with the correct value, such as “The current humidity is 72%.”” — Example of retrieved humidity value.
- p. 6 ✓ “It performed with no lag while testing for 150 IoT devices with simultaneous user queries running to about 50 users.” — Capacity of supported devices and users.
- p. 6 ✓ “Beyond that, there was an average increased response of about 2.4 seconds, remaining under the normally acceptable threshold.” — Response time increase under excess load.
- p. 7 ✓ “There is a user query: “Turn on the living room lights.” It has spent 1.9 seconds in processing. Response: bot verifies: “The living room light has been turned on”.” — Example processing time for a query.
- p. 7 ✓ “As indicated here, anomalous behaviour is detected by an abnormal growth in Indoor_temperature, with the chatbot raising and suggesting, “The temperature rose to 30° degree Celsius. Would you permit me to adjust the thermals?”” — Report of a temperature anomaly in a smart home.
- p. 7 ✓ “The temperature, in this case, is 5°C in the greenhouse, which the system then identifies as an anomaly.” — Example of an agricultural temperature anomaly.
- p. 7 ✓ “The chatbot, in turn, would go on to state the following actionable insights : The temperature of the motor has risen beyond safe limits to 85°C.” — Example of an industrial temperature anomaly insight.
- p. 7 ✓ “During a certain overheating on a motor, for example, the chatbot would relay to the operator, “The temperature of the motor has risen beyond safe limits to 85°C. Reduce operational load immediately.”” — Example of an industrial anomaly relay message.
- p. 7 ✓ “Users rated the system on a scale of 1 to 10 for various criteria such as ease of use, relevance of response, and quality of i nteraction. The overall satisfaction score was 8.9, reflecting positive user experiences.” — System overall user satisfaction score.
- p. 8 ✓ “The ability of the system to respond to queries within 1.85 seconds, as illustrated in Figure 2, is critical to real -time applications such as anomaly detection and emergency response.” — Observed system query response time.
- p. 8 ✓ “Therefore, this system, which can support up to 150 devices and handle simultaneous queries from 50 users, would find its perfect fit into smart cities and industrial automation applications (Hiremath, Hajare, Bhosale, Nanaware, & Wagh, 2018).” — Number of devices and concurrent users supported.
- p. 8 ✓ “Positive feedback from the participants, with an average satisfaction score of 8.9, is presented in Table 1, which underlines a design philosophy that emphasizes the need to make systems user -friendly.” — Average satisfaction score by participants.
- p. 10 ✓ “Although the system was performing well with up to 150 devices, a slight increase in response time was observed beyond this threshold.” — Device number threshold for performance.
- p. 10 ✓ “The fact that it can interpret and generate responses against user queries in less than 2 seconds describes its usability in real -time applications.” — Response generation timeframe.
- p. 10 ✓ “So far, it has realized 96.7% accuracy in user intent identification and responded accordingly with actionable output.” — Accuracy rate for intent identification.
- p. 10 ✓ “Besides that, it can successfully support a total of 150 IoT devices and 50 concurrent user interactions, ensuring it is scalable for various smart homes, industrial automation, and  even precision agriculture applications.” — Scalability capacity of the system.
- p. 10 ✓ “An average user satisfaction score of 8.9 out of 10 assures the usability and effectiveness of the system to the needs of the intended audience.” — User satisfaction score regarding usability.

## c. The estimates mapped to the estimands

### E1 — In Simulated smart environment evaluation, Proposed System versus Target Value on Response Time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | text | Comparison to target |  | 2 |  |  | 1.85 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “The average response time is 1.85 seconds, which is within the target of ≤ 2 seconds.” |  |

*Why E1_1 is the main estimate:* Text explicitly compares the proposed system to the target value.

### E2 — In Simulated smart environment evaluation, Proposed System versus Traditional System on Response Time.

*No estimate mapped.*

### E3 — In Simulated smart environment evaluation, Proposed System versus Target Value on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | text | Comparison to target |  | 95 |  |  | 96.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “It reached an overall accuracy of 96.7%, which is well above the target accuracy of 95%.” |  |

*Why E3_1 is the main estimate:* Text explicitly compares the system accuracy to the target value.

### E4 — In Simulated smart environment evaluation, Proposed System versus Target Value on User Satisfaction.

*No estimate mapped.*

### E5 — In Simulated smart environment evaluation, Proposed System versus Traditional System on User Satisfaction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 3, row User Satisfaction | Comparison between traditional and proposed systems |  | 6.5 |  |  | 8.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “User Satisfaction \| 6.5/10 \| 8.9/10” |  |

*Why E5_1 is the main estimate:* Table 3 presents the comparison between the traditional and proposed systems.

### E6 — In Simulated smart environment evaluation, Proposed System versus Target Value on Scalability.

*No estimate mapped.*

### E7 — In Simulated smart environment evaluation, Proposed System versus Traditional System on Scalability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 3, row Scalability | Comparison between traditional and proposed systems |  | 50 |  |  | 150 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Scalability \| Limited to 50 devices \| Supports 150+ devices” |  |

*Why E7_1 is the main estimate:* Table 3 compares scalability between traditional and proposed systems.

### Estimands without a number

- E2: The reference arm value is given as a range (3-5 seconds) instead of a single point estimate, and no explicit effect size is printed.
- E4: The target value (≥ 8.0) and proposed system score (8.9) are reported without a direct numeric comparison in the same exhibit or sentence.
- E6: The scalability target and capacity are reported as bounds (100+ and Supports 150+ devices) without a specific point estimate for the difference.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 7 ✓) |
| research_design | "other" [proposed: comparative system evaluation] (p. 8 ✓) |
| identification_strategy | "none" (p. 8 ✓) |
| experimental_design | "not_applicable" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 7 ✓) |
| data_source | ["experimental_data"] (p. 7 ✓) |
| period_start_year | null (p. 4 ✓) |
| period_start_month | null |
| period_end_year | null (p. 4 ✓) |
| period_end_month | null |
| sample_size | -1 (p. 7 ✓) |
| preregistered | "not_stated" (p. 7 ✓) |
| preregistration_id | null (p. 7 ✓) |
| also_reported_in | null (p. 7 ✓) |
| incentivized | "not_stated" (p. 7 ✓) |
| focus_topic | "other" [proposed: system efficiency and user interaction] (p. 2 ✓) |
| focus_topic_secondary | [] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper mostly evaluates the technical performance and user interaction of a proposed AI-powered IoT chatbot system against targets and an unassisted traditional system." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Simulated smart environment evaluation" |
| task_label | "other" [proposed: system control and status queries] (p. 6 ✓) |
| soc_major_group | "not_applicable" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "The task represents end users interacting with the smart systems to check status and execute commands." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Target Value" |
| is_baseline | true |
| control_type | "external_norm" (p. 5 ✓) |
| sample_population | "Target Value" (p. 5 ✓) |
| sample_population_type | "other" [proposed: benchmark targets] (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "not_applicable" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Predetermined target values acting as performance benchmarks." (p. 5 ✓) |
| arm_notes | "This arm is an external norm/benchmark set by the researchers for the system's performance." |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Traditional System" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 8 ✓) |
| sample_population | "participants in simulated environments" (p. 7 ✓) |
| sample_population_type | "general_population" (p. 7 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 7 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Traditional IoT systems using a command-based interface." (p. 8 ✓) |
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
| arm_label | "Proposed System" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "participants in simulated environments" (p. 7 ✓) |
| sample_population_type | "general_population" (p. 7 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 7 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "An AI-powered IoT-Chatbot integrated framework." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "Rasa fine-tuned with pre-trained models like BERT and GPT" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 8 result row(s) (4 reference-arm rows, 8 marked main). Quotes found: 75/75.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Response Time | full sample |  | reference | ✓ |  | 2 |  |  |  |  | text |
| T1 | T1 | C | Response Time | full sample |  | main | ✓ |  | 1.85 |  |  |  |  | text |
| T1 | C |  | Accuracy | full sample |  | reference | ✓ |  | 95 |  |  |  |  | text |
| T1 | T1 | C | Accuracy | full sample |  | main | ✓ |  | 96.7 |  |  |  |  | text |
| T1 | C2 |  | User Satisfaction | full sample |  | reference | ✓ |  | 6.5 |  |  |  |  | Table 3, row User Satisfaction |
| T1 | T1 | C2 | User Satisfaction | full sample |  | main | ✓ |  | 8.9 |  |  |  |  | Table 3, row User Satisfaction |
| T1 | C2 |  | Scalability | full sample |  | reference | ✓ |  | 50 |  |  |  |  | Table 3, row Scalability |
| T1 | T1 | C2 | Scalability | full sample |  | main | ✓ |  | 150 |  |  |  |  | Table 3, row Scalability |

### Checks: 2 failing, 4 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = -1 does not appear in its quote
- **fail** `tasks[0].arms[0].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **warn** `exhibits[Table 3].panels[0].rows[0]` exhibit_row_unreferenced: row “Response Time” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “Traditional System” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[2]` exhibit_column_unreferenced: column “Proposed System” of Table 3 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 4 of 4
- estimands: 7 in both runs, 0 only here, 0 only in r2
- estimates: 4 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 4/4, arms 23/24
- design cells over 0 runs and the primary: 37 agree, 4 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'quasi_experiment' by 2 of 3 readings; also other (1)
- `study.experimental_design`: 'not_applicable' by 2 of 3 readings; also across_person (1)
- `study.unit_of_analysis`: 'individual' by 2 of 3 readings; also other (1)
- `study.sample_size`: -1 by 2 of 3 readings; also 50 (1)
