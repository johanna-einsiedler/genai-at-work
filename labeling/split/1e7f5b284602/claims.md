# The abstract's claims — An eyecare foundation model for clinical assistance: a randomized controlled trial (1e7f5b284602)

Two calls run 2026-11-01 08:42 with gemini-3.1-pro-preview, prompt version de773e57b5; 8,916 input and 6,780 output tokens, about $0.10. The abstract as printed in the PDF (p. 1, head); the introduction pp. 1–2 (2,290 characters, ending at heading: Analysis), 9 sentences.

18 sentences, 4 results: 3 with a number, 1 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 2 exact, 0 consistent, 1 partial, 1 none; 11/12 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | method | In the context of an increasing need for clinical assessments of foundation models, we developed EyeFM, a multimodal vision–language eyecare copilot, and conducted a multifaceted evaluation, including retrospective validations, multicountry efficacy validation as a clinical copilot and a double-masked randomized controlled trial (RCT). |  |  |  |  |  |  |
| A2 | method | EyeFM was pretrained on 14.5 million ocular images from five imaging modalities paired with clinical texts from global, multiethnic datasets. | 14.5 million, five |  |  |  |  |  |
| A3 | method | Efficacy validation invited 44 ophthalmologists across North America, Europe, Asia and Africa in primary and specialty care settings, highlighting its utility as a clinical copilot. | 44 |  |  |  |  |  |
| A4 | method | The RCT—a parallel, single-center, double-masked study—assessed EyeFM as a clinical copilot in retinal disease screening among a high-risk population in China. |  |  |  |  |  |  |
| A5 | method | A total of 668 participants (mean age 57.5 years, 79.5% male) were randomized to 16 ophthalmologists, equally allocated into intervention (with EyeFM copilot) and control (standard care) groups. | 668, 57.5, 79.5%, 16 |  |  |  |  |  |
| A6 | result | The primary endpoint indicated that ophthalmologists with EyeFM copilot achieved higher correct diagnostic rate (92.2% versus 75.4%, P < 0.001) and referral rate (92.2% versus 80.5%, P < 0.001). | 92.2%, 75.4%, 0.001, 92.2%, 80.5%, 0.001 |  | est_3_diag_full, est_3_ref_full | exact | 92.2% (abstract): exact in est_3_diag_full.mean_treat; 75.4% (abstract): exact in est_3_diag_full.mean_ref; 0.001 (abstract): exact in est_3_diag_full.quote; 80.5% (abstract): exact in est_3_ref_full.mean_ref | 92.2 and 75.4 in est_3_diag_full; 92.2 and 80.5 in est_3_ref_full |
| A7 | result | Secondary outcome indicated improved standardization score of clinical reports (median 33 versus 37, P < 0.001). | 33, 37, 0.001 |  | est_3_score_overall | exact | 33 (abstract): exact in est_3_score_overall.mean_ref; 37 (abstract): exact in est_3_score_overall.mean_treat; 0.001 (abstract): exact in est_3_score_overall.quote | 33 and 37 in est_3_score_overall |
| A8 | result | Participant satisfaction with the screening was similar between groups, whereas the intervention group demonstrated higher compliance with self-management (70.1% versus 49.1%, P < 0.001) and referral suggestions (33.7% versus 20.2%, P < 0.001) at follow-up. | 70.1%, 49.1%, 0.001, 33.7%, 20.2%, 0.001 |  | est_3_comp_mgmt, est_3_comp_ref | partial | 70.1% (abstract): exact in est_3_comp_mgmt.mean_treat; 49.1% (abstract): exact in est_3_comp_mgmt.mean_ref; 0.001 (abstract): exact in est_3_comp_mgmt.quote; 33.7% (abstract): not printed; 20.2% (abstract): exact in est_3_comp_ref.mean_ref | The record lacks an estimate for participant satisfaction, and it prints 37.7% instead of 33.7% for compliance with referral suggestions in the intervention group. |
| A9 | result | Post-deployment evaluations indicated strong user acceptance. |  |  |  | none |  | The record lacks estimates for post-deployment user acceptance. |
| A10 | implication | Our study provided evidence that implementing EyeFM copilot can improve the performance of ophthalmologists and the outcome of patients. |  |  |  |  |  |  |
| A11 | other | Chinese Clinical Trial Registry registration: ChiCTR2500095518. |  |  |  |  |  |  |
| A12 | background | FMs have markedly advanced the medical potential application of AI in clinical care1– 3. |  |  |  |  |  |  |
| A13 | background | Although these models have demonstrated strong performance in retrospective analyses, their impact in real-world clinical settings remains underexplored. |  |  |  |  |  |  |
| A14 | background | Considering the complex ethical, legal and social challenges in medicine, the previous consensus of the general public was that AI should function as an augmentative tool to enhance, rather than replace, the expertise of clinicians4– 6. |  |  |  |  |  |  |
| A15 | background | Therefore, previous studies evaluating the performance of AI models in isolation on retrospective datasets were insufficient, as they neglected the human–AI interaction in real-world clinical settings 7. |  |  |  |  |  |  |
| A16 | background | It is essential to assess the combined performance of clinicians working collaboratively with AI as a copilot. |  |  |  |  |  |  |
| A17 | background | Critically, the absence of rigorous prospective validations and RCTs creates a gap in evidence-based medicine, impeding the broader adoption of FMs in diverse real-world clinical settings8. |  |  |  |  |  |  |
| A18 | background | Bridging this gap is essential to ensure that FMs meet the stringent standards required for future potential clinical translation9–12 . |  |  |  |  |  |  |

