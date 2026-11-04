# Split extraction, a trial — An eyecare foundation model for clinical assistance: a randomized controlled trial (1e7f5b284602)

Four passes run 2026-11-04 05:25 with gemini-3.1-pro-preview, prompt version 6c23d30a34+f236623eff; 154,419 input and 128,569 output tokens, about $1.85. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Head-to-head VQA comparison | EyeFM-generated answers were compared with ophthalmologists' answers for visual question answering. | 300 pairs of VQA and ophthalmologists | p. 3 ✓ “In the head-to-head comparison for 300 pairs of VQA with ophthalmologists, EyeFM-generated answers scored higher summed rating” |
| T2 | Multicountry reader study for common diseases | Ophthalmologists evaluated CFPs for vision-threatening eye diseases and DME, with or without AI assistance. | 32 ophthalmologists from six countries | p. 12 ✓ “The multicountry reader study included two tasks designed for imitating disease screening conducted in primary care settings.” |
| T3 | Reader study for rare disease | Ophthalmologists diagnosed rare eye diseases from CFPs with or without EyeFM. | 6 ophthalmologists | p. 12 ✓ “Reader study for rare disease was conducted in PUMCH and SSPH, inviting six ophthalmologists (three junior and three senior) to give diagnoses” |
| T4 | Reader study for image report writing | Ophthalmologists drafted FFA reports with or without EyeFM copilot. | 12 ophthalmologists | p. 12 ✓ “The reader study for image report invited 12 ophthalmologists ... to write FFA reports.” |
| T5 | Real-world study in primary care center | Prospective real-world study for eye disease detection by a junior PCP. | 1 junior primary care provider and 137 participants | p. 5 ✓ “Real-world study (Experiment 2b) was conducted in a primary care center and a tertiary care center.” |
| T6 | Real-world study in tertiary care center (CFP) | Prospective real-world study for eye disease detection by junior ophthalmologists using CFP. | 3 junior ophthalmologists and 504 participants | p. 6 ✓ “Confusion matrix of participants at tertiary care center receiving CFP examination by junior ophthalmologists.” |
| T7 | Real-world study in tertiary care center (CFP + OCT) | Prospective real-world study for eye disease detection using both CFP and OCT. | 3 junior ophthalmologists and 180 participants | p. 5 ✓ “Among participants who underwent both CFP and OCT examination at the tertiary care center” |
| T8 | Double-masked RCT for clinical evidence of EyeFM copilot | Randomized controlled trial evaluating the real-world clinical utility of EyeFM copilot in fundus disease screening and management. | 16 ophthalmologists and 668 participants | p. 5 ✓ “To provide evidence for the effectiveness of EyeFM copilot ... we conducted a double-masked RCT in the scenario of fundus disease screening” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | expert_benchmark | Ophthalmologists | Ophthalmologists answering visually based questions without AI assistance | Ophthalmologists | 1200 | p. 3 ✗ “n = 1200” | p. 3 ✓ “In the head-to-head comparison for 300 pairs of VQA with ophthalmologists” |
| T1 | T1 |  |  | EyeFM | EyeFM generating answers alone | AI model | 300 | p. 3 ✗ “n = 300” | p. 3 ✓ “EyeFM-generated answers scored higher summed rating” |
| T2 | T2 | yes | no_ai_concurrent | No AI | Ophthalmologists reading CFPs without AI assistance | 32 ophthalmologists |  |  | p. 3 ✓ “Compared to performing alone, ophthalmologists with EyeFM copilot showed a significant increase in sensitivity” |
| T3 | T2 | yes | no_ai_concurrent | OCT alone | Ophthalmologists reading OCT directly without AI | 32 ophthalmologists |  |  | p. 5 ✓ “ophthalmologists reading CFP with EyeFM copilot showed higher specificity ... and spent less time comparing with reading OCT alone” |
| T4 | T2 |  |  | EyeFM aided (original) | Ophthalmologists reading CFPs with original EyeFM copilot | 32 ophthalmologists |  |  | p. 8 ✓ “ophthalmologists with the assistance of the EyeFM original version” |
| T5 | T2 |  |  | EyeFM aided (human-in-the-loop) | Ophthalmologists reading CFPs with human-in-the-loop EyeFM copilot | 32 ophthalmologists |  |  | p. 3 ✓ “increased sensitivity was found when ophthalmologists were copiloted by the human-in-the-loop version of EyeFM compared to the original version.” |
| T6 | T2 | yes | ai_alone | EyeFM model (original) | Original EyeFM model predicting alone | AI model |  |  | p. 8 ✓ “the human-in-the-loop feedback allows EyeFM to evolve continually (65.0% versus 57.1% for glaucoma, P < 0.001) by learning from clinicians in practice.” |
| T7 | T2 |  |  | EyeFM model (human-in-the-loop) | Human-in-the-loop EyeFM model predicting alone | AI model |  |  | p. 8 ✓ “the human-in-the-loop feedback allows EyeFM to evolve continually (65.0% versus 57.1% for glaucoma, P < 0.001) by learning from clinicians in practice.” |
| T8 | T3 | yes | no_ai_concurrent | No AI | Ophthalmologists diagnosing rare diseases without copilot | 6 ophthalmologists |  |  | p. 5 ✓ “ophthalmologists with EyeFM copilot also showed increased accuracy in rare disease diagnosis test when compared to ophthalmologists without copilot” |
| T9 | T3 |  |  | EyeFM aided | Ophthalmologists diagnosing rare diseases with EyeFM copilot | 6 ophthalmologists |  |  | p. 5 ✓ “ophthalmologists with EyeFM copilot also showed increased accuracy in rare disease diagnosis test” |
| T10 | T4 | yes | no_ai_concurrent | No AI | Ophthalmologists drafting reports without AI | 12 ophthalmologists |  |  | p. 5 ✓ “image reports written by ophthalmologists with EyeFM copilot showed higher summed rating ... compared to those written by ophthalmologists alone” |
| T11 | T4 |  |  | EyeFM aided | Ophthalmologists drafting reports with EyeFM copilot | 12 ophthalmologists |  |  | p. 5 ✓ “image reports written by ophthalmologists with EyeFM copilot showed higher summed rating” |
| T12 | T5 | yes | no_ai_prior | Unassisted arm (Jan) | Diagnosis by junior primary care provider without AI | 1 junior primary care provider |  |  | p. 12 ✓ “Participants evaluated from 1 January to 31 January 2024 (the first month of the study period) were included in the unassisted arm, receiving diagnosis by junior eyecare providers alone” |
| T13 | T5 |  |  | EyeFM arm (Feb) | Diagnosis by junior primary care provider with EyeFM | 1 junior primary care provider |  |  | p. 12 ✓ “Participants evaluated from 1 February to 29 February 2024 (the later month of the study period) were included in the EyeFM arm, receiving diagnosis by junior eyecare providers with EyeFM copilot.” |
| T14 | T6 | yes | no_ai_prior | Unassisted arm (Jan) | Diagnosis by junior ophthalmologists using CFP without AI | 3 junior ophthalmologists | 308 | p. 6 ✓ “CFP only: 308 participants, 504 eyes” | p. 6 ✓ “Confusion matrix of participants at tertiary care center receiving CFP examination by junior ophthalmologists.” |
| T15 | T6 |  |  | EyeFM arm (Feb) | Diagnosis by junior ophthalmologists using CFP with EyeFM | 3 junior ophthalmologists | 196 | p. 6 ✓ “CFP only: 196 participants, 325 eyes” | p. 6 ✓ “EyeFM arm” |
| T16 | T7 | yes | no_ai_prior | Unassisted arm (Jan) | Diagnosis by junior ophthalmologists using CFP and OCT without AI | 3 junior ophthalmologists | 205 | p. 5 ✓ “unassisted arm (n = 205)” | p. 5 ✓ “those in the EyeFM arm (n = 133) had higher diagnosis accuracy for all three diseases when compared to those in the unassisted arm (n = 205)” |
| T17 | T7 |  |  | EyeFM arm (Feb) | Diagnosis by junior ophthalmologists using CFP and OCT with EyeFM | 3 junior ophthalmologists | 133 | p. 5 ✓ “EyeFM arm (n = 133)” | p. 5 ✓ “those in the EyeFM arm (n = 133) had higher diagnosis accuracy” |
| T18 | T8 | yes | no_ai_concurrent | Control group | Standard screening by ophthalmologists alone | 16 ophthalmologists | 334 | p. 2 ✓ “Allocated to control group and received fundus disease screening from ophthalmologists (n = 334)” | p. 2 ✓ “Allocated to control group and received fundus disease screening from ophthalmologists (n = 334)” |
| T19 | T8 |  |  | Intervention group | Screening by ophthalmologists with EyeFM copilot | 16 ophthalmologists | 334 | p. 2 ✓ “Allocated to intervention group and received fundus disease screening from ophthalmologists with EyeFM copilot (n = 334)” | p. 2 ✓ “Allocated to intervention group and received fundus disease screening from ophthalmologists with EyeFM copilot (n = 334)” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o_vqa_rating | Summed rating | score | up | performance | rating | productivity_quality | output | five-class Likert scales evaluated by an expert panel | p. 3 ✓ “scored higher summed rating (15 (interquartile range (IQR) 12–15), n = 300 versus 13 (IQR 11–15), n = 1200; P < 0.001), owing to higher empathy” |
| o_2a_sens_amd | Sensitivity for AMD suspect | % | up | performance | pass_rate | productivity_quality | worker | assessed through ICD-10 codes and reviewed by three ophthalmologists | p. 3 ✓ “ophthalmologists with EyeFM copilot showed a significant increase in sensitivity for detecting common eye diseases (including referable diabetic retinopathy, glaucoma suspect and AMD suspect) from CFP” |
| o_2a_spec_amd | Specificity for AMD suspect | % | up | performance | pass_rate | productivity_quality | worker | assessed through ICD-10 codes and reviewed by three ophthalmologists | p. 3 ✓ “with no significant difference in specificity” |
| o_2a_sens_gla | Sensitivity for glaucoma suspect | % | up | performance | pass_rate | productivity_quality | worker | assessed through ICD-10 codes and reviewed by three ophthalmologists | p. 3 ✓ “ophthalmologists with EyeFM copilot showed a significant increase in sensitivity for detecting common eye diseases (including referable diabetic retinopathy, glaucoma suspect and AMD suspect) from CFP” |
| o_2a_spec_gla | Specificity for glaucoma suspect | % | up | performance | pass_rate | productivity_quality | worker | assessed through ICD-10 codes and reviewed by three ophthalmologists | p. 3 ✓ “with no significant difference in specificity” |
| o_2a_sens_dr | Sensitivity for referable diabetic retinopathy | % | up | performance | pass_rate | productivity_quality | worker | assessed through ICD-10 codes and reviewed by three ophthalmologists | p. 3 ✓ “ophthalmologists with EyeFM copilot showed a significant increase in sensitivity for detecting common eye diseases (including referable diabetic retinopathy, glaucoma suspect and AMD suspect) from CFP” |
| o_2a_spec_dr | Specificity for referable diabetic retinopathy | % | up | performance | pass_rate | productivity_quality | worker | assessed through ICD-10 codes and reviewed by three ophthalmologists | p. 3 ✓ “with no significant difference in specificity” |
| o_2a_sens_dme | Sensitivity for cross-modality DME detection | % | up | performance | pass_rate | productivity_quality | worker | assessed through ICD-10 codes and reviewed by three ophthalmologists | p. 3 ✓ “ophthalmologists with EyeFM copilot showed increased sensitivity (59.0% ... ) for ciDME, which was difficult to detect on CFP.” |
| o_2a_spec_dme | Specificity for cross-modality DME detection | % | up | performance | pass_rate | productivity_quality | worker | assessed through ICD-10 codes and reviewed by three ophthalmologists | p. 5 ✓ “ophthalmologists reading CFP with EyeFM copilot showed higher specificity (94.3% ... versus 90.5% ...)” |
| o_2a_time | Time taken to assess each eye | seconds | down | performance | duration | productivity_time | worker | timer | p. 5 ✓ “spent less time comparing with reading OCT alone” |
| o_rare_acc | Accuracy in rare disease diagnosis test | % | up | performance | pass_rate | productivity_quality | worker | correct/incorrect binary evaluation by two ophthalmologists against ground truth | p. 5 ✓ “showed increased accuracy in rare disease diagnosis test when compared to ophthalmologists without copilot” |
| o_report_rating | Summed rating for image reports | score | up | performance | rating | productivity_quality | output | graded by an expert panel | p. 5 ✓ “image reports written by ophthalmologists with EyeFM copilot showed higher summed rating (Fig. 3b and Supplementary Table 10)” |
| o_report_time | Time taken to write each report | seconds | down | performance | duration | productivity_time | worker | timer | p. 5 ✓ “with an average of 63.3 ... fewer seconds taken for each report.” |
| o_report_factual | Factual error rating | proportion graded as class | up | performance | rating | productivity_quality | output | graded into three classes by expert panel | p. 5 ✓ “Quality of image reports was measured in four axes ... Factual error” |
| o_report_harm | Potential harm rating | proportion graded as class | up | performance | rating | productivity_quality | output | graded into three classes by expert panel | p. 5 ✓ “Quality of image reports was measured in four axes ... Potential harm” |
| o_report_incomplete | Incomplete information rating | proportion graded as class | up | performance | rating | productivity_quality | output | graded into three classes by expert panel | p. 5 ✓ “Quality of image reports was measured in four axes ... Incomplete information” |
| o_report_unrelated | Unrelated information rating | proportion graded as class | up | performance | rating | productivity_quality | output | graded into three classes by expert panel | p. 5 ✓ “Quality of image reports was measured in four axes ... Unrelated information” |
| o_2b_sens_common | Sensitivity for common eye diseases | % | up | performance | pass_rate | productivity_quality | worker | clinical diagnosis from senior ophthalmologists as supervisors | p. 5 ✓ “Among participants who underwent CFP examination only, the sensitivity for common eye diseases was higher in the EyeFM arm than in the unassisted arm at both centers” |
| o_2b_acc_dr | Diagnosis accuracy for referable diabetic retinopathy | % | up | performance | pass_rate | productivity_quality | worker | clinical diagnosis from senior ophthalmologists | p. 5 ✓ “had higher diagnosis accuracy for all three diseases ... P = 0.022 for referable diabetic retinopathy” |
| o_2b_acc_gla | Diagnosis accuracy for glaucoma | % | up | performance | pass_rate | productivity_quality | worker | clinical diagnosis from senior ophthalmologists | p. 5 ✓ “P = 0.043 for glaucoma” |
| o_2b_acc_amd | Diagnosis accuracy for AMD | % | up | performance | pass_rate | productivity_quality | worker | clinical diagnosis from senior ophthalmologists | p. 5 ✓ “P = 0.035 for AMD” |
| o_2b_time | Decreased time consumption | seconds | down | performance | duration | productivity_time | worker | timer | p. 5 ✓ “Decreased time consumption was found in both conditions” |
| o_3_correct_diag | Correct diagnosis rate | % | up | performance | pass_rate | productivity_quality | worker | assessment by consultant-level reviewers based on CFP+OCT | p. 6 ✓ “the correct diagnosis rate was significantly higher in the intervention group ... compared to the control group” |
| o_3_correct_ref | Correct referral rate | % | up | performance | pass_rate | productivity_quality | worker | assessment by consultant-level reviewers based on CFP+OCT | p. 6 ✓ “the correct referral rate showed the same trend” |
| o_3_correct_combined | Correct diagnosis rate for participants with combined diseases | % | up | performance | pass_rate | productivity_quality | worker | assessment by consultant-level reviewers based on CFP+OCT | p. 6 ✓ “the intervention group showed a higher correct diagnosis rate for participants with combined diseases” |
| o_3_sens_dr | Diagnosis sensitivity for DR | % | up | performance | pass_rate | productivity_quality | worker | assessment by consultant-level reviewers based on CFP+OCT | p. 7 ✓ “Detailed diagnosis sensitivity for the seven major eye diseases among all participants in the control and intervention groups.” |
| o_3_sens_gla | Diagnosis sensitivity for GLA | % | up | performance | pass_rate | productivity_quality | worker | assessment by consultant-level reviewers based on CFP+OCT | p. 7 ✓ “Detailed diagnosis sensitivity for the seven major eye diseases among all participants in the control and intervention groups.” |
| o_3_sens_amd | Diagnosis sensitivity for AMD | % | up | performance | pass_rate | productivity_quality | worker | assessment by consultant-level reviewers based on CFP+OCT | p. 7 ✓ “Detailed diagnosis sensitivity for the seven major eye diseases among all participants in the control and intervention groups.” |
| o_3_sens_mmd | Diagnosis sensitivity for MMD | % | up | performance | pass_rate | productivity_quality | worker | assessment by consultant-level reviewers based on CFP+OCT | p. 7 ✓ “Detailed diagnosis sensitivity for the seven major eye diseases among all participants in the control and intervention groups.” |
| o_3_sens_dme | Diagnosis sensitivity for DME | % | up | performance | pass_rate | productivity_quality | worker | assessment by consultant-level reviewers based on CFP+OCT | p. 7 ✓ “Detailed diagnosis sensitivity for the seven major eye diseases among all participants in the control and intervention groups.” |
| o_3_sens_em | Diagnosis sensitivity for EM | % | up | performance | pass_rate | productivity_quality | worker | assessment by consultant-level reviewers based on CFP+OCT | p. 7 ✓ “Detailed diagnosis sensitivity for the seven major eye diseases among all participants in the control and intervention groups.” |
| o_3_sens_mh | Diagnosis sensitivity for MH | % | up | performance | pass_rate | productivity_quality | worker | assessment by consultant-level reviewers based on CFP+OCT | p. 7 ✓ “Detailed diagnosis sensitivity for the seven major eye diseases among all participants in the control and intervention groups.” |
| o_3_score_overall | Standardization score of reports | score | up | performance | rating | productivity_quality | output | graded according to clinical guidelines by three graders | p. 6 ✓ “the standardization score of reports was significantly higher in the intervention group compared to the control group” |
| o_3_score_exam_comp | Completeness score for examination suggestion | score | up | performance | rating | productivity_quality | output | five-class Likert scales by three graders | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| o_3_score_exam_corr | Correctness score for examination suggestion | score | up | performance | rating | productivity_quality | output | five-class Likert scales by three graders | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| o_3_score_exam_nec | Necessity score for examination suggestion | score | up | performance | rating | productivity_quality | output | five-class Likert scales by three graders | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| o_3_score_exam_safe | Safety score for examination suggestion | score | up | performance | rating | productivity_quality | output | five-class Likert scales by three graders | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| o_3_score_mgmt_comp | Completeness score for management suggestion | score | up | performance | rating | productivity_quality | output | five-class Likert scales by three graders | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| o_3_score_mgmt_corr | Correctness score for management suggestion | score | up | performance | rating | productivity_quality | output | five-class Likert scales by three graders | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| o_3_score_mgmt_nec | Necessity score for management suggestion | score | up | performance | rating | productivity_quality | output | five-class Likert scales by three graders | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| o_3_score_mgmt_safe | Safety score for management suggestion | score | up | performance | rating | productivity_quality | output | five-class Likert scales by three graders | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| o_3_satisfaction | Patient satisfaction with the screening experience | score | up | subjective |  | secondary_outcome | recipient | self-reported on a five-class Likert scale | p. 6 ✓ “Participants in the intervention and control groups expressed similar satisfaction regarding the screening experience (P = 0.911).” |
| o_3_comp_mgmt | Patient compliance with self-management suggestions | % | up | behaviour |  | other | recipient | self-reported via telephone follow-up | p. 6 ✓ “Participants in the intervention group showed significantly higher compliance with self-management suggestions compared to the control group” |
| o_3_comp_ref | Patient compliance with referral suggestion | % | up | behaviour |  | other | recipient | self-reported via telephone follow-up | p. 6 ✓ “as well as higher compliance with referral suggestion” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e_1_vqa_rating | T1 | T1 vs C | o_vqa_rating | full sample |  | vs_benchmark | not_applicable |  | In Head-to-head VQA comparison, EyeFM versus Ophthalmologists on Summed rating, for full sample. | p. 3 ✓ “In the head-to-head comparison for 300 pairs of VQA with ophthalmologists, EyeFM-generated answers scored higher summed rating (15 (interquartile range (IQR) 12–15), n = 300 versus 13 (IQR 11–15), n = 1200; P < 0.001), owing to higher empathy” |
| e_2a_sens_amd | T2 | T4 vs T2 | o_2a_sens_amd | full sample |  | ai_vs_no_ai | itt | Fig. 3a | In Multicountry reader study for common diseases, EyeFM aided (original) versus No AI on Sensitivity for AMD suspect, for full sample. | p. 3 ✓ “Compared to performing alone, ophthalmologists with EyeFM copilot showed a significant increase in sensitivity for detecting common eye diseases (including referable diabetic retinopathy, glaucoma suspect and AMD suspect) from CFP, with no significant difference in specificity (Fig. 3a).” |
| e_2a_spec_amd | T2 | T4 vs T2 | o_2a_spec_amd | full sample |  | ai_vs_no_ai | itt | Fig. 3a | In Multicountry reader study for common diseases, EyeFM aided (original) versus No AI on Specificity for AMD suspect, for full sample. | p. 3 ✓ “Compared to performing alone, ophthalmologists with EyeFM copilot showed a significant increase in sensitivity for detecting common eye diseases (including referable diabetic retinopathy, glaucoma suspect and AMD suspect) from CFP, with no significant difference in specificity (Fig. 3a).” |
| e_2a_sens_gla | T2 | T4 vs T2 | o_2a_sens_gla | full sample |  | ai_vs_no_ai | itt | Fig. 3a | In Multicountry reader study for common diseases, EyeFM aided (original) versus No AI on Sensitivity for glaucoma suspect, for full sample. | p. 3 ✓ “Compared to performing alone, ophthalmologists with EyeFM copilot showed a significant increase in sensitivity for detecting common eye diseases (including referable diabetic retinopathy, glaucoma suspect and AMD suspect) from CFP, with no significant difference in specificity (Fig. 3a).” |
| e_2a_spec_gla | T2 | T4 vs T2 | o_2a_spec_gla | full sample |  | ai_vs_no_ai | itt | Fig. 3a | In Multicountry reader study for common diseases, EyeFM aided (original) versus No AI on Specificity for glaucoma suspect, for full sample. | p. 3 ✓ “Compared to performing alone, ophthalmologists with EyeFM copilot showed a significant increase in sensitivity for detecting common eye diseases (including referable diabetic retinopathy, glaucoma suspect and AMD suspect) from CFP, with no significant difference in specificity (Fig. 3a).” |
| e_2a_sens_dr | T2 | T4 vs T2 | o_2a_sens_dr | full sample |  | ai_vs_no_ai | itt | Fig. 3a | In Multicountry reader study for common diseases, EyeFM aided (original) versus No AI on Sensitivity for referable diabetic retinopathy, for full sample. | p. 3 ✓ “Compared to performing alone, ophthalmologists with EyeFM copilot showed a significant increase in sensitivity for detecting common eye diseases (including referable diabetic retinopathy, glaucoma suspect and AMD suspect) from CFP, with no significant difference in specificity (Fig. 3a).” |
| e_2a_spec_dr | T2 | T4 vs T2 | o_2a_spec_dr | full sample |  | ai_vs_no_ai | itt | Fig. 3a | In Multicountry reader study for common diseases, EyeFM aided (original) versus No AI on Specificity for referable diabetic retinopathy, for full sample. | p. 3 ✓ “Compared to performing alone, ophthalmologists with EyeFM copilot showed a significant increase in sensitivity for detecting common eye diseases (including referable diabetic retinopathy, glaucoma suspect and AMD suspect) from CFP, with no significant difference in specificity (Fig. 3a).” |
| e_2a_sens_dme | T2 | T4 vs T2 | o_2a_sens_dme | full sample |  | ai_vs_no_ai | itt | Fig. 3a | In Multicountry reader study for common diseases, EyeFM aided (original) versus No AI on Sensitivity for cross-modality DME detection, for full sample. | p. 3 ✓ “For cross-modality disease detection, compared to ophthalmologists alone (45.3% (95% CI: 43.0–47.5%), n = 1,920), ophthalmologists with EyeFM copilot showed increased sensitivity (59.0% (95% CI: 56.8–61.2%), n = 1,920; P < 0.001) for ciDME” |
| e_2a_spec_dme_oct | T2 | T4 vs T3 | o_2a_spec_dme | full sample |  | ai_vs_no_ai | itt | Fig. 3a | In Multicountry reader study for common diseases, EyeFM aided (original) versus OCT alone on Specificity for cross-modality DME detection, for full sample. | p. 5 ✓ “Although this sensitivity was still lower than reading OCT directly, ophthalmologists reading CFP with EyeFM copilot showed higher specificity (94.3% (95% CI: 93.6–95.0%) versus 90.5% (95% CI: 89.6–91.4%), n = 4,060, P < 0.001) and spent less time comparing with reading OCT alone” |
| e_2a_time_oct | T2 | T4 vs T3 | o_2a_time | full sample |  | ai_vs_no_ai | itt | Fig. 3a | In Multicountry reader study for common diseases, EyeFM aided (original) versus OCT alone on Time taken to assess each eye, for full sample. | p. 5 ✓ “Although this sensitivity was still lower than reading OCT directly, ophthalmologists reading CFP with EyeFM copilot showed higher specificity (94.3% (95% CI: 93.6–95.0%) versus 90.5% (95% CI: 89.6–91.4%), n = 4,060, P < 0.001) and spent less time comparing with reading OCT alone” |
| e_2a_hitl_vs_orig_gla | T2 | T5 vs T4 | o_2a_sens_gla | full sample |  | ai_variant | itt | Fig. 3a | In Multicountry reader study for common diseases, EyeFM aided (human-in-the-loop) versus EyeFM aided (original) on Sensitivity for glaucoma suspect, for full sample. | p. 8 ✓ “ophthalmologists with the assistance of EyeFM human-in-the-loop version (76.5%, 95% CI: 72.5–80.6% for glaucoma) showed tendency to be higher than ophthalmologists with the assistance of the EyeFM original version (65.0%, 95% CI: 60.3–69.6%, P < 0.001).” |
| e_2a_model_hitl_vs_orig_gla | T2 | T7 vs T6 | o_2a_sens_gla | full sample |  | ai_vs_ai | not_applicable | Fig. 3a | In Multicountry reader study for common diseases, EyeFM model (human-in-the-loop) versus EyeFM model (original) on Sensitivity for glaucoma suspect, for full sample. | p. 8 ✓ “the human-in-the-loop feedback allows EyeFM to evolve continually (65.0% versus 57.1% for glaucoma, P < 0.001) by learning from clinicians in practice.” |
| e_rare_acc | T3 | T9 vs T8 | o_rare_acc | full sample |  | ai_vs_no_ai | itt |  | In Reader study for rare disease, EyeFM aided versus No AI on Accuracy in rare disease diagnosis test, for full sample. | p. 5 ✓ “In addition to the common retinal diseases, ophthalmologists with EyeFM copilot also showed increased accuracy in rare disease diagnosis test when compared to ophthalmologists without copilot (Supplementary Table 9).” |
| e_report_rating | T4 | T11 vs T10 | o_report_rating | full sample |  | ai_vs_no_ai | itt | Fig. 3b | In Reader study for image report writing, EyeFM aided versus No AI on Summed rating for image reports, for full sample. | p. 5 ✓ “image reports written by ophthalmologists with EyeFM copilot showed higher summed rating (Fig. 3b and Supplementary Table 10) compared to those written by ophthalmologists alone, with an average of 63.3 (95% CI: 37.9–88.6, n = 5,980) fewer seconds taken for each report.” |
| e_report_time | T4 | T11 vs T10 | o_report_time | full sample |  | ai_vs_no_ai | itt | Fig. 3b | In Reader study for image report writing, EyeFM aided versus No AI on Time taken to write each report, for full sample. | p. 5 ✓ “image reports written by ophthalmologists with EyeFM copilot showed higher summed rating (Fig. 3b and Supplementary Table 10) compared to those written by ophthalmologists alone, with an average of 63.3 (95% CI: 37.9–88.6, n = 5,980) fewer seconds taken for each report.” |
| e_2b_pri_sens | T5 | T13 vs T12 | o_2b_sens_common | full sample |  | ai_vs_no_ai | itt | Fig. 4b | In Real-world study in primary care center, EyeFM arm (Feb) versus Unassisted arm (Jan) on Sensitivity for common eye diseases, for full sample. | p. 5 ✓ “Among participants who underwent CFP examination only, the sensitivity for common eye diseases was higher in the EyeFM arm than in the unassisted arm at both centers (Fig. 4b,c).” |
| e_2b_ter_cfp_sens | T6 | T15 vs T14 | o_2b_sens_common | full sample |  | ai_vs_no_ai | itt | Fig. 4c | In Real-world study in tertiary care center (CFP), EyeFM arm (Feb) versus Unassisted arm (Jan) on Sensitivity for common eye diseases, for full sample. | p. 5 ✓ “Among participants who underwent CFP examination only, the sensitivity for common eye diseases was higher in the EyeFM arm than in the unassisted arm at both centers (Fig. 4b,c).” |
| e_2b_ter_oct_dr | T7 | T17 vs T16 | o_2b_acc_dr | full sample |  | ai_vs_no_ai | itt | Fig. 4d | In Real-world study in tertiary care center (CFP + OCT), EyeFM arm (Feb) versus Unassisted arm (Jan) on Diagnosis accuracy for referable diabetic retinopathy, for full sample. | p. 5 ✓ “Among participants who underwent both CFP and OCT examination at the tertiary care center, those in the EyeFM arm (n = 133) had higher diagnosis accuracy for all three diseases when compared to those in the unassisted arm (n = 205)” |
| e_2b_ter_oct_gla | T7 | T17 vs T16 | o_2b_acc_gla | full sample |  | ai_vs_no_ai | itt | Fig. 4d | In Real-world study in tertiary care center (CFP + OCT), EyeFM arm (Feb) versus Unassisted arm (Jan) on Diagnosis accuracy for glaucoma, for full sample. | p. 5 ✓ “Among participants who underwent both CFP and OCT examination at the tertiary care center, those in the EyeFM arm (n = 133) had higher diagnosis accuracy for all three diseases when compared to those in the unassisted arm (n = 205)” |
| e_2b_ter_oct_amd | T7 | T17 vs T16 | o_2b_acc_amd | full sample |  | ai_vs_no_ai | itt | Fig. 4d | In Real-world study in tertiary care center (CFP + OCT), EyeFM arm (Feb) versus Unassisted arm (Jan) on Diagnosis accuracy for AMD, for full sample. | p. 5 ✓ “Among participants who underwent both CFP and OCT examination at the tertiary care center, those in the EyeFM arm (n = 133) had higher diagnosis accuracy for all three diseases when compared to those in the unassisted arm (n = 205)” |
| e_2b_ter_oct_time | T7 | T17 vs T16 | o_2b_time | full sample |  | ai_vs_no_ai | itt |  | In Real-world study in tertiary care center (CFP + OCT), EyeFM arm (Feb) versus Unassisted arm (Jan) on Decreased time consumption, for full sample. | p. 5 ✓ “Decreased time consumption was found in both conditions (Supplementary Table 14), providing further evidence of EyeFM copilot’s improvement to the efficiency of clinical works.” |
| e_3_diag_full | T8 | T19 vs T18 | o_3_correct_diag | full sample |  | ai_vs_no_ai | itt | Fig. 5a | In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Correct diagnosis rate, for full sample. | p. 6 ✓ “For the primary outcomes, the correct diagnosis rate was significantly higher in the intervention group (92.2% (95% CI: 89.8–94.6%), n = 334) compared to the control group (75.4% (95% CI: 71.1–79.8%, n = 334), P < 0.001)” |
| e_3_diag_sex | T8 | T19 vs T18 | o_3_correct_diag | sex subgroup |  | ai_vs_no_ai | itt |  | In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Correct diagnosis rate, for sex subgroup. | p. 6 ✓ “These results remained consistent across sex and age subgroups (Supplementary Table 19).” |
| e_3_diag_age | T8 | T19 vs T18 | o_3_correct_diag | age subgroup |  | ai_vs_no_ai | itt |  | In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Correct diagnosis rate, for age subgroup. | p. 6 ✓ “These results remained consistent across sex and age subgroups (Supplementary Table 19).” |
| e_3_ref_full | T8 | T19 vs T18 | o_3_correct_ref | full sample |  | ai_vs_no_ai | itt | Fig. 5a | In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Correct referral rate, for full sample. | p. 6 ✓ “the correct referral rate showed the same trend (92.2% (95% CI: 89.8–94.6%, n = 334) versus 80.5% (95% CI: 76.7–84.4%, n = 334), P < 0.001) (Fig. 5a).” |
| e_3_diag_combined | T8 | T19 vs T18 | o_3_correct_combined | participants with combined diseases |  | ai_vs_no_ai | itt |  | In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Correct diagnosis rate for participants with combined diseases, for participants with combined diseases. | p. 6 ✓ “the intervention group showed a higher correct diagnosis rate for participants with combined diseases (16/22 for the intervention group versus 7/19 for the control group, P = 0.021).” |
| e_3_sens_dr | T8 | T19 vs T18 | o_3_sens_dr | full sample |  | ai_vs_no_ai | itt | Fig. 5b | In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Diagnosis sensitivity for DR, for full sample. | p. 6 ✓ “The intervention group showed significant improvement in diagnostic accuracy, especially for referable macular diseases that commonly require OCT for accurate diagnosis (Fig. 5b and Supplementary Table 20).” |
| e_3_sens_gla | T8 | T19 vs T18 | o_3_sens_gla | full sample |  | ai_vs_no_ai | itt | Fig. 5b | In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Diagnosis sensitivity for GLA, for full sample. | p. 6 ✓ “The intervention group showed significant improvement in diagnostic accuracy, especially for referable macular diseases that commonly require OCT for accurate diagnosis (Fig. 5b and Supplementary Table 20).” |
| e_3_sens_amd | T8 | T19 vs T18 | o_3_sens_amd | full sample |  | ai_vs_no_ai | itt | Fig. 5b | In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Diagnosis sensitivity for AMD, for full sample. | p. 6 ✓ “The intervention group showed significant improvement in diagnostic accuracy, especially for referable macular diseases that commonly require OCT for accurate diagnosis (Fig. 5b and Supplementary Table 20).” |
| e_3_score_overall | T8 | T19 vs T18 | o_3_score_overall | full sample |  | ai_vs_no_ai | itt | Fig. 5c | In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Standardization score of reports, for full sample. | p. 6 ✓ “For secondary outcomes, the standardization score of reports was significantly higher in the intervention group compared to the control group (37 (IQR 33–40), n = 334 versus 33 (IQR 27.25–40), n = 334, P < 0.001) (Fig. 5c).” |
| e_3_score_exam_comp | T8 | T19 vs T18 | o_3_score_exam_comp | full sample |  | ai_vs_no_ai | itt | Fig. 5d | In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Completeness score for examination suggestion, for full sample. | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety (Fig. 5d and Supplementary Table 21).” |
| e_3_score_exam_corr | T8 | T19 vs T18 | o_3_score_exam_corr | full sample |  | ai_vs_no_ai | itt | Fig. 5d | In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Correctness score for examination suggestion, for full sample. | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety (Fig. 5d and Supplementary Table 21).” |
| e_3_satisfaction | T8 | T19 vs T18 | o_3_satisfaction | full sample |  | ai_vs_no_ai | itt |  | In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Patient satisfaction with the screening experience, for full sample. | p. 6 ✓ “Participants in the intervention and control groups expressed similar satisfaction regarding the screening experience (P = 0.911).” |
| e_3_comp_mgmt | T8 | T19 vs T18 | o_3_comp_mgmt | participants with retinal abnormalities | 2-week follow-up | ai_vs_no_ai | itt | Fig. 5e | In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Patient compliance with self-management suggestions, for participants with retinal abnormalities, at 2-week follow-up. | p. 6 ✓ “Participants in the intervention group showed significantly higher compliance with self-management suggestions compared to the control group (70.1% (95% CI: 63.6–76.5%, n = 167) versus 49.1% (95% CI: 41.7–56.5%, n = 173), P < 0.001)” |
| e_3_comp_ref | T8 | T19 vs T18 | o_3_comp_ref | participants with retinal abnormalities | 2-week follow-up | ai_vs_no_ai | itt | Fig. 5e | In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Patient compliance with referral suggestion, for participants with retinal abnormalities, at 2-week follow-up. | p. 6 ✓ “as well as higher compliance with referral suggestion (37.7% (95% CI: 30.2–45.3%, n = 167) versus 20.2% (95% CI: 13.6–26.8%, n = 173), P < 0.001)” |

