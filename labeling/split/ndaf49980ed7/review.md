# Split extraction, a trial — RAG-Based Code Intelligence for Real-Time Fault Diagnosis in Enterprise Systems (ndaf49980ed7)

Four passes run 2026-12-03 01:04 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 57,856 input and 70,809 output tokens, about $0.97. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Fault diagnosis in enterprise systems | Engineers diagnose faults in enterprise software systems using synthetic and partner data incident logs. | Engineers and simulated/partner enterprise incidents | p. 4 ✓ “6-month controlled study: Baseline (months 1–2, 347 incidents), RAG intervention (months 3-4), comparative analysis (months 5-6) with randomized method assignment.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Traditional Method | Traditional debugging using manual analysis, logs, and performance metrics without AI assistance. | Incidents and engineers in the baseline/traditional condition | 347 | p. 4 ✓ “6-month controlled study: Baseline (months 1–2, 347 incidents), RAG intervention (months 3-4)” | p. 3 ✓ “Traditional Method: Teams spent 4.8 hours analyzing logs from 12 services, initially focusing on database performance” |
| T1 | T1 |  |  | RAG-Based | RAG-based Code Intelligence Framework combining static code analysis, dynamic logs, and performance test data. | Incidents and engineers using the full RAG-based framework |  |  | p. 2 ✓ “The RAG-based Code Intelligence Framework consists of five core components designed to work synergistically for real-time fault diagnosis” |
| C2 | T1 | yes | other_ai | RAG without Reranking | RAG framework without the reranking component for retrieved context items. | Incidents in the ablation study without reranking |  |  | p. 4 ✓ “With vs No Reranking: Reranking improved accuracy by 12% (89% vs 77%).” |
| C3 | T1 | yes | other_ai | Naive chunking | RAG framework using naive chunking instead of semantic Tree-sitter parsing. | Incidents in the ablation study using naive chunking |  |  | p. 4 ✓ “Tree-sitter vs Naive: 30% MTTR improvement from semantic chunking.” |
| C4 | T1 | yes | other_ai | Mistral-7B | RAG framework utilizing the Mistral-7B model as the LLM engine. | Incidents in the ablation study using Mistral-7B |  |  | p. 4 ✓ “GPT-4 vs Mistral: 24% faster resolution at 16x cost” |
| T2 | T1 |  |  | GPT-4 | RAG framework utilizing the GPT-4 model as the LLM engine. | Incidents in the ablation study using GPT-4 |  |  | p. 3 ✓ “The system supports both OpenAI’s GPT-4 and open-source alternatives like Mistral-7B, allowing organizations to choose” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_MTTR | Mean Time to Resolution | hours | down | performance | duration | productivity_time | worker | Time taken to successfully resolve a software incident. | p. 4 ✓ “Mean Time to Resolution 4.2±1.8 hours 1.6±0.7 hours” |
| O_Acc | Fix Accuracy | % | up | performance | pass_rate | productivity_quality | output | Percentage of generated top-3 recommendations matching the ground truth resolution, validated by senior engineers. | p. 4 ✓ “Diagnostic Accuracy: Percentage where RAG’s top-3 recommendations matched ground truth validated by senior engineers.” |
| O_Trust | Developer Trust Score | 1-10 | up | subjective |  | secondary_outcome | worker | A composite score summarizing confidence, reuse likelihood, and explanation quality on 1 to 10 scales. | p. 4 ✓ “Developer Trust: Composite score from confidence, reuse likelihood, explanation quality (1–10 scales).” |
| O_FPR | False Positive Rate | % | down | performance | other | productivity_quality | output | The percentage of retrieved or generated suggestions that were false positives. | p. 5 ✓ “The reduction in false positive rates demonstrates that the ranking mechanisms effectively filter irrelevant context” |
| O_Context | Context Relevance | % | up | performance | pass_rate | productivity_quality | output | The proportion of documents retrieved by the system that were rated at least 3 out of 5 by evaluating engineers. | p. 4 ✓ “Context Relevance: Proportion of retrieved documents rated ≥ 3/5 by engineers.” |
| O_FirstTry | First-Try Success Rate | % | up | performance | pass_rate | productivity_quality | worker | The percentage of faults successfully diagnosed or fixed on the first attempt. | p. 4 ✓ “First-Try Success Rate 42% 71% +69%” |
| O_Knowledge | Knowledge Transfer Score | 1-10 | up | subjective |  | secondary_outcome | worker | A score measuring knowledge transfer to the engineers. | p. 4 ✓ “Knowledge Transfer Score 5.8/10 8.4/10 +45%” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_MTTR | full sample |  | ai_vs_no_ai |  | TABLE I, Fig. 4 | In T1, T_RAG versus C on O_MTTR. | p. 4 ✓ “Table I summarizes the quantitative results from the evaluation, demonstrating significant improvements across all measured dimensions.” |
| E2 | T1 | T1 vs C | O_Acc | full sample |  | ai_vs_no_ai |  | TABLE I, Fig. 4 | In T1, T_RAG versus C on O_Acc. | p. 5 ✓ “The improvement in diagnostic accuracy from 65% to 89% indicates that the RAG-based approach not only works faster but also produces more reliable results” |
| E3 | T1 | T1 vs C | O_Trust | full sample |  | ai_vs_no_ai |  | TABLE I, Fig. 4 | In T1, T_RAG versus C on O_Trust. | p. 5 ✓ “Developer trust scores improved significantly, with post-incident surveys indicating that engineers found the AI-generated explanations helpful and actionable.” |
| E4 | T1 | T1 vs C | O_FPR | full sample |  | ai_vs_no_ai |  | TABLE I, Fig. 4 | In T1, T_RAG versus C on O_FPR. | p. 4 ✓ “False Positive Rate 28% 12% -57%” |
| E5 | T1 | T1 vs C | O_Context | full sample |  | ai_vs_no_ai |  | TABLE I, Fig. 4 | In T1, T_RAG versus C on O_Context. | p. 5 ✓ “Context relevance scores highlight the effectiveness of the retrieval strategy, with 78% of retrieved documents being deemed relevant” |
| E6 | T1 | T1 vs C | O_FirstTry | full sample |  | ai_vs_no_ai |  | TABLE I, Fig. 4 | In T1, T_RAG versus C on O_FirstTry. | p. 4 ✓ “First-Try Success Rate 42% 71% +69%” |
| E7 | T1 | T1 vs C | O_Knowledge | full sample |  | ai_vs_no_ai |  | TABLE I, Fig. 4 | In T1, T_RAG versus C on O_Knowledge. | p. 4 ✓ “Knowledge Transfer Score 5.8/10 8.4/10 +45%” |
| E8 | T1 | T1 vs C | O_MTTR | Database Issues |  | ai_vs_no_ai |  | TABLE II, Fig. 5 | In T1, T_RAG versus C on O_MTTR, for Database Issues. | p. 5 ✓ “Database Issues 47 68% 92%” |
| E9 | T1 | T1 vs C | O_MTTR | Memory Leaks |  | ai_vs_no_ai |  | TABLE II, Fig. 5 | In T1, T_RAG versus C on O_MTTR, for Memory Leaks. | p. 5 ✓ “Memory Leaks 32 71% 94%” |
| E10 | T1 | T1 vs C | O_MTTR | API Rate Limiting |  | ai_vs_no_ai |  | TABLE II, Fig. 5 | In T1, T_RAG versus C on O_MTTR, for API Rate Limiting. | p. 5 ✓ “API Rate Limiting 28 55% 85%” |
| E11 | T1 | T1 vs C | O_MTTR | Microservice Comm. |  | ai_vs_no_ai |  | TABLE II, Fig. 5 | In T1, T_RAG versus C on O_MTTR, for Microservice Comm. | p. 5 ✓ “Microservice Comm. 41 59% 87%” |
| E12 | T1 | T1 vs C | O_MTTR | Deadlocks |  | ai_vs_no_ai |  | TABLE II, Fig. 5 | In T1, T_RAG versus C on O_MTTR, for Deadlocks. | p. 5 ✓ “Deadlocks 19 74% 89%” |
| E13 | T1 | T1 vs C | O_MTTR | Cache Issues |  | ai_vs_no_ai |  | TABLE II, Fig. 5 | In T1, T_RAG versus C on O_MTTR, for Cache Issues. | p. 5 ✓ “Cache Issues 25 49% 82%” |
| E14 | T1 | T1 vs C | O_MTTR | Configuration Drift |  | ai_vs_no_ai |  | TABLE II, Fig. 5 | In T1, T_RAG versus C on O_MTTR, for Configuration Drift. | p. 5 ✓ “Configuration Drift 33 63% 91%” |
| E15 | T1 | T1 vs C | O_MTTR | Race Conditions |  | ai_vs_no_ai |  | TABLE II, Fig. 5 | In T1, T_RAG versus C on O_MTTR, for Race Conditions. | p. 5 ✓ “Race Conditions 21 52% 79%” |
| E16 | T1 | T1 vs C | O_Acc | Database Issues |  | ai_vs_no_ai |  | TABLE II, Fig. 5 | In T1, T_RAG versus C on O_Acc, for Database Issues. | p. 5 ✓ “The performance for database issues (68%), memory leaks (71%), and microservice communication (59%) directly correspond” |
| E17 | T1 | T1 vs C | O_Acc | Memory Leaks |  | ai_vs_no_ai |  | TABLE II, Fig. 5 | In T1, T_RAG versus C on O_Acc, for Memory Leaks. | p. 5 ✓ “The framework demonstrated exceptional performance for deterministic issues like deadlocks (74%) and memory leaks (71%)” |
| E18 | T1 | T1 vs C | O_Acc | API Rate Limiting |  | ai_vs_no_ai |  | TABLE II, Fig. 5 | In T1, T_RAG versus C on O_Acc, for API Rate Limiting. | p. 5 ✓ “Table II presents performance metrics segmented by fault categories, revealing varying effectiveness across different problem domains.” |
| E19 | T1 | T1 vs C | O_Acc | Microservice Comm. |  | ai_vs_no_ai |  | TABLE II, Fig. 5 | In T1, T_RAG versus C on O_Acc, for Microservice Comm. | p. 5 ✓ “while showing moderate effectiveness for timing-dependent issues like race conditions (52%) and cache invalidation problems (49%).” |
| E20 | T1 | T1 vs C | O_Acc | Deadlocks |  | ai_vs_no_ai |  | TABLE II, Fig. 5 | In T1, T_RAG versus C on O_Acc, for Deadlocks. | p. 5 ✓ “Deadlocks 19 74% 89%” |
| E21 | T1 | T1 vs C | O_Acc | Cache Issues |  | ai_vs_no_ai |  | TABLE II, Fig. 5 | In T1, T_RAG versus C on O_Acc, for Cache Issues. | p. 5 ✓ “Cache Issues 25 49% 82%” |
| E22 | T1 | T1 vs C | O_Acc | Configuration Drift |  | ai_vs_no_ai |  | TABLE II, Fig. 5 | In T1, T_RAG versus C on O_Acc, for Configuration Drift. | p. 5 ✓ “Configuration Drift 33 63% 91%” |
| E23 | T1 | T1 vs C | O_Acc | Race Conditions |  | ai_vs_no_ai |  | TABLE II, Fig. 5 | In T1, T_RAG versus C on O_Acc, for Race Conditions. | p. 5 ✓ “Race Conditions 21 52% 79%” |
| E24 | T1 | T1 vs C | O_Acc | Junior engineers |  | ai_vs_no_ai |  |  | In T1, T_RAG versus C on O_Acc, for Junior engineers. | p. 5 ✓ “showing 78% improvement in diagnostic accuracy compared to 23% for senior engineers.” |
| E25 | T1 | T1 vs C | O_Acc | Senior engineers |  | ai_vs_no_ai |  |  | In T1, T_RAG versus C on O_Acc, for Senior engineers. | p. 5 ✓ “compared to 23% for senior engineers.” |
| E26 | T1 | T1 vs C | O_Acc | Junior vs Senior engineers |  | interaction |  |  | In T1, T_RAG versus C on O_Acc, for Junior vs Senior engineers. | p. 5 ✓ “Junior engineers particularly benefited from this filtering, showing 78% improvement in diagnostic accuracy compared to 23% for senior engineers.” |
| E27 | T1 | T1 vs C2 | O_Acc | full sample |  | ai_variant |  |  | In T1, T_RAG versus T_NoReranking on O_Acc. | p. 4 ✓ “With vs No Reranking: Reranking improved accuracy by 12% (89% vs 77%).” |
| E28 | T1 | T1 vs C3 | O_MTTR | full sample |  | ai_variant |  |  | In T1, T_RAG versus T_Naive on O_MTTR. | p. 4 ✓ “Tree-sitter vs Naive: 30% MTTR improvement from semantic chunking.” |
| E29 | T1 | T2 vs C4 | O_MTTR | full sample |  | ai_vs_ai |  |  | In T1, T_GPT4 versus T_Mistral on O_MTTR. | p. 4 ✓ “GPT-4 vs Mistral: 24% faster resolution at 16x cost ($2.40 vs $0.15/incident).” |

