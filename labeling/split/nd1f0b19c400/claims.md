# The abstract's claims — From Text to Trust: Empowering AI-assisted Decision Making with Adaptive LLM-powered Analysis (nd1f0b19c400)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 14,832 input and 3,480 output tokens, about $0.07. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–2 (8,941 characters, ending at heading: 2 RELATED WORK), 40 sentences.

5 sentences, 2 results: 0 with a number, 2 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 1 consistent, 0 partial, 1 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | AI-assisted decision making becomes increasingly prevalent, yet individuals often fail to utilize AI-based decision aids appropriately especially when the AI explanations are absent, potentially as they do not reflect on AI’s decision recommendations critically. |  |  |  |  |  |  |
| A2 | background | Large language models (LLMs), with their exceptional conversational and analytical capabilities, present great opportunities to enhance AI-assisted decision making in the absence of AI explanations by providing natural-language-based analysis of AI’s decision recommendation, e.g., how each feature of a decision making task might contribute to the AI recommendation. |  |  |  |  |  |  |
| A3 | result | In this paper, via a randomized experiment, we first show that presenting LLM-powered analysis of each task feature, either sequentially or concurrently, does not significantly improve people’s AI-assisted decision performance. |  | I31 (p. 2): “Our experimental results show that presenting LLM-powered analysis either sequentially or concurrently to human decision makers does not significantly improve their decision accuracy compared to those decision makers who did not receive any LLM-powered analysis.” |  | none |  | The record lacks estimates for the effect of sequential or concurrent LLM-powered analysis compared to control on decision accuracy, as it only reports these comparisons as bar plots without printing numerical values. |
| A4 | method | To enable decision makers to better leverage LLM-powered analysis, we then propose an algorithmic framework to characterize the effects of LLM-powered analysis on human decisions and dynamically decide which analysis to present. |  |  |  |  |  |  |
| A5 | result | Our evaluation with human subjects shows that this approach effectively improves decision makers’ appropriate reliance on AI in AI-assisted decision making. |  | I37 (p. 2): “We find that compared to other baseline approaches for presenting LLM-powered analysis, when the LLM-powered analyses are selected using our algorithmic approach, human decision makers can achieve significantly higher accuracy in their final decisions and reduce overreliance on the AI model across different types of decision making tasks.” | E25_text, E26_text, E28_text, E29_text, E31_text, E32_text, E35_text, E70_1, E72_1, E73_1, E75_1, E76_1, E78_1, E79_1, est_E104, est_E105, est_E107, est_E113, est_E114, est_E116 | consistent |  |  |

## Claims the record does not back in full

- **A3** (none): “In this paper, via a randomized experiment, we first show that presenting LLM-powered analysis of each task feature, either sequentially or concurrently, does not significantly improve people’s AI-assisted decision performance.” — The record lacks estimates for the effect of sequential or concurrent LLM-powered analysis compared to control on decision accuracy, as it only reports these comparisons as bar plots without printing numerical values.

## Main estimates no claim rests on