## b. The exhibits as printed

### Table 1 (p. 2) — Baseline characteristics of participants in the RCT

Cells found on the page: 11/11 (table_cells).

|  | Control group | Intervention group | P value |
|---|---|---|---|
| Number of participants | 334 | 334 |  |
| Age (years) (mean (s.d.)) | 57.7 (9.1) | 57.3 (9.6) | 0.734a |
| Sex (male:female) | 273:61 | 258:76 | 0.151b |
| Participants with Normal fundus:Fundus abnormality | 156:178 | 162:172 | 0.642b |

*Notes:* aP value was calculated with t-test for independent samples. bP values were calculated with chi-square tests.

### Fig. 1 (p. 2) — CONSORT diagram of the RCT . A total of 689 participants were assessed for eligibility, of whom 668 were enrolled as participants and randomly allocated into control and intervention groups. All participants received screening reports and were analyzed for primary outcomes and secondary outcomes 1 and 2. In total, 318 of the participants ended the trial after that because they had no retinal diseases for further referral or management. T en of the remaining 350 participants were lost to follow-up. All 340 participants who received follow-up were analyzed for secondary outcome 3.

Flowchart representing trial participant inclusion, randomization, follow-up, and analysis.

| label | value |
|---|---|
| Assessed for eligibility n = | 689 |
| Excluded (n = ... participants) | 21 |
| Not meeting inclusion criteria (n =) | 15 |
| Declined to participate (n =) | 6 |
| Allocated to control group (n =) | 334 |
| Did not receive allocated intervention (n =) | 0 |
| Randomization in patient level N = | 668 |
| Allocated to intervention group (n =) | 334 |
| Did not receive allocated intervention (n =) | 0 |
| Follow-up (n =) | 178 |
| End the trial (n =) | 156 |
| Without fundus abnormality, n = | 156 |
| Lost to follow-up (n =) | 5 |
| Received follow-up (n =) | 173 |
| Follow-up (n =) | 172 |
| End the trial (n =) | 162 |
| Without fundus abnormality, n = | 162 |
| Lost to follow-up (n =) | 5 |
| Received follow-up (n =) | 167 |
| Analyzed (n =) | 334 |
| Excluded from analysis (n =) | 0 |
| Analyzed (n =) | 334 |
| Excluded from analysis (n =) | 0 |
| Analyzed (n =) | 173 |
| Excluded from analysis (n =) | 0 |
| Analyzed (n =) | 167 |
| Excluded from analysis (n =) | 0 |

