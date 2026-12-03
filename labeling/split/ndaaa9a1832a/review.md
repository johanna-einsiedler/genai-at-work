# Split extraction, a trial — FaMA: LLM-Empowered Agentic Assistant for Consumer-to-Consumer Marketplace (ndaaa9a1832a)

Four passes run 2026-12-03 01:04 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 53,284 input and 58,666 output tokens, about $0.81. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Automated Evaluation - Inventory Search | Automated evaluation of FaMA searching the inventory for an item on the marketplace with a simulated user. | LLM-based user simulator | p. 5 ✓ “For the single-step Inventory Search task, the agent achieved a 98% success rate, with 100% of successful attempts completed in the optimal single step.” |
| T2 | Automated Evaluation - Renew Listing | Automated evaluation of FaMA renewing an existing item to improve its visibility with a simulated user. | LLM-based user simulator | p. 5 ✓ “For the more complex, multi-step tasks of Renew Listing and Bulk Reply, FaMA also performed robustly, achieving a success rate of over 96%.” |
| T3 | Automated Evaluation - Bulk Messages Reply | Automated evaluation of FaMA performing a bulk reply to multiple inquiries about a listing with a simulated user. | LLM-based user simulator | p. 5 ✓ “A task is marked as a failure if it is not completed within 5 interactive steps.” |
| T4 | Human Evaluation - Bulk Messaging | Sending a reply to five unread inquiries for a single listing, timed by experienced users manually versus with FaMA. | experienced users of the Facebook Marketplace | p. 5 ✓ “Many routine tasks on e-commerce platforms can be time-consuming and cumbersome.” |
| T5 | Human Evaluation - Filtered Inventory Search | Searching for an item with three specific filters applied, timed by experienced users manually versus with FaMA. | experienced users of the Facebook Marketplace | p. 5 ✓ “For buyers, navigating complex interfaces with multiple filters to find a specific item can be a non-trivial task.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3 | yes | none | No comparison baseline | No comparison | not applicable |  |  | p. 4 ✓ “To quantitatively assess the agent’s core performance, we developed an automated evaluation pipeline.” |
| T1 | T1, T2, T3 |  |  | FaMA (Automated) | FaMA interacting with an LLM-based user simulator | synthetic dataset of 100 diverse marketplace listings | 100 | p. 5 ✓ “The evaluation was conducted on a synthetic dataset of 100 diverse marketplace listings” | p. 4 ✓ “This pipeline leverages an LLM-based user simulator to interact with FaMA, allowing for scalable and repeatable testing.” |
| C2 | T4, T5 | yes | no_ai_concurrent | Manual | manual operation on the Marketplace app on a mobile device | experienced users of the Facebook Marketplace |  |  | p. 5 ✓ “As experienced users of the Facebook Marketplace, we timed the process of completing two common tasks: once manually using the standard mobile application, and once conversationally using FaMA.” |
| T2 | T4, T5 |  |  | FaMA (Human) | conversationally using FaMA | experienced users of the Facebook Marketplace |  |  | p. 1 ✓ “By interacting with an agent through natural language, users can delegate complex tasks and bypass the need to navigate the traditional app interface for most core operations.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Task Success Rate | percentage | up | performance | pass_rate | productivity_quality | output | percentage of tasks completed within a 5-step limit | p. 5 ✓ “Task Success Rate, defined as the percentage of tasks completed within a 5-step limit.” |
| O2 | Task Optimality Rate | percentage | up | performance | pass_rate | productivity_quality | output | percentage of tasks completed in the minimum possible number of steps | p. 5 ✓ “Task Optimality Rate, which is the percentage of tasks completed in the minimum possible number of steps.” |
| O3 | Interaction Time | seconds | down | performance | duration | productivity_time | worker | timed the process of completing two common tasks | p. 5 ✓ “Table 1: Comparison of the interaction time to complete a task using FaMA versus manual operation on the Marketplace app on a mobile device.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | other |  | Figure 3 | In Automated Evaluation - Inventory Search, FaMA (Automated) versus No comparison baseline on Task Success Rate. | p. 5 ✓ “This indicates a high proficiency in basic tool selection and execution.” |
| E2 | T1 | T1 vs C | O2 | full sample |  | other |  | Figure 3 | In Automated Evaluation - Inventory Search, FaMA (Automated) versus No comparison baseline on Task Optimality Rate. | p. 5 ✓ “The overall success rate is 98% or higher and the optimality rate is above 84%.” |
| E3 | T2 | T1 vs C | O1 | full sample |  | other |  | Figure 3 | In Automated Evaluation - Renew Listing, FaMA (Automated) versus No comparison baseline on Task Success Rate. | p. 5 ✓ “The 100% success rate on the Renew Listing task also indicates that the agent can effectively distinguish the correct item from the 100 listings stored in the Listings Information Memory based on a user’s natural language description.” |
| E4 | T2 | T1 vs C | O2 | full sample |  | other |  | Figure 3 | In Automated Evaluation - Renew Listing, FaMA (Automated) versus No comparison baseline on Task Optimality Rate. | p. 5 ✓ “Among these successful multi-step tasks, more than 84% were completed in the optimal number of steps.” |
| E5 | T3 | T1 vs C | O1 | full sample |  | other |  | Figure 3 | In Automated Evaluation - Bulk Messages Reply, FaMA (Automated) versus No comparison baseline on Task Success Rate. | p. 5 ✓ “The overall failure rate across these complex tasks remained below 2%.” |
| E6 | T3 | T1 vs C | O2 | full sample |  | other |  | Figure 3 | In Automated Evaluation - Bulk Messages Reply, FaMA (Automated) versus No comparison baseline on Task Optimality Rate. | p. 5 ✓ “Task success and optimality rates for the automated evaluation of FaMA on representative tasks.” |
| E7 | T4 | T2 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Table 1 | In Human Evaluation - Bulk Messaging, FaMA (Human) versus Manual on Interaction Time. | p. 5 ✓ “This experiment aims to quantify the efficiency gains offered by FaMA for these types of workflows.” |
| E8 | T5 | T2 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Table 1 | In Human Evaluation - Filtered Inventory Search, FaMA (Human) versus Manual on Interaction Time. | p. 5 ✓ “The results of this analysis are presented in Table 1.” |