## b. The exhibits as printed

### TABLE I (p. 4) — COMPARATIVE PERFORMANCE RESULTS

Cells found on the page: 21/21 (table_cells).

| Metric | Traditional | RAG-Based | Improvement |
|---|---|---|---|
| Mean Time to Resolution | 4.2±1.8 hours | 1.6±0.7 hours | 62% |
| Fix Accuracy (validated) | 65% | 89% | +24% |
| Developer Trust Score | 6.3/10 | 8.9/10 | +41% |
| False Positive Rate | 28% | 12% | -57% |
| Context Relevance | 45% | 78% | +73% |
| First-Try Success Rate | 42% | 71% | +69% |
| Knowledge Transfer Score | 5.8/10 | 8.4/10 | +45% |

### TABLE II (p. 5) — PERFORMANCE BY FAULT CATEGORY

Cells found on the page: 24/24 (table_cells).

| Fault Category | Inst. | MTTR Red. | Acc. |
|---|---|---|---|
| Database Issues | 47 | 68% | 92% |
| Memory Leaks | 32 | 71% | 94% |
| API Rate Limiting | 28 | 55% | 85% |
| Microservice Comm. | 41 | 59% | 87% |
| Deadlocks | 19 | 74% | 89% |
| Cache Issues | 25 | 49% | 82% |
| Configuration Drift | 33 | 63% | 91% |
| Race Conditions | 21 | 52% | 79% |

