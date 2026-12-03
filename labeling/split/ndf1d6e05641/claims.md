# The abstract's claims — Intelligent Multi-Model Visualisation Framework Using Large Language Models (ndf1d6e05641)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 3,604 input and 3,731 output tokens, about $0.05. The abstract as printed in the PDF (p. 2, anchored); the introduction pp. 2–2 (2,277 characters, ending at heading: II. RELATED WORK), 10 sentences.

7 sentences, 2 results: 2 with a number, 0 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 2 exact, 0 consistent, 0 partial, 0 none; 4/4 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | The growth and spread of huge, non -homogeneous datasets in areas like healthcare, finance, and education has also created significant difficulties in providing data in a way that is useful enough to be accessible t o non -expert stakeholders. |  |  |  |  |  |  |
| A2 | background | Traditional methods of visualization, such as fixed dashboard displays and ready -made charts, have been suffic ient as a communication mechanism to trained analysts but often fail when communicating subtle information to users not prepared in the formal data science. |  |  |  |  |  |  |
| A3 | other | This paper introduces Intelligent Multi-Modal Visualization Framework using Large Language Models (IMVF-LLM), an end -to-end model that combines multimodal data integration, chain -of-thought style reasoning that relies on Large Language Models and automated declarative visualization generation to convert heterogeneous da ta sets into coherent human-readable narrative reports. |  |  |  |  |  |  |
| A4 | method | The framework relies on the state-of-the-art vision-language models including GPT-4, CLIP, Flamingo, BLIP-2, and MiniGPT-4 to do alignment between the vision and the visualization synthesis. |  |  |  |  |  |  |
| A5 | result | An organizational user study of 214 subjects, when controlled showed an increase by 71 percent in data understanding and an 18 percent enhancem ent in information storage as compared to either a visual or textual display. | 71 percent, 18 percent |  | est_6, est_7 | exact | 71 (abstract): exact in est_6.effect_reported; 18 (abstract): exact in est_6.text_quote | 71% for comprehension gain in est_6, 18% for retention gain in est_7 |
| A6 | result | Experimental assessment al so provided 22 per cent enhancement in the cross -modal retrieval accuracy and 92 per cent fidelity in generated Vega -Lite specifications over human generated counterparts. | 22 per cent, 92 per cent |  | est_1, est_3 | exact | 22 (abstract): exact in est_1.effect_reported; 92 (abstract): exact in est_3.mean_treat | 22% for cross-modal retrieval accuracy in est_1, 92% for Vega-Lite fidelity in est_3 |
| A7 | implication | Taken together, these results justify the enhanced generalizability of multi modal storytelling that i s based on LLM to analyze data in a variety of real-life applications. |  |  |  |  |  |  |

## Main estimates no claim rests on

- est_2: In Benchmark assessment, IMVF-LLM versus Standalone baselines (CLIP, Flamingo) on Anomaly detection accuracy. — +22pp (Table III, col Improvement, row Anomaly detection)
- est_4: In Benchmark assessment, IMVF-LLM versus Unimodal systems on Sentiment F1. — None (Table III, col IMVF-LLM, row Sentiment F1)
- est_5: In Visualization clarity rating, IMVF-LLM visualizations versus Manually designed D3.js equivalents on User clarity. — +47% (Table III, col Improvement, row User clarity (/5))
- est_8: In Controlled user study, Multimodal storytelling versus Text or visual representation on Insight time. — −30% (Table III, col IMVF-LLM, row Insight time)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_6 | main | In Controlled user study, Multimodal storytelling versus Text or visual representation on Comprehension gain. | +71% | A5 |
| est_7 | main | In Controlled user study, Multimodal storytelling versus Text or visual representation on Retention gain. | +18% | A5 |
| est_1 | main | In Benchmark assessment, IMVF-LLM versus Standalone baselines (CLIP, Flamingo) on mAP@5 retrieval. | +22% | A6 |
| est_3 | main | In Benchmark assessment, IMVF-LLM versus Specifications written by humans on Vega-Lite fidelity. |  | A6 |