Numbers found on the page: 27/27.

### Fig. 2 (p. 3) — Overview of EyeFM model structure and validation experiments. As a multimodality vision–language FM, EyeFM was pretrained with 14.5 million images in five modalities aligned with clinical text from a multiethnic dataset. EyeFM contains an image module for single-modality and multi-modality vision tasks, a language module for vision–language tasks and a human-in-the-loop design for collecting clinical feedback (Methods and Extended Data Fig. 2). EyeFM was validated for the below tasks to facilitate eyecare providers for different clinical needs under different clinical settings...

Diagram reporting the sample sizes involved in the experiment design and training sets.

| label | value |
|---|---|
| C o n t r o l g r o u p n = | 334 |
| I n t e r v e n t i o n g r o u p n = | 334 |
| Masked a n d r a n d o m i z e d n = | 668 |
| million images of fiv e modalities | 14.5 |
| million clinical texts | 0.4 |

Numbers found on the page: 5/5.

### Fig. 3 (p. 5) — Experiment 2a: reader studies to validate the EyeFM copilot. a, Sensitivity and specificity of ophthalmologists conducting reader study with or without EyeFM aided (bar representing rate and error bar representing 95% CI), along with performance of the EyeFM original model (represented with dashed line) and EyeFM human-in-the-loop (dot with 95% CI)... b, Quality of image reports was measured in four axes as shown in the x axis, and each axis was graded into three classes. The stacked bar plots reflect proportion of reports graded as each class. In total, 240 reports were written by each group. Time taken for each ophthalmologist to write each report (bar representing mean and error bar representing 95% CI) was compared with paired two-sided t-test.