### TABLE III (p. 5) — SYSTEM PERFORMANCE METRICS

Cells found on the page: 23/23 (table_cells).

| Metric | Baseline | Peak | 95% |
|---|---|---|---|
| Response (sec) | 2.3 | 5.7 | 7.8 |
| Memory (MB) | 245 | 495 | 485 |
| CPU (%) | 12 | 45 | 42 |
| Search (sec) | 0.8 | 2.1 | 1.9 |
| Requests | 1 | 50 | 45 |
| Update (min) | N/A | 8.7 | 7.5 |
| Storage (GB) | 2.1 | 6.3 | 5.9 |
| Uptime (%) | 99.2 | 99.5 | 99.1 |

### Fig. 1 (p. 2) — Related work analysis

A chart or diagram mapping AI-driven code analysis, AIOps, and RAG applications, not detailing numeric effects.

### Fig. 2 (p. 3) — Work flow Architecture

A diagram describing the system's fault diagnosis workflow.

### Fig. 3 (p. 3) — RAG Framework Implementation

A diagram of the core RAG framework architecture.

### Fig. 4 (p. 4) — COMPARATIVE PERFORMANCE RESULTS

Caption identifying the preceding table or chart for comparative performance results.

### Fig. 5 (p. 5) — PERFORMANCE BY FAULT CATEGORY

Caption identifying the preceding table or chart for performance by fault category.

### Fig. 6 (p. 5) — System Performance Metrics

Caption identifying the preceding table or chart for system performance metrics.

### Numbers stated in the text

