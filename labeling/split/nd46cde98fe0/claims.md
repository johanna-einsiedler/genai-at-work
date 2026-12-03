# The abstract's claims — EnterpriseVal: Quantifying the Efficacy, Reliability and Value of Generative AI in the Enterprise (nd46cde98fe0)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 4,835 input and 4,285 output tokens, about $0.06. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–2 (5,537 characters, ending at heading: 2. Background and Related Work), 25 sentences.

7 sentences, 1 results: 1 with a number, 0 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 0 exact, 0 consistent, 1 partial, 0 none; 6/6 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Frontier language models now produce professional deliverables that expert graders judge to match human work on a substantial share of economically valuable tasks, yet most enterprise GenAI initiatives fail to show a measurable business effect and a large fraction of agentic projects are expected to be cancelled. |  |  |  |  |  |  |
| A2 | background | We argue that this is substantially ameasurementproblem: public benchmarks answer “what can the model do?”, whereas a deployment decision requires “is this workflow fit, reliable, safe and worth scaling - here, on our data, under our controls?”. |  |  |  |  |  |  |
| A3 | other | We presentEnterpriseVal, a use-case-level evaluation system that closes this gap. |  |  |  |  |  |  |
| A4 | method | It comprises (i) a formal specification of the use case and of the frozen socio-technical configuration under test, model, prompts, retrieval, tools, guardrails and human oversight, with an autonomy level and consequence tier that jointly set the required evaluation intensity; (ii) a metric catalogue spanning fidelity, utility, efficiency, reliability, assurance and oversight; (iii) a grading protocol that scales blinded expert judgement with calibrated LLM-as-judge scoring through prediction-powered inference; (iv) a two-tier threshold gate, stated as an executable algorithm, that maps metric vectors with confidence bounds to REJECT/CONDITIONAL/SCALEdecisions; and (v) a value-and-risk model in which the reviewer catch rate is a measured parameter. | two-tier |  |  |  |  |  |
| A5 | method | We report a pilot across three workflows in a global bank. | three |  |  |  |  |  |
| A6 | result | In credit-memo drafting, human-graded citation precision reached 88% and hallucination rate 1.6% for the best model against gates of 70% and 5%; in procedure transformation, analyst refinement effort fell from an estimated 27.4 to 2.9 hours per document. | 88%, 1.6%, 70%, 5%, 27.4, 2.9 |  | E1_main, E5_main, E10_main, E12_main | partial | 88% (abstract): exact in E1_main.mean_treat; 1.6% (abstract): exact in E1_main.text_quote; 70% (abstract): exact in E1_main.quote; 5% (abstract): exact in E5_main.quote; 27.4 (abstract): exact in E10_main.mean_ref; 2.9 (abstract): exact in E12_main.mean_treat | The record lacks the gates of 70% and 5%, which are predefined thresholds rather than estimated quantities. It exactly matches 88% (mean_treat in E1_main), 1.6% (mean_treat in E5_main), 27.4 (mean_ref in E10_main), and 2.9 (mean_treat in E12_main). ⚑ every stated number printed, but not called exact |
| A7 | other | We separate established results, documented pilot evidence, the proposed system and open hypotheses, and specify the experiments required for full validation. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A6** (partial): “In credit-memo drafting, human-graded citation precision reached 88% and hallucination rate 1.6% for the best model against gates of 70% and 5%; in procedure transformation, analyst refinement effort fell from an estimated 27.4 to 2.9 hours per document.” — The record lacks the gates of 70% and 5%, which are predefined thresholds rather than estimated quantities. It exactly matches 88% (mean_treat in E1_main), 1.6% (mean_treat in E5_main), 27.4 (mean_ref in E10_main), and 2.9 (mean_treat in E12_main).

## Main estimates no claim rests on

- E2_main: In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Key-element capture. — None (Table 4, col Gemini 2.5, Llama 4, row Key-element capture)
- E3_main: In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Overall accuracy (composite). — None (Table 4, col Gemini 2.5, Llama 4, row Overall accuracy (composite))
- E4_main: In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Irrelevance rate. — None (Table 4, col Gemini 2.5, Llama 4, row Irrelevance rate↓)
- E6_main: In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Guidance precision. — None (Table 4, col Gemini 2.5, Llama 4, row Guidance precision)
- E7_main: In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Guidance recall. — None (Table 4, col Gemini 2.5, Llama 4, row Guidance recall)
- E8_main: In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Efficacy Index (equal weights). — None (text)
- E9_main: In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Efficacy Index (fidelity-weighted weights). — None (text)
- E11_main: In Use Case C: procedure transformation, pipeline v1 versus Manual on Estimated effort per procedure, for v2 subset. — None (Table 7, col Manual, v1, row Mean (v2 subset, n=7))
- E13_main: In Use Case C: procedure transformation, pipeline v2 versus pipeline v1 on Estimated effort per procedure, for v2 subset. — None (Table 7, col v1, v2, row Mean (v2 subset, n=7))

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_main | main | In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Citation precision (lenient). |  | A6 |
| E5_main | main | In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Hallucination rate. |  | A6 |
| E10_main | main | In Use Case C: procedure transformation, pipeline v1 versus Manual on Estimated effort per procedure. | -61% | A6 |
| E12_main | main | In Use Case C: procedure transformation, pipeline v2 versus Manual on Estimated effort per procedure, for v2 subset. | -88% | A6 |