Bar charts plotting the effect estimates (rates, specificities, times, and quality proportions) of the experiments testing the clinical copilot.

| label | value |
|---|---|
| Rate | 1.0 |
| Rate | 0.8 |
| Rate | 0.6 |
| Rate | 0.4 |
| Rate | 0.2 |
| Rate | 0 |
| Bar value | 39.6 |
| Bar value | 47.5 |
| Bar value | 90.4 |
| Bar value | 95.0 |
| Bar value | 67.9 |
| Bar value | 76.6 |
| Bar value | 51.7 |
| Bar value | 69.2 |
| Bar value | 44.2 |
| Bar value | 50.4 |
| Eﬀiciency Time (s) | 7.5 |
| Eﬀiciency Time (s) | 4.3 |
| Eﬀiciency Time (s) | 20.8 |
| Eﬀiciency Time (s) | 19.6 |
| Eﬀiciency Time (s) | 29.6 |
| Eﬀiciency Time (s) | 27.5 |
| Eﬀiciency Time (s) | 16.3 |
| Eﬀiciency Time (s) | 2.1 |
| Eﬀiciency Time (s) | 2.1 |
| Eﬀiciency Time (s) | 0.8 |
| Eﬀiciency Time (s) | 11.3 |
| Eﬀiciency Time (s) | 3.8 |
| Eﬀiciency Time (s) | 18.8 |
| Eﬀiciency Time (s) | 3.3 |
| Time (s) | 0 |
| Time (s) | 5 |
| Time (s) | 10 |
| Time (s) | 15 |
| Time (s) | 20 |
| Time (s) | 25 |
| Proportion (%) | 0 |
| Proportion (%) | 50 |
| Proportion (%) | 100 |
| Time (s) | 0 |
| Time (s) | 100 |
| Time (s) | 200 |
| Time (s) | 300 |
| Time (s) | 400 |

Numbers found on the page: 40/40.

### Fig. 4 (p. 6) — Experiment 2b: multicenter real-world study to validate EyeFM copilot. a, Prospective real-world study was conducted in a primary care center and a tertiary care center. Participants in each center were separated into two arms (unassisted arm and EyeFM arm) to receive eye examination provided by junior PCPs or ophthalmologists for eye disease detection. b, Confusion matrix of participants at primary care center undergoing CFP examination for vision-threatening eye disease screening by a junior PCP. The y axis represents reference diagnosis, and the x axis represents the results given by the PCP. c, Confusion matrix of participants at tertiary care center receiving CFP examination by junior ophthalmologists. d, Confusion matrix of participants at tertiary care center undergoing both CFP and OCT examination by junior ophthalmologists. DR, diabetic retinopathy; PCP, primary care provider. Analysis was conducted at eye level.

Flowchart and confusion matrices detailing the population sizes, arms, and proportional results in multicenter real-world validation of the intervention.

| label | value |
|---|---|
| Unassisted arm (Jan.) participants | 77 |
| Unassisted arm (Jan.) eyes | 133 |
| EyeFM arm (Feb.) participants | 60 |
| EyeFM arm (Feb.) eyes | 98 |
| Unassisted arm (Jan.) participants | 418 |
| Unassisted arm (Jan.) eyes | 709 |
| EyeFM arm (Feb.) participants | 266 |
| EyeFM arm (Feb.) eyes | 458 |
| CFP only: participants | 308 |
| CFP only: eyes | 504 |
| CFP + OCT: participants | 110 |
| CFP + OCT: eyes | 205 |
| CFP only: participants | 196 |
| CFP only: eyes | 325 |
| CFP + OCT: participants | 70 |
| CFP + OCT: eyes | 133 |
| Proportion | 1.0 |
| Proportion | 0.8 |
| Proportion | 0.6 |
| Proportion | 0.4 |
| Proportion | 0.2 |
| Proportion | 0 |
| Proportion % | 81.58 |
| n = | 31 |
| Proportion % | 18.42 |
| n = | 7 |
| Proportion % | 96.84 |
| n = | 92 |
| Proportion % | 3.16 |
| n = | 3 |
| Proportion % | 97.06 |
| n = | 33 |
| Proportion % | 2.94 |
| n = | 1 |
| Proportion % | 100.00 |
| n = | 64 |
| Proportion % | 0.00 |
| n = | 0 |
| Proportion % | 52.94 |
| n = | 9 |
| Proportion % | 47.06 |
| n = | 8 |
| Proportion % | 87.93 |
| n = | 102 |
| Proportion % | 12.07 |
| n = | 14 |
| Proportion % | 81.25 |
| n = | 13 |
| Proportion % | 18.75 |
| n = | 3 |
| Proportion % | 87.80 |
| n = | 72 |
| Proportion % | 12.20 |
| n = | 10 |
| Proportion % | 22.22 |
| n = | 2 |
| Proportion % | 77.78 |
| n = | 7 |
| Proportion % | 97.58 |
| n = | 121 |
| Proportion % | 2.42 |
| n = | 3 |
| Proportion % | 71.43 |
| n = | 5 |
| Proportion % | 28.57 |
| n = | 2 |
| Proportion % | 97.80 |
| n = | 89 |
| Proportion % | 2.20 |
| n = | 2 |
| Proportion % | 72.73 |
| n = | 32 |
| Proportion % | 27.27 |
| n = | 12 |
| Proportion % | 98.91 |
| n = | 455 |
| Proportion % | 1.09 |
| n = | 5 |
| Proportion % | 89.74 |
| n = | 35 |
| Proportion % | 10.26 |
| n = | 4 |
| Proportion % | 97.55 |
| n = | 279 |
| Proportion % | 2.45 |
| n = | 7 |
| Proportion % | 63.33 |
| n = | 19 |
| Proportion % | 36.67 |
| n = | 11 |
| Proportion % | 97.68 |
| n = | 463 |
| Proportion % | 2.32 |
| n = | 11 |
| Proportion % | 90.91 |
| n = | 20 |
| Proportion % | 9.09 |
| n = | 2 |
| Proportion % | 99.34 |
| n = | 301 |
| Proportion % | 0.66 |
| n = | 2 |
| Proportion % | 46.15 |
| n = | 6 |
| Proportion % | 53.85 |
| n = | 7 |
| Proportion % | 98.57 |
| n = | 484 |
| Proportion % | 1.43 |
| n = | 7 |
| Proportion % | 81.82 |
| n = | 9 |
| Proportion % | 18.18 |
| n = | 2 |
| Proportion % | 99.36 |
| n = | 312 |
| Proportion % | 0.64 |
| n = | 2 |
| Proportion % | 74.07 |
| n = | 20 |
| Proportion % | 25.93 |
| n = | 7 |
| Proportion % | 94.38 |
| n = | 168 |
| Proportion % | 5.62 |
| n = | 10 |
| Proportion % | 95.45 |
| n = | 21 |
| Proportion % | 4.55 |
| n = | 1 |
| Proportion % | 98.20 |
| n = | 109 |
| Proportion % | 1.80 |
| n = | 2 |
| Proportion % | 65.22 |
| n = | 15 |
| Proportion % | 34.78 |
| n = | 8 |
| Proportion % | 96.15 |
| n = | 175 |
| Proportion % | 3.85 |
| n = | 7 |
| Proportion % | 93.33 |
| n = | 14 |
| Proportion % | 6.67 |
| n = | 1 |
| Proportion % | 98.31 |
| n = | 116 |
| Proportion % | 1.69 |
| n = | 2 |
| Proportion % | 45.45 |
| n = | 5 |
| Proportion % | 54.55 |
| n = | 6 |
| Proportion % | 96.39 |
| n = | 187 |
| Proportion % | 3.61 |
| n = | 7 |
| Proportion % | 88.89 |
| n = | 8 |
| Proportion % | 11.11 |
| n = | 1 |
| Proportion % | 99.19 |
| n = | 123 |
| Proportion % | 0.81 |
| n = | 1 |

Numbers found on the page: 40/40.

