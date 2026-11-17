# The abstract's claims — Who Needs What Explanation? How User Traits Affect Explanation Effectiveness in AI-Assisted Decision-Making (3357dbbc74ac)

Two calls run 2026-11-17 12:34 with gemini-3.1-pro-preview, prompt version de773e57b5; 11,384 input and 4,087 output tokens, about $0.07. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–2 (6,007 characters, ending at heading: 2 Related Work), 31 sentences.

8 sentences, 2 results: 0 with a number, 2 without (1 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 0 consistent, 2 partial, 0 none; 0/1 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Can personalized AI explanations improve human-AI team performance? |  |  |  |  |  |  |
| A2 | background | Motivated by research on individual diferences in cognitive science, we examine whether user characteristics infuence the effectiveness of AI explanations in AI-assisted decision making. |  |  |  |  |  |  |
| A3 | method | We study this question through preregistered experiments in two tasks. | two |  |  |  |  |  |
| A4 | result | In a sentiment-analysis task, we fnd that individual diferences in user characteristics shape how users respond to explanations, but these diferences do not lead to human-AI complementarity, where the joint performance of humans and AI exceeds that of either alone. |  | I21 (p. 2): “Our results revealed a signifcant interaction efect between need for cognition and explanation length on task performance and provided evidence for interaction between experience and explanation length on performance.” I22 (p. 2): “However, overall, participants performed worse with AI assistance than without it, regardless of whether explanations were provided.” I23 (p. 2): “The results suggest that while users characteristics do infuence how people respond explanations, there is limited potential for personalization to enhance complementarity in this setting.” | E9_1, E9_2, E13_1, E13_2, E14_1 | partial |  | The record contains the interaction estimates for need for cognition and experience with explanation length, but lacks estimates comparing AI assistance to the no-AI control to support the overall worse performance and lack of complementarity. |
| A5 | method | Motivated by this limitation, we design a new geography-guessing task in which humans and AI possess complementary strengths. |  |  |  |  |  |  |
| A6 | result | In this setting, we again observe that user characteristics interact with explanation types, and now these efects also contribute to complementarity. |  | I28 (p. 2): “We again recruited 400 participants from Prolifc and found a signifcant interaction efect between openness and explanation modality on performance, as well as evidence for an interaction between travel experience and modality on performance.” I29 (p. 2): “Participants who received AI assistance with explanations showed improved overall performance and achieved complementarity, and these benefts were more pronounced when the explanation format aligned with their personality traits.” | E24_1, E25_1, E26_1, E26_2, E34_1, E34_2, E35_1 | partial | 400 (I28): not printed | The record contains the interaction estimates for openness and experience with explanation modality, and shows the performance of humans with AI compared to AI alone, but lacks the estimates comparing human-AI joint performance against the no-AI control required to fully demonstrate complementarity. |
| A7 | implication | These results suggest that tailoring explanations to individual users can improve performance and provide valuable insights into how personalization may enhance human-AI collaboration. |  |  |  |  |  |  |
| A8 | other | CCS Concepts • Human-centered computing → Empirical studies in HCI. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A4** (partial): “In a sentiment-analysis task, we fnd that individual diferences in user characteristics shape how users respond to explanations, but these diferences do not lead to human-AI complementarity, where the joint performance of humans and AI exceeds that of either alone.” — The record contains the interaction estimates for need for cognition and experience with explanation length, but lacks estimates comparing AI assistance to the no-AI control to support the overall worse performance and lack of complementarity.
- **A6** (partial): “In this setting, we again observe that user characteristics interact with explanation types, and now these efects also contribute to complementarity.” — The record contains the interaction estimates for openness and experience with explanation modality, and shows the performance of humans with AI compared to AI alone, but lacks the estimates comparing human-AI joint performance against the no-AI control required to fully demonstrate complementarity.

## Main estimates no claim rests on

- E5_1: In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Openness (Continuous) — -0.0040 (Table 1, col Coef., row Interaction)
- E11_1: In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Medium NFC — 1.8 (text)
- E12_1: In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for High NFC — 4 (text)
- E23_1: In Task 2, Unexplained AI versus AI Alone on Task Accuracy, for Full sample — None (text)
- E30_1: In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for NFC (Continuous) — 0.0006 (Table 5, col Coef., row Interaction)
- E51_1: In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for Low NFC — None (Figure 20)
- E66_1: In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for High Experience — None (Figure 19)
- E70_1: In Task 2, Visual-Based Explanation versus Unexplained AI on Reliance, for Full sample — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E9_1 | main | In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for NFC (Continuous) | -0.0316 | A4 |
| E9_2 | robustness | In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for NFC (Continuous) | −0.032 | A4 |
| E13_1 | main | In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Experience (Continuous) | -0.0116 | A4 |
| E13_2 | robustness | In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Experience (Continuous) | −0.012 | A4 |
| E14_1 | main | In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for High vs Not High Experience | −0.060 | A4 |
| E24_1 | main | In Task 2, Text-Based Explanation versus AI Alone on Task Accuracy, for Full sample |  | A6 |
| E25_1 | main | In Task 2, Visual-Based Explanation versus AI Alone on Task Accuracy, for Full sample |  | A6 |
| E26_1 | main | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Openness (Continuous) | -0.0346 | A6 |
| E26_2 | robustness | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Openness (Continuous) | −0.035 | A6 |
| E34_1 | main | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Experience (Continuous) | 0.0208 | A6 |
| E34_2 | robustness | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Experience (Continuous) | 0.021 | A6 |
| E35_1 | main | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for High vs Not High Experience | 0.084 | A6 |
