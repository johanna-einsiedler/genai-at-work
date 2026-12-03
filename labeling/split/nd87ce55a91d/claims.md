# The abstract's claims — Research on a Mental Health Service System Based on an Improved RAG Algorithm (nd87ce55a91d)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 4,574 input and 3,618 output tokens, about $0.05. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–2 (6,110 characters, ending at heading: DESIGN), 37 sentences.

7 sentences, 2 results: 2 with a number, 0 without (0 given one by the introduction); 1 restated in the introduction. Against the record: 2 exact, 0 consistent, 0 partial, 0 none; 7/8 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | —Mental health service systems face significant challenges, including high costs, limited accessibility, and a scarcity of expert resources. |  |  |  |  |  |  |
| A2 | method | This paper presents an AI -driven dual-layer service system optimized by the Retrieval - Augmented Generation (RAG) algorithm. |  |  |  |  |  |  |
| A3 | method | By incorporating a hybrid retrieval and dynamic r e-ranking mechanism, the system addresses issues such as knowledge hallucination, low recall rates, and inaccurate intervention suggestions commonly encountered in general large language models for psychological counseling. |  |  |  |  |  |  |
| A4 | method | The system deploys AI digital ag ents (first-line) in collaboration with human experts (second-line) to provide 24/7 mental health support. | 24/7 |  |  |  |  |  |
| A5 | result | Experimental results show that the optimized RAG system achieves a Top-5 knowledge recall accuracy of 99.35%. | Top-5, 99.35% |  | E4_1 | exact | 5 (abstract): not printed; 99.35% (abstract): exact in E4_1.mean_treat | 99.35 for mean_treat in E4_1 |
| A6 | result | After deployment, the system serves over 30,000 users monthly, increases expert efficiency by over 200%, and reduces service costs by 80%. | 30,000, 200%, 80% | I20 (p. 2): “Target pricing ≤20% of tr aditional counseling; our operations show >80% cost reduction.” I24 (p. 2): “Our system serves >30,000 users monthly, evidencing robust capacity and headroom for growth.” | E7_1, E8_1, E10_1 | exact | 30,000 (abstract): exact in E10_1.mean_treat; 200% (abstract): exact in E7_1.effect_reported; 80% (abstract): exact in E8_1.effect_reported; 20% (I20): exact in E7_1.mean_ref; 80% (I20): exact in E8_1.effect_reported; 30,000 (I24): exact in E10_1.mean_treat | 200% for effect_value in E7_1, 80% for effect_value in E8_1, and 30000 for mean_treat in E10_1 (note: The introduction restates the findings on users and cost reduction but does not mention the 200% increase in expert efficiency.) |
| A7 | other | This paper comprehensively discusses the system architecture, RAG optimization process, and real -world deployment evaluation, providing a reusable paradigm for the engineering implementation of mental health services. |  |  |  |  |  |  |

## Main estimates no claim rests on

- E1_1: In Simulation QA test, Hybrid Retrieval versus Baseline RAG on Recall@5, for full sample. — None (TABLE I., col Recall@5, row Hybrid Retrieval)
- E3_1: In Simulation QA test, Hybrid Retrieval versus Baseline RAG on Avg. Response time, for full sample. — None (TABLE I., col Avg.Response Time, row Hybrid Retrieval)
- E6_1: In Simulation QA test, Domain-Augmented RAG versus Baseline RAG on Avg. Response time, for full sample. — None (TABLE I., col Avg.Response Time, row Domain-Augmented RAG)
- E9_1: In Real-world deployment, Deployed System versus No comparison on User satisfaction (NPS), for full sample. — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E4_1 | main | In Simulation QA test, Domain-Augmented RAG versus Baseline RAG on Recall@5, for full sample. |  | A5 |
| E7_1 | main | In Real-world deployment, Deployed System versus Experts before system on Average cases handled per expert per day, for  | 200% | A6 |
| E8_1 | main | In Real-world deployment, Deployed System versus Market baseline on Average cost per consultation, for full sample. | 80% | A6 |
| E10_1 | main | In Real-world deployment, Deployed System versus No comparison on Monthly service usage, for full sample. |  | A6 |