### Fig. 5 (p. 7) — Experiment 3: RCT for clinical evidence of EyeFM copilot. a, Primary outcomes of the RCT, the correct diagnosis rate and the correct referral rate for all participants in the control and intervention groups. Correct diagnosis rate was defined as the proportion of participants correctly diagnosed with any of the seven diseases among all participants. The reference for diagnosis and referral was by consultant-level reviewer based on CFP+OCT. The sample size was 334 for each group. b, Detailed diagnosis sensitivity for the seven major eye diseases among all participants in the control and intervention groups. * represented P values are 0.029, 0.044 and 0.025, respectively; ** represented P values are 0.005 and 0.009, respectively. The sample sizes for the sensitivity of seven diseases were 52, 34, 38, 17, 10, 24 and 13, representatively, for the control group and 47, 38, 33, 16, 10, 28 and 15, representatively, for the intervention group. c, Kernal density plot presenting the standardized score of the reports. The sample size was 334 for each group. d, Detailed scores for each axis of the two parts of the report. Four axes, including completeness, correctness, necessity and safety, were graded for each part of the report, and each axis was graded in a five-class Likert scale. The sample size was 334 for each group. e, Patient compliance with the suggestions of the report, measured for examination and management, respectively. The sample size was 173 for the control group and 167 for the intervention group. *** denotes P < 0.001. The error bars show the Clopper–Pearson 95% CI. P values were calculated with chi-square tests. DR, diabetic retinopathy; EM, epiretinal membrane; GLA, glaucoma; MH, macular hole. Analysis was conducted at individual level.

Bar charts, density plots, and axis details estimating clinical performance effect parameters.

| label | value |
|---|---|
| Density | 0 |
| Density | 0.01 |
| Density | 0.02 |
| Density | 0.03 |
| Density | 0.04 |
| Density | 0.05 |
| Density | 0.06 |
| Density | 0.07 |
| Density | 0.08 |
| Score | 8 |
| Score | 14 |
| Score | 20 |
| Score | 27 |
| Score | 33 |
| Score | 40 |
| Correct rate | 0 |
| Correct rate | 0.2 |
| Correct rate | 0.4 |
| Correct rate | 0.6 |
| Correct rate | 0.8 |
| Correct rate | 1.0 |
| Sensitivity rate | 0.5 |
| Sensitivity rate | 0.6 |
| Sensitivity rate | 0.7 |
| Sensitivity rate | 0.8 |
| Sensitivity rate | 0.9 |
| Sensitivity rate | 1.0 |
| Compliance rate | 0 |
| Compliance rate | 0.2 |
| Compliance rate | 0.4 |
| Compliance rate | 0.6 |
| Compliance rate | 0.8 |
| Compliance rate | 1.0 |
| Score axis | 0 |
| Score axis | 0.5 |
| Score axis | 1 |
| Score axis | 2 |
| Score axis | 3 |
| Score axis | 4 |
| Score axis | 5 |

Numbers found on the page: 40/40.

### Extended Data Fig. 4 (p. 19) — Experiment 1 – Retrospective validation of EyeFM on multi-ethnic datasets. a) For disease detection on CFP, the sample sizes and P values are: DR (n = 1501, P = 0.042), glaucoma suspect (n = 405, P = 0.533), AMD suspect (n = 370, P = 0.627), MMD (n = 643, P = 0.030). For disease detection on OCT, the sample sizes and P values are: ciDME (n = 523, P = 0.002), glaucoma (n = 412, P = 0.333), AMD (n = 379, n = 0.036). The sample size for cataract detection on external eye photo was 198 and the P value was 0.102. Error bars represent 95% CI. b)Segmentation dice similarity coefficient. The sample size for segmentation on CFP are: HE (n = 13), SE (n = 14), HM (n = 27) and MA (n = 27). The P value for haemorrhages was 0.083. The sample size was 759 for OCT segmentation. Error bars represent 95% CI. c) Cross-modality disease detection of ciDME that usually need to be diagnosed by OCT with CFP inputs only (left), the sample size was 405 and the P value was <0.001. Cross-modality disease detection of wet-AMD that usually need to be diagnosed by CFP with external eye photo inputs (right) the sample size was 332 and the P value was 0.583. Boxes indicate quartile values and whiskers indicate 1.5×the interquartile range. d) Image-report generation, model performance was evaluated by automatic metrics labelled as the x-axis. The sample size was 500. Boxes indicate quartile values and whiskers indicate 1.5× the interquartile range. e) Head-to-head comparison of answers generated by EyeFM and ophthalmologists, the measurement was summed score for quality, safety and empathy, ranged from 3–15 scores. Presented as Kernel Density Plot. The sample size was 300 for EyeFM and 1200 for ophthalmologists. P values were calculated with two-sided t-test between EyeFM and the better-performed reference model. *** denotes P < 0.001, n.s. represents P > 0.05. CFP, colour fundus photo; OCT, optical coherence tomography; EEP, external eye photo; DR, diabetic retinopathy; DME, diabetic macular oedema; AMD, age-related macular degeneration; MMD, myopic macular degeneration; MA, microaneurysms; HE, hard exudates; HM, haemorrhages; SE, soft exudates.

Metrics printed in the caption associated with outcomes for validation across numerous modalities and tests.

| label | value |
|---|---|
| DR (n =) | 1501 |
| DR (P =) | 0.042 |
| glaucoma suspect (n =) | 405 |
| glaucoma suspect (P =) | 0.533 |
| AMD suspect (n =) | 370 |
| AMD suspect (P =) | 0.627 |
| MMD (n =) | 643 |
| MMD (P =) | 0.030 |
| ciDME (n =) | 523 |
| ciDME (P =) | 0.002 |
| glaucoma (n =) | 412 |
| glaucoma (P =) | 0.333 |
| AMD (n =) | 379 |
| AMD (n =) | 0.036 |
| cataract detection sample size | 198 |
| cataract detection P value | 0.102 |
| HE (n =) | 13 |
| SE (n =) | 14 |
| HM (n =) | 27 |
| MA (n =) | 27 |
| haemorrhages P value | 0.083 |
| OCT segmentation sample size | 759 |
| ciDME sample size | 405 |
| ciDME P value | <0.001 |
| wet-AMD sample size | 332 |
| wet-AMD P value | 0.583 |
| Image-report generation sample size | 500 |
| summed score range min | 3 |
| summed score range max | 15 |
| EyeFM sample size | 300 |
| ophthalmologists sample size | 1200 |

Numbers found on the page: 31/31.

### Extended Data Fig. 5 (p. 20) — Workflow for the diagnostic study and management study in the RCT. Participants included in the trial will first receive diagnosis and report by ophthalmologists by CFP, then receive additional OCT examinations for consultant-level reviewers to assess and revise the diagnosis and report. All diagnosis and reports before revision by consultant-level reviewers will be included in the analysis for correct diagnosis rate, correct referral rate and standardization score of reports. Only participants that are correctly diagnosed as ‘with fundus abnormality’ will be included in the follow-up for patient compliance analysis. CFP, colour fundus photo; OCT, optical coherence tomography.

Diagram illustrating the workflow stages without printed numbers detailing samples or estimates.

### Numbers stated in the text

- p. 2 ✓ “Specifically, EyeFM used 14.5 million ocular images from five imaging modalities and 0.4 million correlated clinical texts sourced from multiethnic datasets for development (Extended Data Fig. 2 and Supplementary Table 1).” — Sample size for model development
- p. 3 ✓ “A total of 44 ophthalmologists from six countries across Asia, Africa, Europe and North America were invited for the multicountry reader studies (Experiment 2a).” — Sample size for the multicountry reader studies
- p. 3 ✓ “Using central-involved diabetic macular edema (ciDME) (area under the receiver operating characteristic curve (AUROC): 0.883, 95% confidence interval (CI): 0.872–0.893, n = 405) as an example (Extended Data Fig. 4c), EyeFM achieved the best performance compared to ImageNET and RETFound (P < 0.001).” — Performance of EyeFM in detecting ciDME
- p. 3 ✓ “The performance of EyeFM in detecting AMD with integrated input (AUROC: 0.932, 95% CI: 0.927–0.937, n = 243) was better than single-modality input (P < 0.001), with the results for ciDME (AUROC: 0.845, 95% CI: 0.833–0.857, n = 291) and glaucoma (AUROC: 0.821, 95% CI: 0.810–0.833, n = 245) showing the same trend (Supplementary Fig. 1).” — Performance of EyeFM in detecting AMD, ciDME, and glaucoma
- p. 3 ✓ “In the head-to-head comparison for 300 pairs of VQA with ophthalmologists, EyeFM-generated answers scored higher summed rating (15 (interquartile range (IQR) 12–15), n = 300 versus 13 (IQR 11–15), n = 1200; P < 0.001), owing to higher empathy (5 (IQR 5–5) versus 4 (IQR 3–5), P < 0.001), and similar quality and potential harm (Supplementary Fig. 1).” — VQA performance comparison
- p. 5 ✓ “Although this sensitivity was still lower than reading OCT directly, ophthalmologists reading CFP with EyeFM copilot showed higher specificity (94.3% (95% CI: 93.6–95.0%) versus 90.5% (95% CI: 89.6–91.4%), n = 4,060, P < 0.001) and spent less time comparing with reading OCT alone (Fig. 3a).” — Specificity and time spent by ophthalmologists with EyeFM copilot
- p. 5 ✓ “For the vision–language task, image reports written by ophthalmologists with EyeFM copilot showed higher summed rating (Fig. 3b and Supplementary Table 10) compared to those written by ophthalmologists alone, with an average of 63.3 (95% CI: 37.9–88.6, n = 5,980) fewer seconds taken for each report.” — Efficiency and quality of image reports written with EyeFM copilot
- p. 5 ✓ “A total of 821 participants (Fig. 4a and Supplementary Table 13) were allocated into two arms, with the unassisted arm assessed by junior eyecare providers alone and the EyeFM arm assessed by junior eyecare providers with EyeFM copilot.” — Sample size for the real-world study arms
- p. 5 ✓ “Among participants who underwent both CFP and OCT examination at the tertiary care center, those in the EyeFM arm (n = 133) had higher diagnosis accuracy for all three diseases when compared to those in the unassisted arm (n = 205) (97.7% (95% CI: 96.3–99.2%) versus 91.7% (95% CI 88.7–94.8%), P = 0.022 for referable diabetic retinopathy; 97.7% (95% CI: 96.3–99.2%) versus 92.7% (95% CI: 89.8–95.5%), P = 0.043 for glaucoma; 98.5% (95% CI: 97.4–99.6%) versus 93.7% (95% CI: 91.1–96.3%), P = 0.035 for AMD) (Fig. 4d).” — Diagnosis accuracy in the tertiary care center
- p. 5 ✓ “A total of 668 participants were included in the trial.” — Total participants in the RCT
- p. 6 ✓ “For the primary outcomes, the correct diagnosis rate was significantly higher in the intervention group (92.2% (95% CI: 89.8–94.6%), n = 334) compared to the control group (75.4% (95% CI: 71.1–79.8%, n = 334), P < 0.001), and the correct referral rate showed the same trend (92.2% (95% CI: 89.8–94.6%, n = 334) versus 80.5% (95% CI: 76.7–84.4%, n = 334), P < 0.001) (Fig. 5a).” — Primary outcomes of the RCT
- p. 6 ✓ “Moreover, additional analysis revealed that the intervention group showed a higher correct diagnosis rate for participants with combined diseases (16/22 for the intervention group versus 7/19 for the control group, P = 0.021).” — Correct diagnosis rate for combined diseases
- p. 6 ✓ “For secondary outcomes, the standardization score of reports was significantly higher in the intervention group compared to the control group (37 (IQR 33–40), n = 334 versus 33 (IQR 27.25–40), n = 334, P < 0.001) (Fig. 5c).” — Standardization score of reports
- p. 6 ✓ “Mobile follow-up was conducted among the 350 participants with retinal abnormalities, and 340 received the follow-up, resulting in a 2.9% (95% CI: 0.5–5.2%) loss rate.” — Follow-up rate among participants with retinal abnormalities
- p. 6 ✓ “Participants in the intervention group showed significantly higher compliance with self-management suggestions compared to the control group (70.1% (95% CI: 63.6–76.5%, n = 167) versus 49.1% (95% CI: 41.7–56.5%, n = 173), P < 0.001) as well as higher compliance with referral suggestion (37.7% (95% CI: 30.2–45.3%, n = 167) versus 20.2% (95% CI: 13.6–26.8%, n = 173), P < 0.001) (Fig. 5e and Supplementary Table 25).” — Patient compliance with self-management and referral suggestions
- p. 7 ✓ “Among 334 cases, ophthalmologists made 25 diagnoses that differed from the EyeFM copilot’s results (Supplementary Table 27).” — Number of differing diagnoses between ophthalmologists and EyeFM
- p. 7 ✓ “Of these, ophthalmologists were correct in 11 cases, which were primarily no fundus abnormalities, whereas EyeFM copilot was correct in 12 cases, which involved fundus diseases.” — Correct diagnoses among the differing cases
- p. 7 ✓ “Moreover, in the post-deployment interview (Supplementary Tables 28 and 29), ophthalmologists graded 92.5 out of 100 for EyeFM in the Standard Usability Scale, which demonstrates good usability and acceptability of EyeFM as a clinical copilot when implemented in this trial.” — Usability score for EyeFM copilot
- p. 8 ✓ “On the other hand, ophthalmologists with the assistance of EyeFM human-in-the-loop version (76.5%, 95% CI: 72.5–80.6% for glaucoma) showed tendency to be higher than ophthalmologists with the assistance of the EyeFM original version (65.0%, 95% CI: 60.3–69.6%, P < 0.001).” — Performance comparison between EyeFM human-in-the-loop and original versions
- p. 8 ✓ “Particularly for the detection of referable macular degeneration diseases20 where OCTs are usually required, the cross-modality capabilities of EyeFM significantly increased the correct diagnosis rate of clinicians using CFPs alone (57.5% (95% CI: 47.8–66.5%) for the control group and 85.9% (95% CI: 80.2–91.6%) for the intervention group, P < 0.001).” — Cross-modality correct diagnosis rate for referable macular degeneration diseases

