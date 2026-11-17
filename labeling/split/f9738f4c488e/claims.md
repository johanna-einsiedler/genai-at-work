# The abstract's claims — The Role of Generative AI in Human Creative Processes: Experimental Evidence (f9738f4c488e)

Two calls run 2026-11-17 13:20 with gemini-3.1-pro-preview, prompt version de773e57b5; 11,659 input and 5,389 output tokens, about $0.09. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 2–4 (4,608 characters, ending at heading: Methods), 30 sentences.

6 sentences, 4 results: 0 with a number, 4 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 0 exact, 3 consistent, 1 partial, 0 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Generative artificial intelligence (AI) technologies are believed to have the potential to enhance human creativity. |  |  |  |  |  |  |
| A2 | method | In a preregistered lab experiment, we assigned novel creative tasks to 124 university students and provided a random half of them access to ChatGPT. | 124, half |  |  |  |  |  |
| A3 | result | ChatGPT access worsened creative performance for participants whose creative potential was above the sample median. |  |  | E_Grade_ChatGPT_AboveDAT_1, E_Grade_ChatGPT_AboveDAT_2, E_Grade_ChatGPT_AboveDAT_3, E_Grade_ChatGPT_ThemeA_AboveDAT_1, E_Grade_ChatGPT_ThemeB_AboveDAT_1, E_Grade2eval_ChatGPT_AboveDAT_1, E_Gradediff_ChatGPT_AboveDAT_1 | consistent |  |  |
| A4 | result | This negative treatment effect can be explained by the intensity of the human-AI interactions. |  |  | E_Grade_ChatGPT_AboveDAT_2, E_PromptCount_Assoc_1, E_PromptChars_Assoc_1, E_OverlapPct_Assoc_1, E_AssessedContrib_Assoc_1 | partial |  | The claim states a qualitative explanation based on mechanism or mediation analysis; the record provides some estimates controlling for or describing human-AI interaction metrics (like overlapping percentage and prompt counts) across subgroups, but lacks a single direct estimate of the explained variance. |
| A5 | result | However, participants with access to ChatGPT reported higher levels of satisfaction and self-efficacy. |  |  | E_Satisfaction_ChatGPT_1, E_SelfEfficacy_ChatGPT_1 | consistent |  |  |
| A6 | result | After the interaction, participants’ self-rated skills 1 Electronic copy available at: https://ssrn.com/abstract=4676053 in creativity and actual performances in a modified creativity potential task rose, while their self-rated skills in communication, willingness-topay (WTP) for ChatGPT access in a future task, and concern and excitement about AI’s creativity, all dropped. |  |  | E_SkillCreative_ChatGPT_1, E_modDAT_ChatGPT_1, E_SkillComm_ChatGPT_1, E_WTP_ChatGPT_Full_1, E_OpAICreative_ChatGPT_1, E_OpAIReplaces_ChatGPT_1, E_OpAIEnhance_ChatGPT_1 | consistent |  |  (note: Sentence contains a footnote artifact ('1 Electronic copy available at...').) |

## Claims the record does not back in full

- **A4** (partial): “This negative treatment effect can be explained by the intensity of the human-AI interactions.” — The claim states a qualitative explanation based on mechanism or mediation analysis; the record provides some estimates controlling for or describing human-AI interaction metrics (like overlapping percentage and prompt counts) across subgroups, but lacks a single direct estimate of the explained variance.

## Main estimates no claim rests on

