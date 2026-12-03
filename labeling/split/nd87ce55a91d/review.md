# Split extraction, a trial — Research on a Mental Health Service System Based on an Improved RAG Algorithm (nd87ce55a91d)

Four passes run 2026-12-03 01:03 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 67,423 input and 52,737 output tokens, about $0.77. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Simulation QA test | Evaluation of different RAG retrieval configurations using a custom-built test set of 2,000 expert-labeled mental health Q&A pairs. | Custom-built mental health QA test set (2,000 Q&A pairs) | p. 5 ✓ “This test set contains 2,000 expert-labeled Q&A pairs specifically designed to assess the system's performance in complex and high-risk scenarios.” |
| T2 | Real-world deployment | Six months of real online business deployment of the dual-tier AI and human expert system, measuring expert efficiency, cost, and user adoption. | System users and cooperating mental health experts | p. 6 ✓ “After six months of operation, real online business data was collected and analyzed, which fully validated the significant value of the system in practical applications.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | Baseline RAG | Baseline RAG utilizing single-path retrieval (either dense or sparse). | Mental health Q&A test set | 2000 | p. 5 ✓ “This test set contains 2,000 expert-labeled Q&A pairs specifically designed to assess the system's performance in complex and high-risk scenarios.” | p. 3 ✓ “To establish a performance baseline, two retrieval approaches were implemented: sparse retrieval based on ES keywords and dense retrieval using BGE vectors.” |
| T1 | T1 |  |  | Hybrid Retrieval | Parallel execution of sparse and dense retrieval, integrating their complementary signals. | Mental health Q&A test set | 2000 | p. 5 ✓ “This test set contains 2,000 expert-labeled Q&A pairs specifically designed to assess the system's performance in complex and high-risk scenarios.” | p. 3 ✓ “Building on this, the system introduced a hybrid retrieval architecture, executing both sparse and dense retrieval in parallel and integrating the complementary signals” |
| T2 | T1 |  |  | Domain-Augmented RAG | Hybrid retrieval with tokenization optimization, dynamic weight adjustment based on recency/authority, and a final re-ranking model. | Mental health Q&A test set | 2000 | p. 5 ✓ “This test set contains 2,000 expert-labeled Q&A pairs specifically designed to assess the system's performance in complex and high-risk scenarios.” | p. 3 ✓ “To further meet the stringent safety and accuracy requirements of clinical environments, the system implemented deep domain-adaptive optimization on top of the hybrid retrieval.” |
| C2 | T2 | yes | no_ai_prior | Experts before system | Traditional practice of cooperating mental health experts handling cases without the AI system. | Cooperating mental health experts |  |  | p. 6 ✓ “After integrating the system, the average number of cases handled per day by cooperating mental health experts increased from 20 to 60” |
| C3 | T2 | yes | external_norm | Market baseline | Market baseline cost for an effective mental health consultation. | Market average |  |  | p. 6 ✓ “By handling a large number of routine issues through AI, the average cost per effective consultation was reduced from approximately 200 RMB in the market to 40 RMB” |
| C4 | T2 | yes | none | No comparison | Descriptive baseline for single arm outcomes with no formal comparison. | System users |  |  | p. 6 ✓ “The system has been running stably for 6 months with zero incidents, and thousands of high-risk scenarios were promptly transferred for human expert intervention” |
| T3 | T2 |  |  | Deployed System | Use of the AI-driven dual-layer system (Xiao Yue Zhi Xin) for screening, preliminary responses, and expert handoff. | System users and cooperating mental health experts |  |  | p. 5 ✓ “The core operational model of this system is a dual-tier service model where AI and human experts collaborate, designed to maximize service efficiency” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_recall | Recall@5 | % | up | performance | pass_rate | productivity_quality | output | Proportion of correct answers within the top 5 knowledge segments retrieved. | p. 5 ✓ “Top-5 Recall Accuracy (Recall@5): This metric indicates the proportion of correct answers within the top 5 knowledge segments retrieved by the system.” |
| O_halluc | Hallucination rate | % | down | performance | error_count | productivity_quality | output | Frequency of generated responses containing fabricated facts, detected against the knowledge source. | p. 5 ✓ “Hallucination Rate: Measures the frequency at which the LLM generates responses that fabricate facts not provided by the knowledge source.” |
| O_time | Avg. Response time | seconds | down | performance | duration | productivity_time | output | Average time taken by the system to return a response to a user request. | p. 5 ✓ “Average Response Time: Measures the system's real-time performance, with the target being under 2 seconds to ensure a good user experience [39].” |
| O_cases | Average cases handled per expert per day | cases | up | performance | throughput | productivity_time | worker | Total number of cases handled per day divided by the number of experts. | p. 5 ✓ “Average Cases Handled Per Expert Per Day: Measures the system's impact on improving expert work efficiency, which has been validated in similar intelligent healthcare systems [40].” |
| O_cost | Average cost per consultation | RMB | down | performance | other | other | output | Calculated financial cost per effective consultation via operational data tracking. | p. 6 ✓ “By handling a large number of routine issues through AI, the average cost per effective consultation was reduced from approximately 200 RMB in the market to 40 RMB (calculated from the 80% cost reduction in AICA-P11), cutting costs by 80%.” |
| O_nps | User satisfaction (NPS) | score | up | subjective |  | secondary_outcome | recipient | Net Promoter Score (NPS) collected from users. | p. 6 ✓ “User Satisfaction: Measured through the Net Promoter Score (NPS), with the target being an NPS score above 70, indicating a very high level of user recommendation willingness [41].” |
| O_usage | Monthly service usage | users | up | behaviour |  | adoption_usage | recipient | Operational logs of active users accessing the service per month. | p. 6 ✓ “The system quickly gained user recognition, with monthly service usage consistently exceeding 30,000+ users (AICA-P11).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_recall | full sample |  | ai_variant |  | TABLE I. | In Simulation QA test, Hybrid Retrieval versus Baseline RAG on Recall@5, for full sample. | p. 6 ✓ “After introducing hybrid retrieval, the recall rate significantly improved to 95.84%, demonstrating the effectiveness of integrating multiple signals.” |
| E2 | T1 | T1 vs C | O_halluc | full sample |  | ai_variant |  | TABLE I. | In Simulation QA test, Hybrid Retrieval versus Baseline RAG on Hallucination rate, for full sample. | p. 6 ✓ “The experimental results, summarized in TABLE I, clearly demonstrate the significant improvements brought by each optimization step.” |
| E3 | T1 | T1 vs C | O_time | full sample |  | ai_variant |  | TABLE I. | In Simulation QA test, Hybrid Retrieval versus Baseline RAG on Avg. Response time, for full sample. | p. 6 ✓ “The experimental results, summarized in TABLE I, clearly demonstrate the significant improvements brought by each optimization step.” |
| E4 | T1 | T2 vs C | O_recall | full sample |  | ai_variant |  | TABLE I. | In Simulation QA test, Domain-Augmented RAG versus Baseline RAG on Recall@5, for full sample. | p. 6 ✓ “The final domain-enhanced RAG, through tokenization optimization, dynamic weighting, and the re-ranking model, elevated the recall accuracy to an excellent 99.35%.” |
| E5 | T1 | T2 vs C | O_halluc | full sample |  | ai_variant |  | TABLE I. | In Simulation QA test, Domain-Augmented RAG versus Baseline RAG on Hallucination rate, for full sample. | p. 6 ✓ “Additionally, the hallucination rate approached zero due to strict knowledge anchoring, while the response time remained within an acceptable range for users.” |
| E6 | T1 | T2 vs C | O_time | full sample |  | ai_variant |  | TABLE I. | In Simulation QA test, Domain-Augmented RAG versus Baseline RAG on Avg. Response time, for full sample. | p. 6 ✓ “Additionally, the hallucination rate approached zero due to strict knowledge anchoring, while the response time remained within an acceptable range for users.” |
| E7 | T2 | T3 vs C2 | O_cases | full sample |  | pre_vs_post |  |  | In Real-world deployment, Deployed System versus Experts before system on Average cases handled per expert per day, for full sample. | p. 6 ✓ “After integrating the system, the average number of cases handled per day by cooperating mental health experts increased from 20 to 60” |
| E8 | T2 | T3 vs C3 | O_cost | full sample |  | vs_benchmark |  |  | In Real-world deployment, Deployed System versus Market baseline on Average cost per consultation, for full sample. | p. 6 ✓ “By handling a large number of routine issues through AI, the average cost per effective consultation was reduced from approximately 200 RMB in the market to 40 RMB” |
| E9 | T2 | T3 vs C4 | O_nps | full sample |  | other |  |  | In Real-world deployment, Deployed System versus No comparison on User satisfaction (NPS), for full sample. | p. 6 ✓ “User satisfaction (NPS) remained above 75, far surpassing the expected target, indicating a high level of user trust and willingness to recommend this new service model.” |
| E10 | T2 | T3 vs C4 | O_usage | full sample |  | other |  |  | In Real-world deployment, Deployed System versus No comparison on Monthly service usage, for full sample. | p. 6 ✓ “The system quickly gained user recognition, with monthly service usage consistently exceeding 30,000+ users (AICA-P11).” |