## c. The estimates mapped to the estimands

### e_1_vqa_rating — In Head-to-head VQA comparison, EyeFM versus Ophthalmologists on Summed rating, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_vqa_rating | main | text | VQA pairs rating by expert panel | 1200 | 13 |  | 300 | 15 |  |  |  |  | mean_difference | score |  |  |  | <0.01 |  |  | p. 3 ✓ “In the head-to-head comparison for 300 pairs of VQA with ophthalmologists, EyeFM-generated answers scored higher summed rating (15 (interquartile range (IQR) 12–15), n = 300 versus 13 (IQR 11–15), n = 1200; P < 0.001)” |  |

*Why est_1_vqa_rating is the main estimate:* Primary comparison for the VQA task explicitly reported in the text.

### e_2a_sens_amd — In Multicountry reader study for common diseases, EyeFM aided (original) versus No AI on Sensitivity for AMD suspect, for full sample.

*No estimate mapped.*

### e_2a_spec_amd — In Multicountry reader study for common diseases, EyeFM aided (original) versus No AI on Specificity for AMD suspect, for full sample.

*No estimate mapped.*

### e_2a_sens_gla — In Multicountry reader study for common diseases, EyeFM aided (original) versus No AI on Sensitivity for glaucoma suspect, for full sample.

*No estimate mapped.*

### e_2a_spec_gla — In Multicountry reader study for common diseases, EyeFM aided (original) versus No AI on Specificity for glaucoma suspect, for full sample.

*No estimate mapped.*

### e_2a_sens_dr — In Multicountry reader study for common diseases, EyeFM aided (original) versus No AI on Sensitivity for referable diabetic retinopathy, for full sample.

*No estimate mapped.*

### e_2a_spec_dr — In Multicountry reader study for common diseases, EyeFM aided (original) versus No AI on Specificity for referable diabetic retinopathy, for full sample.

*No estimate mapped.*

### e_2a_sens_dme — In Multicountry reader study for common diseases, EyeFM aided (original) versus No AI on Sensitivity for cross-modality DME detection, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2a_sens_dme | main | text | Cross-modality ciDME detection sensitivity | 1920 | 45.3 |  | 1920 | 59.0 |  |  |  |  | mean_difference | percent |  |  |  | <0.01 |  |  | p. 3 ✓ “For cross-modality disease detection, compared to ophthalmologists alone (45.3% (95% CI: 43.0–47.5%), n = 1,920), ophthalmologists with EyeFM copilot showed increased sensitivity (59.0% (95% CI: 56.8–61.2%), n = 1,920; P < 0.001) for ciDME” |  |

*Why est_2a_sens_dme is the main estimate:* Primary cross-modality sensitivity estimate highlighted in the text.

### e_2a_spec_dme_oct — In Multicountry reader study for common diseases, EyeFM aided (original) versus OCT alone on Specificity for cross-modality DME detection, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2a_spec_dme_oct | main | text | Cross-modality ciDME specificity compared to OCT reading alone |  | 90.5 |  |  | 94.3 |  | 4060 |  |  | mean_difference | percent |  |  |  | <0.01 |  |  | p. 5 ✓ “ophthalmologists reading CFP with EyeFM copilot showed higher specificity (94.3% (95% CI: 93.6–95.0%) versus 90.5% (95% CI: 89.6–91.4%), n = 4,060, P < 0.001)” |  |

*Why est_2a_spec_dme_oct is the main estimate:* Primary comparison against reading OCT alone reported in the text.

### e_2a_time_oct — In Multicountry reader study for common diseases, EyeFM aided (original) versus OCT alone on Time taken to assess each eye, for full sample.

*No estimate mapped.*

### e_2a_hitl_vs_orig_gla — In Multicountry reader study for common diseases, EyeFM aided (human-in-the-loop) versus EyeFM aided (original) on Sensitivity for glaucoma suspect, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2a_hitl_vs_orig_gla | main | text | Human-in-the-loop vs original copilot for glaucoma sensitivity |  | 65.0 |  |  | 76.5 |  |  |  |  | mean_difference | percent |  |  |  | <0.01 |  |  | p. 8 ✓ “ophthalmologists with the assistance of EyeFM human-in-the-loop version (76.5%, 95% CI: 72.5–80.6% for glaucoma) showed tendency to be higher than ophthalmologists with the assistance of the EyeFM original version (65.0%, 95% CI: 60.3–69.6%, P < 0.001).” |  |

*Why est_2a_hitl_vs_orig_gla is the main estimate:* Only estimate quantifying the hitl vs original copilot performance for glaucoma in the text.

### e_2a_model_hitl_vs_orig_gla — In Multicountry reader study for common diseases, EyeFM model (human-in-the-loop) versus EyeFM model (original) on Sensitivity for glaucoma suspect, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2a_model_hitl_vs_orig_gla | main | text | Model evolution feedback (HITL vs original) for glaucoma |  | 57.1 |  |  | 65.0 |  |  |  |  | mean_difference | percent |  |  |  | <0.01 |  |  | p. 8 ✓ “the human-in-the-loop feedback allows EyeFM to evolve continually (65.0% versus 57.1% for glaucoma, P < 0.001) by learning from clinicians in practice.” |  |

*Why est_2a_model_hitl_vs_orig_gla is the main estimate:* Only estimate for pure model evolution explicitly reported in the text.

### e_rare_acc — In Reader study for rare disease, EyeFM aided versus No AI on Accuracy in rare disease diagnosis test, for full sample.

*No estimate mapped.*

### e_report_rating — In Reader study for image report writing, EyeFM aided versus No AI on Summed rating for image reports, for full sample.

*No estimate mapped.*

### e_report_time — In Reader study for image report writing, EyeFM aided versus No AI on Time taken to write each report, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_report_time | main | text | Difference in time taken to write image reports |  |  |  |  |  |  | 5980 | 63.3 | 63.3 | mean_difference | seconds |  | [37.9, 88.6] |  |  |  |  | p. 5 ✓ “with an average of 63.3 (95% CI: 37.9–88.6, n = 5,980) fewer seconds taken for each report.” |  |

*Why est_report_time is the main estimate:* Primary estimate for time saved reported explicitly in the text.

### e_2b_pri_sens — In Real-world study in primary care center, EyeFM arm (Feb) versus Unassisted arm (Jan) on Sensitivity for common eye diseases, for full sample.

*No estimate mapped.*

### e_2b_ter_cfp_sens — In Real-world study in tertiary care center (CFP), EyeFM arm (Feb) versus Unassisted arm (Jan) on Sensitivity for common eye diseases, for full sample.

*No estimate mapped.*

### e_2b_ter_oct_dr — In Real-world study in tertiary care center (CFP + OCT), EyeFM arm (Feb) versus Unassisted arm (Jan) on Diagnosis accuracy for referable diabetic retinopathy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2b_ter_oct_dr | main | text | Diagnosis accuracy for referable diabetic retinopathy (CFP + OCT) | 205 | 91.7 |  | 133 | 97.7 |  |  |  |  | mean_difference | percent |  |  | 0.022 |  |  |  | p. 5 ✓ “97.7% (95% CI: 96.3–99.2%) versus 91.7% (95% CI 88.7–94.8%), P = 0.022 for referable diabetic retinopathy” |  |

*Why est_2b_ter_oct_dr is the main estimate:* Primary accuracy estimate for referable DR at tertiary center in the text.

### e_2b_ter_oct_gla — In Real-world study in tertiary care center (CFP + OCT), EyeFM arm (Feb) versus Unassisted arm (Jan) on Diagnosis accuracy for glaucoma, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2b_ter_oct_gla | main | text | Diagnosis accuracy for glaucoma (CFP + OCT) | 205 | 92.7 |  | 133 | 97.7 |  |  |  |  | mean_difference | percent |  |  | 0.043 |  |  |  | p. 5 ✓ “97.7% (95% CI: 96.3–99.2%) versus 92.7% (95% CI: 89.8–95.5%), P = 0.043 for glaucoma” |  |

*Why est_2b_ter_oct_gla is the main estimate:* Primary accuracy estimate for glaucoma at tertiary center in the text.

### e_2b_ter_oct_amd — In Real-world study in tertiary care center (CFP + OCT), EyeFM arm (Feb) versus Unassisted arm (Jan) on Diagnosis accuracy for AMD, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2b_ter_oct_amd | main | text | Diagnosis accuracy for AMD (CFP + OCT) | 205 | 93.7 |  | 133 | 98.5 |  |  |  |  | mean_difference | percent |  |  | 0.035 |  |  |  | p. 5 ✓ “98.5% (95% CI: 97.4–99.6%) versus 93.7% (95% CI: 91.1–96.3%), P = 0.035 for AMD” |  |

*Why est_2b_ter_oct_amd is the main estimate:* Primary accuracy estimate for AMD at tertiary center in the text.

### e_2b_ter_oct_time — In Real-world study in tertiary care center (CFP + OCT), EyeFM arm (Feb) versus Unassisted arm (Jan) on Decreased time consumption, for full sample.

*No estimate mapped.*

### e_3_diag_full — In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Correct diagnosis rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_diag_full | main | text | Correct diagnosis rate for the full RCT sample | 334 | 75.4 |  | 334 | 92.2 |  |  |  |  | mean_difference | percent |  |  |  | <0.01 |  |  | p. 6 ✓ “the correct diagnosis rate was significantly higher in the intervention group (92.2% (95% CI: 89.8–94.6%), n = 334) compared to the control group (75.4% (95% CI: 71.1–79.8%, n = 334), P < 0.001)” |  |

*Why est_3_diag_full is the main estimate:* Main primary outcome of the RCT reported in the text.

### e_3_diag_sex — In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Correct diagnosis rate, for sex subgroup.

*No estimate mapped.*

### e_3_diag_age — In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Correct diagnosis rate, for age subgroup.

*No estimate mapped.*

### e_3_ref_full — In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Correct referral rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_ref_full | main | text | Correct referral rate for the full RCT sample | 334 | 80.5 |  | 334 | 92.2 |  |  |  |  | mean_difference | percent |  |  |  | <0.01 |  |  | p. 6 ✓ “and the correct referral rate showed the same trend (92.2% (95% CI: 89.8–94.6%, n = 334) versus 80.5% (95% CI: 76.7–84.4%, n = 334), P < 0.001)” |  |

*Why est_3_ref_full is the main estimate:* Main primary outcome of the RCT reported in the text.

### e_3_diag_combined — In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Correct diagnosis rate for participants with combined diseases, for participants with combined diseases.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_diag_combined | main | text | Diagnosis accuracy for patients with combined diseases | 19 |  |  | 22 |  |  |  | 16/22 vs 7/19 |  | ratio | proportion |  |  | 0.021 |  |  |  | p. 6 ✓ “the intervention group showed a higher correct diagnosis rate for participants with combined diseases (16/22 for the intervention group versus 7/19 for the control group, P = 0.021).” |  |

*Why est_3_diag_combined is the main estimate:* Subgroup analysis result explicitly detailed in the text.

### e_3_sens_dr — In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Diagnosis sensitivity for DR, for full sample.

*No estimate mapped.*

### e_3_sens_gla — In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Diagnosis sensitivity for GLA, for full sample.

*No estimate mapped.*

### e_3_sens_amd — In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Diagnosis sensitivity for AMD, for full sample.

*No estimate mapped.*