- E37_text: In Income Prediction (Experiment 2), Alg versus Human-Solo on decision accuracy, for full sample. — None (text)
- E39_text: In Income Prediction (Experiment 2), Alg versus Human-Solo on underreliance, for full sample. — None (text)
- E40_Table2: In Income Prediction (Experiment 2), Seq versus None on number of interaction rounds, for full sample. — None (Table 2, col Income prediction, row Seq)
- E41_1: In Income Prediction (Experiment 2), Rank versus None on number of interaction rounds, for full sample. — None (Table 2, col Income prediction, row Rank)
- E42_1: In Income Prediction (Experiment 2), Alg versus None on number of interaction rounds, for full sample. — None (Table 2, col Income prediction, row Alg)
- E43_1: In Income Prediction (Experiment 2), Alg versus Seq on number of interaction rounds, for full sample. — None (text)
- E44_1: In Income Prediction (Experiment 2), Alg versus Rank on number of interaction rounds, for full sample. — None (text)
- E45_1: In Income Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI Correct. — None (Table 3, col Initial Analysis - AI Correct, row Income Prediction)
- E46_1: In Income Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI Incorrect. — None (Table 3, col Initial Analysis - AI Incorrect, row Income Prediction)
- E47_1: In Income Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI Correct vs AI Incorrect. — None (Table 3, col Initial Analysis - AI Correct, row Income Prediction)
- E48_1: In Income Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI Correct. — None (Table 3, col All Analyses - AI Correct, row Income Prediction)
- E49_1: In Income Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI Incorrect. — None (Table 3, col All Analyses - AI Incorrect, row Income Prediction)
- E50_1: In Income Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI Correct vs AI Incorrect. — None (Table 3, col All Analyses - AI Correct, row Income Prediction)
- E51_1: In Income Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI = Target. — None (Table 4, col Initial Analysis - AI = Target, row Income Prediction)
- E52_1: In Income Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI ≠ Target. — None (Table 4, col Initial Analysis - AI ≠ Target, row Income Prediction)
- E54_1: In Income Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI = Target. — None (Table 4, col All Analyses - AI = Target, row Income Prediction)
- E55_1: In Income Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI ≠ Target. — None (Table 4, col All Analyses - AI ≠ Target, row Income Prediction)
- est_E81: In Recidivism Prediction (Experiment 2), Alg versus Human-Solo on decision accuracy, for full sample. — None (text)
- est_E82: In Recidivism Prediction (Experiment 2), Alg versus Human-Solo on overreliance, for full sample. — None (text)
- est_E84: In Recidivism Prediction (Experiment 2), Seq versus None on number of interaction rounds, for full sample. — None (Table 2, col Recidivism prediction, row Seq)
- est_E85: In Recidivism Prediction (Experiment 2), Rank versus None on number of interaction rounds, for full sample. — None (Table 2, col Recidivism prediction, row Rank)
- est_E86: In Recidivism Prediction (Experiment 2), Alg versus None on number of interaction rounds, for full sample. — None (Table 2, col Recidivism prediction, row Alg)
- est_E87: In Recidivism Prediction (Experiment 2), Alg versus Seq on number of interaction rounds, for full sample. — None (Table 2, col Recidivism prediction, row Alg)
- est_E88: In Recidivism Prediction (Experiment 2), Alg versus Rank on number of interaction rounds, for full sample. — None (Table 2, col Recidivism prediction, row Alg)
- est_E89: In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI Correct. — None (Table 3, col Initial Analysis - AI Correct, row Recidivism Prediction)
- est_E90: In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI Incorrect. — None (Table 3, col Initial Analysis - AI Incorrect, row Recidivism Prediction)
- est_E91: In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI Correct vs AI Incorrect. — None (Table 3, col Initial Analysis - AI Correct, row Recidivism Prediction)
- est_E92: In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI Correct. — None (Table 3, col All Analyses - AI Correct, row Recidivism Prediction)
- est_E93: In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI Incorrect. — None (Table 3, col All Analyses - AI Incorrect, row Recidivism Prediction)
- est_E95: In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI = Target. — None (Table 4, col Initial Analysis - AI = Target, row Recidivism Prediction)
- est_E96: In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI ≠ Target. — None (Table 4, col Initial Analysis - AI ≠ Target, row Recidivism Prediction)
- est_E98: In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI = Target. — None (Table 4, col All Analyses - AI = Target, row Recidivism Prediction)
- est_E99: In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI ≠ Target. — None (Table 4, col All Analyses - AI ≠ Target, row Recidivism Prediction)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E25_text | main | In Income Prediction (Experiment 2), Alg versus Control on decision accuracy, for full sample. |  | A5 |
| E26_text | main | In Income Prediction (Experiment 2), Alg versus Control on overreliance, for full sample. |  | A5 |
| E28_text | main | In Income Prediction (Experiment 2), Alg versus Seq on decision accuracy, for full sample. |  | A5 |
| E29_text | main | In Income Prediction (Experiment 2), Alg versus Seq on overreliance, for full sample. |  | A5 |
| E31_text | main | In Income Prediction (Experiment 2), Alg versus Rank on decision accuracy, for full sample. |  | A5 |
| E32_text | main | In Income Prediction (Experiment 2), Alg versus Rank on overreliance, for full sample. |  | A5 |
| E35_text | main | In Income Prediction (Experiment 2), Alg versus All on overreliance, for full sample. |  | A5 |
| E70_1 | main | In Recidivism Prediction (Experiment 2), Alg versus Control on overreliance, for full sample. |  | A5 |
| E72_1 | main | In Recidivism Prediction (Experiment 2), Alg versus Seq on decision accuracy, for full sample. |  | A5 |
| E73_1 | main | In Recidivism Prediction (Experiment 2), Alg versus Seq on overreliance, for full sample. |  | A5 |
| E75_1 | main | In Recidivism Prediction (Experiment 2), Alg versus Rank on decision accuracy, for full sample. |  | A5 |
| E76_1 | main | In Recidivism Prediction (Experiment 2), Alg versus Rank on overreliance, for full sample. |  | A5 |
| E78_1 | main | In Recidivism Prediction (Experiment 2), Alg versus All on decision accuracy, for full sample. |  | A5 |
| E79_1 | main | In Recidivism Prediction (Experiment 2), Alg versus All on overreliance, for full sample. |  | A5 |
| est_E104 | main | In Income Prediction (Experiment 3), Alg versus Seq on decision accuracy, for full sample. |  | A5 |
| est_E105 | main | In Income Prediction (Experiment 3), Alg versus Seq on overreliance, for full sample. |  | A5 |
| est_E107 | main | In Income Prediction (Experiment 3), Alg versus Rank on decision accuracy, for full sample. |  | A5 |
| est_E113 | main | In Recidivism Prediction (Experiment 3), Alg versus Seq on decision accuracy, for full sample. |  | A5 |
| est_E114 | main | In Recidivism Prediction (Experiment 3), Alg versus Seq on overreliance, for full sample. |  | A5 |
| est_E116 | main | In Recidivism Prediction (Experiment 3), Alg versus Rank on decision accuracy, for full sample. |  | A5 |