## b. The exhibits as printed

### TABLE I. (p. 6) — RESULTS OF DIFFERENT RETRIEVAL CONFIGURATIONS

Cells found on the page: 6/6 (table_cells).

| Phase | Recall@5 | Hallucination Rate | Avg.Response Time |
|---|---|---|---|
| Baseline RAG | 79.31% | Uncontrolled | ~1.8s |
| Hybrid Retrieval | 95.84% | Partially Controlled | ~2.1s |
| Domain-Augmented RAG | 99.35% | Strictly Controlled | ~2.0s |

### Fig. 1. (p. 2) — Advantage Radar Chart

A radar chart summarizing advantages. No numbers are printed.

### Fig. 2. (p. 3) — Three stage progressive RAG optimization flowchart

A flowchart outlining RAG optimization phases. No printed numbers in the caption.

### Fig. 3. (p. 4) — System Architecture Diagram

A diagram of the system's layered architecture. No numbers are printed.

### Numbers stated in the text

- p. 1 ✓ “In China alone, there are approximately 95 million individuals suffering from depression, with over 280,000 suicides annually [1].” — Number of individuals with depression and suicides annually in China.
- p. 2 ✓ “Target pricing ≤20% of tr aditional counseling; our operations show >80% cost reduction.” — Target pricing compared to traditional counseling and observed cost reduction.
- p. 2 ✓ “Two requirements: crisis detection accuracy >95% (e.g., CA+ enhances safety in crisis scenarios [12]); and zero hallucination, enforced by grounding outputs in audited, authoritative knowledge bases.” — Crisis detection accuracy requirement.
- p. 2 ✓ “Our system serves >30,000 users monthly, evidencing robust capacity and headroom for growth.” — Number of users served monthly by the system.
- p. 2 ✓ “Cons: rigid interaction, poor generalization beyond scripts, low personalization; overall accuracy typically <60%, yielding suboptimal user experience.” — Overall accuracy typically yielded by rule-driven systems.
- p. 2 ✓ “However, baseline RAG on counseling corpora often yields Top-k recall accuracy <70%.” — Baseline RAG Top-k recall accuracy on counseling corpora.
- p. 3 ✓ “Baseline experiments confirm that in medical Q&A scenarios, the Top -5 recall accuracy from a single path often falls below 70%, limiting its applicability in high-risk mental health interventions.” — Top-5 recall accuracy from a single path in baseline experiments.
- p. 3 ✓ “Experimental results showed that the Top- 5 recall accuracy for these single -path methods were 63.25% and 60.31%, respectively (referencing AICA-P17), which are insufficient for high-reliability scenarios.” — Top-5 recall accuracy for single-path methods in experiments.
- p. 3 ✓ “This approach resulted in a Top -5 recall accuracy of 94.28% in the experiment (AICA -P17, “Multi- path Retrieval and Re -ranking 1”), significantly outperforming the single -path methods and meeting the clinical usability threshold.” — Top-5 recall accuracy of the hybrid retrieval approach.
- p. 3 ✓ “In the final experiment (AICA -P17, “ Multi-path Retrieval and Re- ranking 3” ), this optimization strategy raised the Top-5 recall accuracy to 99.35%, with a generation accuracy of 88.23%, fully meeting the design goals for high safety and zero hallucination.” — Top-5 recall accuracy and generation accuracy achieved in the final experiment.
- p. 4 ✓ “First, the mental health knowledge base, which contains over 50,000 anonymized psychological Q&A data covering typical psychological scenarios such as anxiety, depression, and interpersonal conflicts, providing rich semantic support for upper -layer intelligent components.” — Number of anonymized psychological Q&A data in the mental health knowledge base.
- p. 4 ✓ “The AI digital agent module can automatically handle around 70% of routine psychological responses, such as emotional regul ation advice and explanations for common psychological issues, effectively alleviating the workload of human experts.” — Percentage of routine psychological responses handled automatically by the AI digital agent.
- p. 4 ✓ “For more complex and high- risk user scenarios, the system is equipped with an expert assistance panel, which displays real -time user profile metrics, including emotion heatmaps, stress source identification, and suicide risk scores (0–100).” — Range for suicide risk scores.
- p. 4 ✓ “To ensure the system’s availability and scalability under high concurrency, the project is deployed on the Tencent Cloud TKE platform, utilizing a containerized cluster architecture to handle a peak QPS of 2000.” — Peak QPS handled by the containerized cluster architecture.
- p. 5 ✓ “Instant Response: The AI digital agent serves as the user's first point of contact, ensuring an average response time of less th an 2 seconds, providing immediate and uninterrupted support.” — Average response time ensured by the AI digital agent.
- p. 5 ✓ “According to the system's operational data (AICA -P11), this model has increased the overall efficiency of human experts by over 200%, allowing experts to focus their energy on the most critical communication and intervention tasks.” — Increase in overall efficiency of human experts.
- p. 5 ✓ “This test set contains 2,000 expert -labeled Q&A pairs specifically designed to assess the system's performance in complex and high-risk scenarios.” — Number of expert-labeled Q&A pairs in the custom-built test set.
- p. 5 ✓ “This metric indicates the proportion of correct answers within the top 5 knowledge segments retrieved by the system.” — Number of retrieved knowledge segments considered for the recall accuracy metric.
- p. 5 ✓ “Average Response Time: Measures the system's real-time performance, with the target being under 2 seconds to ensure a good user experience [39].” — Target average response time.
- p. 5 ✓ “User Satisfaction: Measured through the Net Promoter Score (NPS), with the target being an NPS score above 70, indicating a very high level of user recommendation willingness [41].” — Target Net Promoter Score (NPS) for user satisfaction.
- p. 6 ✓ “The baseline RAG recall rate (Top -5 of single -path vector retrieval in AICA -P17 was 79.31%) fell short of clinical application requirements, with an uncontrollable hallucination rate.” — Baseline RAG Top-5 recall rate.
- p. 6 ✓ “After introducing hybrid retrieval, the recall rate s ignificantly improved to 95.84%, demonstrating the effectiveness of integrating multiple signals.” — Recall rate after the introduction of hybrid retrieval.
- p. 6 ✓ “The final domain-enhanced RAG, through tokenization optimization, dynamic weighting, and the re -ranking model, elevated the recall accuracy to an excellent 99 .35%.” — Recall accuracy after applying final domain-enhanced RAG optimization.
- p. 6 ✓ “The system quickly gained user recognition, with monthly service usage consistently exceeding 30,000+ users (AICA-P11).” — Number of monthly users.
- p. 6 ✓ “User satisfaction (NPS) remained above 75, far surpassing the expected target, indicating a high level of user trust and willingness to recommend this new service model.” — Sustained user satisfaction (NPS) score.
- p. 6 ✓ “After integrating the system, the average number of cases handled per day by cooperating mental health experts increased from 20 to 60 (calculated from the 200% efficiency increase in AICA -P11), boosting expert efficiency by 200%.” — Average number of cases handled per day by experts before and after integration, and percentage efficiency boost.
- p. 6 ✓ “By handling a large number of routine issues through AI, the average cost per effective consultation was reduced from approximately 200 RMB in the market to 40 RMB (calculated from the 80% cost reduction in AICA -P11), cutting costs by 80%.” — Average cost reduction per effective consultation.
- p. 6 ✓ “Through a three-stage progressive RAG optimization and expert collaboration mechanism, the system achieved a professional knowledge Top- 5 recall rate of 99.35% on a custom -built complex test set, laying the foundation for clinically safe applications.” — Professional knowledge Top-5 recall rate achieved by the optimized system.
- p. 6 ✓ “The system has been running stably for 6 months with zero incidents, and thousands of high- risk scenarios were promptly transfer red for human expert intervention, validating the robustness of the safety framework.” — Months of stable running and number of incidents recorded.
- p. 6 ✓ “Additionally, the system reduced the cost per service by 80%, significantly improved expert efficiency, and achieved both accessibility and depth, forming a sustainable b usiness and social model.” — Percentage reduction in cost per service.

