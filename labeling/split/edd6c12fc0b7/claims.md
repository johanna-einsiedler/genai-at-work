# The abstract's claims — Essays on Using Large Language Models in Forecasting and Knowledge Augmentation (edd6c12fc0b7)

Two calls run 2026-11-30 23:32 with gemini-3.1-pro-preview, prompt version de773e57b5; 37,281 input and 13,076 output tokens, about $0.23. The abstract as printed in the PDF (p. 3, anchored); the introduction pp. 3–18 (22,670 characters, ending at heading: 1.2 Related Work), 165 sentences.

18 sentences, 2 results: 1 with a number, 1 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 0 exact, 1 consistent, 0 partial, 1 none; 0/1 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Large language models (LLMs) have advanced rapidly, raising new questions about how their capabilities are evaluated and how they interact with individuals and surrounding communities. |  |  |  |  |  |  |
| A2 | other | This dissertation examines the usage of LLMs across three contexts. | three |  |  |  |  |  |
| A3 | method | It begins by developing a framework for assessing models in isolation on event-based forecasting tasks. |  |  |  |  |  |  |
| A4 | method | It then introduces humans into the loop, evaluating how the value of human–AI collaboration shifts as model capabilities improve. |  |  |  |  |  |  |
| A5 | method | Finally, it moves beyond controlled settings to examine how the diffusion of LLMs correlates with patterns of participation in an online knowledgesharing community. |  |  |  |  |  |  |
| A6 | other | Chapter 1 discusses the evaluation of LLMs on event-based forecasting. | 1 |  |  |  |  |  |
| A7 | method | This chapter proposes a backtesting framework that evaluates forecasts of public events based only on knowledge that was available before the event occurred. |  |  |  |  |  |  |
| A8 | method | The framework uses frozen context snapshots: forecasting questions paired with contemporaneous, structured summaries of web search results relevant to the questions. |  |  |  |  |  |  |
| A9 | method | The pipeline collects unresolved questions from prediction markets and captures their supporting context at the time of collection, eliminating temporal contamination. |  |  |  |  |  |  |
| A10 | other | Chapter 2 examines how the value of human–AI collaboration changes as LLM systems become more capable. | 2 |  |  |  |  |  |
| A11 | method | We provide an empirical instantiation through the case of short story writing. |  |  |  |  |  |  |
| A12 | result | From the point of view of speed and quality, our experiment characterizes the progression in three stages: (a) AI provides limited benefit, (b) humans and AI achieve synergy, and (c) the marginal contribution of human input declines. | three |  |  | none | three (abstract): not printed | a qualitative statement describing a conceptual framework of three stages across the three AI models, rather than a specific numerical estimate (note: The introduction only contains the table of contents for Chapter 2, which outlines the section titles but does not state the findings.) |
| A13 | implication | The findings suggest that, as AI capabilities continue to advance, the nature of human–AI collaboration may be redefined, with the human role shifting from direct performance augmentation toward fostering exploration and conceptual diversity. |  |  |  |  |  |  |
| A14 | other | Chapter 3 turns to how the diffusion of LLMs correlates with patterns of contributor engagement on online knowledge communities. | 3 |  |  |  |  |  |
| A15 | method | Through a descriptive, correlational analysis of Stack Overflow, we document patterns and shifts in contributor engagement following the release of ChatGPT. |  |  |  |  |  |  |
| A16 | method | We cluster 394,295 users into canonical contributor profiles based on pre-ChatGPT behavioral data. | 394,295 |  |  |  |  |  |
| A17 | method | Using a two-step method combining graph-based community detection and guided Latent Dirichlet Allocation, we identify nine user roles. | two, nine |  |  |  |  |  |
| A18 | result | A matched panel comparison with a difference-in-differences-style specification documents bounded heterogeneity across clusters within a context of platform-wide decline. |  |  | E_T4_O5_C1_Ref_T3.5, E_T4_O5_C1_Int_T3.5_b2, E_T4_O5_C2_Ref_T3.5, E_T4_O5_C2_Int_T3.5_b2, E_T4_O5_C3_Ref_T3.5, E_T4_O5_C3_Int_T3.5_b2, E_T4_O5_C4_Ref_T3.5, E_T4_O5_C4_Int_T3.5_b2, E_T4_O5_C5_Ref_T3.5, E_T4_O5_C5_Int_T3.5_b2, E_T4_O5_C6_Ref_T3.5, E_T4_O5_C6_Int_T3.5_b2, E_T4_O5_C7_Ref_T3.5, E_T4_O5_C7_Int_T3.5_b2, E_T4_O5_C8_Ref_T3.5, E_T4_O5_C8_Int_T3.5_b2, E_T4_O5_C9_Ref_T3.5, E_T4_O5_C9_Int_T3.5_b2, est_T4_O6_C1_Ref_1, est_T4_O6_C1_Int_1, est_T4_O6_C2_Ref_1, est_T4_O6_C2_Int_1, est_T4_O6_C3_Ref_1, est_T4_O6_C3_Int_1, est_T4_O6_C4_Ref_1, est_T4_O6_C4_Int_1, est_T4_O6_C5_Ref_1, est_T4_O6_C5_Int_1, est_T4_O6_C6_Ref_1, est_T4_O6_C6_Int_1, est_T4_O6_C7_Ref_1, est_T4_O6_C7_Int_1, est_T4_O6_C8_Ref_1, est_T4_O6_C8_Int_1, est_T4_O6_C9_Ref_1, est_T4_O6_C9_Int_1 | consistent |  |  (note: The introduction only contains the table of contents for Chapter 3, which lists the sections but does not state the results.) |