## b. The exhibits as printed

### Table 1 (p. 5) — Comparison of the interaction time to complete a task using FaMA versus manual operation on the Marketplace app on a mobile device.

Cells found on the page: 6/6 (table_cells).

| Task | FaMA | Manual | Speedup |
|---|---|---|---|
| Bulk Messages Reply | 25 sec | 50 sec | 2x |
| Inventory Search | 15 sec | 25 sec | 1.66x |

### Figure 1 (p. 2) — Architecture of FaMA.

Architecture diagram illustrating system components such as Llama 4, Maverick LLM, Memory, and Tools.

### Figure 2 (p. 3) — The user tells the FaMA which listing to act on by describing the item for sale. The LLM’s reasoning process, a sequence of thought-action-observation steps, is saved to a scratchpad shown on the right of the figure.

UI and system reasoning flowchart displaying a multi-turn conversation and scratchpad memory logic.

### Figure 3 (p. 5) — Task success and optimality rates for the automated evaluation of FaMA on representative tasks. The overall success rate is 98% or higher and the optimality rate is above 84%.

Bar chart showing Failed, Suboptimal, and Optimal completion rates for three representative tasks.

| label | value |
|---|---|
| X-axis tick | 0% |
| X-axis tick | 25% |
| X-axis tick | 50% |
| X-axis tick | 75% |
| X-axis tick | 100% |
| Search Inventory Suboptimal | 2% |
| Search Inventory Optimal | 98% |
| Renew Listing Suboptimal | 16% |
| Renew Listing Optimal | 84% |
| Bulk Messages Reply Failed | 2% |
| Bulk Messages Reply Suboptimal | 13% |
| Bulk Messages Reply Optimal | 85% |

Numbers found on the page: 12/12.

### Numbers stated in the text