## c. The estimates mapped to the estimands

### E1 — In Simulation QA test, Hybrid Retrieval versus Baseline RAG on Recall@5, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | TABLE I., col Recall@5, row Hybrid Retrieval | Comparison of hybrid retrieval against baseline RAG |  | 79.31 |  |  | 95.84 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Hybrid Retrieval \| 95.84% \| Partially Controlled \| ~2.1s” | p. 6 ✓ “After introducing hybrid retrieval, the recall rate s ignificantly improved to 95.84%, demonstrating the effectiveness of integrating multiple signals.” |

*Why E1_1 is the main estimate:* Table I provides the primary experimental results for retrieval configurations.

### E2 — In Simulation QA test, Hybrid Retrieval versus Baseline RAG on Hallucination rate, for full sample.

*No estimate mapped.*

### E3 — In Simulation QA test, Hybrid Retrieval versus Baseline RAG on Avg. Response time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | TABLE I., col Avg.Response Time, row Hybrid Retrieval | Comparison of hybrid retrieval against baseline RAG |  | 1.8 |  |  | 2.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Hybrid Retrieval \| 95.84% \| Partially Controlled \| ~2.1s” |  |

*Why E3_1 is the main estimate:* Table I provides the primary experimental results for retrieval configurations.

### E4 — In Simulation QA test, Domain-Augmented RAG versus Baseline RAG on Recall@5, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | TABLE I., col Recall@5, row Domain-Augmented RAG | Comparison of domain-augmented RAG against baseline RAG |  | 79.31 |  |  | 99.35 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Domain-Augmented RAG \| 99.35% \| Strictly Controlled \| ~2.0s” | p. 6 ✓ “The final domain-enhanced RAG, through tokenization optimization, dynamic weighting, and the re -ranking model, elevated the recall accuracy to an excellent 99 .35%.” |