- E_Grade_ChatGPT_Full_1: In T_creative, T_ChatGPT versus C on Grade, for Full Sample, at Tasks 2 and 3 — -0.131 (Table 2, col (1) Treated and Control, row Treated)
- E_Grade_Team_Full_1: In T_creative, T_Team versus C on Grade, for Full Sample, at Tasks 2 and 3 — 0.31 (text)
- E_Grade_ChatGPT_BelowDAT_1: In T_creative, T_ChatGPT versus C on Grade, for Below Median DAT, at Tasks 2 and 3 — 0.011 (Table 2, col (2) Below Median, row Treated)
- E_Grade_ChatGPT_BelowFirst_1: In T_creative, T_ChatGPT versus C on Grade, for Below Median First Task Grade, at Tasks 2 and 3 — 0.194 (Table S5, col (2) Below Median, row Treated)
- E_Grade_ChatGPT_AboveFirst_1: In T_creative, T_ChatGPT versus C on Grade, for Above Median First Task Grade, at Tasks 2 and 3 — -0.436** (Table S5, col (3) Above Median, row Treated)
- E_Grade_ChatGPT_InteractionDAT_1: In T_creative, T_ChatGPT versus C on Grade, for Interaction (Above vs Below median DAT), at Tasks 2 and 3 — -0.181 (Table S8, col (2), row TreatedAbove Median)
- E_Grade_ChatGPT_ThemeA_Full_1: In T_creative, T_ChatGPT versus C on Grade, for Theme A, at Tasks 2 and 3 — -0.175* (Table S9, col (1) Treated and Control, row Treated)
- E_Grade_ChatGPT_ThemeA_BelowDAT_1: In T_creative, T_ChatGPT versus C on Grade, for Theme A, Below Median DAT, at Tasks 2 and 3 — -0.109 (Table S9, col (2) Below Median, row Treated)
- E_Grade_ChatGPT_ThemeB_Full_1: In T_creative, T_ChatGPT versus C on Grade, for Theme B, at Tasks 2 and 3 — -0.114 (Table S10, col (1) Treated and Control, row Treated)
- E_Grade_ChatGPT_ThemeB_BelowDAT_1: In T_creative, T_ChatGPT versus C on Grade, for Theme B, Below Median DAT, at Tasks 2 and 3 — 0.087 (Table S10, col (2) Below Median, row Treated)
- E_Grade2eval_ChatGPT_Full_1: In T_creative, T_ChatGPT versus C on Grade_2eval, for Full Sample, at Tasks 2 and 3 — -0.032 (Table S6, col (1) Treated and Control, row Treated)
- E_Grade2eval_ChatGPT_BelowDAT_1: In T_creative, T_ChatGPT versus C on Grade_2eval, for Below Median DAT, at Tasks 2 and 3 — 0.106 (Table S6, col (2) Below Median, row Treated)
- E_Gradediff_ChatGPT_Full_1: In T_creative, T_ChatGPT versus C on Grade_diff, for Full Sample, at Tasks 2 and 3 — -0.293** (Table S7, col (1) Treated and Control, row Treated)
- E_Gradediff_ChatGPT_BelowDAT_1: In T_creative, T_ChatGPT versus C on Grade_diff, for Below Median DAT, at Tasks 2 and 3 — -0.041 (Table S7, col (2) Below Median, row Treated)
- E_Timespent_ChatGPT_Second_1: In T_creative, T_ChatGPT versus C_prior on Time_spent, for Full Sample, at Second Task — None (text)
- E_Timespent_ChatGPT_Third_1: In T_creative, T_ChatGPT versus C_prior on Time_spent, for Full Sample, at Third Task — None (text)
- E_WTP_Team_Full_1: In T_WTP, T_Team versus C on WTP, for Full Sample — −0.9243 ∗∗ (Table 3, col (1) Full Sample, row Team)
- E_WTP_ChatGPT_AboveDAT_1: In T_WTP, T_ChatGPT versus C on WTP, for Above Median DAT — −0.5274 (Table 3, col (2) Above Median, row Treated)
- E_WTP_Team_AboveDAT_1: In T_WTP, T_Team versus C on WTP, for Above Median DAT — −1.3176 ∗∗ (Table 3, col (2) Above Median, row Team)
- E_WTP_ChatGPT_BelowDAT_1: In T_WTP, T_ChatGPT versus C on WTP, for Below Median DAT — −0.7544 (Table 3, col (3) Below Median, row Treated)
- E_WTP_Team_BelowDAT_1: In T_WTP, T_Team versus C on WTP, for Below Median DAT — −0.6095 (Table 3, col (3) Below Median, row Team)
- E_Satisfaction_Team_1: In T_survey, T_Team versus C on Satisfaction, for Full Sample — 0.48 (text)
- E_SelfEfficacy_Team_1: In T_survey, T_Team versus C on Self_efficacy, for Full Sample — 0.53 (text)
- E_Meaningfulness_Team_1: In T_survey, T_Team versus C on Meaningfulness, for Full Sample — 0.46 (text)
- E_OpAIGeneral_ChatGPT_1: In T_survey, T_ChatGPT versus C on Opinion_AI_general, for Full Sample — None (text)
- E_SkillCreative_Team_1: In T_survey, T_Team versus C on Skill_creative, for Full Sample — 0.23 (text)
- E_SkillProblem_Team_1: In T_survey, T_Team versus C on Skill_problem, for Full Sample — 0.15 (text)
- E_SkillCollab_Team_1: In T_survey, T_Team versus C on Skill_collab, for Full Sample — 0.10 (text)
- E_modDAT_Team_1: In T_modDAT, T_Team versus C on modDAT_score, for Full Sample, at Post-treatment — 0.19 (text)
- E_PromptCount_Desc_1: In T_creative, T_ChatGPT versus C_none on Prompt_count, for Full Sample, at Tasks 2 and 3 — None (text)
- E_PromptChars_Desc_1: In T_creative, T_ChatGPT versus C_none on Prompt_chars, for Full Sample, at Tasks 2 and 3 — None (text)
- E_ResponseChars_Desc_1: In T_creative, T_ChatGPT versus C_none on Response_chars, for Full Sample, at Tasks 2 and 3 — None (text)
- E_OverlapPct_Desc_1: In T_creative, T_ChatGPT versus C_none on Overlap_pct, for Full Sample, at Tasks 2 and 3 — None (text)
- E_AssessedContrib_Desc_1: In T_creative, T_ChatGPT versus C_none on Assessed_contrib, for Full Sample, at Tasks 2 and 3 — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E_Grade_ChatGPT_AboveDAT_1 | main | In T_creative, T_ChatGPT versus C on Grade, for Above Median DAT, at Tasks 2 and 3 | -0.245*** | A3 |
| E_Grade_ChatGPT_AboveDAT_2 | robustness | In T_creative, T_ChatGPT versus C on Grade, for Above Median DAT, at Tasks 2 and 3 | -0.225 | A3, A4 |
| E_Grade_ChatGPT_AboveDAT_3 | robustness | In T_creative, T_ChatGPT versus C on Grade, for Above Median DAT, at Tasks 2 and 3 | -0.129*** | A3 |
| E_Grade_ChatGPT_ThemeA_AboveDAT_1 | main | In T_creative, T_ChatGPT versus C on Grade, for Theme A, Above Median DAT, at Tasks 2 and 3 | -0.259 | A3 |
| E_Grade_ChatGPT_ThemeB_AboveDAT_1 | main | In T_creative, T_ChatGPT versus C on Grade, for Theme B, Above Median DAT, at Tasks 2 and 3 | -0.239 | A3 |
| E_Grade2eval_ChatGPT_AboveDAT_1 | main | In T_creative, T_ChatGPT versus C on Grade_2eval, for Above Median DAT, at Tasks 2 and 3 | -0.088*** | A3 |
| E_Gradediff_ChatGPT_AboveDAT_1 | main | In T_creative, T_ChatGPT versus C on Grade_diff, for Above Median DAT, at Tasks 2 and 3 | -0.448*** | A3 |
| E_PromptCount_Assoc_1 | main | In T_creative, T_ChatGPT versus C_none on Prompt_count, for Interaction (Above vs Below median DAT), at Tasks 2 and 3 |  | A4 |
| E_PromptChars_Assoc_1 | main | In T_creative, T_ChatGPT versus C_none on Prompt_chars, for Interaction (Above vs Below median DAT), at Tasks 2 and 3 |  | A4 |
| E_OverlapPct_Assoc_1 | main | In T_creative, T_ChatGPT versus C_none on Overlap_pct, for Interaction (Above vs Below median DAT), at Tasks 2 and 3 |  | A4 |
| E_AssessedContrib_Assoc_1 | main | In T_creative, T_ChatGPT versus C_none on Assessed_contrib, for Interaction (Above vs Below median DAT), at Tasks 2 and  |  | A4 |
| E_Satisfaction_ChatGPT_1 | main | In T_survey, T_ChatGPT versus C on Satisfaction, for Full Sample | 0.39 | A5 |
| E_SelfEfficacy_ChatGPT_1 | main | In T_survey, T_ChatGPT versus C on Self_efficacy, for Full Sample | 0.32 | A5 |
| E_SkillCreative_ChatGPT_1 | main | In T_survey, T_ChatGPT versus C on Skill_creative, for Full Sample | 0.13 | A6 |
| E_modDAT_ChatGPT_1 | main | In T_modDAT, T_ChatGPT versus C on modDAT_score, for Full Sample, at Post-treatment | 0.15 | A6 |
| E_SkillComm_ChatGPT_1 | main | In T_survey, T_ChatGPT versus C on Skill_comm, for Full Sample | -0.10 | A6 |
| E_WTP_ChatGPT_Full_1 | main | In T_WTP, T_ChatGPT versus C on WTP, for Full Sample | −0.6058 ∗ | A6 |
| E_OpAICreative_ChatGPT_1 | main | In T_survey, T_ChatGPT versus C on Opinion_AI_creative, for Full Sample | -0.64 | A6 |
| E_OpAIReplaces_ChatGPT_1 | main | In T_survey, T_ChatGPT versus C on Opinion_AI_replaces, for Full Sample | -0.53 | A6 |
| E_OpAIEnhance_ChatGPT_1 | main | In T_survey, T_ChatGPT versus C on Opinion_AI_enhance, for Full Sample |  | A6 |