### e_3_score_overall — In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Standardization score of reports, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_score_overall | main | text | Standardization score of reports | 334 | 33 |  | 334 | 37 |  |  |  |  | mean_difference | score |  |  |  | <0.01 |  |  | p. 6 ✓ “the standardization score of reports was significantly higher in the intervention group compared to the control group (37 (IQR 33–40), n = 334 versus 33 (IQR 27.25–40), n = 334, P < 0.001)” |  |

*Why est_3_score_overall is the main estimate:* Primary secondary outcome reported in the text.

### e_3_score_exam_comp — In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Completeness score for examination suggestion, for full sample.

*No estimate mapped.*

### e_3_score_exam_corr — In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Correctness score for examination suggestion, for full sample.

*No estimate mapped.*

### e_3_satisfaction — In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Patient satisfaction with the screening experience, for full sample.

*No estimate mapped.*

### e_3_comp_mgmt — In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Patient compliance with self-management suggestions, for participants with retinal abnormalities, at 2-week follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_comp_mgmt | main | text | Patient compliance with self-management suggestions | 173 | 49.1 |  | 167 | 70.1 |  |  |  |  | mean_difference | percent |  |  |  | <0.01 |  |  | p. 6 ✓ “Participants in the intervention group showed significantly higher compliance with self-management suggestions compared to the control group (70.1% (95% CI: 63.6–76.5%, n = 167) versus 49.1% (95% CI: 41.7–56.5%, n = 173), P < 0.001)” |  |

*Why est_3_comp_mgmt is the main estimate:* Primary secondary outcome for compliance reported in the text.

### e_3_comp_ref — In Double-masked RCT for clinical evidence of EyeFM copilot, Intervention group versus Control group on Patient compliance with referral suggestion, for participants with retinal abnormalities, at 2-week follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_comp_ref | main | text | Patient compliance with referral suggestion | 173 | 20.2 |  | 167 | 37.7 |  |  |  |  | mean_difference | percent |  |  |  | <0.01 |  |  | p. 6 ✓ “higher compliance with referral suggestion (37.7% (95% CI: 30.2–45.3%, n = 167) versus 20.2% (95% CI: 13.6–26.8%, n = 173), P < 0.001)” |  |

*Why est_3_comp_ref is the main estimate:* Primary secondary outcome for compliance reported in the text.

### Estimands without a number

- e_2a_sens_amd: Bars are present in Fig 3a without specific data labels linking perfectly to the text/caption for this disease.
- e_2a_spec_amd: Bars are present in Fig 3a without specific data labels linking perfectly to the text/caption for this disease.
- e_2a_sens_gla: Bars are present in Fig 3a without specific data labels linking perfectly to the text/caption for this disease.
- e_2a_spec_gla: Bars are present in Fig 3a without specific data labels linking perfectly to the text/caption for this disease.
- e_2a_sens_dr: Bars are present in Fig 3a without specific data labels linking perfectly to the text/caption for this disease.
- e_2a_spec_dr: Bars are present in Fig 3a without specific data labels linking perfectly to the text/caption for this disease.
- e_2a_time_oct: No specific numerical differences or values compared directly to OCT alone are reported in the text or exhibits for time taken.
- e_rare_acc: The text mentions increased accuracy but does not supply the quantitative estimates in the main manuscript.
- e_report_rating: Numerical values for the summed rating for image reports are not reported in the text, and bars are plotted without data labels.
- e_2b_pri_sens: Confusion matrices separately report rates for specific diseases (DR, GLA, AMD), but an overall pooled sensitivity for common eye diseases is not explicitly provided.
- e_2b_ter_cfp_sens: Confusion matrices separately report counts for specific diseases, but no explicit single sensitivity estimate for all common eye diseases is printed.
- e_2b_ter_oct_time: No numbers reported for time consumption in the tertiary care center.
- e_3_diag_sex: No specific subgroup estimates printed for the sex subgroup.
- e_3_diag_age: No specific subgroup estimates printed for the age subgroup.
- e_3_sens_dr: Bars are presented in Fig 5b but explicit numerical values for sensitivity are absent.
- e_3_sens_gla: Bars are presented in Fig 5b but explicit numerical values for sensitivity are absent.
- e_3_sens_amd: Bars are presented in Fig 5b but explicit numerical values for sensitivity are absent.
- e_3_score_exam_comp: Stacked bars are presented in Fig 5d without explicit data labels.
- e_3_score_exam_corr: Stacked bars are presented in Fig 5d without explicit data labels.
- e_3_satisfaction: Text reports 'similar satisfaction' and a P value, but no numerical effect estimates.

### Effect estimates in the exhibits that belong to no estimand

