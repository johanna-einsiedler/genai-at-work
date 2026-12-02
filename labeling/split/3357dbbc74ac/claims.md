# The abstract's claims — Who Needs What Explanation? How User Traits Affect Explanation Effectiveness in AI-Assisted Decision-Making (3357dbbc74ac)

Two calls run 2026-11-30 23:24 with gemini-3.1-pro-preview, prompt version de773e57b5; 15,159 input and 3,062 output tokens, about $0.07. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–2 (6,007 characters, ending at heading: 2 Related Work), 31 sentences.

8 sentences, 2 results: 0 with a number, 2 without (1 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 0 consistent, 2 partial, 0 none; 0/1 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Can personalized AI explanations improve human-AI team performance? |  |  |  |  |  |  |
| A2 | background | Motivated by research on individual diferences in cognitive science, we examine whether user characteristics infuence the effectiveness of AI explanations in AI-assisted decision making. |  |  |  |  |  |  |
| A3 | method | We study this question through preregistered experiments in two tasks. | two |  |  |  |  |  |
| A4 | result | In a sentiment-analysis task, we fnd that individual diferences in user characteristics shape how users respond to explanations, but these diferences do not lead to human-AI complementarity, where the joint performance of humans and AI exceeds that of either alone. |  | I21 (p. 2): “Our results revealed a signifcant interaction efect between need for cognition and explanation length on task performance and provided evidence for interaction between experience and explanation length on performance.” I22 (p. 2): “However, overall, participants performed worse with AI assistance than without it, regardless of whether explanations were provided.” I23 (p. 2): “The results suggest that while users characteristics do infuence how people respond explanations, there is limited potential for personalization to enhance complementarity in this setting.” | est42_tab2, est42_tab8, est43_tab3, est43_tab9 | partial |  | The record contains the interaction effects between user characteristics (need for cognition, experience) and explanation type, but lacks estimates comparing AI assistance to no AI assistance to support the claim that participants performed worse with AI than without it (lack of complementarity). |
| A5 | method | Motivated by this limitation, we design a new geography-guessing task in which humans and AI possess complementary strengths. |  |  |  |  |  |  |
| A6 | result | In this setting, we again observe that user characteristics interact with explanation types, and now these efects also contribute to complementarity. |  | I28 (p. 2): “We again recruited 400 participants from Prolifc and found a signifcant interaction efect between openness and explanation modality on performance, as well as evidence for an interaction between travel experience and modality on performance.” I29 (p. 2): “Participants who received AI assistance with explanations showed improved overall performance and achieved complementarity, and these benefts were more pronounced when the explanation format aligned with their personality traits.” | est85_tab4, est85_tab11, est87_tab6, est87_tab13, est88_tab14 | partial | 400 (I28): not printed | The record contains the interaction effects between user characteristics (openness, experience) and explanation type, but lacks estimates comparing AI assistance to no AI assistance to support the claim that AI assistance improved overall performance (complementarity). |
| A7 | implication | These results suggest that tailoring explanations to individual users can improve performance and provide valuable insights into how personalization may enhance human-AI collaboration. |  |  |  |  |  |  |
| A8 | other | CCS Concepts • Human-centered computing → Empirical studies in HCI. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A4** (partial): “In a sentiment-analysis task, we fnd that individual diferences in user characteristics shape how users respond to explanations, but these diferences do not lead to human-AI complementarity, where the joint performance of humans and AI exceeds that of either alone.” — The record contains the interaction effects between user characteristics (need for cognition, experience) and explanation type, but lacks estimates comparing AI assistance to no AI assistance to support the claim that participants performed worse with AI than without it (lack of complementarity).
- **A6** (partial): “In this setting, we again observe that user characteristics interact with explanation types, and now these efects also contribute to complementarity.” — The record contains the interaction effects between user characteristics (openness, experience) and explanation type, but lacks estimates comparing AI assistance to no AI assistance to support the claim that AI assistance improved overall performance (complementarity).

## Main estimates no claim rests on

- est24_text: In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for Medium NFC. — 1.8 (text)
- est28_text: In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for High NFC. — 4 (text)
- est41_tab1: In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for by Openness score. — -0.0040 (Table 1, col Coef., row Interaction)
- est44_tab10: In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for High experience vs not-high experience. — −0.060 (Table 10, col Estimate, row Interaction)
- est48_text: In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy. — None (text)
- est86_tab5: In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for by NFC score. — 0.0006 (Table 5, col Coef., row Interaction)
- est90_text: In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Reliance. — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est42_tab2 | main | In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for by NFC score. | -0.0316 | A4 |
| est42_tab8 | robustness | In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for by NFC score. | −0.032 | A4 |
| est43_tab3 | main | In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for by Experience score. | -0.0116 | A4 |
| est43_tab9 | robustness | In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for by Experience score. | −0.012 | A4 |
| est85_tab4 | main | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for by Openness score. | -0.0346 | A6 |
| est85_tab11 | robustness | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for by Openness score. | −0.035 | A6 |
| est87_tab6 | main | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for by Experience score. | 0.0208 | A6 |
| est87_tab13 | robustness | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for by Experience score. | 0.021 | A6 |
| est88_tab14 | main | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for High experience vs not-hi | 0.084 | A6 |
