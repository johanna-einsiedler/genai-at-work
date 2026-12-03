# The abstract's claims — RAG-Based Code Intelligence for Real-Time Fault Diagnosis in Enterprise Systems (ndaf49980ed7)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 8,013 input and 3,159 output tokens, about $0.05. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–4 (13,553 characters, ending at heading: VI. EVALUATION ANDRESULTS), 82 sentences.

5 sentences, 1 results: 1 with a number, 0 without (0 given one by the introduction); 1 restated in the introduction. Against the record: 1 exact, 0 consistent, 0 partial, 0 none; 4/5 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | —In large-scale enterprise software systems, identifying performance issues and application faults remains a time-consuming task, often relying on manual analysis of logs, code, and telemetry. |  |  |  |  |  |  |
| A2 | other | This paper presents a novel RAG-based Code Intelligence Framework that integrates large language models (LLMs) with Retrieval-Augmented Generation (RAG) to automate and contextualize fault diagnosis in real time. |  |  |  |  |  |  |
| A3 | method | By combining static code analysis, dynamic logs, and performance test data with a vectorized document store, the framework retrieves relevant artifacts and generates natural language explanations for detected anomalies. |  |  |  |  |  |  |
| A4 | method | The approach is validated using three comprehensive case studies across FinTech, HealthTech, and e-commerce domains, along with controlled experiments on synthetic enterprise data. | three |  |  |  |  |  |
| A5 | result | Experimental results show a 62% reduction in mean time to resolution (MTTR), 89% diagnostic accuracy, and significantly increased developer trust through explainable root cause suggestions. | 62%, 89% | I12 (p. 1): “The key contributions of this work include: (1) a novel RAG-based architecture for contextual fault diagnosis in enterprise systems, (2) a prototype implementation using LangChain and FAISS with comprehensive evaluation metrics, and (3) a benchmarked case study demonstrating significant improvements in mean time to resolution and developer satisfaction.” | E1_1, E2_1, E3_1 | exact | 62% (abstract): exact in E1_1.effect_reported; 89% (abstract): exact in E2_1.mean_treat; 1 (I12): rounded in E1_1.sd_treat; 2 (I12): rounded in E1_1.sd_ref; 3 (I12): not printed | 62% MTTR reduction is matched in E1_1 and 89% diagnostic accuracy in E2_1; E3_1 supports the significant increase in developer trust. (note: The introduction restates these findings qualitatively without mentioning the exact 62% and 89% figures.) |

## Main estimates no claim rests on

- E4_1: In T1, T_RAG versus C on O_FPR. — -57% (TABLE I, col Improvement, row False Positive Rate)
- E5_1: In T1, T_RAG versus C on O_Context. — +73% (TABLE I, col Improvement, row Context Relevance)
- E6_1: In T1, T_RAG versus C on O_FirstTry. — +69% (TABLE I, col Improvement, row First-Try Success Rate)
- E7_1: In T1, T_RAG versus C on O_Knowledge. — +45% (TABLE I, col Improvement, row Knowledge Transfer Score)
- E8_1: In T1, T_RAG versus C on O_MTTR, for Database Issues. — 68% (TABLE II, col MTTR Red., row Database Issues)
- E9_1: In T1, T_RAG versus C on O_MTTR, for Memory Leaks. — 71% (TABLE II, col MTTR Red., row Memory Leaks)
- E10_1: In T1, T_RAG versus C on O_MTTR, for API Rate Limiting. — 55% (TABLE II, col MTTR Red., row API Rate Limiting)
- E11_1: In T1, T_RAG versus C on O_MTTR, for Microservice Comm. — 59% (TABLE II, col MTTR Red., row Microservice Comm.)
- E12_1: In T1, T_RAG versus C on O_MTTR, for Deadlocks. — 74% (TABLE II, col MTTR Red., row Deadlocks)
- E13_1: In T1, T_RAG versus C on O_MTTR, for Cache Issues. — 49% (TABLE II, col MTTR Red., row Cache Issues)
- E14_1: In T1, T_RAG versus C on O_MTTR, for Configuration Drift. — 63% (TABLE II, col MTTR Red., row Configuration Drift)
- E15_1: In T1, T_RAG versus C on O_MTTR, for Race Conditions. — 52% (TABLE II, col MTTR Red., row Race Conditions)
- E16_1: In T1, T_RAG versus C on O_Acc, for Database Issues. — None (TABLE II, col Acc., row Database Issues)
- E17_1: In T1, T_RAG versus C on O_Acc, for Memory Leaks. — None (TABLE II, col Acc., row Memory Leaks)
- E18_1: In T1, T_RAG versus C on O_Acc, for API Rate Limiting. — None (TABLE II, col Acc., row API Rate Limiting)
- E19_1: In T1, T_RAG versus C on O_Acc, for Microservice Comm. — None (TABLE II, col Acc., row Microservice Comm.)
- E20_1: In T1, T_RAG versus C on O_Acc, for Deadlocks. — None (TABLE II, col Acc., row Deadlocks)
- E21_1: In T1, T_RAG versus C on O_Acc, for Cache Issues. — None (TABLE II, col Acc., row Cache Issues)
- E22_1: In T1, T_RAG versus C on O_Acc, for Configuration Drift. — None (TABLE II, col Acc., row Configuration Drift)
- E23_1: In T1, T_RAG versus C on O_Acc, for Race Conditions. — None (TABLE II, col Acc., row Race Conditions)
- E24_1: In T1, T_RAG versus C on O_Acc, for Junior engineers. — 78% (text)
- E25_1: In T1, T_RAG versus C on O_Acc, for Senior engineers. — 23% (text)
- E27_1: In T1, T_RAG versus T_NoReranking on O_Acc. — 12% (text)
- E28_1: In T1, T_RAG versus T_Naive on O_MTTR. — 30% (text)
- E29_1: In T1, T_GPT4 versus T_Mistral on O_MTTR. — 24% (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_1 | main | In T1, T_RAG versus C on O_MTTR. | 62% | A5 |
| E2_1 | main | In T1, T_RAG versus C on O_Acc. | +24% | A5 |
| E3_1 | main | In T1, T_RAG versus C on O_Trust. | +41% | A5 |
