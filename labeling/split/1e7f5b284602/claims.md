# The abstract's claims — An eyecare foundation model for clinical assistance: a randomized controlled trial (1e7f5b284602)

Two calls run 2026-11-30 23:23 with gemini-3.1-pro-preview, prompt version de773e57b5; 10,400 input and 5,722 output tokens, about $0.09. The abstract as printed in the PDF (p. 1, head); the introduction pp. 1–2 (2,290 characters, ending at heading: Analysis), 9 sentences.

18 sentences, 4 results: 3 with a number, 1 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 2 exact, 0 consistent, 1 partial, 1 none; 11/12 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | method | In the context of an increasing need for clinical assessments of foundation models, we developed EyeFM, a multimodal vision–language eyecare copilot, and conducted a multifaceted evaluation, including retrospective validations, multicountry efficacy validation as a clinical copilot and a double-masked randomized controlled trial (RCT). |  |  |  |  |  |  |
| A2 | method | EyeFM was pretrained on 14.5 million ocular images from five imaging modalities paired with clinical texts from global, multiethnic datasets. | 14.5 million, five |  |  |  |  |  |
| A3 | method | Efficacy validation invited 44 ophthalmologists across North America, Europe, Asia and Africa in primary and specialty care settings, highlighting its utility as a clinical copilot. | 44 |  |  |  |  |  |
| A4 | method | The RCT—a parallel, single-center, double-masked study—assessed EyeFM as a clinical copilot in retinal disease screening among a high-risk population in China. |  |  |  |  |  |  |
| A5 | method | A total of 668 participants (mean age 57.5 years, 79.5% male) were randomized to 16 ophthalmologists, equally allocated into intervention (with EyeFM copilot) and control (standard care) groups. | 668, 57.5, 79.5%, 16 |  |  |  |  |  |
| A6 | result | The primary endpoint indicated that ophthalmologists with EyeFM copilot achieved higher correct diagnostic rate (92.2% versus 75.4%, P < 0.001) and referral rate (92.2% versus 80.5%, P < 0.001). | 92.2%, 75.4%, 0.001, 92.2%, 80.5%, 0.001 |  | E9_1_text, E9_5_text | exact | 92.2% (abstract): exact in E9_1_text.mean_treat; 75.4% (abstract): exact in E9_1_text.mean_ref; 0.001 (abstract): exact in E9_1_text.p_value; 80.5% (abstract): exact in E9_5_text.mean_ref | 92.2% and 75.4% in E9_1_text; 92.2% and 80.5% in E9_5_text |
| A7 | result | Secondary outcome indicated improved standardization score of clinical reports (median 33 versus 37, P < 0.001). | 33, 37, 0.001 |  | E9_13_text | exact | 33 (abstract): exact in E9_13_text.mean_ref; 37 (abstract): exact in E9_13_text.mean_treat; 0.001 (abstract): exact in E9_13_text.p_value | 33 and 37 in E9_13_text |
| A8 | result | Participant satisfaction with the screening was similar between groups, whereas the intervention group demonstrated higher compliance with self-management (70.1% versus 49.1%, P < 0.001) and referral suggestions (33.7% versus 20.2%, P < 0.001) at follow-up. | 70.1%, 49.1%, 0.001, 33.7%, 20.2%, 0.001 |  | E9_23_text, E9_24_text | partial | 70.1% (abstract): exact in E9_23_text.mean_treat; 49.1% (abstract): exact in E9_23_text.mean_ref; 0.001 (abstract): exact in E9_23_text.p_value; 33.7% (abstract): not printed; 20.2% (abstract): exact in E9_24_text.mean_ref | The record prints 37.7% for compliance with referral instead of the stated 33.7%, and satisfaction is only qualitatively supported without estimates. |
| A9 | result | Post-deployment evaluations indicated strong user acceptance. |  |  |  | none |  | There is no estimate of user acceptance in the record. |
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

- **A8** (partial): “Participant satisfaction with the screening was similar between groups, whereas the intervention group demonstrated higher compliance with self-management (70.1% versus 49.1%, P < 0.001) and referral suggestions (33.7% versus 20.2%, P < 0.001) at follow-up.” — The record prints 37.7% for compliance with referral instead of the stated 33.7%, and satisfaction is only qualitatively supported without estimates.
- **A9** (none): “Post-deployment evaluations indicated strong user acceptance.” — There is no estimate of user acceptance in the record.

## Main estimates no claim rests on

- E1_1_text: In VQA head-to-head comparison, EyeFM versus Ophthalmologists alone on summed rating — None (text)
- E1_2_text: In VQA head-to-head comparison, EyeFM versus Ophthalmologists alone on empathy — None (text)
- E2_14_text: In Multicountry reader study for vision-threatening eye disease screening, EyeFM human-in-the-loop versus EyeFM copilot on sensitivity — None (text)
- E3_1_text: In Multicountry reader study for cross-modality detection of DME, CFP with EyeFM versus CFP alone on sensitivity, for DME — None (text)
- E5_6_text: In Reader study for image report writing, EyeFM-aided versus Unaided on Time taken — 63.3 (text)
- E6_1_fig4: In Real-world study at primary care center, EyeFM arm versus Unassisted arm on sensitivity, for referable diabetic retinopathy — None (Fig. 4, panel b, col Referable DR, row Reference diagnosis Yes)
- E6_2_fig4: In Real-world study at primary care center, EyeFM arm versus Unassisted arm on sensitivity, for glaucoma suspect — None (Fig. 4, panel b, col Glaucoma suspect, row Reference diagnosis Yes)
- E6_3_fig4: In Real-world study at primary care center, EyeFM arm versus Unassisted arm on sensitivity, for AMD suspect — None (Fig. 4, panel b, col AMD suspect, row Reference diagnosis Yes)
- E7_1_fig4: In Real-world study at tertiary care center (CFP only), EyeFM arm versus Unassisted arm on sensitivity, for referable diabetic retinopathy — None (Fig. 4, panel c, col Referable DR, row Reference diagnosis Yes)
- E7_2_fig4: In Real-world study at tertiary care center (CFP only), EyeFM arm versus Unassisted arm on sensitivity, for glaucoma suspect — None (Fig. 4, panel c, col Glaucoma suspect, row Reference diagnosis Yes)
- E7_3_fig4: In Real-world study at tertiary care center (CFP only), EyeFM arm versus Unassisted arm on sensitivity, for AMD suspect — None (Fig. 4, panel c, col AMD suspect, row Reference diagnosis Yes)
- E8_1_text: In Real-world study at tertiary care center (CFP and OCT), EyeFM arm versus Unassisted arm on diagnosis accuracy, for referable diabetic retinopathy — None (text)
- E8_2_text: In Real-world study at tertiary care center (CFP and OCT), EyeFM arm versus Unassisted arm on diagnosis accuracy, for glaucoma suspect — None (text)
- E8_3_text: In Real-world study at tertiary care center (CFP and OCT), EyeFM arm versus Unassisted arm on diagnosis accuracy, for AMD suspect — None (text)
- E9_2_text: In Double-masked RCT for fundus disease screening, Intervention group versus Control group on correct diagnosis rate, for participants with combined diseases — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E9_1_text | main | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on correct diagnosis rate |  | A6 |
| E9_5_text | main | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on correct referral rate |  | A6 |
| E9_13_text | main | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on standardization score of r |  | A7 |
| E9_23_text | main | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on compliance with self-manag |  | A8 |
| E9_24_text | main | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on compliance with referral,  |  | A8 |