- p. 1 ✓ “We evaluate the agent’s reliability and reasoning capabilities through an automated framework that shows a 98% task success rate.” — Automated framework task success rate
- p. 1 ✓ “We also quantify its real-world efficiency gains through an interaction timing study, which confirms up to a 2x speedup in task completion time.” — Speedup in task completion time
- p. 4 ✓ “The evaluation was conducted on a synthetic dataset of 100 diverse marketplace listings (including electronics, vehicles, toys, and furniture) that we pre-generated using an LLM.” — Number of items in the synthetic dataset of listings
- p. 5 ✓ “For each of the 100 listings in our dataset, the simulator was assigned a set of representative tasks, such as renewing an existing item to improve its visibility, searching the inventory for an item on the marketplace, and performing a bulk reply to multiple inquiries about a listing.” — Number of listings evaluated by the user simulator
- p. 5 ✓ “Our primary metric is the Task Success Rate, defined as the percentage of tasks completed within a 5-step limit.” — Definition of the step limit for a successful task
- p. 5 ✓ “A task is marked as a failure if it is not completed within 5 interactive steps.” — Step limit for task failure
- p. 5 ✓ “For the single-step Inventory Search task, the agent achieved a 98% success rate, with 100% of successful attempts completed in the optimal single step.” — Performance rates for the Inventory Search task
- p. 5 ✓ “For the more complex, multi-step tasks of Renew Listing and Bulk Reply, FaMA also performed robustly, achieving a success rate of over 96%.” — Success rate for complex, multi-step tasks
- p. 5 ✓ “Among these successful multi-step tasks, more than 84% were completed in the optimal number of steps.” — Optimality rate for successful multi-step tasks
- p. 5 ✓ “The overall failure rate across these complex tasks remained below 2%.” — Failure rate for complex tasks
- p. 5 ✓ “The 100% success rate on the Renew Listing task also indicates that the agent can effectively distinguish the correct item from the 100 listings stored in the Listings Information Memory based on a user’s natural language description.” — Success rate and item storage quantity for Renew Listing evaluations
- p. 5 ✓ “The two evaluated tasks were: (1) Bulk Messaging, defined as sending a reply to five unread inquiries for a single listing, and (2) Filtered Inventory Search, defined as searching for an item with three specific filters applied (e.g., condition, price, and location).” — Number of unread inquiries and search filters applied in evaluated tasks
- p. 6 ✓ “Our experiments show that FMA is highly effective, achieving a 98% success rate in complex, automated evaluations and enabling up to a 2x speedup in common user workflows compared to manual operation.” — Overall automated evaluation success rate and workflow speedup

## c. The estimates mapped to the estimands

### E1 — In Automated Evaluation - Inventory Search, FaMA (Automated) versus No comparison baseline on Task Success Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_text | main | text | Automated evaluation of task success rate |  |  |  |  | 98 |  |  | 98% | 98 | other | percent |  |  |  |  |  |  | p. 5 ✓ “For the single-step Inventory Search task, the agent achieved a 98% success rate, with 100% of successful attempts completed in the optimal single step.” |  |

*Why E1_text is the main estimate:* Main result for success rate on this task.

### E2 — In Automated Evaluation - Inventory Search, FaMA (Automated) versus No comparison baseline on Task Optimality Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_fig3 | main | Figure 3, col Optimal, row Search Inventory | Automated evaluation of task optimality rate |  |  |  |  | 98 |  |  | 98% | 98 | other | percent |  |  |  |  |  |  | p. 5 ✓ “Search Inventory Optimal: 98%” |  |

*Why E2_fig3 is the main estimate:* Main result for optimality rate on this task.

### E3 — In Automated Evaluation - Renew Listing, FaMA (Automated) versus No comparison baseline on Task Success Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_text | main | text | Automated evaluation of task success rate |  |  |  |  | 100 |  |  | 100% | 100 | other | percent |  |  |  |  |  |  | p. 5 ✓ “The 100% success rate on the Renew Listing task also indicates that the agent can effectively distinguish the correct item from the 100 listings stored in the Listings Information Memory based on a user’s natural language description.” |  |

*Why E3_text is the main estimate:* Main result for success rate on this task.

### E4 — In Automated Evaluation - Renew Listing, FaMA (Automated) versus No comparison baseline on Task Optimality Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_fig3 | main | Figure 3, col Optimal, row Renew Listing | Automated evaluation of task optimality rate |  |  |  |  | 84 |  |  | 84% | 84 | other | percent |  |  |  |  |  |  | p. 5 ✓ “Renew Listing Optimal: 84%” |  |

*Why E4_fig3 is the main estimate:* Main result for optimality rate on this task.

### E5 — In Automated Evaluation - Bulk Messages Reply, FaMA (Automated) versus No comparison baseline on Task Success Rate.

*No estimate mapped.*

### E6 — In Automated Evaluation - Bulk Messages Reply, FaMA (Automated) versus No comparison baseline on Task Optimality Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_fig3 | main | Figure 3, col Optimal, row Bulk Messages Reply | Automated evaluation of task optimality rate |  |  |  |  | 85 |  |  | 85% | 85 | other | percent |  |  |  |  |  |  | p. 5 ✓ “Bulk Messages Reply Optimal: 85%” |  |