## Claims the record does not back in full

- **A12** (none): “From the point of view of speed and quality, our experiment characterizes the progression in three stages: (a) AI provides limited benefit, (b) humans and AI achieve synergy, and (c) the marginal contribution of human input declines.” — a qualitative statement describing a conceptual framework of three stages across the three AI models, rather than a specific numerical estimate

## Main estimates no claim rests on

- E1_main: In Prompt Granularity Prediction, Event-level prompting GPT-4o versus Market-level prompting GPT-4o on Brier score. — −0.018 (Table 1.5, col Estimate, row GPT-4o)
- E2_main: In Prompt Granularity Prediction, Event-level prompting GPT-5 versus Market-level prompting GPT-5 on Brier score. — −0.003 (Table 1.5, col Estimate, row GPT-5)
- E3_main: In Prompt Granularity Prediction, Without context snapshots versus With context snapshots on Brier score. — 0.019*** (Table 1.4, col Coefficient, row Context)
- E4_main: In Prompt Granularity Prediction, GPT-5 model versus GPT-4o model on Brier score. — -0.016*** (Table 1.4, col Coefficient, row Model)
- E5_main: In Context Ensemble Prediction, Three context snapshots versus Single context snapshot on Brier score. — None (text)
- E6_main: In Context Ensemble Prediction, Three context snapshots versus Single context snapshot on Brier score, for Sports. — None (text)
- E7_main: In Context Ensemble Prediction, Three context snapshots versus Single context snapshot on Brier score, for Politics. — None (text)
- E8_main: In Context Ensemble Prediction, Three context snapshots versus Single context snapshot on Brier score, for Economics. — None (text)
- E9_main: In Context Ensemble Prediction, Three context snapshots versus Single context snapshot on Brier score, for Entertainment. — None (text)
- E10_main: In Context Ensemble Prediction, Three context snapshots versus Single context snapshot on Brier score, for Other. — None (text)
- E11_main: In Short Story Writing, Revision (GPT-2) versus Writing (GPT-2 assigned group) on log-completion time. — −0.20** (Table 2.4, col GPT-2 T, row Revision)
- E12_main: In Short Story Writing, Selection (GPT-2) versus Writing (GPT-2 assigned group) on log-completion time. — −0.83*** (Table 2.4, col GPT-2 T, row Selection)
- E13_main: In Short Story Writing, Computer (GPT-2) versus Writing (GPT-2 assigned group) on log-completion time. — −3.10*** (Table 2.4, col GPT-2 T, row Computer)
- E17_main: In Short Story Writing, Revision (GPT-2) versus Writing (GPT-2 assigned group) on story quality. — −27.08*** (Table 2.4, col GPT-2 Q, row Revision)
- E18_main: In Short Story Writing, Selection (GPT-2) versus Writing (GPT-2 assigned group) on story quality. — −57.88*** (Table 2.4, col GPT-2 Q, row Selection)
- E19_main: In Short Story Writing, Computer (GPT-2) versus Writing (GPT-2 assigned group) on story quality. — −57.88*** (Table 2.4, col GPT-2 Q, row Computer)
- E23_main: In Short Story Writing, Revision (GPT-3) versus Writing (GPT-3 assigned group) on log-completion time. — −0.35*** (Table 2.4, col GPT-3 T, row Revision)
- E24_main: In Short Story Writing, Selection (GPT-3) versus Writing (GPT-3 assigned group) on log-completion time. — −1.11*** (Table 2.4, col GPT-3 T, row Selection)
- E25_main: In Short Story Writing, Computer (GPT-3) versus Writing (GPT-3 assigned group) on log-completion time. — −5.74*** (Table 2.4, col GPT-3 T, row Computer)
- E29_main: In Short Story Writing, Revision (GPT-3) versus Writing (GPT-3 assigned group) on story quality. — −10.24* (Table 2.4, col GPT-3 Q, row Revision)
- E30_main: In Short Story Writing, Selection (GPT-3) versus Writing (GPT-3 assigned group) on story quality. — 4.80 (Table 2.4, col GPT-3 Q, row Selection)
- E31_main: In Short Story Writing, Computer (GPT-3) versus Writing (GPT-3 assigned group) on story quality. — −45.13* (Table 2.4, col GPT-3 Q, row Computer)
- E35_main: In Short Story Writing, Revision (GPT-4) versus Writing (GPT-4 assigned group) on log-completion time. — −0.76*** (Table 2.4, col GPT-4 T, row Revision)
- E36_main: In Short Story Writing, Selection (GPT-4) versus Writing (GPT-4 assigned group) on log-completion time. — −1.60*** (Table 2.4, col GPT-4 T, row Selection)
- E37_main: In Short Story Writing, Computer (GPT-4) versus Writing (GPT-4 assigned group) on log-completion time. — −3.98*** (Table 2.4, col GPT-4 T, row Computer)
- E41_T2.4: In Short Story Writing, Revision (GPT-4) versus Writing (GPT-4 assigned group) on story quality. — 30.65*** (Table 2.4, col GPT-4 Q, row Revision)
- E42_T2.4: In Short Story Writing, Selection (GPT-4) versus Writing (GPT-4 assigned group) on story quality. — 31.81*** (Table 2.4, col GPT-4 Q, row Selection)
- E43_T2.4: In Short Story Writing, Computer (GPT-4) versus Writing (GPT-4 assigned group) on story quality. — 31.81** (Table 2.4, col GPT-4 Q, row Computer)
- E_T4_O7_C1_Ref_T3.6: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average question length, for matched reference group for Disciplined Users. — 0.115*** (Table 3.6, col β1 Estimate, row Disciplined Users)
- E_T4_O7_C1_Int_T3.6_b2: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average question length, for Disciplined Users vs matched reference group. — −0.043 (Table 3.6, col β2 Estimate, row Disciplined Users)
- E_T4_O7_C2_Ref_T3.6: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average question length, for matched reference group for Steadfast Contributors. — 0.128*** (Table 3.6, col β1 Estimate, row Steadfast Contributors)
- E_T4_O7_C2_Int_T3.6_b2: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average question length, for Steadfast Contributors vs matched reference group. — −0.030 (Table 3.6, col β2 Estimate, row Steadfast Contributors)
- E_T4_O7_C3_Ref_T3.6: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average question length, for matched reference group for Solution Seekers. — 0.084*** (Table 3.6, col β1 Estimate, row Solution Seekers)
- E_T4_O7_C3_Int_T3.6_b2: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average question length, for Solution Seekers vs matched reference group. — −0.006 (Table 3.6, col β2 Estimate, row Solution Seekers)
- E_T4_O7_C4_Ref_T3.6: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average question length, for matched reference group for Thread Revivers. — 0.123*** (Table 3.6, col β1 Estimate, row Thread Revivers)
- E_T4_O7_C4_Int_T3.6_b2: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average question length, for Thread Revivers vs matched reference group. — −0.025 (Table 3.6, col β2 Estimate, row Thread Revivers)
- E_T4_O7_C5_Ref_T3.6: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average question length, for matched reference group for Low-Feedback Answerers. — 0.071*** (Table 3.6, col β1 Estimate, row Low-Feedback Answerers)
- E_T4_O7_C5_Int_T3.6_b2: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average question length, for Low-Feedback Answerers vs matched reference group. — 0.040 (Table 3.6, col β2 Estimate, row Low-Feedback Answerers)
- est_T4_O7_C6_Ref_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average question length, for matched reference group for Post Retractors. — 0.118*** (Table 3.6, col β1 Estimate, row Post Retractors)
- est_T4_O7_C6_Int_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average question length, for Post Retractors vs matched reference group. — 0.074*** (Table 3.6, col β2 Estimate, row Post Retractors)
- est_T4_O7_C7_Ref_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average question length, for matched reference group for Viral Askers. — 0.123*** (Table 3.6, col β1 Estimate, row Viral Askers)
- est_T4_O7_C7_Int_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average question length, for Viral Askers vs matched reference group. — −0.011 (Table 3.6, col β2 Estimate, row Viral Askers)
- est_T4_O7_C8_Ref_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average question length, for matched reference group for Expert Answerers. — 0.114* (Table 3.6, col β1 Estimate, row Expert Answerers)
- est_T4_O7_C8_Int_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average question length, for Expert Answerers vs matched reference group. — −0.038 (Table 3.6, col β2 Estimate, row Expert Answerers)
- est_T4_O7_C9_Ref_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average question length, for matched reference group for Peak Performers. — −0.002 (Table 3.6, col β1 Estimate, row Peak Performers)
- est_T4_O7_C9_Int_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average question length, for Peak Performers vs matched reference group. — 0.101 (Table 3.6, col β2 Estimate, row Peak Performers)
- est_T4_O8_C1_Ref_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average answer length, for matched reference group for Disciplined Users. — 0.049** (Table 3.8, col β1 Estimate, row Disciplined Users)
- est_T4_O8_C1_Int_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average answer length, for Disciplined Users vs matched reference group. — 0.028 (Table 3.8, col β2 Estimate, row Disciplined Users)
- est_T4_O8_C2_Ref_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average answer length, for matched reference group for Steadfast Contributors. — 0.060*** (Table 3.8, col β1 Estimate, row Steadfast Contributors)
- est_T4_O8_C2_Int_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average answer length, for Steadfast Contributors vs matched reference group. — 0.013 (Table 3.8, col β2 Estimate, row Steadfast Contributors)
- est_T4_O8_C3_Ref_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average answer length, for matched reference group for Solution Seekers. — 0.039** (Table 3.8, col β1 Estimate, row Solution Seekers)
- est_T4_O8_C3_Int_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average answer length, for Solution Seekers vs matched reference group. — 0.022 (Table 3.8, col β2 Estimate, row Solution Seekers)
- est_T4_O8_C4_Ref_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average answer length, for matched reference group for Thread Revivers. — 0.052*** (Table 3.8, col β1 Estimate, row Thread Revivers)
- est_T4_O8_C4_Int_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average answer length, for Thread Revivers vs matched reference group. — −0.018* (Table 3.8, col β2 Estimate, row Thread Revivers)
- est_T4_O8_C5_Ref_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average answer length, for matched reference group for Low-Feedback Answerers. — 0.085*** (Table 3.8, col β1 Estimate, row Low-Feedback Answerers)
- est_T4_O8_C5_Int_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average answer length, for Low-Feedback Answerers vs matched reference group. — 0.012 (Table 3.8, col β2 Estimate, row Low-Feedback Answerers)
- est_T4_O8_C6_Ref_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average answer length, for matched reference group for Post Retractors. — 0.133*** (Table 3.8, col β1 Estimate, row Post Retractors)
- est_T4_O8_C6_Int_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average answer length, for Post Retractors vs matched reference group. — −0.003 (Table 3.8, col β2 Estimate, row Post Retractors)
- est_T4_O8_C7_Ref_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average answer length, for matched reference group for Viral Askers. — 0.052*** (Table 3.8, col β1 Estimate, row Viral Askers)
- est_T4_O8_C7_Int_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average answer length, for Viral Askers vs matched reference group. — −0.023 (Table 3.8, col β2 Estimate, row Viral Askers)
- E_T4_O8_C8_Ref_est_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average answer length, for matched reference group for Expert Answerers. — 0.048 (Table 3.8, col β1 Estimate, row Expert Answerers)
- E_T4_O8_C8_Int_est_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average answer length, for Expert Answerers vs matched reference group. — −0.017 (Table 3.8, col β2 Estimate, row Expert Answerers)
- E_T4_O8_C9_Ref_est_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average answer length, for matched reference group for Peak Performers. — 0.042 (Table 3.8, col β1 Estimate, row Peak Performers)
- E_T4_O8_C9_Int_est_1: In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average answer length, for Peak Performers vs matched reference group. — −0.052 (Table 3.8, col β2 Estimate, row Peak Performers)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E_T4_O5_C1_Ref_T3.5 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly qu | −1.191*** | A18 |
| E_T4_O5_C1_Int_T3.5_b2 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly qu | −0.083 | A18 |
| E_T4_O5_C2_Ref_T3.5 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly qu | −1.238*** | A18 |
| E_T4_O5_C2_Int_T3.5_b2 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly qu | 0.168*** | A18 |
| E_T4_O5_C3_Ref_T3.5 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly qu | −1.224*** | A18 |
| E_T4_O5_C3_Int_T3.5_b2 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly qu | −0.105*** | A18 |
| E_T4_O5_C4_Ref_T3.5 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly qu | −1.151*** | A18 |
| E_T4_O5_C4_Int_T3.5_b2 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly qu | −0.056*** | A18 |
| E_T4_O5_C5_Ref_T3.5 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly qu | −1.149*** | A18 |
| E_T4_O5_C5_Int_T3.5_b2 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly qu | −0.057 | A18 |
| E_T4_O5_C6_Ref_T3.5 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly qu | −1.174*** | A18 |
| E_T4_O5_C6_Int_T3.5_b2 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly qu | −0.591*** | A18 |
| E_T4_O5_C7_Ref_T3.5 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly qu | −1.339*** | A18 |
| E_T4_O5_C7_Int_T3.5_b2 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly qu | 0.245*** | A18 |
| E_T4_O5_C8_Ref_T3.5 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly qu | −1.135*** | A18 |
| E_T4_O5_C8_Int_T3.5_b2 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly qu | 0.105 | A18 |
| E_T4_O5_C9_Ref_T3.5 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly qu | −1.455*** | A18 |
| E_T4_O5_C9_Int_T3.5_b2 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly qu | −0.257 | A18 |
| est_T4_O6_C1_Ref_1 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly an | −1.083*** | A18 |
| est_T4_O6_C1_Int_1 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly an | 0.269* | A18 |
| est_T4_O6_C2_Ref_1 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly an | −1.278*** | A18 |
| est_T4_O6_C2_Int_1 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly an | 0.218*** | A18 |
| est_T4_O6_C3_Ref_1 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly an | −1.207*** | A18 |
| est_T4_O6_C3_Int_1 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly an | −0.181* | A18 |
| est_T4_O6_C4_Ref_1 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly an | −1.061*** | A18 |
| est_T4_O6_C4_Int_1 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly an | −0.129*** | A18 |
| est_T4_O6_C5_Ref_1 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly an | −1.257*** | A18 |
| est_T4_O6_C5_Int_1 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly an | −0.151* | A18 |
| est_T4_O6_C6_Ref_1 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly an | −1.176*** | A18 |
| est_T4_O6_C6_Int_1 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly an | −0.442*** | A18 |
| est_T4_O6_C7_Ref_1 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly an | −1.009*** | A18 |
| est_T4_O6_C7_Int_1 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly an | −0.140*** | A18 |
| est_T4_O6_C8_Ref_1 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly an | −1.094*** | A18 |
| est_T4_O6_C8_Int_1 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly an | 0.289* | A18 |
| est_T4_O6_C9_Ref_1 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly an | −1.688*** | A18 |
| est_T4_O6_C9_Int_1 | main | In Stack Overflow Participation, Stack Overflow after ChatGPT versus Stack Overflow before ChatGPT on average monthly an | 0.116 | A18 |