## Claims the record does not back in full

- **A8** (partial): “Participant satisfaction with the screening was similar between groups, whereas the intervention group demonstrated higher compliance with self-management (70.1% versus 49.1%, P < 0.001) and referral suggestions (33.7% versus 20.2%, P < 0.001) at follow-up.” — The record lacks an estimate for participant satisfaction, and it prints 37.7% instead of 33.7% for compliance with referral suggestions in the intervention group.
- **A9** (none): “Post-deployment evaluations indicated strong user acceptance.” — The record lacks estimates for post-deployment user acceptance.

## Main estimates no claim rests on

- est_1_vqa_rating: In Head-to-head VQA comparison, EyeFM versus Ophthalmologists on Summed rating, for full sample. — None (text)
- est_2a_sens_dme: In Multicountry reader study for common diseases, EyeFM aided (original) versus No AI on Sensitivity for cross-modality DME detection, for full sample. — None (text)
- est_2a_spec_dme_oct: In Multicountry reader study for common diseases, EyeFM aided (original) versus OCT alone on Specificity for cross-modality DME detection, for full sample. — None (text)
- est_2a_hitl_vs_orig_gla: In Multicountry reader study for common diseases, EyeFM aided (human-in-the-loop) versus EyeFM aided (original) on Sensitivity for glaucoma suspect, for full sample. — None (text)
- est_2a_model_hitl_vs_orig_gla: In Multicountry reader study for common diseases, EyeFM model (human-in-the-loop) versus EyeFM model (original) on Sensitivity for glaucoma suspect, for full sample. — None (text)
- est_report_time: In Reader study for image report writing, EyeFM aided versus No AI on Time taken to write each report, for full sample. — 63.3 (text)
- est_2b_ter_oct_dr: In Real-world study in tertiary care center (CFP + OCT), EyeFM arm (Feb) versus Unassisted arm (Jan) on Diagnosis accuracy for referable diabetic retinopathy, for full sample. — None (text)
- est_2b_ter_oct_gla: In Real-world study in tertiary care center (CFP + OCT), EyeFM arm (Feb) versus Unassisted arm (Jan) on Diagnosis accuracy for glaucoma, for full sample. — None (text)
- est_2b_ter_oct_amd: In Real-world study in tertiary care center (CFP + OCT), EyeFM arm (Feb) versus Unassisted arm (Jan) on Diagnosis accuracy for AMD, for full sample. — None (text)
- est_3_diag_combined: In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Correct diagnosis rate for participants with combined diseases, for participants with combined diseases. — 16/22 vs 7/19 (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_3_diag_full | main | In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Correct diagnosi |  | A6 |
| est_3_ref_full | main | In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Correct referral |  | A6 |
| est_3_score_overall | main | In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Standardization  |  | A7 |
| est_3_comp_mgmt | main | In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Patient complian |  | A8 |
| est_3_comp_ref | main | In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Patient complian |  | A8 |