*Why E6_fig3 is the main estimate:* Main result for optimality rate on this task.

### E7 — In Human Evaluation - Bulk Messaging, FaMA (Human) versus Manual on Interaction Time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_tab1 | main | Table 1, col Speedup, row Bulk Messages Reply | Interaction time comparison |  | 50 |  |  | 25 |  |  | 2x | 2 | ratio | Speedup |  |  |  |  |  |  | p. 5 ✓ “Bulk Messages Reply \| 25 sec \| 50 sec \| 2x” | p. 1 ✓ “We also quantify its real-world efficiency gains through an interaction timing study, which confirms up to a 2x speedup in task completion time.” |

*Why E7_tab1 is the main estimate:* Main result for human evaluation timing on this task.

### E8 — In Human Evaluation - Filtered Inventory Search, FaMA (Human) versus Manual on Interaction Time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_tab1 | main | Table 1, col Speedup, row Inventory Search | Interaction time comparison |  | 25 |  |  | 15 |  |  | 1.66x | 1.66 | ratio | Speedup |  |  |  |  |  |  | p. 5 ✓ “Inventory Search \| 15 sec \| 25 sec \| 1.66x” |  |

*Why E8_tab1 is the main estimate:* Main result for human evaluation timing on this task.

### Estimands without a number

- E5: Figure 3 plots Failed and Suboptimal components but does not provide a single overall Success Rate number for Bulk Messages Reply, and the text only mentions a general success rate of over 96% for multi-step tasks without giving the specific number for this task.

### Effect estimates in the exhibits that belong to no estimand

