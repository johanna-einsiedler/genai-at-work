# The abstract's claims — Explainable AI as a Double-Edged Sword in Dermatology: The Impact on Clinicians versus The Public (nd6647fdbfdf)

Two calls run 2026-12-03 16:01 with gemini-3.1-pro-preview, prompt version de773e57b5; 10,066 input and 4,904 output tokens, about $0.08. The abstract from the pool (not found in the PDF); the introduction pp. 1–3 (6,685 characters, ending at heading: Results), 29 sentences.

7 sentences, 3 results: 0 with a number, 3 without (1 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 2 consistent, 1 partial, 0 none; 1/3 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Artificial intelligence (AI) is increasingly permeating healthcare, from physician assistants to consumer applications. |  |  |  |  |  |  |
| A2 | background | Since AI algorithm's opacity challenges human interaction, explainable AI (XAI) addresses this by providing AI decision-making insight, but evidence suggests XAI can paradoxically induce over-reliance or bias. |  |  |  |  |  |  |
| A3 | method | We present results from two large-scale experiments (623 lay people; 153 primary care physicians, PCPs) combining a fairness-based diagnosis AI model and different XAI explanations to examine how XAI assistance, particularly multimodal large language models (LLMs), influences diagnostic performance. | two, 623, 153 |  |  |  |  |  |
| A4 | result | AI assistance balanced across skin tones improved accuracy and reduced diagnostic disparities. |  | I2 (p. 1): “We present results from two large-scale experiments (623 lay people; 153 primary care physicians, PCPs) combining a fairness-based diagnosis AI model and different XAI to examine how XAI assistance, particularly multimodal large language models (LLMs), influences diagnostic AI assistance balanced across skin tones improved accuracy and reduced diagnostic disparities.” | E1_1, E4_1, E20_1, E26_1 | consistent | 623 (I2): not printed; 153 (I2): not printed; two (I2): exact in E1_1.quote |  |
| A5 | result | However, LLM explanations yielded divergent effects: lay users showed higher automation bias - accuracy boosted when AI was correct, reduced when AI erred - while experienced PCPs remained resilient, benefiting irrespective of AI accuracy. |  | I3 (p. 1): “However, LLM yielded divergent effects: lay users showed higher automation bias – accuracy boosted when AI was correct, reduced when AI erred – while experienced PCPs remained resilient, benefiting irrespective of AI accuracy.” | E11_1, E12_1, E29_1 | consistent |  |  |
| A6 | result | Presenting AI suggestions first also led to worse outcomes when the AI was incorrect for both groups. |  |  | E17_1, E18_1, E33_1 | partial |  | the record includes estimates comparing the AI-First and Human-First paradigms overall, but lacks estimates specifically for the subgroup where the AI was incorrect |
| A7 | implication | These findings highlight XAI's varying impact based on expertise and timing, underscoring LLMs as a "double-edged sword" in medical AI and informing future human-AI collaborative system design. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A6** (partial): “Presenting AI suggestions first also led to worse outcomes when the AI was incorrect for both groups.” — the record includes estimates comparing the AI-First and Human-First paradigms overall, but lacks estimates specifically for the subgroup where the AI was incorrect

## Main estimates no claim rests on

- E2_1: In T1, T_AnyAI versus C_NoAI on O_Acc, for Nevus — 0.111 (STable 8, panel Decision (Ref: Rd. 1), col β, row Rd. 2 with AI Assistance)
- E3_1: In T1, T_AnyAI versus C_NoAI on O_Acc, for Melanoma — 0.005 (STable 9, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance)
- E6_1: In T1, T_AnyAI versus C_NoAI on O_Acc, for AI Wrong — -0.233 (STable 12, panel AI correctness (Ref: Correct), col β, row Wrong)
- E7_1: In T1, T_CBIR versus C_Basic on O_Acc — -0.015 (STable 7, panel Explanation Group (Ref: Basic AI), col β, row CBIR)
- E8_1: In T1, T_GradCAM versus C_Basic on O_Acc — 0.025 (STable 7, panel Explanation Group (Ref: Basic AI), col β, row GradCAM)
- E9_1: In T1, T_LLM versus C_Basic on O_Acc — -0.015 (STable 7, panel Explanation Group (Ref: Basic AI), col β, row LLM)
- E10_1: In T1, T_AnyAI versus C_NoAI on O_Conf — 0.018 (STable 10, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance)
- E14_1: In T1, T_LLM versus C_NoAI on O_Consistency — None (text)
- E15_1: In T1, T_AnyAI versus C_NoAI on O_Acc, for Deferential vs Non-deferential — -0.055 (STable 28, panel Interaction Terms, col β, row Deferential Group Non-Deferential : Decision Rd. 2)
- E16_1: In T1, T_LLM versus C_Basic on O_Deference — -0.071 (STable 30, panel Explanation Group (Ref: LLM), col β, row Basic AI)
- E19_1: In T1, T_HumanFirst versus C_AIFirst on O_Deference — -0.097 (STable 36, panel HAI Paradigm (Ref: AI First), col β, row Human First)
- E21_1: In T2, T_AnyAI versus C_NoAI on O_Top3 — 0.450 (STable 16, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance)
- E22_1: In T2, T_AnyAI versus C_NoAI on O_Top1, for Atopic Dermatitis — 0.340 (STable 17, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance)
- E23_1: In T2, T_AnyAI versus C_NoAI on O_Top1, for Pityriasis Rosea — 0.271 (STable 18, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance)
- E24_1: In T2, T_AnyAI versus C_NoAI on O_Top1, for Lyme disease — 0.260 (STable 19, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance)
- E25_1: In T2, T_AnyAI versus C_NoAI on O_Top1, for CTCL — 0.212 (STable 20, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance)
- E27_1: In T2, T_LLM versus C_Basic on O_Top1 — -0.081 (STable 16, panel Interaction Terms, col β, row Decision Rd. 2 : Explanation Group LLM)
- E28_1: In T2, T_LLM versus C_Basic on O_Conf — 0.017 (STable 21, panel Interaction Terms, col β, row Decision Rd. 2 : Explanation Group LLM)
- E30_1: In T2, T_LLM versus C_NoAI on O_Consistency — None (text)
- E31_1: In T2, T_AnyAI versus C_NoAI on O_Top1, for Deferential vs Non-deferential — -0.118 (STable 29, panel Interaction Terms, col β, row Decision Rd. 2 : Deferential Group Non-Deferential)
- E32_1: In T2, T_LLM versus C_Basic on O_Deference — 0.082 (STable 31, panel Explanation Group (Ref: LLM), col β, row Basic AI)
- E34_1: In T_pooled, T_PCP versus C_MedStudent on O_Deference — -0.067 (STable 25, panel Medical Role (Ref: Medical Student), col β, row PCP)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_1 | main | In T1, T_AnyAI versus C_NoAI on O_Acc | 0.061 | A4 |
| E4_1 | main | In T1, T_AnyAI versus C_NoAI on O_Acc, for Light vs. Dark skin | 0.006 | A4 |
| E20_1 | main | In T2, T_AnyAI versus C_NoAI on O_Top1 | 0.258 | A4 |
| E26_1 | main | In T2, T_AnyAI versus C_NoAI on O_Top1, for Light vs. Dark skin | -0.017 | A4 |
| E11_1 | main | In T1, T_LLM versus C_Basic on O_Acc, for AI Right | 0.051 | A5 |
| E12_1 | main | In T1, T_LLM versus C_Basic on O_Acc, for AI Wrong | -0.062 | A5 |
| E29_1 | main | In T2, T_LLM versus C_Basic on O_Top1, for AI Wrong | 0.028 | A5 |
| E17_1 | main | In T1, T_HumanFirst versus C_AIFirst on O_Acc, at Round 1 | -0.054 | A6 |
| E18_1 | main | In T1, T_HumanFirst versus C_AIFirst on O_Acc, at Round 2 | 0.005 | A6 |
| E33_1 | main | In T2, T_HumanFirst versus C_AIFirst on O_Top1, at Round 2 | -0.020 | A6 |
