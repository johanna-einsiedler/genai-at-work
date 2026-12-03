# The abstract's claims — Divergent impacts of explainable AI for dermatological diagnosis on clinicians versus lay people (ndf5e088b3ef)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 6,376 input and 4,406 output tokens, about $0.07. The abstract as printed in the PDF (p. 1, head); the introduction pp. 2–3 (4,881 characters, ending at heading: Results), 24 sentences.

8 sentences, 3 results: 0 with a number, 3 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 0 exact, 0 consistent, 2 partial, 1 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Artificial intelligence (AI) is increasingly permeating healthcare, from physician assistants to consumer applications. |  |  |  |  |  |  |
| A2 | background | Since AI algorithm’s opacity challenges human interaction, explainable AI (XAI) addresses this by providing AI decision -making insight, but evidence suggests XAI can paradoxically induce over-reliance or bias. |  |  |  |  |  |  |
| A3 | method | We present results from two large-scale experiments (623 lay people; 153 primary care physicians, PCPs) combining a fairness -based diagnosis AI model and different XAI explanations t o examine how XAI assistance, particularly multimodal large language models (LLMs), influences diagnostic performance. | two, 623, 153 |  |  |  |  |  |
| A4 | result | AI assistance balanced across skin tones improved accuracy and reduced diagnostic disparities. |  |  | est_T1_Acc_Overall, est_T2_Top1_Overall, est_T2_Top3_Overall | partial |  | the record estimates the overall improvement in accuracy, but lacks an estimate for the reduction in diagnostic disparities across skin tones |
| A5 | result | However, LLM explanations yielded divergen t effects: lay users showed higher automation bias – accuracy boosted when AI was correct, reduced when AI erred – while experienced PCPs remained resilient, benefiting irrespective of AI accuracy. |  |  | est_T1_Acc_AIWrong | partial |  | the record estimates a reduction in lay user accuracy when any AI is wrong, but lacks estimates for the effects of LLM explanations specifically, for lay users when the AI is correct, and for PCPs whether the AI is correct or incorrect |
| A6 | result | Presenting AI suggestions first also led to worse outcomes when the AI was incorrect for both groups. |  |  |  | none |  | the record lacks estimates comparing the AI-First and Human-First paradigms when the AI is incorrect |
| A7 | implication | These findings highlight XAI's varying impact . |  |  |  |  |  |  |
| A8 | implication | CC-BY-NC-ND 4.0 International licenseIt is made available under a is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint The copyright holder for thisthis version posted December 29, 2025. ; https://doi.org/10.64898/2025.12.19.25342205doi: medRxiv preprint NOTE: This preprint reports new research that has not been certified by peer review and should not be used to guide clinical practice. based on expertise and timing, underscoring LLMs as a “double-edged sword” in medical AI and informing future human-AI collaborative system design. |  |  |  |  |  |  (note: This sentence contains medRxiv boilerplate text interspersed with the final conclusion of the abstract.) |

## Claims the record does not back in full

- **A4** (partial): “AI assistance balanced across skin tones improved accuracy and reduced diagnostic disparities.” — the record estimates the overall improvement in accuracy, but lacks an estimate for the reduction in diagnostic disparities across skin tones
- **A5** (partial): “However, LLM explanations yielded divergen t effects: lay users showed higher automation bias – accuracy boosted when AI was correct, reduced when AI erred – while experienced PCPs remained resilient, benefiting irrespective of AI accuracy.” — the record estimates a reduction in lay user accuracy when any AI is wrong, but lacks estimates for the effects of LLM explanations specifically, for lay users when the AI is correct, and for PCPs whether the AI is correct or incorrect
- **A6** (none): “Presenting AI suggestions first also led to worse outcomes when the AI was incorrect for both groups.” — the record lacks estimates comparing the AI-First and Human-First paradigms when the AI is incorrect

## Main estimates no claim rests on

- est_T1_Acc_Basic: In T1, Basic versus C_prior on O_Acc_T1 — 0.048 (text)
- est_T1_Acc_LLM: In T1, LLM versus C_prior on O_Acc_T1 — 0.077 (text)
- est_T1_Paradigm_Acc_Rd2: In T1, AIFirst versus HumanFirst on O_Acc_T1, at the second round — 0.005 (text)
- est_T2_Top1_Basic: In T2, Basic versus C_prior on O_Top1 — 0.258 (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_T1_Acc_Overall | main | In T1, AnyAI versus C_prior on O_Acc_T1 | 0.061 | A4 |
| est_T2_Top1_Overall | main | In T2, AnyAI versus C_prior on O_Top1 | 0.258 | A4 |
| est_T2_Top3_Overall | main | In T2, AnyAI versus C_prior on O_Top3 | 0.450 | A4 |
| est_T1_Acc_AIWrong | main | In T1, AnyAI versus C_prior on O_Acc_T1, for AI-wrong | -0.233 | A5 |