*Why E4_1 is the main estimate:* Table I provides the primary experimental results for retrieval configurations.

### E5 — In Simulation QA test, Domain-Augmented RAG versus Baseline RAG on Hallucination rate, for full sample.

*No estimate mapped.*

### E6 — In Simulation QA test, Domain-Augmented RAG versus Baseline RAG on Avg. Response time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | TABLE I., col Avg.Response Time, row Domain-Augmented RAG | Comparison of domain-augmented RAG against baseline RAG |  | 1.8 |  |  | 2.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Domain-Augmented RAG \| 99.35% \| Strictly Controlled \| ~2.0s” |  |

*Why E6_1 is the main estimate:* Table I provides the primary experimental results for retrieval configurations.

### E7 — In Real-world deployment, Deployed System versus Experts before system on Average cases handled per expert per day, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | text | Real-world deployment comparison of cases handled pre and post integration |  | 20 |  |  | 60 |  |  | 200% | 200 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “After integrating the system, the average number of cases handled per day by cooperating mental health experts increased from 20 to 60 (calculated from the 200% efficiency increase in AICA -P11), boosting expert efficiency by 200%.” |  |

*Why E7_1 is the main estimate:* This is the only quantitative estimate of the effect on expert cases handled.

### E8 — In Real-world deployment, Deployed System versus Market baseline on Average cost per consultation, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | text | Real-world deployment vs market baseline for cost per consultation |  | 200 |  |  | 40 |  |  | 80% | 80 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “By handling a large number of routine issues through AI, the average cost per effective consultation was reduced from approximately 200 RMB in the market to 40 RMB (calculated from the 80% cost reduction in AICA -P11), cutting costs by 80%.” |  |