- p. 1 ✓ “Experimental results show a 62% reduction in mean time to resolution (MTTR), 89% diagnostic accuracy, and significantly increased developer trust through explainable root cause suggestions.” — MTTR reduction and diagnostic accuracy
- p. 2 ✓ “Microsoft’s approaches combine log analysis with repository mining, achieving 76% accuracy in automated diagnosis.” — Accuracy of Microsoft's automated diagnosis
- p. 2 ✓ “Recent work in manufacturing achieved 85% fault classification accuracy, while telecommunications applications reported 78% reduction in resolution time.” — Accuracy and resolution time reduction in other industries
- p. 3 ✓ “Problem: A payment processing service experienced intermittent timeouts during peak hours, affecting 15% of transactions.” — Percentage of transactions affected
- p. 3 ✓ “Traditional Method: Teams spent 4.8 hours analyzing logs from 12 services, initially focusing on database performance before discovering the actual cause: a connection pool configuration issue under specific load patterns.” — Time and services involved in traditional debugging
- p. 3 ✓ “RAG Solution: The framework identified similar historical incidents and retrieved relevant code snippets within 8 minutes.” — Time taken by framework to retrieve relevant snippets
- p. 4 ✓ “Results: Resolution time dropped from 4.8 to 1.5 hours (68% improvement), providing actionable recommendations with high confidence.” — Resolution time reduction and improvement percentage
- p. 4 ✓ “Problem: A healthcare data pipeline showed gradual memory increases over 48 hours, causing out-of-memory errors that affected patient data synchronization.” — Time over which memory increased
- p. 4 ✓ “Traditional Method: Memory profiling and heap analysis took 5.5 hours to identify improper cleanup of XML parsing objects in a third-party library.” — Time spent on memory profiling
- p. 4 ✓ “Results: Issue resolved in 1.6 hours (71% improvement), with both immediate fixes and architectural recommendations provided.” — Resolution time and improvement for memory leak
- p. 4 ✓ “Traditional Method: Four teams coordinated for 4.4 hours, performing manual log correlation to identify a circuit breaker configuration problem.” — Time and teams for manual log correlation
- p. 4 ✓ “Results: Resolution reduced to 1.8 hours (59% improvement), including comprehensive resilience recommendations for the entire architecture.” — Resolution time and improvement for microservice failure
- p. 4 ✓ “Synthetic Dataset: Generated 2.3M events across 47 microservices over 6 months using JMeter v5.5 and Gatling v3.9.5, following MSR community benchmarking standards.” — Parameters of generated synthetic dataset
- p. 4 ✓ “Partner Data: Three organizations under signed DPAs and IRB approval (#2023-ENT-047).” — Number of partner organizations
- p. 4 ✓ “Data anonymized using differential privacy (ε= 1.0, δ= 10 −5): FinTech payment processor, healthcare platform, e-commerce marketplace.” — Differential privacy parameters used for anonymization
- p. 4 ✓ “6-month controlled study: Baseline (months 1–2, 347 incidents), RAG intervention (months 3–4), comparative analysis (months 5–6) with randomized method assignment.” — Details of controlled study timeline and incident counts
- p. 4 ✓ “Diagnostic Accuracy: Percentage where RAG’s top-3 recommendations matched ground truth validated by senior engineers.” — Number of recommendations considered for accuracy
- p. 4 ✓ “Developer Trust: Composite score from confidence, reuse likelihood, explanation quality (1–10 scales).” — Scale range used for developer trust composite score
- p. 4 ✓ “With vs No Reranking: Reranking improved accuracy by 12% (89% vs 77%).” — Accuracy improvement with reranking
- p. 4 ✓ “GPT-4 vs Mistral: 24% faster resolution at 16x cost ($2.40 vs $0.15/incident).” — Resolution speed and cost differences between models
- p. 4 ✓ “The most striking result is the 62% average reduction in MTTR across all synthetic test scenarios, representing substantial cost savings for enterprise operations.” — Average MTTR reduction across synthetic scenarios
- p. 5 ✓ “Statistical analysis using paired t-tests confirmed the significance of this improvement (p<0.001).” — p-value of MTTR improvement statistical significance
- p. 5 ✓ “Individual case studies showed varying but consistent improvements: 68% reduction for the payment processing scenario, 71% for the healthcare pipeline, and 59% for the microservice communication failure.” — MTTR reduction percentages for individual case studies
- p. 5 ✓ “The improvement in diagnostic accuracy from 65% to 89% indicates that the RAG-based approach not only works faster but also produces more reliable results than traditional methods.” — Improvement in diagnostic accuracy
- p. 5 ✓ “Specific feedback highlighted the system’s ability to provide contextual explanations linking symptoms to root causes, with 87% of participants reporting increased confidence in their diagnostic decisions.” — Percentage of participants reporting increased confidence
- p. 5 ✓ “Junior engineers particularly benefited from this filtering, showing 78% improvement in diagnostic accuracy compared to 23% for senior engineers.” — Accuracy improvement comparison between junior and senior engineers
- p. 5 ✓ “Context relevance scores highlight the effectiveness of the retrieval strategy, with 78% of retrieved documents being deemed relevant by human evaluators compared to 45% for baseline keyword-based search approaches.” — Context relevance score comparison
- p. 5 ✓ “The framework demonstrated exceptional performance for deterministic issues like deadlocks (74%) and memory leaks (71%), while showing moderate effectiveness for timing-dependent issues like race conditions (52%) and cache invalidation problems (49%).” — Performance improvements across distinct fault categories
- p. 5 ✓ “Notably, the performance for database issues (68%), memory leaks (71%), and microservice communication (59%) directly correspond to the improvements observed in the real-world case studies.” — Improvements matching real-world deployments
- p. 5 ✓ “The RAG framework added an average of 2.3 seconds per query with 95th percentile response times under 8 seconds.” — System response time overhead
- p. 5 ✓ “Memory overhead remained below 500MB across all test scenarios, making the system suitable for production deployment.” — System memory overhead
- p. 5 ✓ “Scalability testing with simulated concurrent incidents (up to 50 simultaneous diagnoses) showed linear performance degradation with response times increasing by approximately 0.4 seconds per additional concurrent request.” — Impact of concurrent requests on response time
- p. 5 ✓ “Linear scaling up to 50 concurrent requests. Economic analysis: $2.40/incident (GPT-4) vs $420 traditional approach.” — Economic analysis comparison of incident resolution
- p. 6 ✓ “The experimental validation shows promising results, with 62% reduction in MTTR and 89% diagnostic accuracy.” — Reduction in MTTR and diagnostic accuracy summary

## c. The estimates mapped to the estimands

### E1 — In T1, T_RAG versus C on O_MTTR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | TABLE I, col Improvement, row Mean Time to Resolution | Comparison of mean time to resolution between traditional and RAG-based methods over the controlled study |  | 4.2 | 1.8 |  | 1.6 | 0.7 |  | 62% | 62 | percent_change | percent |  |  |  | <0.001 |  |  | p. 4 ✓ “Mean Time to Resolution \| 4.2±1.8 hours \| 1.6±0.7 hours \| 62%” | p. 5 ✓ “Statistical analysis using paired t-tests confirmed the significance of this improvement (p<0.001).” |

*Why E1_1 is the main estimate:* Table I is the main comparative performance results table, and MTTR is the leading metric discussed.

### E2 — In T1, T_RAG versus C on O_Acc.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | TABLE I, col Improvement, row Fix Accuracy (validated) | Comparison of diagnostic accuracy between traditional and RAG-based methods |  | 65 |  |  | 89 |  |  | +24% | 24 | mean_difference | percentage points |  |  |  |  |  |  | p. 4 ✓ “Fix Accuracy (validated) \| 65% \| 89% \| +24%” | p. 5 ✓ “The improvement in diagnostic accuracy from 65% to 89% indicates that the RAG-based approach not only works faster but also produces more reliable results” |

*Why E2_1 is the main estimate:* Main performance table in the results section evaluating accuracy.

### E3 — In T1, T_RAG versus C on O_Trust.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | TABLE I, col Improvement, row Developer Trust Score | Comparison of developer trust score composite metric |  | 6.3 |  |  | 8.9 |  |  | +41% | 41 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “Developer Trust Score \| 6.3/10 \| 8.9/10 \| +41%” |  |

*Why E3_1 is the main estimate:* Main performance table evaluating subjective trust score.

### E4 — In T1, T_RAG versus C on O_FPR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | TABLE I, col Improvement, row False Positive Rate | Comparison of false positive rate between traditional and RAG-based methods |  | 28 |  |  | 12 |  |  | -57% | -57 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “False Positive Rate \| 28% \| 12% \| -57%” |  |

*Why E4_1 is the main estimate:* Main performance table evaluating false positive rate.

### E5 — In T1, T_RAG versus C on O_Context.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | TABLE I, col Improvement, row Context Relevance | Comparison of context relevance metric between traditional and RAG-based methods |  | 45 |  |  | 78 |  |  | +73% | 73 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “Context Relevance \| 45% \| 78% \| +73%” |  |

*Why E5_1 is the main estimate:* Main performance table evaluating context relevance.

### E6 — In T1, T_RAG versus C on O_FirstTry.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | TABLE I, col Improvement, row First-Try Success Rate | Comparison of first-try success rate between traditional and RAG-based methods |  | 42 |  |  | 71 |  |  | +69% | 69 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “First-Try Success Rate \| 42% \| 71% \| +69%” |  |

*Why E6_1 is the main estimate:* Main performance table evaluating first-try success rate.

### E7 — In T1, T_RAG versus C on O_Knowledge.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | TABLE I, col Improvement, row Knowledge Transfer Score | Comparison of subjective knowledge transfer score |  | 5.8 |  |  | 8.4 |  |  | +45% | 45 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “Knowledge Transfer Score \| 5.8/10 \| 8.4/10 \| +45%” |  |

*Why E7_1 is the main estimate:* Main performance table evaluating knowledge transfer score.

### E8 — In T1, T_RAG versus C on O_MTTR, for Database Issues.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | TABLE II, col MTTR Red., row Database Issues | Performance MTTR improvement by fault category subset |  |  |  |  |  |  | 47 | 68% | 68 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “Database Issues \| 47 \| 68% \| 92%” | p. 5 ✓ “Notably, the performance for database issues (68%), memory leaks (71%), and microservice communication (59%) directly correspond to the improvements observed in the real-world case studies.” |

*Why E8_1 is the main estimate:* Secondary breakdown of performance metrics by fault category in Table II.

### E9 — In T1, T_RAG versus C on O_MTTR, for Memory Leaks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | TABLE II, col MTTR Red., row Memory Leaks | Performance MTTR improvement by fault category subset |  |  |  |  |  |  | 32 | 71% | 71 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “Memory Leaks \| 32 \| 71% \| 94%” |  |

*Why E9_1 is the main estimate:* Secondary breakdown of performance metrics by fault category in Table II.

### E10 — In T1, T_RAG versus C on O_MTTR, for API Rate Limiting.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | TABLE II, col MTTR Red., row API Rate Limiting | Performance MTTR improvement by fault category subset |  |  |  |  |  |  | 28 | 55% | 55 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “API Rate Limiting \| 28 \| 55% \| 85%” |  |

*Why E10_1 is the main estimate:* Secondary breakdown of performance metrics by fault category in Table II.

### E11 — In T1, T_RAG versus C on O_MTTR, for Microservice Comm.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | TABLE II, col MTTR Red., row Microservice Comm. | Performance MTTR improvement by fault category subset |  |  |  |  |  |  | 41 | 59% | 59 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “Microservice Comm. \| 41 \| 59% \| 87%” |  |

*Why E11_1 is the main estimate:* Secondary breakdown of performance metrics by fault category in Table II.

### E12 — In T1, T_RAG versus C on O_MTTR, for Deadlocks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | TABLE II, col MTTR Red., row Deadlocks | Performance MTTR improvement by fault category subset |  |  |  |  |  |  | 19 | 74% | 74 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “Deadlocks \| 19 \| 74% \| 89%” |  |

*Why E12_1 is the main estimate:* Secondary breakdown of performance metrics by fault category in Table II.

### E13 — In T1, T_RAG versus C on O_MTTR, for Cache Issues.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | TABLE II, col MTTR Red., row Cache Issues | Performance MTTR improvement by fault category subset |  |  |  |  |  |  | 25 | 49% | 49 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “Cache Issues \| 25 \| 49% \| 82%” |  |

*Why E13_1 is the main estimate:* Secondary breakdown of performance metrics by fault category in Table II.

### E14 — In T1, T_RAG versus C on O_MTTR, for Configuration Drift.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | TABLE II, col MTTR Red., row Configuration Drift | Performance MTTR improvement by fault category subset |  |  |  |  |  |  | 33 | 63% | 63 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “Configuration Drift \| 33 \| 63% \| 91%” |  |

*Why E14_1 is the main estimate:* Secondary breakdown of performance metrics by fault category in Table II.

### E15 — In T1, T_RAG versus C on O_MTTR, for Race Conditions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | TABLE II, col MTTR Red., row Race Conditions | Performance MTTR improvement by fault category subset |  |  |  |  |  |  | 21 | 52% | 52 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “Race Conditions \| 21 \| 52% \| 79%” |  |

*Why E15_1 is the main estimate:* Secondary breakdown of performance metrics by fault category in Table II.

### E16 — In T1, T_RAG versus C on O_Acc, for Database Issues.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | TABLE II, col Acc., row Database Issues | Accuracy of the RAG framework for Database Issues |  |  |  |  | 92 |  | 47 |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Database Issues \| 47 \| 68% \| 92%” |  |

*Why E16_1 is the main estimate:* Secondary breakdown of performance metrics by fault category in Table II.

### E17 — In T1, T_RAG versus C on O_Acc, for Memory Leaks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | TABLE II, col Acc., row Memory Leaks | Accuracy of the RAG framework for Memory Leaks |  |  |  |  | 94 |  | 32 |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Memory Leaks \| 32 \| 71% \| 94%” |  |

*Why E17_1 is the main estimate:* Secondary breakdown of performance metrics by fault category in Table II.

### E18 — In T1, T_RAG versus C on O_Acc, for API Rate Limiting.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | TABLE II, col Acc., row API Rate Limiting | Accuracy of the RAG framework for API Rate Limiting |  |  |  |  | 85 |  | 28 |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “API Rate Limiting \| 28 \| 55% \| 85%” |  |

*Why E18_1 is the main estimate:* Secondary breakdown of performance metrics by fault category in Table II.

### E19 — In T1, T_RAG versus C on O_Acc, for Microservice Comm.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | TABLE II, col Acc., row Microservice Comm. | Accuracy of the RAG framework for Microservice Comm. |  |  |  |  | 87 |  | 41 |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Microservice Comm. \| 41 \| 59% \| 87%” |  |

*Why E19_1 is the main estimate:* Secondary breakdown of performance metrics by fault category in Table II.

### E20 — In T1, T_RAG versus C on O_Acc, for Deadlocks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | TABLE II, col Acc., row Deadlocks | Accuracy of the RAG framework for Deadlocks |  |  |  |  | 89 |  | 19 |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Deadlocks \| 19 \| 74% \| 89%” |  |

*Why E20_1 is the main estimate:* Secondary breakdown of performance metrics by fault category in Table II.

### E21 — In T1, T_RAG versus C on O_Acc, for Cache Issues.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | TABLE II, col Acc., row Cache Issues | Accuracy of the RAG framework for Cache Issues |  |  |  |  | 82 |  | 25 |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Cache Issues \| 25 \| 49% \| 82%” |  |

*Why E21_1 is the main estimate:* Secondary breakdown of performance metrics by fault category in Table II.

### E22 — In T1, T_RAG versus C on O_Acc, for Configuration Drift.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | TABLE II, col Acc., row Configuration Drift | Accuracy of the RAG framework for Configuration Drift |  |  |  |  | 91 |  | 33 |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Configuration Drift \| 33 \| 63% \| 91%” |  |

*Why E22_1 is the main estimate:* Secondary breakdown of performance metrics by fault category in Table II.

### E23 — In T1, T_RAG versus C on O_Acc, for Race Conditions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | TABLE II, col Acc., row Race Conditions | Accuracy of the RAG framework for Race Conditions |  |  |  |  | 79 |  | 21 |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Race Conditions \| 21 \| 52% \| 79%” |  |

*Why E23_1 is the main estimate:* Secondary breakdown of performance metrics by fault category in Table II.

### E24 — In T1, T_RAG versus C on O_Acc, for Junior engineers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | text | Comparison for junior engineers subset |  |  |  |  |  |  |  | 78% | 78 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “Junior engineers particularly benefited from this filtering, showing 78% improvement in diagnostic accuracy compared to 23% for senior engineers.” |  |

*Why E24_1 is the main estimate:* Discussed in the main text qualitative analysis.

### E25 — In T1, T_RAG versus C on O_Acc, for Senior engineers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_1 | main | text | Comparison for senior engineers subset |  |  |  |  |  |  |  | 23% | 23 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “Junior engineers particularly benefited from this filtering, showing 78% improvement in diagnostic accuracy compared to 23% for senior engineers.” |  |

*Why E25_1 is the main estimate:* Discussed in the main text qualitative analysis.

### E26 — In T1, T_RAG versus C on O_Acc, for Junior vs Senior engineers.

*No estimate mapped.*

### E27 — In T1, T_RAG versus T_NoReranking on O_Acc.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_1 | main | text | Ablation study evaluating the impact of the reranking component |  | 77 |  |  | 89 |  |  | 12% | 12 | mean_difference | percentage points |  |  |  |  |  |  | p. 4 ✓ “With vs No Reranking: Reranking improved accuracy by 12% (89% vs 77%).” |  |

*Why E27_1 is the main estimate:* Ablation study reported in text.

### E28 — In T1, T_RAG versus T_Naive on O_MTTR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_1 | main | text | Ablation study evaluating semantic tree-sitter chunking versus naive chunking |  |  |  |  |  |  |  | 30% | 30 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “Tree-sitter vs Naive: 30% MTTR improvement from semantic chunking.” |  |

*Why E28_1 is the main estimate:* Ablation study reported in text.

### E29 — In T1, T_GPT4 versus T_Mistral on O_MTTR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_1 | main | text | Comparison of GPT-4 versus Mistral in ablation study |  |  |  |  |  |  |  | 24% | 24 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “GPT-4 vs Mistral: 24% faster resolution at 16x cost ($2.40 vs $0.15/incident).” |  |

*Why E29_1 is the main estimate:* Ablation study reported in text comparing LLM engines.

### Estimands without a number

- E26: The text compares the improvement for junior vs senior engineers (78% vs 23%) but does not estimate the explicit difference-in-differences directly as a single printed effect size.

### Effect estimates in the exhibits that belong to no estimand

- text, Ablation Studies section, page 4: Effect of RAG versus an unidentified No-RAG baseline on MTTR and accuracy, as part of an ablation study

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "field_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | null |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data", "private_admin_data"] (p. 4 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | -1 (p. 4 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 6 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 6 ✓) |
| study_notes | "The study mentions evaluating over 347 incidents initially, and multiple interventions, but does not state the exact number of unique engineers in the analytical sample." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Fault diagnosis in enterprise systems" |
| task_label | "analytical_problem_solving" (p. 1 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "closed" (p. 4 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "" |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Traditional Method" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "engineers" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 347 (p. 4 ✓) |
| arm_description | "Traditional debugging using manual analysis, logs, and performance metrics without AI assistance." (p. 3 ✓) |
| arm_notes | "" |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "RAG-Based" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "engineers" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "RAG-based Code Intelligence Framework combining static code analysis, dynamic logs, and performance test data." (p. 2 ✓) |
| arm_notes | "" |
| ai_model | "Mistral-7B or GPT-4" (p. 3 ✓) |
| ai_role | "ai_advice" (p. 3 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "RAG without Reranking" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "engineers" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "RAG framework without the reranking component for retrieved context items." (p. 4 ✓) |
| arm_notes | "" |
| ai_model | "Mistral-7B or GPT-4" (p. 3 ✓) |
| ai_role | "ai_advice" (p. 3 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Naive chunking" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "engineers" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "RAG framework using naive chunking instead of semantic Tree-sitter parsing." (p. 4 ✓) |
| arm_notes | "" |
| ai_model | "Mistral-7B or GPT-4" (p. 3 ✓) |
| ai_role | "ai_advice" (p. 3 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Mistral-7B" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "engineers" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "RAG framework utilizing the Mistral-7B model as the LLM engine." (p. 4 ✓) |
| arm_notes | "" |
| ai_model | "Mistral-7B" (p. 4 ✓) |
| ai_role | "ai_advice" (p. 3 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "GPT-4" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "engineers" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "RAG framework utilizing the GPT-4 model as the LLM engine." (p. 3 ✓) |
| arm_notes | "" |
| ai_model | "GPT-4" (p. 4 ✓) |
| ai_role | "ai_advice" (p. 3 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 6 arm(s), 56 result row(s) (28 reference-arm rows, 56 marked main). Quotes found: 169/169.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Mean Time to Resolution | full sample |  | reference | ✓ |  | 4.2 | 1.8 |  |  |  | TABLE I, col Improvement, row Mean Time to Resolution |
| T1 | T1 | C | Mean Time to Resolution | full sample |  | main | ✓ |  | 1.6 | 0.7 | 62% |  | <0.001 | TABLE I, col Improvement, row Mean Time to Resolution |
| T1 | C |  | Fix Accuracy | full sample |  | reference | ✓ |  | 65 |  |  |  |  | TABLE I, col Improvement, row Fix Accuracy (validated) |
| T1 | T1 | C | Fix Accuracy | full sample |  | main | ✓ |  | 89 |  | +24% |  |  | TABLE I, col Improvement, row Fix Accuracy (validated) |
| T1 | C |  | Developer Trust Score | full sample |  | reference | ✓ |  | 6.3 |  |  |  |  | TABLE I, col Improvement, row Developer Trust Score |
| T1 | T1 | C | Developer Trust Score | full sample |  | main | ✓ |  | 8.9 |  | +41% |  |  | TABLE I, col Improvement, row Developer Trust Score |
| T1 | C |  | False Positive Rate | full sample |  | reference | ✓ |  | 28 |  |  |  |  | TABLE I, col Improvement, row False Positive Rate |
| T1 | T1 | C | False Positive Rate | full sample |  | main | ✓ |  | 12 |  | -57% |  |  | TABLE I, col Improvement, row False Positive Rate |
| T1 | C |  | Context Relevance | full sample |  | reference | ✓ |  | 45 |  |  |  |  | TABLE I, col Improvement, row Context Relevance |
| T1 | T1 | C | Context Relevance | full sample |  | main | ✓ |  | 78 |  | +73% |  |  | TABLE I, col Improvement, row Context Relevance |
| T1 | C |  | First-Try Success Rate | full sample |  | reference | ✓ |  | 42 |  |  |  |  | TABLE I, col Improvement, row First-Try Success Rate |
| T1 | T1 | C | First-Try Success Rate | full sample |  | main | ✓ |  | 71 |  | +69% |  |  | TABLE I, col Improvement, row First-Try Success Rate |
| T1 | C |  | Knowledge Transfer Score | full sample |  | reference | ✓ |  | 5.8 |  |  |  |  | TABLE I, col Improvement, row Knowledge Transfer Score |
| T1 | T1 | C | Knowledge Transfer Score | full sample |  | main | ✓ |  | 8.4 |  | +45% |  |  | TABLE I, col Improvement, row Knowledge Transfer Score |
| T1 | C |  | Mean Time to Resolution | Database Issues |  | reference | ✓ |  |  |  |  |  |  | TABLE II, col MTTR Red., row Database Issues |
| T1 | T1 | C | Mean Time to Resolution | Database Issues |  | main | ✓ |  |  |  | 68% |  |  | TABLE II, col MTTR Red., row Database Issues |
| T1 | C |  | Mean Time to Resolution | Memory Leaks |  | reference | ✓ |  |  |  |  |  |  | TABLE II, col MTTR Red., row Memory Leaks |
| T1 | T1 | C | Mean Time to Resolution | Memory Leaks |  | main | ✓ |  |  |  | 71% |  |  | TABLE II, col MTTR Red., row Memory Leaks |
| T1 | C |  | Mean Time to Resolution | API Rate Limiting |  | reference | ✓ |  |  |  |  |  |  | TABLE II, col MTTR Red., row API Rate Limiting |
| T1 | T1 | C | Mean Time to Resolution | API Rate Limiting |  | main | ✓ |  |  |  | 55% |  |  | TABLE II, col MTTR Red., row API Rate Limiting |
| T1 | C |  | Mean Time to Resolution | Microservice Comm. |  | reference | ✓ |  |  |  |  |  |  | TABLE II, col MTTR Red., row Microservice Comm. |
| T1 | T1 | C | Mean Time to Resolution | Microservice Comm. |  | main | ✓ |  |  |  | 59% |  |  | TABLE II, col MTTR Red., row Microservice Comm. |
| T1 | C |  | Mean Time to Resolution | Deadlocks |  | reference | ✓ |  |  |  |  |  |  | TABLE II, col MTTR Red., row Deadlocks |
| T1 | T1 | C | Mean Time to Resolution | Deadlocks |  | main | ✓ |  |  |  | 74% |  |  | TABLE II, col MTTR Red., row Deadlocks |
| T1 | C |  | Mean Time to Resolution | Cache Issues |  | reference | ✓ |  |  |  |  |  |  | TABLE II, col MTTR Red., row Cache Issues |
| T1 | T1 | C | Mean Time to Resolution | Cache Issues |  | main | ✓ |  |  |  | 49% |  |  | TABLE II, col MTTR Red., row Cache Issues |
| T1 | C |  | Mean Time to Resolution | Configuration Drift |  | reference | ✓ |  |  |  |  |  |  | TABLE II, col MTTR Red., row Configuration Drift |
| T1 | T1 | C | Mean Time to Resolution | Configuration Drift |  | main | ✓ |  |  |  | 63% |  |  | TABLE II, col MTTR Red., row Configuration Drift |
| T1 | C |  | Mean Time to Resolution | Race Conditions |  | reference | ✓ |  |  |  |  |  |  | TABLE II, col MTTR Red., row Race Conditions |
| T1 | T1 | C | Mean Time to Resolution | Race Conditions |  | main | ✓ |  |  |  | 52% |  |  | TABLE II, col MTTR Red., row Race Conditions |
| T1 | C |  | Fix Accuracy | Database Issues |  | reference | ✓ |  |  |  |  |  |  | TABLE II, col Acc., row Database Issues |
| T1 | T1 | C | Fix Accuracy | Database Issues |  | main | ✓ |  | 92 |  |  |  |  | TABLE II, col Acc., row Database Issues |
| T1 | C |  | Fix Accuracy | Memory Leaks |  | reference | ✓ |  |  |  |  |  |  | TABLE II, col Acc., row Memory Leaks |
| T1 | T1 | C | Fix Accuracy | Memory Leaks |  | main | ✓ |  | 94 |  |  |  |  | TABLE II, col Acc., row Memory Leaks |
| T1 | C |  | Fix Accuracy | API Rate Limiting |  | reference | ✓ |  |  |  |  |  |  | TABLE II, col Acc., row API Rate Limiting |
| T1 | T1 | C | Fix Accuracy | API Rate Limiting |  | main | ✓ |  | 85 |  |  |  |  | TABLE II, col Acc., row API Rate Limiting |
| T1 | C |  | Fix Accuracy | Microservice Comm. |  | reference | ✓ |  |  |  |  |  |  | TABLE II, col Acc., row Microservice Comm. |
| T1 | T1 | C | Fix Accuracy | Microservice Comm. |  | main | ✓ |  | 87 |  |  |  |  | TABLE II, col Acc., row Microservice Comm. |
| T1 | C |  | Fix Accuracy | Deadlocks |  | reference | ✓ |  |  |  |  |  |  | TABLE II, col Acc., row Deadlocks |
| T1 | T1 | C | Fix Accuracy | Deadlocks |  | main | ✓ |  | 89 |  |  |  |  | TABLE II, col Acc., row Deadlocks |
| T1 | C |  | Fix Accuracy | Cache Issues |  | reference | ✓ |  |  |  |  |  |  | TABLE II, col Acc., row Cache Issues |
| T1 | T1 | C | Fix Accuracy | Cache Issues |  | main | ✓ |  | 82 |  |  |  |  | TABLE II, col Acc., row Cache Issues |
| T1 | C |  | Fix Accuracy | Configuration Drift |  | reference | ✓ |  |  |  |  |  |  | TABLE II, col Acc., row Configuration Drift |
| T1 | T1 | C | Fix Accuracy | Configuration Drift |  | main | ✓ |  | 91 |  |  |  |  | TABLE II, col Acc., row Configuration Drift |
| T1 | C |  | Fix Accuracy | Race Conditions |  | reference | ✓ |  |  |  |  |  |  | TABLE II, col Acc., row Race Conditions |
| T1 | T1 | C | Fix Accuracy | Race Conditions |  | main | ✓ |  | 79 |  |  |  |  | TABLE II, col Acc., row Race Conditions |
| T1 | C |  | Fix Accuracy | Junior engineers |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Fix Accuracy | Junior engineers |  | main | ✓ |  |  |  | 78% |  |  | text |
| T1 | C |  | Fix Accuracy | Senior engineers |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Fix Accuracy | Senior engineers |  | main | ✓ |  |  |  | 23% |  |  | text |
| T1 | C2 |  | Fix Accuracy | full sample |  | reference | ✓ |  | 77 |  |  |  |  | text |
| T1 | T1 | C2 | Fix Accuracy | full sample |  | main | ✓ |  | 89 |  | 12% |  |  | text |
| T1 | C3 |  | Mean Time to Resolution | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C3 | Mean Time to Resolution | full sample |  | main | ✓ |  |  |  | 30% |  |  | text |
| T1 | C4 |  | Mean Time to Resolution | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C4 | Mean Time to Resolution | full sample |  | main | ✓ |  |  |  | 24% |  |  | text |

### Checks: 0 failing, 51 warnings

- **info** `tasks[0].results[1].effect_value` sign_corrected: the sign of the percent change was corrected from the two arms' means (see result_notes)
- **warn** `exhibits[TABLE I].panels[0].header[1]` exhibit_column_unreferenced: column “Traditional” of TABLE I is never cited although the panel is in use
- **warn** `exhibits[TABLE I].panels[0].header[2]` exhibit_column_unreferenced: column “RAG-Based” of TABLE I is never cited although the panel is in use
- **warn** `exhibits[TABLE II].panels[0].header[1]` exhibit_column_unreferenced: column “Inst.” of TABLE II is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_Knowledge
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_MTTR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_Trust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_FPR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_FirstTry
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_Context
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_Knowledge
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_Trust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_Acc
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_FPR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_FirstTry
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_Context
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_Knowledge
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_MTTR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_Trust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_Acc
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_FPR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_FirstTry
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_Context
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_Knowledge
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_MTTR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_Trust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_Acc
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_FPR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_FirstTry
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_Context
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_Knowledge
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_MTTR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_Trust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_Acc
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_FPR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_FirstTry
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_Context
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O_Knowledge
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O_MTTR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O_Trust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O_Acc
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O_FPR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O_FirstTry
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O_Context
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on O_Knowledge
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on O_Trust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on O_Acc
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on O_FPR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on O_FirstTry
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on O_Context
- **warn** `estimates[E1_1]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 6 of 6; outcomes 7 of 7
- estimands: 29 in both runs, 0 only here, 0 only in r2
- estimates: 28 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 4/4, arms 45/48
- design cells over 0 runs and the primary: 60 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'field_rct' by 2 of 3 readings; also lab_rct (1)
- `study.experimental_design`: None by 2 of 3 readings; also across_person (1)
- `study.unit_of_analysis`: 'other' by 2 of 3 readings; also individual (1)