- Fig. 3, Panel a: Sensitivity and specificity rates of ophthalmologists with or without EyeFM aided
- Fig. 4, Panel b: Confusion matrix TP/TN counts and proportions for primary care center (Sensitivity and Specificity components)
- Fig. 4, Panel c: Confusion matrix TP/TN counts and proportions for tertiary care center using CFP (Sensitivity and Specificity components)
- Fig. 4, Panel d: Confusion matrix TP/TN counts and proportions for tertiary care center using CFP + OCT (Sensitivity and Specificity components)
- text, Discussion (p. 8): Cross-modality correct diagnosis rate for referable macular degeneration diseases in the RCT

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "field_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 13 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | 2025 (p. 13 ✓) |
| period_start_month | 1 |
| period_end_year | 2025 (p. 13 ✓) |
| period_end_month | 3 |
| sample_size | 668 (p. 2 ✓) |
| preregistered | "yes" (p. 11 ✓) |
| incentivized | "not_stated" (p. 13 ✓) |
| focus_topic | "productivity" (p. 10 ✓) |
| focus_topic_secondary | [] (p. 10 ✓) |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The paper presents multiple tasks across a multi-stage validation including a multi-country reader study, real-world observational pre-post studies, and a randomized controlled trial. The study variables capture the overall field RCT." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "vision question answering (VQA)" |
| task_label | "advising_recommending" (p. 12 ✓) |
| soc_major_group | "29" (p. 3 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "A head-to-head reader study comparing answers generated by the AI alone versus human ophthalmologists on image-based questions." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Ophthalmologists" |
| is_baseline | true |
| control_type | "expert_benchmark" (p. 3 ✓) |
| sample_population | "Two junior ophthalmologists and two senior ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | 1200 (p. 3 ✓) |
| arm_description | "Ophthalmologists answering visually based questions without AI assistance" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null (p. 12 ✓) |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null (p. 12 ✓) |
| ai_measure | null (p. 12 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "EyeFM" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "AI model" (p. 3 ✓) |
| sample_population_type | "other" [proposed: AI model alone] (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | 300 (p. 3 ✓) |
| arm_description | "EyeFM generating answers alone" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 3 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Multicountry reader study for common diseases" |
| task_label | "classification_detection" (p. 12 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | "Within-subject randomized reader study across different AI assistance types and AI models." |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "32 ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "India", "Malaysia", "Denmark", "Equatorial Guinea"] (p. 12 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Ophthalmologists reading CFPs without AI assistance" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "OCT alone" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "32 ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "India", "Malaysia", "Denmark", "Equatorial Guinea"] (p. 12 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Ophthalmologists reading OCT directly without AI" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "EyeFM aided (original)" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "32 ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "India", "Malaysia", "Denmark", "Equatorial Guinea"] (p. 12 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Ophthalmologists reading CFPs with original EyeFM copilot" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "EyeFM original version" (p. 8 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "EyeFM aided (human-in-the-loop)" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "32 ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "India", "Malaysia", "Denmark", "Equatorial Guinea"] (p. 12 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Ophthalmologists reading CFPs with human-in-the-loop EyeFM copilot" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "EyeFM human-in-the-loop version" (p. 8 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "EyeFM model (original)" |
| is_baseline | true |
| control_type | "ai_alone" (p. 8 ✓) |
| sample_population | "AI model" (p. 5 ✓) |
| sample_population_type | "other" [proposed: AI model alone] (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States", "China", "India", "Malaysia", "Denmark", "Equatorial Guinea"] (p. 12 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Original EyeFM model predicting alone" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "EyeFM original version" (p. 5 ✓) |
| ai_role | "ai_only" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "EyeFM model (human-in-the-loop)" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "AI model" (p. 5 ✓) |
| sample_population_type | "other" [proposed: AI model alone] (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States", "China", "India", "Malaysia", "Denmark", "Equatorial Guinea"] (p. 12 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Human-in-the-loop EyeFM model predicting alone" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "EyeFM human-in-the-loop version" (p. 5 ✓) |
| ai_role | "ai_only" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Reader study for rare disease" |
| task_label | "problem_solving_reasoning" (p. 12 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | null |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "six ophthalmologists (three junior and three senior)" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Ophthalmologists diagnosing rare diseases without copilot" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 12 ✓) |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null (p. 12 ✓) |
| ai_measure | null (p. 12 ✓) |

**Arm T9**

| field | value |
|---|---|
| arm_id | "T9" |
| arm_label | "EyeFM aided" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "six ophthalmologists (three junior and three senior)" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Ophthalmologists diagnosing rare diseases with EyeFM copilot" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "EyeFM copilot" (p. 12 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Reader study for image report writing" |
| task_label | "writing" (p. 5 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | null |

**Arm T10**

| field | value |
|---|---|
| arm_id | "T10" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "12 ophthalmologists (six junior and six senior)" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Ophthalmologists drafting reports without AI" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 12 ✓) |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null (p. 12 ✓) |
| ai_measure | null (p. 12 ✓) |

**Arm T11**

| field | value |
|---|---|
| arm_id | "T11" |
| arm_label | "EyeFM aided" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "12 ophthalmologists (six junior and six senior)" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Ophthalmologists drafting reports with EyeFM copilot" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "EyeFM-generated reports" (p. 12 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Real-world study in primary care center" |
| task_label | "classification_detection" (p. 6 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "co_present" (p. 12 ✓) |
| task_notes | "A real-world prospective study where patients examined in January served as the unassisted arm, and patients in February as the AI arm." |

**Arm T12**

| field | value |
|---|---|
| arm_id | "T12" |
| arm_label | "Unassisted arm (Jan)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 12 ✓) |
| sample_population | "junior primary care provider" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Diagnosis by junior primary care provider without AI" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null (p. 12 ✓) |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null (p. 12 ✓) |
| ai_measure | null (p. 12 ✓) |

**Arm T13**

| field | value |
|---|---|
| arm_id | "T13" |
| arm_label | "EyeFM arm (Feb)" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "junior primary care provider" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Diagnosis by junior primary care provider with EyeFM" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "EyeFM copilot" (p. 12 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "Real-world study in tertiary care center (CFP)" |
| task_label | "classification_detection" (p. 6 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "co_present" (p. 12 ✓) |
| task_notes | null |

**Arm T14**

| field | value |
|---|---|
| arm_id | "T14" |
| arm_label | "Unassisted arm (Jan)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 6 ✓) |
| sample_population | "three junior ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | 308 (p. 6 ✓) |
| arm_description | "Diagnosis by junior ophthalmologists using CFP without AI" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 12 ✓) |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null (p. 12 ✓) |
| ai_measure | null (p. 12 ✓) |

**Arm T15**

| field | value |
|---|---|
| arm_id | "T15" |
| arm_label | "EyeFM arm (Feb)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "three junior ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | 196 (p. 6 ✓) |
| arm_description | "Diagnosis by junior ophthalmologists using CFP with EyeFM" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "EyeFM copilot" (p. 12 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
| task_name | "Real-world study in tertiary care center (CFP + OCT)" |
| task_label | "classification_detection" (p. 6 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "co_present" (p. 12 ✓) |
| task_notes | "Subset of patients that underwent both types of examination." |

**Arm T16**

| field | value |
|---|---|
| arm_id | "T16" |
| arm_label | "Unassisted arm (Jan)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 5 ✓) |
| sample_population | "three junior ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | 205 (p. 5 ✓) |
| arm_description | "Diagnosis by junior ophthalmologists using CFP and OCT without AI" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 12 ✓) |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null (p. 12 ✓) |
| ai_measure | null (p. 12 ✓) |

**Arm T17**

| field | value |
|---|---|
| arm_id | "T17" |
| arm_label | "EyeFM arm (Feb)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "three junior ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | 133 (p. 5 ✓) |
| arm_description | "Diagnosis by junior ophthalmologists using CFP and OCT with EyeFM" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "EyeFM copilot" (p. 12 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T8

| field | value |
|---|---|
| task_id | "T8" |
| task_name | "Double-masked RCT for clinical evidence of EyeFM copilot" |
| task_label | "classification_detection" (p. 1 ✓) |
| soc_major_group | "29" (p. 13 ✓) |
| task_structure | "closed" (p. 13 ✓) |
| task_embodiment | "co_present" (p. 1 ✓) |
| task_notes | "Main experiment of the paper examining the clinical outcomes, diagnosis accuracy, report standardization, and subsequent patient compliance." |

**Arm T18**

| field | value |
|---|---|
| arm_id | "T18" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "ophthalmologists" (p. 13 ✓) |
| sample_population_type | "professionals_in_domain" (p. 13 ✓) |
| sample_expertise | "mixed" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["China"] (p. 13 ✓) |
| n_arm | 334 (p. 2 ✓) |
| arm_description | "Standard screening by ophthalmologists alone" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 13 ✓) |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null (p. 13 ✓) |
| ai_measure | null (p. 13 ✓) |

**Arm T19**

| field | value |
|---|---|
| arm_id | "T19" |
| arm_label | "Intervention group" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "ophthalmologists" (p. 13 ✓) |
| sample_population_type | "professionals_in_domain" (p. 13 ✓) |
| sample_expertise | "mixed" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["China"] (p. 13 ✓) |
| n_arm | 334 (p. 2 ✓) |
| arm_description | "Screening by ophthalmologists with EyeFM copilot" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "EyeFM copilot" (p. 13 ✓) |
| ai_role | "ai_advice" (p. 13 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

## The assembled record and its checks

8 task(s), 20 arm(s), 30 result row(s) (15 reference-arm rows, 30 marked main). Quotes found: 363/363.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Summed rating | full sample |  | reference | ✓ | 1200 | 13 |  |  |  |  | text |
| T1 | T1 | C | Summed rating | full sample |  | main | ✓ | 300 | 15 |  |  |  | <0.01 | text |
| T2 | T2 |  | Sensitivity for cross-modality DME detection | full sample |  | reference | ✓ | 1920 | 45.3 |  |  |  |  | text |
| T2 | T4 | T2 | Sensitivity for cross-modality DME detection | full sample |  | main | ✓ | 1920 | 59.0 |  |  |  | <0.01 | text |
| T2 | T3 |  | Specificity for cross-modality DME detection | full sample |  | reference | ✓ |  | 90.5 |  |  |  |  | text |
| T2 | T4 | T3 | Specificity for cross-modality DME detection | full sample |  | main | ✓ |  | 94.3 |  |  |  | <0.01 | text |
| T2 | T4 |  | Sensitivity for glaucoma suspect | full sample |  | reference | ✓ |  | 65.0 |  |  |  |  | text |
| T2 | T5 | T4 | Sensitivity for glaucoma suspect | full sample |  | main | ✓ |  | 76.5 |  |  |  | <0.01 | text |
| T2 | T6 |  | Sensitivity for glaucoma suspect | full sample |  | reference | ✓ |  | 57.1 |  |  |  |  | text |
| T2 | T7 | T6 | Sensitivity for glaucoma suspect | full sample |  | main | ✓ |  | 65.0 |  |  |  | <0.01 | text |
| T4 | T10 |  | Time taken to write each report | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T11 | T10 | Time taken to write each report | full sample |  | main | ✓ |  |  |  | 63.3 |  |  | text |
| T7 | T16 |  | Diagnosis accuracy for referable diabetic retinopathy | full sample |  | reference | ✓ | 205 | 91.7 |  |  |  |  | text |
| T7 | T17 | T16 | Diagnosis accuracy for referable diabetic retinopathy | full sample |  | main | ✓ | 133 | 97.7 |  |  |  | 0.022 | text |
| T7 | T16 |  | Diagnosis accuracy for glaucoma | full sample |  | reference | ✓ | 205 | 92.7 |  |  |  |  | text |
| T7 | T17 | T16 | Diagnosis accuracy for glaucoma | full sample |  | main | ✓ | 133 | 97.7 |  |  |  | 0.043 | text |
| T7 | T16 |  | Diagnosis accuracy for AMD | full sample |  | reference | ✓ | 205 | 93.7 |  |  |  |  | text |
| T7 | T17 | T16 | Diagnosis accuracy for AMD | full sample |  | main | ✓ | 133 | 98.5 |  |  |  | 0.035 | text |
| T8 | T18 |  | Correct diagnosis rate | full sample |  | reference | ✓ | 334 | 75.4 |  |  |  |  | text |
| T8 | T19 | T18 | Correct diagnosis rate | full sample |  | main | ✓ | 334 | 92.2 |  |  |  | <0.01 | text |
| T8 | T18 |  | Correct referral rate | full sample |  | reference | ✓ | 334 | 80.5 |  |  |  |  | text |
| T8 | T19 | T18 | Correct referral rate | full sample |  | main | ✓ | 334 | 92.2 |  |  |  | <0.01 | text |
| T8 | T18 |  | Correct diagnosis rate for participants with combined diseases | participants with combined diseases |  | reference | ✓ | 19 |  |  |  |  |  | text |
| T8 | T19 | T18 | Correct diagnosis rate for participants with combined diseases | participants with combined diseases |  | main | ✓ | 22 |  |  | 16/22 vs 7/19 |  | 0.021 | text |
| T8 | T18 |  | Standardization score of reports | full sample |  | reference | ✓ | 334 | 33 |  |  |  |  | text |
| T8 | T19 | T18 | Standardization score of reports | full sample |  | main | ✓ | 334 | 37 |  |  |  | <0.01 | text |
| T8 | T18 |  | Patient compliance with self-management suggestions | participants with retinal abnormalities | 2-week follow-up | reference | ✓ | 173 | 49.1 |  |  |  |  | text |
| T8 | T19 | T18 | Patient compliance with self-management suggestions | participants with retinal abnormalities | 2-week follow-up | main | ✓ | 167 | 70.1 |  |  |  | <0.01 | text |
| T8 | T18 |  | Patient compliance with referral suggestion | participants with retinal abnormalities | 2-week follow-up | reference | ✓ | 173 | 20.2 |  |  |  |  | text |
| T8 | T19 | T18 | Patient compliance with referral suggestion | participants with retinal abnormalities | 2-week follow-up | main | ✓ | 167 | 37.7 |  |  |  | <0.01 | text |

### Checks: 2 failing, 82 warnings

- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 1500 exceeds sample_size 668
- **fail** `tasks[1].arms` several_baselines: more than one baseline arm
- **warn** `tasks[6].results[0].stats:n` number_on_page_not_in_quote: n = 205 is on the cited page but not in the quote
- **warn** `tasks[6].results[1].stats:n` number_on_page_not_in_quote: n = 133 is on the cited page but not in the quote
- **warn** `tasks[6].results[2].stats:n` number_on_page_not_in_quote: n = 205 is on the cited page but not in the quote
- **warn** `tasks[6].results[3].stats:n` number_on_page_not_in_quote: n = 133 is on the cited page but not in the quote
- **warn** `tasks[6].results[4].stats:n` number_on_page_not_in_quote: n = 205 is on the cited page but not in the quote
- **warn** `tasks[6].results[5].stats:n` number_on_page_not_in_quote: n = 133 is on the cited page but not in the quote
- **warn** `tasks[1].results[1]` contrast_mismatch: contrast_type 'ai_vs_no_ai' against a reference arm of type 'ai_alone'
- **warn** `tasks[7].results[8].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[7].results[9].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[7].results[10].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[7].results[11].finding_type` other_without_term: finding_type is other without a proposed term
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs T2 on o_2a_time
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs T2 on o_2a_spec_dme
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs T3 on o_2a_sens_gla
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs T3 on o_2a_spec_gla
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs T3 on o_2a_sens_dme
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs T3 on o_2a_sens_amd
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs T3 on o_2a_spec_amd
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs T3 on o_2a_spec_dr
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs T3 on o_2a_sens_dr
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs T6 on o_2a_time
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs T6 on o_2a_sens_gla
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs T6 on o_2a_spec_gla
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs T6 on o_2a_spec_dme
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs T6 on o_2a_sens_dme
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs T6 on o_2a_sens_amd
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs T6 on o_2a_spec_amd
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs T6 on o_2a_spec_dr
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs T6 on o_2a_sens_dr
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T2 on o_2a_time
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T2 on o_2a_sens_gla
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T2 on o_2a_spec_gla
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T2 on o_2a_spec_dme
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T2 on o_2a_sens_dme
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T2 on o_2a_sens_amd
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T2 on o_2a_spec_amd
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T2 on o_2a_spec_dr
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T2 on o_2a_sens_dr
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T3 on o_2a_time
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T3 on o_2a_sens_gla
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T3 on o_2a_spec_gla
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T3 on o_2a_spec_dme
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T3 on o_2a_sens_dme
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T3 on o_2a_sens_amd
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T3 on o_2a_spec_amd
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T3 on o_2a_spec_dr
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T3 on o_2a_sens_dr
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T6 on o_2a_time
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T6 on o_2a_sens_gla
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T6 on o_2a_spec_gla
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T6 on o_2a_spec_dme
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T6 on o_2a_sens_dme
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T6 on o_2a_sens_amd
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T6 on o_2a_spec_amd
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T6 on o_2a_spec_dr
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs T6 on o_2a_sens_dr
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T7 vs T2 on o_2a_time
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T7 vs T2 on o_2a_sens_gla
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T7 vs T2 on o_2a_spec_gla
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T7 vs T2 on o_2a_spec_dme
- …

## Stability across runs (primary vs r2)

- tasks: 7 of 8 aligned (13 in r2); arms 20 of 20; outcomes 21 of 44
- estimands: 9 in both runs, 26 only here, 33 only in r2
- estimates: 5 stable, 2 with a differing field, 8 without a counterpart in r2, 1 extra in r2 (1 matched by their cell under another estimand)
- design cells equal: study 14/14, tasks 25/28, arms 49/56
- design cells over 0 runs and the primary: 182 agree, 12 settled by a majority (uncertainty marker), 12 unsettled (for a coder)

Disagreements:

- `tasks[0].results[1]`: estimate est_1_vqa_rating: run r2 gives mean_ref=13.0, mean_treat=15.0
- `tasks[7].results[7]`: estimate est_3_score_overall: run r2 gives mean_ref=33.0, mean_treat=37.0
- `tasks`: 8 tasks in the primary run, 13 in run r2
- `study.period_start_year`: 2025 by 2 of 3 readings; also 2024 (1)
- `tasks[0].task_label`: 'problem_solving_reasoning' by 2 of 3 readings; also advising_recommending (1)
- `tasks[0].arms[0].control_type`: 'expert_benchmark' by 2 of 3 readings; also no_ai_concurrent (1)
- `tasks[0].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[0].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[1].arms[1].sample_expertise`: 2 readings, no majority: mixed (1), expert (1)
- `tasks[1].arms[2].sample_expertise`: 2 readings, no majority: mixed (1), expert (1)
- `tasks[1].arms[3].sample_expertise`: 2 readings, no majority: mixed (1), expert (1)
- `tasks[1].arms[4].sample_representativeness`: 2 readings, no majority: non_representative_sample (1), not_applicable (1)
- `tasks[1].arms[5].sample_representativeness`: 2 readings, no majority: non_representative_sample (1), not_applicable (1)
- `tasks[2].task_label`: 'classification_detection' by 2 of 3 readings; also problem_solving_reasoning (1)
- `tasks[2].arms[0].sample_expertise`: 2 readings, no majority: mixed (1), expert (1)
- `tasks[2].arms[1].sample_expertise`: 2 readings, no majority: mixed (1), expert (1)
- `tasks[3].arms[0].sample_expertise`: 2 readings, no majority: mixed (1), expert (1)
- `tasks[3].arms[1].sample_expertise`: 2 readings, no majority: mixed (1), expert (1)
- `tasks[3].arms[1].ai_role`: 2 readings, no majority: ai_advice (1), human_review (1)
- `tasks[5].task_embodiment`: 'co_present' by 2 of 3 readings; also remote (1)
- `tasks[5].arms[0].control_type`: 'no_ai_prior' by 2 of 3 readings; also no_ai_concurrent (1)
- `tasks[5].arms[0].sample_expertise`: 'intermediate' by 2 of 3 readings; also mixed (1)
- `tasks[7].arms[0].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also general_population (1)
- `tasks[7].arms[0].sample_expertise`: 3 readings, no majority: mixed (1), novice (1), expert (1)
- `tasks[7].arms[1].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also general_population (1)
- `tasks[7].arms[1].sample_expertise`: 3 readings, no majority: mixed (1), novice (1), expert (1)