*Why E8_1 is the main estimate:* This is the only quantitative estimate of the cost reduction.

### E9 — In Real-world deployment, Deployed System versus No comparison on User satisfaction (NPS), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | text | Descriptive report of user satisfaction |  |  |  |  | 75 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “User satisfaction (NPS) remained above 75, far surpassing the expected target, indicating a high level of user trust and willingness to recommend this new service model.” |  |

*Why E9_1 is the main estimate:* This is the main report of user satisfaction during deployment.

### E10 — In Real-world deployment, Deployed System versus No comparison on Monthly service usage, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | text | Descriptive report of monthly service usage |  |  |  |  | 30000 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “The system quickly gained user recognition, with monthly service usage consistently exceeding 30,000+ users (AICA-P11).” |  |

*Why E10_1 is the main estimate:* This is the main report of user adoption.

### Estimands without a number

- E2: The hallucination rate is described qualitatively ('Uncontrolled', 'Partially Controlled') in Table I, but no numerical value is printed.
- E5: The hallucination rate is described qualitatively ('Strictly Controlled') in Table I, but no numerical value is printed.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 6 ✓) |
| research_design | "quasi_experiment" (p. 6 ✓) |
| identification_strategy | "pre_post" (p. 6 ✓) |
| experimental_design | "within_person" (p. 6 ✓) |
| unit_of_analysis | "individual" (p. 6 ✓) |
| data_source | ["private_admin_data"] (p. 6 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | -1 (p. 6 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 6 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 6 ✓) |
| study_notes | "The paper includes an AI-only benchmarking task (T1) and a real-world pre/post deployment evaluation (T2). Total sample size of the human experts is not explicitly stated." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Evaluation of different RAG retrieval configurations" |
| task_label | null |
| soc_major_group | "29" (p. 4 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "This is an AI-only task where the system evaluates different RAG retrieval algorithms on a custom QA dataset. No humans performed the task." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Baseline RAG" |
| is_baseline | true |
| control_type | "other_ai" (p. 3 ✓) |
| sample_population | "Mental health QA test set" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 2000 (p. 5 ✓) |
| arm_description | "Baseline RAG utilizing single-path retrieval (either dense or sparse)." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "Baseline RAG" (p. 6 ✓) |
| ai_role | "ai_only" (p. 6 ✓) |
| ai_use_required | "required" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Hybrid Retrieval" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "Mental health QA test set" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 2000 (p. 5 ✓) |
| arm_description | "Parallel execution of sparse and dense retrieval, integrating their complementary signals." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "Hybrid Retrieval RAG" (p. 6 ✓) |
| ai_role | "ai_only" (p. 6 ✓) |
| ai_use_required | "required" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Domain-Augmented RAG" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "Mental health QA test set" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 2000 (p. 5 ✓) |
| arm_description | "Hybrid retrieval with tokenization optimization, dynamic weight adjustment based on recency/authority, and a final re-ranking model." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "Domain-Augmented RAG" (p. 6 ✓) |
| ai_role | "ai_only" (p. 6 ✓) |
| ai_use_required | "required" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Real-world online business deployment" |
| task_label | "customer_interaction" (p. 5 ✗) |
| soc_major_group | "29" (p. 6 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Evaluates the quasi-experimental pre/post deployment outcomes for experts handling mental health cases online." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Experts before system" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 6 ✓) |
| sample_population | "cooperating mental health experts" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["China"] (p. 6 ✗) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Traditional practice of cooperating mental health experts handling cases without the AI system." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Market baseline" |
| is_baseline | true |
| control_type | "external_norm" (p. 6 ✓) |
| sample_population | "Market average" (p. 6 ✓) |
| sample_population_type | "other" [proposed: Market benchmark] (p. 6 ✓) |
| sample_expertise | "not_applicable" (p. 6 ✓) |
| sample_representativeness | "population_wide" (p. 6 ✓) |
| countries | ["China"] (p. 6 ✗) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Market baseline cost for an effective mental health consultation." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "No comparison" |
| is_baseline | true |
| control_type | "none" (p. 6 ✓) |
| sample_population | "System users" (p. 6 ✓) |
| sample_population_type | "recipients" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["China"] (p. 6 ✗) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Descriptive baseline for single arm outcomes with no formal comparison." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Deployed System" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "cooperating mental health experts" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["China"] (p. 6 ✗) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Use of the AI-driven dual-layer system (Xiao Yue Zhi Xin) for screening, preliminary responses, and expert handoff." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "Xiao Yue Zhi Xin" (p. 5 ✓) |
| ai_role | "ai_acts_human_oversees" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | true (p. 5 ✓) |
| ai_measure | "adoption" (p. 6 ✓) |

## The assembled record and its checks

2 task(s), 7 arm(s), 14 result row(s) (6 reference-arm rows, 14 marked main). Quotes found: 120/125.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Recall@5 | full sample |  | reference | ✓ |  | 79.31 |  |  |  |  | TABLE I., col Recall@5, row Hybrid Retrieval |
| T1 | T1 | C | Recall@5 | full sample |  | main | ✓ |  | 95.84 |  |  |  |  | TABLE I., col Recall@5, row Hybrid Retrieval |
| T1 | C |  | Avg. Response time | full sample |  | reference | ✓ |  | 1.8 |  |  |  |  | TABLE I., col Avg.Response Time, row Hybrid Retrieval |
| T1 | T1 | C | Avg. Response time | full sample |  | main | ✓ |  | 2.1 |  |  |  |  | TABLE I., col Avg.Response Time, row Hybrid Retrieval |
| T1 | T2 | C | Recall@5 | full sample |  | main | ✓ |  | 99.35 |  |  |  |  | TABLE I., col Recall@5, row Domain-Augmented RAG |
| T1 | T2 | C | Avg. Response time | full sample |  | main | ✓ |  | 2.0 |  |  |  |  | TABLE I., col Avg.Response Time, row Domain-Augmented RAG |
| T2 | C2 |  | Average cases handled per expert per day | full sample |  | reference | ✓ |  | 20 |  |  |  |  | text |
| T2 | T3 | C2 | Average cases handled per expert per day | full sample |  | main | ✓ |  | 60 |  | 200% |  |  | text |
| T2 | C3 |  | Average cost per consultation | full sample |  | reference | ✓ |  | 200 |  |  |  |  | text |
| T2 | T3 | C3 | Average cost per consultation | full sample |  | main | ✓ |  | 40 |  | 80% |  |  | text |
| T2 | C4 |  | User satisfaction (NPS) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C4 | User satisfaction (NPS) | full sample |  | main | ✓ |  | 75 |  |  |  |  | text |
| T2 | C4 |  | Monthly service usage | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C4 | Monthly service usage | full sample |  | main | ✓ |  | 30000 |  |  |  |  | text |

### Checks: 8 failing, 15 warnings

- **fail** `tasks[1].task_label` quote_not_found: quote not found in the PDF text (p. 5): "serving or dealing with customers, clients or other outside parties in a live, two-way exchange"
- **fail** `tasks[1].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 6): "RMB"
- **fail** `tasks[1].arms[1].countries` quote_not_found: quote not found in the PDF text (p. 6): "RMB"
- **fail** `tasks[1].arms[2].countries` quote_not_found: quote not found in the PDF text (p. 6): "RMB"
- **fail** `tasks[1].arms[3].countries` quote_not_found: quote not found in the PDF text (p. 6): "RMB"
- **fail** `study.sample_size` number_not_in_quote: sample_size = -1 does not appear in its quote
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 79.31 does not appear in its quote
- **fail** `tasks[0].results[2].stats:mean` number_not_in_quote: mean = 1.8 does not appear in its quote
- **info** `tasks[1].results[3].effect_value` sign_corrected: the sign of the percent change was corrected from the two arms' means (see result_notes)
- **warn** `estimates[E1_1]` number_not_in_source_row: mean_ref = 79.31 is not in the cited row “Hybrid Retrieval” nor its SE row
- **warn** `estimates[E3_1]` number_not_in_source_row: mean_ref = 1.8 is not in the cited row “Hybrid Retrieval” nor its SE row
- **warn** `estimates[E4_1]` number_not_in_source_row: mean_ref = 79.31 is not in the cited row “Domain-Augmented RAG” nor its SE row
- **warn** `estimates[E6_1]` number_not_in_source_row: mean_ref = 1.8 is not in the cited row “Domain-Augmented RAG” nor its SE row
- **warn** `exhibits[TABLE I.].panels[0].rows[0]` exhibit_row_unreferenced: row “Baseline RAG” of TABLE I. carries coefficients but no estimate cites it
- **warn** `exhibits[TABLE I.].panels[0].header[2]` exhibit_column_unreferenced: column “Hallucination Rate” of TABLE I. is never cited although the panel is in use
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C2 on O_usage
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C2 on O_nps
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C2 on O_cost
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C3 on O_usage
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C3 on O_cases
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C3 on O_nps
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C4 on O_cases
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C4 on O_cost

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 7 of 7; outcomes 7 of 7
- estimands: 10 in both runs, 0 only here, 0 only in r2
- estimates: 8 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 7/8, arms 44/56
- design cells over 0 runs and the primary: 61 agree, 12 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('experimental_data', 'private_admin_data') by 2 of 3 readings; also ('private_admin_data',) (1)
- `tasks[0].task_label`: None by 2 of 3 readings; also analytical_problem_solving (1)
- `tasks[1].task_label`: 'customer_interaction' by 2 of 3 readings; also analytical_problem_solving (1)
- `tasks[1].arms[1].sample_population_type`: 'other' by 2 of 3 readings; also general_population (1)
- `tasks[1].arms[1].sample_expertise`: 'not_applicable' by 2 of 3 readings; also not_stated (1)
- `tasks[1].arms[2].sample_population_type`: 'recipients' by 2 of 3 readings; also general_population (1)
- `tasks[1].arms[2].ai_role`: 'none' by 2 of 3 readings; also ai_acts_human_oversees (1)
- `tasks[1].arms[2].is_agentic`: None by 2 of 3 readings; also True (1)
- `tasks[1].arms[2].ai_measure`: None by 2 of 3 readings; also observed_usage (1)
- `tasks[1].arms[3].ai_role`: 'ai_acts_human_oversees' by 2 of 3 readings; also ai_prepares_inputs (1)
- `tasks[1].arms[3].is_agentic`: True by 2 of 3 readings; also False (1)
- `tasks[1].arms[3].ai_measure`: 'adoption' by 2 of 3 readings; also observed_usage (1)