- Figure 3, Search Inventory Suboptimal: Task Suboptimal Rate for Inventory Search
- Figure 3, Renew Listing Suboptimal: Task Suboptimal Rate for Renew Listing
- Figure 3, Bulk Messages Reply Failed: Task Failure Rate for Bulk Messages Reply
- Figure 3, Bulk Messages Reply Suboptimal: Task Suboptimal Rate for Bulk Messages Reply

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "quasi_experiment" (p. 5 ✓) |
| identification_strategy | "other" [proposed: comparative timing analysis] (p. 5 ✓) |
| experimental_design | "within_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | -1 (p. 5 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 5 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The human evaluation is a small informal comparative timing analysis conducted by the authors as experienced users." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Inventory Search" |
| task_label | "finding_information" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Automated evaluation task with no human participants." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No comparison baseline" |
| is_baseline | true |
| control_type | "none" (p. 4 ✓) |
| sample_population | "synthetic dataset of 100 diverse marketplace listings" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "No comparison" (p. 4 ✓) |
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
| arm_label | "FaMA (Automated)" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "LLM-based user simulator" (p. 4 ✓) |
| sample_population_type | "ai_alone" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 100 (p. 5 ✓) |
| arm_description | "FaMA interacting with an LLM-based user simulator" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Llama-4-Maverick-17B-128E-Instruct" (p. 5 ✓) |
| ai_role | "ai_only" (p. 4 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | true (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Renew Listing" |
| task_label | "other" [proposed: listing management] (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Automated evaluation task with no human participants." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No comparison baseline" |
| is_baseline | true |
| control_type | "none" (p. 4 ✓) |
| sample_population | "synthetic dataset of 100 diverse marketplace listings" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "No comparison" (p. 4 ✓) |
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
| arm_label | "FaMA (Automated)" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "LLM-based user simulator" (p. 4 ✓) |
| sample_population_type | "ai_alone" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 100 (p. 5 ✓) |
| arm_description | "FaMA interacting with an LLM-based user simulator" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Llama-4-Maverick-17B-128E-Instruct" (p. 5 ✓) |
| ai_role | "ai_only" (p. 4 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | true (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Bulk Messages Reply" |
| task_label | "customer_interaction" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Automated evaluation task with no human participants." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No comparison baseline" |
| is_baseline | true |
| control_type | "none" (p. 4 ✓) |
| sample_population | "synthetic dataset of 100 diverse marketplace listings" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "No comparison" (p. 4 ✓) |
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
| arm_label | "FaMA (Automated)" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "LLM-based user simulator" (p. 4 ✓) |
| sample_population_type | "ai_alone" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 100 (p. 5 ✓) |
| arm_description | "FaMA interacting with an LLM-based user simulator" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Llama-4-Maverick-17B-128E-Instruct" (p. 5 ✓) |
| ai_role | "ai_only" (p. 4 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | true (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Bulk Messaging" |
| task_label | "customer_interaction" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Small scale informal task for timing analysis." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Manual" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "experienced users of the Facebook Marketplace" (p. 5 ✓) |
| sample_population_type | "general_population" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "manual operation on the Marketplace app on a mobile device" (p. 5 ✓) |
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
| arm_label | "FaMA (Human)" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "experienced users of the Facebook Marketplace" (p. 5 ✓) |
| sample_population_type | "general_population" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 1 ✓) |
| arm_description | "conversationally using FaMA" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "Llama-4-Maverick-17B-128E-Instruct" (p. 2 ✓) |
| ai_role | "ai_acts_human_oversees" (p. 3 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | true (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Filtered Inventory Search" |
| task_label | "finding_information" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Small scale informal task for timing analysis." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Manual" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "experienced users of the Facebook Marketplace" (p. 5 ✓) |
| sample_population_type | "general_population" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "manual operation on the Marketplace app on a mobile device" (p. 5 ✓) |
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
| arm_label | "FaMA (Human)" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "experienced users of the Facebook Marketplace" (p. 5 ✓) |
| sample_population_type | "general_population" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 1 ✓) |
| arm_description | "conversationally using FaMA" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "Llama-4-Maverick-17B-128E-Instruct" (p. 2 ✓) |
| ai_role | "ai_acts_human_oversees" (p. 3 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | true (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

5 task(s), 10 arm(s), 14 result row(s) (7 reference-arm rows, 14 marked main). Quotes found: 175/175.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Task Success Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Task Success Rate | full sample |  | main | ✓ |  | 98 |  | 98% |  |  | text |
| T1 | C |  | Task Optimality Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 3, col Optimal, row Search Inventory |
| T1 | T1 | C | Task Optimality Rate | full sample |  | main | ✓ |  | 98 |  | 98% |  |  | Figure 3, col Optimal, row Search Inventory |
| T2 | C |  | Task Success Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Task Success Rate | full sample |  | main | ✓ |  | 100 |  | 100% |  |  | text |
| T2 | C |  | Task Optimality Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 3, col Optimal, row Renew Listing |
| T2 | T1 | C | Task Optimality Rate | full sample |  | main | ✓ |  | 84 |  | 84% |  |  | Figure 3, col Optimal, row Renew Listing |
| T3 | C |  | Task Optimality Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 3, col Optimal, row Bulk Messages Reply |
| T3 | T1 | C | Task Optimality Rate | full sample |  | main | ✓ |  | 85 |  | 85% |  |  | Figure 3, col Optimal, row Bulk Messages Reply |
| T4 | C2 |  | Interaction Time | full sample |  | reference | ✓ |  | 50 |  |  |  |  | Table 1, col Speedup, row Bulk Messages Reply |
| T4 | T2 | C2 | Interaction Time | full sample |  | main | ✓ |  | 25 |  | 2x |  |  | Table 1, col Speedup, row Bulk Messages Reply |
| T5 | C2 |  | Interaction Time | full sample |  | reference | ✓ |  | 25 |  |  |  |  | Table 1, col Speedup, row Inventory Search |
| T5 | T2 | C2 | Interaction Time | full sample |  | main | ✓ |  | 15 |  | 1.66x |  |  | Table 1, col Speedup, row Inventory Search |

### Checks: 1 failing, 3 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = -1 does not appear in its quote
- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “FaMA” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “Manual” of Table 1 is never cited although the panel is in use
- **warn** `estimates[E1_text]` duplicate_numbers_across_estimands: the same numbers (effect_value = 98, mean_treat = 98) under estimands E1, E2: E1_text, E2_fig3

## Stability across runs (primary vs r2)

- tasks: 5 of 5 aligned (5 in r2); arms 4 of 4; outcomes 3 of 3
- estimands: 8 in both runs, 0 only here, 0 only in r2
- estimates: 7 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 20/20, arms 80/80
- design cells over 0 runs and the primary: 112 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.identification_strategy`: 'pre_post' by 2 of 3 readings; also other (1)
- `study.sample_size`: -1 by 2 of 3 readings; also 100 (1)
