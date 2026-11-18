# Split extraction, a trial — An eyecare foundation model for clinical assistance: a randomized controlled trial (1e7f5b284602)

Four passes run 2026-11-18 00:41 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 147,320 input and 119,422 output tokens, about $1.73. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Multicountry reader study - Single-modality disease detection | Ophthalmologists conducted vision-threatening eye disease screening using single-modality color fundus photos. | 32 ophthalmologists | p. 12 ✓ “The multicountry reader study included two tasks... Task 1 is to conduct vision-threatening eye disease screening (including referable diabetic retinopathy, glaucoma suspect and AMD suspect) for each CFP” |
| T2 | Multicountry reader study - Cross-modality DME detection | Ophthalmologists detected diabetic macular edema using color fundus photos or OCT images. | 32 ophthalmologists | p. 12 ✓ “task 2 is for detection of DME base on CFP with paired OCT. In both tasks, each ophthalmologist was required to give a diagnosis to the same 200 eyes” |
| T3 | Reader study for rare disease diagnosis | Ophthalmologists provided the top two possible diagnoses for rare disease cases. | 6 ophthalmologists | p. 12 ✓ “Reader study for rare disease was conducted in PUMCH and SSPH, inviting six ophthalmologists (three junior and three senior) to give diagnoses with or without EyeFM copilot.” |
| T4 | Reader study for image report writing | Ophthalmologists wrote fundus fluorescein angiography reports with and without AI assistance. | 12 ophthalmologists | p. 12 ✓ “The reader study for image report invited 12 ophthalmologists (six junior and six senior) from seven Chinese centers... to write FFA reports.” |
| T5 | Real-world study - Primary care center CFP test | A junior primary care provider screened patients for common eye diseases using CFP. | 1 junior primary care provider and 137 participants | p. 12 ✓ “Real-world study (Experiment 2b) was conducted in a primary care center (Haikou Orthopaedics and Diabetes Hospital, China)... One junior primary care provider... participated” |
| T6 | Real-world study - Tertiary care center CFP test | Junior ophthalmologists screened patients for common eye diseases using CFP only. | 3 junior ophthalmologists and 504 participants | p. 12 ✓ “a tertiary care center (Shanghai Health and Medical Centre, China). One junior primary care provider and three junior ophthalmologists participated, respectively.” |
| T7 | Real-world study - Tertiary care center CFP + OCT test | Junior ophthalmologists diagnosed patients using both CFP and OCT examinations. | 3 junior ophthalmologists and 180 participants | p. 12 ✓ “a tertiary care center (Shanghai Health and Medical Centre, China). One junior primary care provider and three junior ophthalmologists participated, respectively.” |
| T8 | Randomized Controlled Trial for fundus disease screening | Ophthalmologists screened and managed patients for fundus diseases using standard care or the EyeFM copilot. | 16 ophthalmologists and 668 participants | p. 5 ✓ “we conducted a double-masked RCT in the scenario of fundus disease screening among a high-risk population. A total of 668 participants were included in the trial.” |
| T9 | Vision question answering comparison | Comparison of vision-related question answering performance between human experts and the EyeFM model. | 4 ophthalmologists | p. 3 ✓ “In the head-to-head comparison for 300 pairs of VQA with ophthalmologists, EyeFM-generated answers scored higher summed rating” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | No AI | Ophthalmologists performing alone without copilot | Ophthalmologists | 32 | p. 12 ✓ “we invited 32 ophthalmologists from six countries” | p. 3 ✓ “Compared to performing alone, ophthalmologists with EyeFM copilot showed a significant increase in sensitivity” |
| T1 | T1 |  |  | EyeFM aided (original) | Ophthalmologists assisted by the original version of EyeFM copilot | Ophthalmologists | 32 | p. 12 ✓ “we invited 32 ophthalmologists from six countries” | p. 3 ✓ “increased sensitivity was found when ophthalmologists were copiloted by the human-in-the-loop version of EyeFM compared to the original version.” |
| T2 | T1 |  |  | EyeFM aided (human-in-the-loop) | Ophthalmologists assisted by the human-in-the-loop version of EyeFM copilot | Ophthalmologists | 32 | p. 12 ✓ “we invited 32 ophthalmologists from six countries” | p. 3 ✓ “increased sensitivity was found when ophthalmologists were copiloted by the human-in-the-loop version of EyeFM compared to the original version.” |
| C2 | T2 | yes | no_ai_concurrent | No AI (CFP) | Ophthalmologists reading CFP alone without copilot | Ophthalmologists | 32 | p. 12 ✓ “we invited 32 ophthalmologists from six countries” | p. 3 ✓ “For cross-modality disease detection, compared to ophthalmologists alone... ophthalmologists with EyeFM copilot showed increased sensitivity” |
| C3 | T2 | yes | placebo_tool | OCT directly | Ophthalmologists reading OCT directly | Ophthalmologists | 32 | p. 12 ✓ “we invited 32 ophthalmologists from six countries” | p. 5 ✓ “Although this sensitivity was still lower than reading OCT directly, ophthalmologists reading CFP with EyeFM copilot showed higher specificity” |
| T3 | T2 |  |  | CFP + EyeFM | Ophthalmologists reading CFP with EyeFM copilot | Ophthalmologists | 32 | p. 12 ✓ “we invited 32 ophthalmologists from six countries” | p. 5 ✓ “ophthalmologists reading CFP with EyeFM copilot showed higher specificity... and spent less time comparing with reading OCT alone” |
| C4 | T3 | yes | no_ai_concurrent | Without copilot | Ophthalmologists without EyeFM copilot | Ophthalmologists | 6 | p. 12 ✓ “inviting six ophthalmologists (three junior and three senior)” | p. 5 ✓ “when compared to ophthalmologists without copilot (Supplementary Table 9).” |
| T4 | T3 |  |  | With EyeFM copilot | Ophthalmologists with EyeFM copilot | Ophthalmologists | 6 | p. 12 ✓ “inviting six ophthalmologists (three junior and three senior)” | p. 5 ✓ “ophthalmologists with EyeFM copilot also showed increased accuracy in rare disease diagnosis test” |
| C5 | T4 | yes | no_ai_concurrent | Unaided | Ophthalmologists writing reports unaided | Ophthalmologists | 12 | p. 12 ✓ “invited 12 ophthalmologists (six junior and six senior)” | p. 12 ✓ “20 were randomly chosen to be provided with EyeFM-generated reports as facilitation, whereas the other 20 were left unaided.” |
| T5 | T4 |  |  | EyeFM aided | Ophthalmologists writing reports with EyeFM copilot | Ophthalmologists | 12 | p. 12 ✓ “invited 12 ophthalmologists (six junior and six senior)” | p. 5 ✓ “image reports written by ophthalmologists with EyeFM copilot showed higher summed rating” |
| C6 | T5 | yes | no_ai_prior | Unassisted arm (Jan.) | Primary care provider evaluating patients without AI assistance in January | Primary care provider and participants | 77 | p. 6 ✓ “Unassisted arm (Jan.) 77 participants, 133 eyes” | p. 12 ✓ “Participants evaluated from 1 January to 31 January 2024 (the first month of the study period) were included in the unassisted arm” |
| T6 | T5 |  |  | EyeFM arm (Feb.) | Primary care provider evaluating patients with EyeFM assistance in February | Primary care provider and participants | 60 | p. 6 ✓ “EyeFM arm (Feb.) 60 participants, 98 eyes” | p. 12 ✓ “Participants evaluated from 1 February to 29 February 2024 (the later month of the study period) were included in the EyeFM arm” |
| C7 | T6 | yes | no_ai_prior | Unassisted arm (CFP only) | Junior ophthalmologists evaluating CFP patients without AI in January | Junior ophthalmologists and participants | 308 | p. 6 ✓ “CFP only: 308 participants, 504 eyes” | p. 5 ✓ “Among participants who underwent CFP examination only, the sensitivity for common eye diseases was higher in the EyeFM arm than in the unassisted arm” |
| T7 | T6 |  |  | EyeFM arm (CFP only) | Junior ophthalmologists evaluating CFP patients with EyeFM in February | Junior ophthalmologists and participants | 196 | p. 6 ✓ “CFP only: 196 participants, 325 eyes” | p. 5 ✓ “the sensitivity for common eye diseases was higher in the EyeFM arm than in the unassisted arm at both centers” |
| C8 | T7 | yes | no_ai_prior | Unassisted arm (CFP + OCT) | Junior ophthalmologists evaluating CFP and OCT patients without AI in January | Junior ophthalmologists and participants | 205 | p. 5 ✓ “unassisted arm (n = 205)” | p. 5 ✓ “Among participants who underwent both CFP and OCT examination at the tertiary care center, those in the EyeFM arm (n = 133) had higher diagnosis accuracy for all three diseases when compared to those in the unassisted arm (n = 205)” |
| T8 | T7 |  |  | EyeFM arm (CFP + OCT) | Junior ophthalmologists evaluating CFP and OCT patients with EyeFM in February | Junior ophthalmologists and participants | 133 | p. 5 ✓ “those in the EyeFM arm (n = 133)” | p. 5 ✓ “those in the EyeFM arm (n = 133) had higher diagnosis accuracy” |
| C9 | T8 | yes | no_ai_concurrent | Control group | Standard fundus disease screening from ophthalmologists without EyeFM | Ophthalmologists and participants | 334 | p. 2 ✓ “Allocated to control group and received fundus disease screening from ophthalmologists (n = 334)” | p. 2 ✓ “Allocated to control group and received fundus disease screening from ophthalmologists (n = 334)” |
| T9 | T8 |  |  | Intervention group | Fundus disease screening from ophthalmologists using EyeFM copilot | Ophthalmologists and participants | 334 | p. 2 ✓ “Allocated to intervention group and received fundus disease screening from ophthalmologists with EyeFM copilot (n = 334)” | p. 2 ✓ “Allocated to intervention group and received fundus disease screening from ophthalmologists with EyeFM copilot (n = 334)” |
| C10 | T9 | yes | expert_benchmark | Ophthalmologists | Ophthalmologists performing VQA without AI | Ophthalmologists | 4 | p. 12 ✓ “Two junior ophthalmologists and two senior ophthalmologists” | p. 12 ✓ “Two junior ophthalmologists and two senior ophthalmologists were invited to participate in the head-to-head comparison with EyeFM.” |
| T10 | T9 |  |  | EyeFM model | Answers generated by the EyeFM model autonomously | AI Model |  |  | p. 3 ✓ “EyeFM-generated answers scored higher summed rating” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_Sens | Sensitivity | Rate | up | performance | pass_rate | productivity_quality | worker | calculated by comparing diagnoses with the reference standard | p. 3 ✓ “increase in sensitivity for detecting common eye diseases” |
| O_Spec | Specificity | Rate | up | performance | pass_rate | productivity_quality | worker | calculated by comparing diagnoses with the reference standard | p. 3 ✓ “with no significant difference in specificity” |
| O_Time | Time taken | Seconds | down | performance | duration | productivity_time | worker | measured in seconds using a timer or system log | p. 5 ✓ “Time taken for each ophthalmologist to assess each eye” |
| O_Acc | Accuracy | Rate | up | performance | pass_rate | productivity_quality | worker | calculated by comparing diagnoses with the reference standard | p. 5 ✓ “increased accuracy in rare disease diagnosis test” |
| O_Sum_Rat | Summed rating | Score | up | performance | rating | productivity_quality | output | graded on three classes for four axes by an expert panel | p. 5 ✓ “image reports written by ophthalmologists with EyeFM copilot showed higher summed rating” |
| O_Fac_Err | Factual error | Proportion | down | performance | error_count | productivity_quality | output | graded into three classes by an expert panel | p. 5 ✓ “Quality of image reports was measured in four axes... Factual error” |
| O_Pot_Harm | Potential harm | Proportion | down | performance | rating | productivity_quality | output | graded into three classes by an expert panel | p. 5 ✓ “Quality of image reports was measured in four axes... Potential harm” |
| O_Inc_Info | Incomplete information | Proportion | down | performance | rating | productivity_quality | output | graded into three classes by an expert panel | p. 5 ✓ “Quality of image reports was measured in four axes... Incomplete information” |
| O_Unr_Info | Unrelated information | Proportion | down | performance | rating | productivity_quality | output | graded into three classes by an expert panel | p. 5 ✓ “Quality of image reports was measured in four axes... Unrelated information” |
| O_Diag_Acc | Diagnosis accuracy | Rate | up | performance | pass_rate | productivity_quality | worker | calculated by comparing diagnoses with the clinical diagnosis reference | p. 5 ✓ “had higher diagnosis accuracy for all three diseases” |
| O_Cor_Diag | Correct diagnosis rate | Rate | up | performance | pass_rate | productivity_quality | worker | calculated by comparing diagnosis with consultant-level reviewer standard | p. 6 ✓ “the correct diagnosis rate was significantly higher in the intervention group” |
| O_Cor_Ref | Correct referral rate | Rate | up | performance | pass_rate | productivity_quality | worker | calculated by comparing referral with consultant-level reviewer standard | p. 6 ✓ “and the correct referral rate showed the same trend” |
| O_Diag_Sens | Diagnosis sensitivity | Rate | up | performance | pass_rate | productivity_quality | worker | calculated by comparing diagnoses with consultant-level reviewer standard | p. 6 ✓ “The intervention group showed significant improvement in diagnostic accuracy... Diagnosis sensitivity for each of the seven major eye diseases” |
| O_Std_Score | Standardization score of reports | Score | up | performance | rating | productivity_quality | output | graded by three graders on five-class Likert scales | p. 6 ✓ “the standardization score of reports was significantly higher in the intervention group” |
| O_Comp | Completeness | Score | up | performance | rating | productivity_quality | output | graded on a five-class Likert scale by graders | p. 6 ✓ “in all four grading axes, including completeness, correctness, necessity and safety” |
| O_Corr | Correctness | Score | up | performance | rating | productivity_quality | output | graded on a five-class Likert scale by graders | p. 6 ✓ “in all four grading axes, including completeness, correctness, necessity and safety” |
| O_Nec | Necessity | Score | up | performance | rating | productivity_quality | output | graded on a five-class Likert scale by graders | p. 6 ✓ “in all four grading axes, including completeness, correctness, necessity and safety” |
| O_Saf | Safety | Score | up | performance | rating | productivity_quality | output | graded on a five-class Likert scale by graders | p. 6 ✓ “in all four grading axes, including completeness, correctness, necessity and safety” |
| O_Pat_Sat | Patient satisfaction | Score | up | subjective |  | secondary_outcome | recipient | self-reported on a five-class Likert scale | p. 6 ✓ “Participants in the intervention and control groups expressed similar satisfaction regarding the screening experience” |
| O_Comp_Man | Compliance with self-management suggestions | Rate | up | behaviour |  | other | recipient | self-reported via mobile follow-up | p. 6 ✓ “higher compliance with self-management suggestions compared to the control group” |
| O_Comp_Ref | Compliance with referral suggestion | Rate | up | behaviour |  | other | recipient | self-reported via mobile follow-up | p. 6 ✓ “as well as higher compliance with referral suggestion” |
| O_VQA_Emp | Empathy | Score | up | performance | rating | productivity_quality | output | evaluated on a five-class Likert scale | p. 3 ✓ “scored higher summed rating... owing to higher empathy... and similar quality and potential harm” |
| O_VQA_Qua | Quality | Score | up | performance | rating | productivity_quality | output | evaluated on a five-class Likert scale | p. 3 ✓ “and similar quality and potential harm” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_Sens | Referable DR |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study - Single-modality disease detection, EyeFM aided (original) versus No AI on Sensitivity, for Referable DR | p. 3 ✓ “Compared to performing alone, ophthalmologists with EyeFM copilot showed a significant increase in sensitivity” |
| E2 | T1 | T1 vs C | O_Sens | Glaucoma suspect |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study - Single-modality disease detection, EyeFM aided (original) versus No AI on Sensitivity, for Glaucoma suspect | p. 3 ✓ “Compared to performing alone, ophthalmologists with EyeFM copilot showed a significant increase in sensitivity” |
| E3 | T1 | T1 vs C | O_Sens | AMD suspect |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study - Single-modality disease detection, EyeFM aided (original) versus No AI on Sensitivity, for AMD suspect | p. 3 ✓ “Compared to performing alone, ophthalmologists with EyeFM copilot showed a significant increase in sensitivity” |
| E4 | T1 | T2 vs C | O_Sens | Referable DR |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study - Single-modality disease detection, EyeFM aided (human-in-the-loop) versus No AI on Sensitivity, for Referable DR | p. 3 ✓ “increased sensitivity was found when ophthalmologists were copiloted by the human-in-the-loop version of EyeFM compared to the original version.” |
| E5 | T1 | T2 vs C | O_Sens | Glaucoma suspect |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study - Single-modality disease detection, EyeFM aided (human-in-the-loop) versus No AI on Sensitivity, for Glaucoma suspect | p. 3 ✓ “increased sensitivity was found when ophthalmologists were copiloted by the human-in-the-loop version of EyeFM compared to the original version.” |
| E6 | T1 | T2 vs C | O_Sens | AMD suspect |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study - Single-modality disease detection, EyeFM aided (human-in-the-loop) versus No AI on Sensitivity, for AMD suspect | p. 3 ✓ “increased sensitivity was found when ophthalmologists were copiloted by the human-in-the-loop version of EyeFM compared to the original version.” |
| E7 | T1 | T2 vs T1 | O_Sens | glaucoma |  | ai_variant |  |  | In Multicountry reader study - Single-modality disease detection, EyeFM aided (human-in-the-loop) versus EyeFM aided (original) on Sensitivity, for glaucoma | p. 8 ✓ “ophthalmologists with the assistance of the EyeFM original version (65.0%, 95% CI: 60.3–69.6%, P < 0.001).” |
| E8 | T1 | T1 vs C | O_Spec | Referable DR |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study - Single-modality disease detection, EyeFM aided (original) versus No AI on Specificity, for Referable DR | p. 3 ✓ “with no significant difference in specificity” |
| E9 | T1 | T1 vs C | O_Spec | Glaucoma suspect |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study - Single-modality disease detection, EyeFM aided (original) versus No AI on Specificity, for Glaucoma suspect | p. 3 ✓ “with no significant difference in specificity” |
| E10 | T1 | T1 vs C | O_Spec | AMD suspect |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study - Single-modality disease detection, EyeFM aided (original) versus No AI on Specificity, for AMD suspect | p. 3 ✓ “with no significant difference in specificity” |
| E11 | T1 | T2 vs C | O_Spec | Referable DR |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study - Single-modality disease detection, EyeFM aided (human-in-the-loop) versus No AI on Specificity, for Referable DR | p. 3 ✓ “with no significant difference in specificity” |
| E12 | T1 | T2 vs C | O_Spec | Glaucoma suspect |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study - Single-modality disease detection, EyeFM aided (human-in-the-loop) versus No AI on Specificity, for Glaucoma suspect | p. 3 ✓ “with no significant difference in specificity” |
| E13 | T1 | T2 vs C | O_Spec | AMD suspect |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study - Single-modality disease detection, EyeFM aided (human-in-the-loop) versus No AI on Specificity, for AMD suspect | p. 3 ✓ “with no significant difference in specificity” |
| E14 | T1 | T1 vs C | O_Time | full sample |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study - Single-modality disease detection, EyeFM aided (original) versus No AI on Time taken | p. 5 ✓ “Time taken for each ophthalmologist to assess each eye” |
| E15 | T1 | T2 vs C | O_Time | full sample |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study - Single-modality disease detection, EyeFM aided (human-in-the-loop) versus No AI on Time taken | p. 5 ✓ “Time taken for each ophthalmologist to assess each eye” |
| E16 | T2 | T3 vs C2 | O_Sens | ciDME |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study - Cross-modality DME detection, CFP + EyeFM versus No AI (CFP) on Sensitivity, for ciDME | p. 3 ✓ “For cross-modality disease detection, compared to ophthalmologists alone... ophthalmologists with EyeFM copilot showed increased sensitivity” |
| E17 | T2 | T3 vs C3 | O_Sens | ciDME |  | ai_vs_no_ai |  |  | In Multicountry reader study - Cross-modality DME detection, CFP + EyeFM versus OCT directly on Sensitivity, for ciDME | p. 5 ✓ “Although this sensitivity was still lower than reading OCT directly, ophthalmologists reading CFP with EyeFM copilot showed higher specificity” |
| E18 | T2 | C3 vs C2 | O_Sens | ciDME |  | ai_vs_no_ai |  |  | In Multicountry reader study - Cross-modality DME detection, OCT directly versus No AI (CFP) on Sensitivity, for ciDME | p. 5 ✓ “Although this sensitivity was still lower than reading OCT directly, ophthalmologists reading CFP with EyeFM copilot showed higher specificity” |
| E19 | T2 | T3 vs C2 | O_Spec | ciDME |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study - Cross-modality DME detection, CFP + EyeFM versus No AI (CFP) on Specificity, for ciDME | p. 5 ✓ “ophthalmologists reading CFP with EyeFM copilot showed higher specificity... and spent less time comparing with reading OCT alone” |
| E20 | T2 | T3 vs C3 | O_Time | ciDME |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study - Cross-modality DME detection, CFP + EyeFM versus OCT directly on Time taken, for ciDME | p. 5 ✓ “ophthalmologists reading CFP with EyeFM copilot showed higher specificity... and spent less time comparing with reading OCT alone” |
| E21 | T2 | T3 vs C2 | O_Time | ciDME |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study - Cross-modality DME detection, CFP + EyeFM versus No AI (CFP) on Time taken, for ciDME | p. 5 ✓ “ophthalmologists reading CFP with EyeFM copilot showed higher specificity... and spent less time comparing with reading OCT alone” |
| E22 | T3 | T4 vs C4 | O_Acc | full sample |  | ai_vs_no_ai |  |  | In Reader study for rare disease diagnosis, With EyeFM copilot versus Without copilot on Accuracy | p. 5 ✓ “ophthalmologists with EyeFM copilot also showed increased accuracy in rare disease diagnosis test” |
| E23 | T4 | T5 vs C5 | O_Sum_Rat | full sample |  | ai_vs_no_ai |  | Fig. 3 | In Reader study for image report writing, EyeFM aided versus Unaided on Summed rating | p. 5 ✓ “image reports written by ophthalmologists with EyeFM copilot showed higher summed rating” |
| E24 | T4 | T5 vs C5 | O_Time | full sample |  | ai_vs_no_ai |  | Fig. 3 | In Reader study for image report writing, EyeFM aided versus Unaided on Time taken | p. 5 ✓ “fewer seconds taken for each report.” |
| E25 | T4 | T5 vs C5 | O_Fac_Err | full sample |  | ai_vs_no_ai |  | Fig. 3 | In Reader study for image report writing, EyeFM aided versus Unaided on Factual error | p. 5 ✓ “Quality of image reports was measured in four axes as shown in the x axis, and each axis was graded into three classes.” |
| E26 | T4 | T5 vs C5 | O_Pot_Harm | full sample |  | ai_vs_no_ai |  | Fig. 3 | In Reader study for image report writing, EyeFM aided versus Unaided on Potential harm | p. 5 ✓ “Quality of image reports was measured in four axes as shown in the x axis, and each axis was graded into three classes.” |
| E27 | T4 | T5 vs C5 | O_Inc_Info | full sample |  | ai_vs_no_ai |  | Fig. 3 | In Reader study for image report writing, EyeFM aided versus Unaided on Incomplete information | p. 5 ✓ “Quality of image reports was measured in four axes as shown in the x axis, and each axis was graded into three classes.” |
| E28 | T4 | T5 vs C5 | O_Unr_Info | full sample |  | ai_vs_no_ai |  | Fig. 3 | In Reader study for image report writing, EyeFM aided versus Unaided on Unrelated information | p. 5 ✓ “Quality of image reports was measured in four axes as shown in the x axis, and each axis was graded into three classes.” |
| E29 | T5 | T6 vs C6 | O_Sens | Referable DR |  | pre_vs_post |  | Fig. 4 | In Real-world study - Primary care center CFP test, EyeFM arm (Feb.) versus Unassisted arm (Jan.) on Sensitivity, for Referable DR | p. 5 ✓ “the sensitivity for common eye diseases was higher in the EyeFM arm than in the unassisted arm at both centers” |
| E30 | T5 | T6 vs C6 | O_Sens | Glaucoma suspect |  | pre_vs_post |  | Fig. 4 | In Real-world study - Primary care center CFP test, EyeFM arm (Feb.) versus Unassisted arm (Jan.) on Sensitivity, for Glaucoma suspect | p. 5 ✓ “the sensitivity for common eye diseases was higher in the EyeFM arm than in the unassisted arm at both centers” |
| E31 | T5 | T6 vs C6 | O_Sens | AMD suspect |  | pre_vs_post |  | Fig. 4 | In Real-world study - Primary care center CFP test, EyeFM arm (Feb.) versus Unassisted arm (Jan.) on Sensitivity, for AMD suspect | p. 5 ✓ “the sensitivity for common eye diseases was higher in the EyeFM arm than in the unassisted arm at both centers” |
| E32 | T5 | T6 vs C6 | O_Time | full sample |  | pre_vs_post |  |  | In Real-world study - Primary care center CFP test, EyeFM arm (Feb.) versus Unassisted arm (Jan.) on Time taken | p. 5 ✓ “Decreased time consumption was found in both conditions” |
| E33 | T6 | T7 vs C7 | O_Sens | Referable DR |  | pre_vs_post |  | Fig. 4 | In Real-world study - Tertiary care center CFP test, EyeFM arm (CFP only) versus Unassisted arm (CFP only) on Sensitivity, for Referable DR | p. 5 ✓ “the sensitivity for common eye diseases was higher in the EyeFM arm than in the unassisted arm at both centers” |
| E34 | T6 | T7 vs C7 | O_Sens | Glaucoma suspect |  | pre_vs_post |  | Fig. 4 | In Real-world study - Tertiary care center CFP test, EyeFM arm (CFP only) versus Unassisted arm (CFP only) on Sensitivity, for Glaucoma suspect | p. 5 ✓ “the sensitivity for common eye diseases was higher in the EyeFM arm than in the unassisted arm at both centers” |
| E35 | T6 | T7 vs C7 | O_Sens | AMD suspect |  | pre_vs_post |  | Fig. 4 | In Real-world study - Tertiary care center CFP test, EyeFM arm (CFP only) versus Unassisted arm (CFP only) on Sensitivity, for AMD suspect | p. 5 ✓ “the sensitivity for common eye diseases was higher in the EyeFM arm than in the unassisted arm at both centers” |
| E36 | T6 | T7 vs C7 | O_Time | full sample |  | pre_vs_post |  |  | In Real-world study - Tertiary care center CFP test, EyeFM arm (CFP only) versus Unassisted arm (CFP only) on Time taken | p. 5 ✓ “Decreased time consumption was found in both conditions” |
| E37 | T7 | T8 vs C8 | O_Diag_Acc | Referable DR |  | pre_vs_post |  | Fig. 4 | In Real-world study - Tertiary care center CFP + OCT test, EyeFM arm (CFP + OCT) versus Unassisted arm (CFP + OCT) on Diagnosis accuracy, for Referable DR | p. 5 ✓ “those in the EyeFM arm (n = 133) had higher diagnosis accuracy for all three diseases when compared to those in the unassisted arm (n = 205)” |
| E38 | T7 | T8 vs C8 | O_Diag_Acc | Glaucoma |  | pre_vs_post |  | Fig. 4 | In Real-world study - Tertiary care center CFP + OCT test, EyeFM arm (CFP + OCT) versus Unassisted arm (CFP + OCT) on Diagnosis accuracy, for Glaucoma | p. 5 ✓ “those in the EyeFM arm (n = 133) had higher diagnosis accuracy for all three diseases when compared to those in the unassisted arm (n = 205)” |
| E39 | T7 | T8 vs C8 | O_Diag_Acc | AMD |  | pre_vs_post |  | Fig. 4 | In Real-world study - Tertiary care center CFP + OCT test, EyeFM arm (CFP + OCT) versus Unassisted arm (CFP + OCT) on Diagnosis accuracy, for AMD | p. 5 ✓ “those in the EyeFM arm (n = 133) had higher diagnosis accuracy for all three diseases when compared to those in the unassisted arm (n = 205)” |
| E40 | T7 | T8 vs C8 | O_Time | full sample |  | pre_vs_post |  |  | In Real-world study - Tertiary care center CFP + OCT test, EyeFM arm (CFP + OCT) versus Unassisted arm (CFP + OCT) on Time taken | p. 5 ✓ “Decreased time consumption was found in both conditions” |
| E41 | T8 | T9 vs C9 | O_Cor_Diag | full sample |  | ai_vs_no_ai |  | Fig. 5 | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Correct diagnosis rate | p. 6 ✓ “the correct diagnosis rate was significantly higher in the intervention group” |
| E42 | T8 | T9 vs C9 | O_Cor_Diag | sex |  | ai_vs_no_ai |  |  | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Correct diagnosis rate, for sex | p. 6 ✓ “These results remained consistent across sex and age subgroups” |
| E43 | T8 | T9 vs C9 | O_Cor_Diag | age |  | ai_vs_no_ai |  |  | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Correct diagnosis rate, for age | p. 6 ✓ “These results remained consistent across sex and age subgroups” |
| E44 | T8 | T9 vs C9 | O_Cor_Diag | participants with combined diseases |  | ai_vs_no_ai |  |  | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Correct diagnosis rate, for participants with combined diseases | p. 6 ✓ “the intervention group showed a higher correct diagnosis rate for participants with combined diseases” |
| E45 | T8 | T9 vs C9 | O_Cor_Ref | full sample |  | ai_vs_no_ai |  | Fig. 5 | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Correct referral rate | p. 6 ✓ “and the correct referral rate showed the same trend” |
| E46 | T8 | T9 vs C9 | O_Diag_Sens | DR |  | ai_vs_no_ai |  | Fig. 5 | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Diagnosis sensitivity, for DR | p. 6 ✓ “Diagnosis sensitivity for each of the seven major eye diseases” |
| E47 | T8 | T9 vs C9 | O_Diag_Sens | GLA |  | ai_vs_no_ai |  | Fig. 5 | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Diagnosis sensitivity, for GLA | p. 6 ✓ “Diagnosis sensitivity for each of the seven major eye diseases” |
| E48 | T8 | T9 vs C9 | O_Diag_Sens | AMD |  | ai_vs_no_ai |  | Fig. 5 | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Diagnosis sensitivity, for AMD | p. 6 ✓ “Diagnosis sensitivity for each of the seven major eye diseases” |
| E49 | T8 | T9 vs C9 | O_Diag_Sens | MMD |  | ai_vs_no_ai |  | Fig. 5 | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Diagnosis sensitivity, for MMD | p. 6 ✓ “Diagnosis sensitivity for each of the seven major eye diseases” |
| E50 | T8 | T9 vs C9 | O_Diag_Sens | DME |  | ai_vs_no_ai |  | Fig. 5 | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Diagnosis sensitivity, for DME | p. 6 ✓ “Diagnosis sensitivity for each of the seven major eye diseases” |
| E51 | T8 | T9 vs C9 | O_Diag_Sens | EM |  | ai_vs_no_ai |  | Fig. 5 | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Diagnosis sensitivity, for EM | p. 6 ✓ “Diagnosis sensitivity for each of the seven major eye diseases” |
| E52 | T8 | T9 vs C9 | O_Diag_Sens | MH |  | ai_vs_no_ai |  | Fig. 5 | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Diagnosis sensitivity, for MH | p. 6 ✓ “Diagnosis sensitivity for each of the seven major eye diseases” |
| E53 | T8 | T9 vs C9 | O_Std_Score | full sample |  | ai_vs_no_ai |  | Fig. 5 | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Standardization score of reports | p. 6 ✓ “the standardization score of reports was significantly higher in the intervention group” |
| E54 | T8 | T9 vs C9 | O_Comp | Examination suggestion |  | ai_vs_no_ai |  | Fig. 5 | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Completeness, for Examination suggestion | p. 6 ✓ “in all four grading axes, including completeness, correctness, necessity and safety” |
| E55 | T8 | T9 vs C9 | O_Comp | Management suggestion |  | ai_vs_no_ai |  | Fig. 5 | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Completeness, for Management suggestion | p. 6 ✓ “in all four grading axes, including completeness, correctness, necessity and safety” |
| E56 | T8 | T9 vs C9 | O_Corr | Examination suggestion |  | ai_vs_no_ai |  | Fig. 5 | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Correctness, for Examination suggestion | p. 6 ✓ “in all four grading axes, including completeness, correctness, necessity and safety” |
| E57 | T8 | T9 vs C9 | O_Corr | Management suggestion |  | ai_vs_no_ai |  | Fig. 5 | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Correctness, for Management suggestion | p. 6 ✓ “in all four grading axes, including completeness, correctness, necessity and safety” |
| E58 | T8 | T9 vs C9 | O_Nec | Examination suggestion |  | ai_vs_no_ai |  | Fig. 5 | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Necessity, for Examination suggestion | p. 6 ✓ “in all four grading axes, including completeness, correctness, necessity and safety” |
| E59 | T8 | T9 vs C9 | O_Nec | Management suggestion |  | ai_vs_no_ai |  | Fig. 5 | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Necessity, for Management suggestion | p. 6 ✓ “in all four grading axes, including completeness, correctness, necessity and safety” |
| E60 | T8 | T9 vs C9 | O_Saf | Examination suggestion |  | ai_vs_no_ai |  | Fig. 5 | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Safety, for Examination suggestion | p. 6 ✓ “in all four grading axes, including completeness, correctness, necessity and safety” |
| E61 | T8 | T9 vs C9 | O_Saf | Management suggestion |  | ai_vs_no_ai |  | Fig. 5 | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Safety, for Management suggestion | p. 6 ✓ “in all four grading axes, including completeness, correctness, necessity and safety” |
| E62 | T8 | T9 vs C9 | O_Pat_Sat | full sample |  | ai_vs_no_ai |  |  | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Patient satisfaction | p. 6 ✓ “Participants in the intervention and control groups expressed similar satisfaction regarding the screening experience” |
| E63 | T8 | T9 vs C9 | O_Comp_Man | full sample | 2-week follow-up | ai_vs_no_ai |  | Fig. 5 | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Compliance with self-management suggestions, at 2-week follow-up | p. 6 ✓ “higher compliance with self-management suggestions compared to the control group” |
| E64 | T8 | T9 vs C9 | O_Comp_Ref | full sample | 2-week follow-up | ai_vs_no_ai |  | Fig. 5 | In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Compliance with referral suggestion, at 2-week follow-up | p. 6 ✓ “as well as higher compliance with referral suggestion” |
| E65 | T9 | T10 vs C10 | O_Sum_Rat | full sample |  | vs_benchmark |  |  | In Vision question answering comparison, EyeFM model versus Ophthalmologists on Summed rating | p. 3 ✓ “scored higher summed rating... owing to higher empathy... and similar quality and potential harm” |
| E66 | T9 | T10 vs C10 | O_VQA_Emp | full sample |  | vs_benchmark |  |  | In Vision question answering comparison, EyeFM model versus Ophthalmologists on Empathy | p. 3 ✓ “scored higher summed rating... owing to higher empathy... and similar quality and potential harm” |
| E67 | T9 | T10 vs C10 | O_VQA_Qua | full sample |  | vs_benchmark |  |  | In Vision question answering comparison, EyeFM model versus Ophthalmologists on Quality | p. 3 ✓ “scored higher summed rating... owing to higher empathy... and similar quality and potential harm” |
| E68 | T9 | T10 vs C10 | O_Pot_Harm | full sample |  | vs_benchmark |  |  | In Vision question answering comparison, EyeFM model versus Ophthalmologists on Potential harm | p. 3 ✓ “scored higher summed rating... owing to higher empathy... and similar quality and potential harm” |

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

### Fig. 1 (p. 2) — CONSORT diagram of the RCT .

Flow diagram showing participant progression through the randomized controlled trial.

| label | value |
|---|---|
| Assessed for eligibility | n = 689 |
| Excluded | n = 21 |
| Not meeting inclusion criteria | n = 15 |
| Declined to participate | n = 6 |
| Allocated to control group | n = 334 |
| Did not receive allocated intervention | n = 0 |
| Randomization in patient level | N = 668 |
| Allocated to intervention group | n = 334 |
| Did not receive allocated intervention | n = 0 |
| Follow-up | n = 178 |
| End the trial | n = 156 |
| Without fundus abnormality | n = 156 |
| Lost to follow-up | n = 5 |
| Received follow-up | n = 173 |
| Follow-up | n = 172 |
| End the trial | n = 162 |
| Without fundus abnormality | n = 162 |
| Lost to follow-up | n = 5 |
| Received follow-up | n = 167 |
| Analyzed | n = 334 |
| Excluded from analysis | n = 0 |
| Analyzed | n = 334 |
| Excluded from analysis | n = 0 |
| Analyzed | n = 173 |
| Excluded from analysis | n = 0 |
| Analyzed | n = 167 |
| Excluded from analysis | n = 0 |

Numbers found on the page: 27/27.

### Fig. 2 (p. 3) — Overview of EyeFM model structure and validation experiments.

Diagram showing the model structure, technical pathway, and clinical use scenarios.

| label | value |
|---|---|
| images of fiv e modalities | 14.5 million |
| clinical texts | 0.4 million |
| C o n t r o l g r o u p | n = 334 |
| I n t e r v e n t i o n g r o u p | n = 334 |
| Masked a n d r a n d o m i z e d | n = 668 |

Numbers found on the page: 5/5.

### Fig. 3 (p. 5) — Experiment 2a: reader studies to validate the EyeFM copilot.

Bar charts and dot plots showing sensitivity, specificity, efficiency, and report quality.

| label | value |
|---|---|
| Sensitivity referable DR sample size | 1,856 |
| Sensitivity glaucoma suspect sample size | 374 |
| Sensitivity AMD suspect sample size | 464 |
| Specificity referable DR sample size | 3,944 |
| Specificity glaucoma suspect sample size | 5,426 |
| Specificity AMD suspect sample size | 5,336 |
| Cross-modality DME sensitivity sample size | 1,920 |
| Cross-modality DME specificity sample size | 4,060 |
| Reports written by each group | 240 |
| Sensitivity No AI | 39.6 |
| Sensitivity EyeFM aided | 47.5 |
| Specificity No AI | 90.4 |
| Specificity EyeFM aided | 95.0 |
| Sensitivity CFP | 67.9 |
| Sensitivity OCT | 76.6 |
| Sensitivity CFP+EyeFM | 51.7 |
| Specificity CFP | 69.2 |
| Specificity OCT | 44.2 |
| Specificity CFP+EyeFM | 50.4 |

Numbers found on the page: 19/19.

### Fig. 4 (p. 6) — Experiment 2b: multicenter real-world study to validate EyeFM copilot.

Flow diagram and confusion matrices of participants in the multicenter real-world study.

| label | value |
|---|---|
| Unassisted arm (Jan.) Primary care center participants | 77 |
| Unassisted arm (Jan.) Primary care center eyes | 133 |
| EyeFM arm (Feb.) Primary care center participants | 60 |
| EyeFM arm (Feb.) Primary care center eyes | 98 |
| Unassisted arm (Jan.) Tertiary care center participants | 418 |
| Unassisted arm (Jan.) Tertiary care center eyes | 709 |
| EyeFM arm (Feb.) Tertiary care center participants | 266 |
| EyeFM arm (Feb.) Tertiary care center eyes | 458 |
| Tertiary CFP only participants | 308 |
| Tertiary CFP only eyes | 504 |
| Tertiary CFP + OCT participants | 110 |
| Tertiary CFP + OCT eyes | 205 |
| Tertiary CFP only (EyeFM arm) participants | 196 |
| Tertiary CFP only (EyeFM arm) eyes | 325 |
| Tertiary CFP + OCT (EyeFM arm) participants | 70 |
| Tertiary CFP + OCT (EyeFM arm) eyes | 133 |

Numbers found on the page: 16/16.

### Fig. 5 (p. 7) — Experiment 3: RCT for clinical evidence of EyeFM copilot.

Bar charts and density plots showing correct diagnosis and referral rates, diagnosis sensitivity, report scores, and patient compliance.

| label | value |
|---|---|
| Sample size each group | 334 |
| Sensitivity seven diseases control group | 52, 34, 38, 17, 10, 24 and 13 |
| Sensitivity seven diseases intervention group | 47, 38, 33, 16, 10, 28 and 15 |
| Standardization score sample size each group | 334 |
| Detailed scores sample size each group | 334 |
| Patient compliance control group sample size | 173 |
| Patient compliance intervention group sample size | 167 |

Numbers found on the page: 7/7.

### Extended Data Fig. 4 (p. 19) — Experiment 1 – Retrospective validation of EyeFM on multi-ethnic datasets.

Statistical results and sample sizes for retrospective validation of EyeFM.

| label | value |
|---|---|
| DR sample size | n=1501 |
| DR P value | P=0.042 |
| Glaucoma suspect sample size | n=405 |
| Glaucoma suspect P value | P=0.533 |
| AMD suspect sample size | n=370 |
| AMD suspect P value | P=0.627 |
| MMD sample size | n=643 |
| MMD P value | P=0.030 |
| ciDME sample size | n=523 |
| ciDME P value | P=0.002 |
| Glaucoma sample size | n=412 |
| Glaucoma P value | P=0.333 |
| AMD sample size | n=379 |
| AMD P value | P=0.036 |
| Cataract detection sample size | 198 |
| Cataract detection P value | 0.102 |
| HE sample size | n=13 |
| SE sample size | n=14 |
| HM sample size | n=27 |
| MA sample size | n=27 |
| Haemorrhages P value | 0.083 |
| OCT segmentation sample size | 759 |
| Cross-modality ciDME sample size | 405 |
| Cross-modality ciDME P value | <0.001 |
| Cross-modality wet-AMD sample size | 332 |
| Cross-modality wet-AMD P value | 0.583 |
| Image-report generation sample size | 500 |
| EyeFM VQA sample size | 300 |
| Ophthalmologists VQA sample size | 1200 |

Numbers found on the page: 29/29.

### Numbers stated in the text

- p. 2 ✓ “Specifically, EyeFM used 14.5 million ocular images from five imaging modalities and 0.4 million correlated clinical texts sourced from multiethnic datasets for development (Extended Data Fig. 2 and Supplementary Table 1).” — Sample size for model development.
- p. 3 ✓ “Using central-involved diabetic macular edema (ciDME) (area under the receiver operating characteristic curve (AUROC): 0.883, 95% confidence interval (CI): 0.872–0.893, n = 405) as an example (Extended Data Fig. 4c), EyeFM achieved the best performance compared to ImageNET and RETFound (P  < 0.001).” — EyeFM cross-modality detection performance for ciDME.
- p. 3 ✓ “The performance of EyeFM in detecting AMD with integrated input (AUROC: 0.932, 95% CI: 0.927–0.937, n = 243) was better than single-modality input (P < 0.001), with the results for ciDME (AUROC: 0.845, 95% CI: 0.833–0.857, n = 291) and glaucoma (AUROC: 0.821, 95% CI: 0.810–0.833, n  = 245) showing the same trend (Supplementary Fig. 1).” — EyeFM integrated-modality detection performance.
- p. 3 ✓ “EyeFM showed good performance (AUROC: 0.907, 95% CI: 0.890–0.925, n  = 386).” — EyeFM unseen-modality detection performance for proliferative diabetic retinopathy.
- p. 3 ✓ “In the head-to-head comparison for 300 pairs of VQA with ophthalmologists, EyeFM-generated answers scored higher summed rating (15 (interquartile range (IQR) 12–15), n  = 300 versus 13 (IQR 11–15), n = 1200; P < 0.001), owing to higher empathy (5 (IQR 5–5) versus 4 (IQR 3–5), P  < 0.001), and similar quality and potential harm (Supplementary Fig. 1).” — Comparison of VQA answers between EyeFM and ophthalmologists.
- p. 3 ✓ “A total of 44 ophthalmologists from six countries across Asia, Africa, Europe and North America were invited for the multicountry reader studies (Experiment 2a).” — Number of ophthalmologists participating in reader studies.
- p. 3 ✓ “For cross-modality disease detection, compared to ophthalmologists alone (45.3% (95% CI: 43.0–47.5%), n = 1,920), ophthalmologists with EyeFM copilot showed increased sensitivity (59.0% (95% CI: 56.8–61.2%), n = 1,920; P < 0.001) for ciDME, which Fig. 2 | Overview of EyeFM model structure” — Sensitivity of cross-modality disease detection with vs without EyeFM copilot.
- p. 5 ✓ “Although this sensitivity was still lower than reading OCT directly, ophthalmologists reading CFP with EyeFM copilot showed higher specificity (94.3% (95% CI: 93.6–95.0%) versus 90.5% (95% CI: 89.6–91.4%), n  = 4,060, P < 0.001) and spent less time comparing with reading OCT alone (Fig. 3a).” — Specificity of cross-modality disease detection with EyeFM copilot.
- p. 5 ✓ “For the vision–language task, image reports written by ophthalmologists with EyeFM copilot showed higher summed rating (Fig. 3b and Supplementary Table 10) compared to those written by ophthalmologists alone, with an average of 63.3 (95% CI: 37.9–88.6, n  = 5,980) fewer seconds taken for each report.” — Time saved per image report when using EyeFM copilot.
- p. 5 ✓ “A total of 821 participants (Fig. 4a and Supplementary Table 13) were allocated into two arms, with the unassisted arm assessed by junior eyecare providers alone and the EyeFM arm assessed by junior eyecare providers with EyeFM copilot.” — Number of participants in the real-world study.
- p. 5 ✓ “Among participants who underwent both CFP and OCT examination at the tertiary care center, those in the EyeFM arm (n = 133) had higher diagnosis accuracy for all three diseases when compared to those in the unassisted arm (n = 205) (97.7% (95% CI: 96.3–99.2%) versus 91.7% (95% CI 88.7–94.8%), P = 0.022 for referable diabetic retinopathy; 97.7% (95% CI: 96.3–99.2%) versus 92.7% (95% CI: 89.8–95.5%), P  = 0.043 for glaucoma; 98.5% (95% CI: 97.4–99.6%) versus 93.7% (95% CI: 91.1–96.3%), P  = 0.035 for AMD) (Fig. 4d).” — Diagnosis accuracy in the tertiary care center with EyeFM vs unassisted.
- p. 5 ✓ “A total of 668 participants were included in the trial.” — Total number of participants in the double-masked RCT.
- p. 6 ✓ “For the primary outcomes, the correct diagnosis rate was significantly higher in the intervention group (92.2% (95% CI: 89.8–94.6%), n = 334) compared to the control group (75.4% (95% CI: 71.1–79.8%, n = 334), P < 0.001), and the correct referral rate showed the same trend (92.2% (95% CI: 89.8–94.6%, n = 334) versus 80.5% (95% CI: 76.7–84.4%, n = 334), P < 0.001) (Fig. 5a).” — Correct diagnosis and referral rates in the RCT intervention and control groups.
- p. 6 ✓ “Moreover, additional analysis revealed that the intervention group showed a higher correct diagnosis rate for participants with combined diseases (16/22 for the intervention group versus 7/19 for the control group, P = 0.021).” — Correct diagnosis rate for participants with combined diseases.
- p. 6 ✓ “For secondary outcomes, the standardization score of reports was significantly higher in the intervention group compared to the control group (37 (IQR 33–40), n  = 334 versus 33 (IQR 27.25–40), n = 334, P < 0.001) (Fig. 5c).” — Standardization score of reports in the intervention vs control group.
- p. 6 ✓ “Mobile follow-up was conducted among the 350 participants with retinal abnormalities, and 340 received the follow-up, resulting in a 2.9% (95% CI: 0.5–5.2%) loss rate.” — Number of participants receiving follow-up and loss to follow-up rate.
- p. 6 ✓ “Participants in the intervention group showed significantly higher compliance with self-management suggestions compared to the control group (70.1% (95% CI: 63.6–76.5%, n  = 167) versus 49.1% (95% CI: 41.7–56.5%, n = 173), P < 0.001) as well as higher compliance with referral suggestion (37.7% (95% CI: 30.2–45.3%, n = 167) versus 20.2% (95% CI: 13.6–26.8%, n = 173), P < 0.001) (Fig. 5e and Supplementary Table 25).” — Patient compliance with management and referral suggestions by group.
- p. 6 ✓ “Exploratory analysis revealed that the overall score of report was correlated with compliance among all participants with follow-up (r = 0.24, P < 0.001 for compliance with referral and further examination; r = 0.32, P < 0.001 for compliance with treatment and management).” — Correlation between overall report score and patient compliance.
- p. 7 ✗ “Especially for participants with follow-up in the intervention group, completeness of the suggestions for management was found significantly correlated with compliance to management (r = 0.27, P = 0.001) (Supplementary Table 26).” — Correlation between completeness of management suggestions and compliance in the intervention group.
- p. 7 ✓ “Among 334 cases, ophthalmologists made 25 diagnoses that differed from the EyeFM copilot’s results (Supplementary Table 27).” — Number of differing diagnoses between ophthalmologists and EyeFM copilot.
- p. 7 ✓ “Of these, ophthalmologists were correct in 11 cases, which were primarily no fundus abnormalities, whereas EyeFM copilot was correct in 12 cases, which involved fundus diseases.” — Correctness of differing diagnoses between ophthalmologists and EyeFM copilot.
- p. 7 ✓ “Moreover, in the post-deployment interview (Supplementary Tables 28 and 29), ophthalmologists graded 92.5 out of 100 for EyeFM in the Standard Usability Scale, which demonstrates good usability and acceptability of EyeFM as a clinical copilot when implemented in this trial.” — Usability score of EyeFM rated by ophthalmologists.
- p. 8 ✓ “In prospective validations involving ophthalmologists from the United States, China, Denmark, Equatorial Guinea, India and Malaysia, the human-in-the-loop feedback allows EyeFM to evolve continually (65.0% versus 57.1% for glaucoma, P < 0.001) by learning from clinicians in practice.” — Improvement of EyeFM performance through human-in-the-loop feedback.
- p. 8 ✓ “On the other hand, ophthalmologists with the assistance of EyeFM human-in-the-loop version (76.5%, 95% CI: 72.5–80.6% for glaucoma) showed tendency to be higher than ophthalmologists with the assistance of the EyeFM original version (65.0%, 95% CI: 60.3–69.6%, P < 0.001).” — Performance of ophthalmologists assisted by human-in-the-loop vs original EyeFM.
- p. 8 ✓ “Particularly for the detection of referable macular degeneration diseases20 where OCTs are usually required, the cross-modality capabilities of EyeFM significantly increased the correct diagnosis rate of clinicians using CFPs alone (57.5% (95% CI: 47.8–66.5%) for the control group and 85.9% (95% CI: 80.2–91.6%) for the intervention group, P < 0.001).” — Correct diagnosis rate for referable macular degeneration diseases using CFPs alone, control vs intervention.
- p. 11 ✓ “During model pretraining, the mask ratio is 0.85 for OCT and 0.75 for the other modalities.” — Mask ratio used during image module pretraining.
- p. 11 ✓ “For ophthalmology vocabulary alignment, the training epoch is five with a batch size of 16.” — Training parameters for ophthalmology vocabulary alignment.
- p. 11 ✓ “The initial learning rate is set at 2 × 10−3 , and a cosine schedule is used to adjust the learning rate during training.” — Initial learning rate for vocabulary alignment.
- p. 11 ✓ “For ophthalmology visual instruction tuning, the training also lasts five epochs but with a batch size of eight.” — Training parameters for visual instruction tuning.
- p. 11 ✓ “The initial learning rate for this phase is 2 × 10−5 with learning rate adjustments using a cosine schedule.” — Initial learning rate for visual instruction tuning.
- p. 11 ✓ “The total training epoch is 50 with a batch size of 16.” — Training epochs and batch size for downstream image classification tasks.
- p. 11 ✓ “The first 10 epochs involve learning rate warming up from 0 to 5 × 10−4 , followed by a cosine annealing schedule reducing the learning rate from 5 × 10−4 to 1 × 10−6 over the remaining 40 epochs.” — Learning rate schedule for downstream tasks.
- p. 12 ✓ “Each axis was graded into three classes (‘no’ , 3 points; ‘yes with little clinical significance’ , 2 points; and ‘yes with important clinical significance’ , 1 point).” — Grading system for image-to-report generation evaluation.
- p. 12 ✓ “The VQA task consists of 15 questions designed according to previous studies26, including disease definitions, etiology, visual impact, prevention measures, further examinations, treatment options, prognosis, complications and post-test instructions (Supplementary Table 30).” — Number of questions in the VQA task.
- p. 12 ✓ “Twenty cases were randomly chosen from our hospital-derived cohort for FFA image VQA.” — Number of cases used for FFA image VQA.
- p. 12 ✓ “Rare disease diagnosis was tested on an independent dataset consisting of 200 cases randomly chosen from cases collected in Peking Union Medical College Hospital (PUMCH) and Shanghai Sixth People’s Hospital (SSPH) during June 2012 and June 2023 for rare diseases with clinical ground truth diagnosis.” — Dataset size for rare disease diagnosis testing.
- p. 12 ✓ “The dataset used in this experiment included 400 CFPs and 200 paired OCTs randomly chosen from the UK Biobank from patients with diabetes (Supplementary Fig. 3).” — Dataset size for the multicountry reader study.
- p. 12 ✓ “In both tasks, each ophthalmologist was required to give a diagnosis to the same 200 eyes for three rounds, with washout periods designed to avoid memory effects.” — Number of eyes evaluated by each ophthalmologist in reader study tasks.
- p. 12 ✓ “Forty cases were randomly chosen from our hospital-derived retrospective cohort from Wuhan Bright Eye Hospital.” — Number of cases selected for the reader study on image report writing.
- p. 12 ✓ “Among the 40 cases required to be assessed by each ophthalmologist, 20 were randomly chosen to be provided with EyeFM-generated reports as facilitation, whereas the other 20 were left unaided.” — Distribution of aided vs unaided cases in the image report writing study.
- p. 13 ✓ “Sixteen ophthalmologists received training and baseline assessment before being stratified in a randomized manner into the intervention group (perform screening with EyeFM copilot) or the control group (standard screening by ophthalmologists alone) in a 1:1 ratio according to clinical experience, and 668 participants were randomly assigned to each ophthalmologist by central randomization, blocked with a random block size of 4.” — Randomization of ophthalmologists and participants in the RCT.

## c. The estimates mapped to the estimands

### E1 — In Multicountry reader study - Single-modality disease detection, EyeFM aided (original) versus No AI on Sensitivity, for Referable DR

*No estimate mapped.*

### E2 — In Multicountry reader study - Single-modality disease detection, EyeFM aided (original) versus No AI on Sensitivity, for Glaucoma suspect

*No estimate mapped.*

### E3 — In Multicountry reader study - Single-modality disease detection, EyeFM aided (original) versus No AI on Sensitivity, for AMD suspect

*No estimate mapped.*

### E4 — In Multicountry reader study - Single-modality disease detection, EyeFM aided (human-in-the-loop) versus No AI on Sensitivity, for Referable DR

*No estimate mapped.*

### E5 — In Multicountry reader study - Single-modality disease detection, EyeFM aided (human-in-the-loop) versus No AI on Sensitivity, for Glaucoma suspect

*No estimate mapped.*

### E6 — In Multicountry reader study - Single-modality disease detection, EyeFM aided (human-in-the-loop) versus No AI on Sensitivity, for AMD suspect

*No estimate mapped.*

### E7 — In Multicountry reader study - Single-modality disease detection, EyeFM aided (human-in-the-loop) versus EyeFM aided (original) on Sensitivity, for glaucoma

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_text | main | text | unadjusted comparison of means |  | 65.0 |  |  | 76.5 |  |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 8 ✓ “On the other hand, ophthalmologists with the assistance of EyeFM human-in-the-loop version (76.5%, 95% CI: 72.5–80.6% for glaucoma) showed tendency to be higher than ophthalmologists with the assistance of the EyeFM original version (65.0%, 95% CI: 60.3–69.6%, P < 0.001).” |  |

*Why est_E7_text is the main estimate:* Reported in text as main result

### E8 — In Multicountry reader study - Single-modality disease detection, EyeFM aided (original) versus No AI on Specificity, for Referable DR

*No estimate mapped.*

### E9 — In Multicountry reader study - Single-modality disease detection, EyeFM aided (original) versus No AI on Specificity, for Glaucoma suspect

*No estimate mapped.*

### E10 — In Multicountry reader study - Single-modality disease detection, EyeFM aided (original) versus No AI on Specificity, for AMD suspect

*No estimate mapped.*

### E11 — In Multicountry reader study - Single-modality disease detection, EyeFM aided (human-in-the-loop) versus No AI on Specificity, for Referable DR

*No estimate mapped.*

### E12 — In Multicountry reader study - Single-modality disease detection, EyeFM aided (human-in-the-loop) versus No AI on Specificity, for Glaucoma suspect

*No estimate mapped.*

### E13 — In Multicountry reader study - Single-modality disease detection, EyeFM aided (human-in-the-loop) versus No AI on Specificity, for AMD suspect

*No estimate mapped.*

### E14 — In Multicountry reader study - Single-modality disease detection, EyeFM aided (original) versus No AI on Time taken

*No estimate mapped.*

### E15 — In Multicountry reader study - Single-modality disease detection, EyeFM aided (human-in-the-loop) versus No AI on Time taken

*No estimate mapped.*

### E16 — In Multicountry reader study - Cross-modality DME detection, CFP + EyeFM versus No AI (CFP) on Sensitivity, for ciDME

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_text | main | text | unadjusted comparison of means | 1920 | 45.3 |  | 1920 | 59.0 |  |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 3 ✓ “For cross-modality disease detection, compared to ophthalmologists alone (45.3% (95% CI: 43.0–47.5%), n = 1,920), ophthalmologists with EyeFM copilot showed increased sensitivity (59.0% (95% CI: 56.8–61.2%), n = 1,920; P < 0.001) for ciDME” |  |

*Why est_E16_text is the main estimate:* Reported in text as main result

### E17 — In Multicountry reader study - Cross-modality DME detection, CFP + EyeFM versus OCT directly on Sensitivity, for ciDME

*No estimate mapped.*

### E18 — In Multicountry reader study - Cross-modality DME detection, OCT directly versus No AI (CFP) on Sensitivity, for ciDME

*No estimate mapped.*

### E19 — In Multicountry reader study - Cross-modality DME detection, CFP + EyeFM versus No AI (CFP) on Specificity, for ciDME

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_text | main | text | unadjusted comparison of means |  | 90.5 |  |  | 94.3 |  | 4060 |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 5 ✓ “ophthalmologists reading CFP with EyeFM copilot showed higher specificity (94.3% (95% CI: 93.6–95.0%) versus 90.5% (95% CI: 89.6–91.4%), n = 4,060, P < 0.001)” |  |

*Why est_E19_text is the main estimate:* Reported in text as main result

### E20 — In Multicountry reader study - Cross-modality DME detection, CFP + EyeFM versus OCT directly on Time taken, for ciDME

*No estimate mapped.*

### E21 — In Multicountry reader study - Cross-modality DME detection, CFP + EyeFM versus No AI (CFP) on Time taken, for ciDME

*No estimate mapped.*

### E22 — In Reader study for rare disease diagnosis, With EyeFM copilot versus Without copilot on Accuracy

*No estimate mapped.*

### E23 — In Reader study for image report writing, EyeFM aided versus Unaided on Summed rating

*No estimate mapped.*

### E24 — In Reader study for image report writing, EyeFM aided versus Unaided on Time taken

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24_text | main | text | unadjusted difference |  |  |  |  |  |  | 5980 | 63.3 | 63.3 | mean_difference | seconds |  | [37.9, 88.6] |  |  |  |  | p. 5 ✓ “with an average of 63.3 (95% CI: 37.9–88.6, n = 5,980) fewer seconds taken for each report.” |  |

*Why est_E24_text is the main estimate:* Reported in text as main result

### E25 — In Reader study for image report writing, EyeFM aided versus Unaided on Factual error

*No estimate mapped.*

### E26 — In Reader study for image report writing, EyeFM aided versus Unaided on Potential harm

*No estimate mapped.*

### E27 — In Reader study for image report writing, EyeFM aided versus Unaided on Incomplete information

*No estimate mapped.*

### E28 — In Reader study for image report writing, EyeFM aided versus Unaided on Unrelated information

*No estimate mapped.*

### E29 — In Real-world study - Primary care center CFP test, EyeFM arm (Feb.) versus Unassisted arm (Jan.) on Sensitivity, for Referable DR

*No estimate mapped.*

### E30 — In Real-world study - Primary care center CFP test, EyeFM arm (Feb.) versus Unassisted arm (Jan.) on Sensitivity, for Glaucoma suspect

*No estimate mapped.*

### E31 — In Real-world study - Primary care center CFP test, EyeFM arm (Feb.) versus Unassisted arm (Jan.) on Sensitivity, for AMD suspect

*No estimate mapped.*

### E32 — In Real-world study - Primary care center CFP test, EyeFM arm (Feb.) versus Unassisted arm (Jan.) on Time taken

*No estimate mapped.*

### E33 — In Real-world study - Tertiary care center CFP test, EyeFM arm (CFP only) versus Unassisted arm (CFP only) on Sensitivity, for Referable DR

*No estimate mapped.*

### E34 — In Real-world study - Tertiary care center CFP test, EyeFM arm (CFP only) versus Unassisted arm (CFP only) on Sensitivity, for Glaucoma suspect

*No estimate mapped.*

### E35 — In Real-world study - Tertiary care center CFP test, EyeFM arm (CFP only) versus Unassisted arm (CFP only) on Sensitivity, for AMD suspect

*No estimate mapped.*

### E36 — In Real-world study - Tertiary care center CFP test, EyeFM arm (CFP only) versus Unassisted arm (CFP only) on Time taken

*No estimate mapped.*

### E37 — In Real-world study - Tertiary care center CFP + OCT test, EyeFM arm (CFP + OCT) versus Unassisted arm (CFP + OCT) on Diagnosis accuracy, for Referable DR

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E37_text | main | text | unadjusted comparison of means | 205 | 91.7 |  | 133 | 97.7 |  |  |  |  |  |  |  |  | 0.022 |  |  |  | p. 5 ✓ “Among participants who underwent both CFP and OCT examination at the tertiary care center, those in the EyeFM arm (n = 133) had higher diagnosis accuracy for all three diseases when compared to those in the unassisted arm (n = 205) (97.7% (95% CI: 96.3–99.2%) versus 91.7% (95% CI 88.7–94.8%), P = 0.022 for referable diabetic retinopathy” |  |

*Why est_E37_text is the main estimate:* Reported in text as main result

### E38 — In Real-world study - Tertiary care center CFP + OCT test, EyeFM arm (CFP + OCT) versus Unassisted arm (CFP + OCT) on Diagnosis accuracy, for Glaucoma

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E38_text | main | text | unadjusted comparison of means |  | 92.7 |  |  | 97.7 |  |  |  |  |  |  |  |  | 0.043 |  |  |  | p. 5 ✓ “97.7% (95% CI: 96.3–99.2%) versus 92.7% (95% CI: 89.8–95.5%), P = 0.043 for glaucoma” |  |

*Why est_E38_text is the main estimate:* Reported in text as main result

### E39 — In Real-world study - Tertiary care center CFP + OCT test, EyeFM arm (CFP + OCT) versus Unassisted arm (CFP + OCT) on Diagnosis accuracy, for AMD

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E39_text | main | text | unadjusted comparison of means |  | 93.7 |  |  | 98.5 |  |  |  |  |  |  |  |  | 0.035 |  |  |  | p. 5 ✓ “98.5% (95% CI: 97.4–99.6%) versus 93.7% (95% CI: 91.1–96.3%), P = 0.035 for AMD” |  |

*Why est_E39_text is the main estimate:* Reported in text as main result

### E40 — In Real-world study - Tertiary care center CFP + OCT test, EyeFM arm (CFP + OCT) versus Unassisted arm (CFP + OCT) on Time taken

*No estimate mapped.*

### E41 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Correct diagnosis rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E41_text | main | text | unadjusted comparison of means | 334 | 75.4 |  | 334 | 92.2 |  |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 6 ✓ “the correct diagnosis rate was significantly higher in the intervention group (92.2% (95% CI: 89.8–94.6%), n = 334) compared to the control group (75.4% (95% CI: 71.1–79.8%, n = 334), P < 0.001)” |  |

*Why est_E41_text is the main estimate:* Reported in text as main result

### E42 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Correct diagnosis rate, for sex

*No estimate mapped.*

### E43 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Correct diagnosis rate, for age

*No estimate mapped.*

### E44 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Correct diagnosis rate, for participants with combined diseases

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E44_text | main | text | unadjusted comparison |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.021 |  |  |  | p. 6 ✓ “the intervention group showed a higher correct diagnosis rate for participants with combined diseases (16/22 for the intervention group versus 7/19 for the control group, P = 0.021).” |  |

*Why est_E44_text is the main estimate:* Reported in text as main result

### E45 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Correct referral rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E45_text | main | text | unadjusted comparison of means | 334 | 80.5 |  | 334 | 92.2 |  |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 6 ✓ “the correct referral rate showed the same trend (92.2% (95% CI: 89.8–94.6%, n = 334) versus 80.5% (95% CI: 76.7–84.4%, n = 334), P < 0.001)” |  |

*Why est_E45_text is the main estimate:* Reported in text as main result

### E46 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Diagnosis sensitivity, for DR

*No estimate mapped.*

### E47 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Diagnosis sensitivity, for GLA

*No estimate mapped.*

### E48 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Diagnosis sensitivity, for AMD

*No estimate mapped.*

### E49 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Diagnosis sensitivity, for MMD

*No estimate mapped.*

### E50 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Diagnosis sensitivity, for DME

*No estimate mapped.*

### E51 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Diagnosis sensitivity, for EM

*No estimate mapped.*

### E52 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Diagnosis sensitivity, for MH

*No estimate mapped.*

### E53 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Standardization score of reports

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E53_text | main | text | unadjusted comparison of means | 334 | 33.0 |  | 334 | 37.0 |  |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 6 ✓ “the standardization score of reports was significantly higher in the intervention group compared to the control group (37 (IQR 33–40), n = 334 versus 33 (IQR 27.25–40), n = 334, P < 0.001)” |  |

*Why est_E53_text is the main estimate:* Reported in text as main result

### E54 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Completeness, for Examination suggestion

*No estimate mapped.*

### E55 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Completeness, for Management suggestion

*No estimate mapped.*

### E56 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Correctness, for Examination suggestion

*No estimate mapped.*

### E57 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Correctness, for Management suggestion

*No estimate mapped.*

### E58 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Necessity, for Examination suggestion

*No estimate mapped.*

### E59 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Necessity, for Management suggestion

*No estimate mapped.*

### E60 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Safety, for Examination suggestion

*No estimate mapped.*

### E61 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Safety, for Management suggestion

*No estimate mapped.*

### E62 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Patient satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E62_text | main | text | unadjusted comparison |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.911 |  |  |  | p. 6 ✓ “Participants in the intervention and control groups expressed similar satisfaction regarding the screening experience (P = 0.911).” |  |

*Why est_E62_text is the main estimate:* Reported in text as main result

### E63 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Compliance with self-management suggestions, at 2-week follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E63_text | main | text | unadjusted comparison of means | 173 | 49.1 |  | 167 | 70.1 |  |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 6 ✓ “Participants in the intervention group showed significantly higher compliance with self-management suggestions compared to the control group (70.1% (95% CI: 63.6–76.5%, n = 167) versus 49.1% (95% CI: 41.7–56.5%, n = 173), P < 0.001)” |  |

*Why est_E63_text is the main estimate:* Reported in text as main result

### E64 — In Randomized Controlled Trial for fundus disease screening, Intervention group versus Control group on Compliance with referral suggestion, at 2-week follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E64_text | main | text | unadjusted comparison of means | 173 | 20.2 |  | 167 | 37.7 |  |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 6 ✓ “as well as higher compliance with referral suggestion (37.7% (95% CI: 30.2–45.3%, n = 167) versus 20.2% (95% CI: 13.6–26.8%, n = 173), P < 0.001)” |  |

*Why est_E64_text is the main estimate:* Reported in text as main result

### E65 — In Vision question answering comparison, EyeFM model versus Ophthalmologists on Summed rating

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E65_text | main | text | unadjusted comparison of means | 1200 | 13.0 |  | 300 | 15.0 |  |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 3 ✓ “EyeFM-generated answers scored higher summed rating (15 (interquartile range (IQR) 12–15), n = 300 versus 13 (IQR 11–15), n = 1200; P < 0.001)” |  |

*Why est_E65_text is the main estimate:* Reported in text as main result

### E66 — In Vision question answering comparison, EyeFM model versus Ophthalmologists on Empathy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E66_text | main | text | unadjusted comparison of means |  | 4.0 |  |  | 5.0 |  |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 3 ✓ “owing to higher empathy (5 (IQR 5–5) versus 4 (IQR 3–5), P < 0.001)” |  |

*Why est_E66_text is the main estimate:* Reported in text as main result

### E67 — In Vision question answering comparison, EyeFM model versus Ophthalmologists on Quality

*No estimate mapped.*

### E68 — In Vision question answering comparison, EyeFM model versus Ophthalmologists on Potential harm

*No estimate mapped.*

### Estimands without a number

- E1: The bar chart in Fig 3 does not print numbers for this subgroup.
- E2: The bar chart in Fig 3 does not print numbers for this subgroup.
- E3: The bar chart in Fig 3 does not print numbers for this subgroup.
- E4: The bar chart in Fig 3 does not print numbers for this subgroup.
- E5: The bar chart in Fig 3 does not print numbers for this subgroup.
- E6: The bar chart in Fig 3 does not print numbers for this subgroup.
- E8: The bar chart in Fig 3 does not print numbers for this subgroup.
- E9: The bar chart in Fig 3 does not print numbers for this subgroup.
- E10: The bar chart in Fig 3 does not print numbers for this subgroup.
- E11: The bar chart in Fig 3 does not print numbers for this subgroup.
- E12: The bar chart in Fig 3 does not print numbers for this subgroup.
- E13: The bar chart in Fig 3 does not print numbers for this subgroup.
- E14: The bar chart in Fig 3 does not print numbers for this subgroup.
- E15: The bar chart in Fig 3 does not print numbers for this subgroup.
- E17: The text qualitatively states lower sensitivity compared to OCT directly without printing a number.
- E18: The text only implicitly mentions the comparison without reporting numbers.
- E20: The bar chart in Fig 3a prints no numbers for time taken on this task.
- E21: The bar chart in Fig 3a prints no numbers for time taken on this task.
- E22: The text directs readers to Supplementary Table 9 for accuracy results in the rare disease test.
- E23: Fig 3b provides stacked bars without total summed rating scores explicitly printed.
- E25: Fig 3b shows stacked bars without numbers printed for factual errors.
- E26: Fig 3b shows stacked bars without numbers printed for potential harm.
- E27: Fig 3b shows stacked bars without numbers printed for incomplete information.
- E28: Fig 3b shows stacked bars without numbers printed for unrelated information.
- E29: The transcription of Fig 4 contains percentages and counts in a flat list without labels for subgroups and arms, preventing reliable assignment.
- E30: The transcription of Fig 4 contains percentages and counts in a flat list without labels for subgroups and arms, preventing reliable assignment.
- E31: The transcription of Fig 4 contains percentages and counts in a flat list without labels for subgroups and arms, preventing reliable assignment.
- E32: Decreased time consumption results are provided in Supplementary Table 14.
- E33: The transcription of Fig 4 contains percentages and counts in a flat list without labels for subgroups and arms, preventing reliable assignment.
- E34: The transcription of Fig 4 contains percentages and counts in a flat list without labels for subgroups and arms, preventing reliable assignment.
- E35: The transcription of Fig 4 contains percentages and counts in a flat list without labels for subgroups and arms, preventing reliable assignment.
- E36: Decreased time consumption results are provided in Supplementary Table 14.
- E40: Decreased time consumption results are provided in Supplementary Table 14.
- E42: Subgroup analysis results are provided in Supplementary Table 19.
- E43: Subgroup analysis results are provided in Supplementary Table 19.
- E46: The chart in Fig 5b prints no sensitivity numbers; only sample sizes are transcribed.
- E47: The chart in Fig 5b prints no sensitivity numbers; only sample sizes are transcribed.
- E48: The chart in Fig 5b prints no sensitivity numbers; only sample sizes are transcribed.
- E49: The chart in Fig 5b prints no sensitivity numbers; only sample sizes are transcribed.
- E50: The chart in Fig 5b prints no sensitivity numbers; only sample sizes are transcribed.
- E51: The chart in Fig 5b prints no sensitivity numbers; only sample sizes are transcribed.
- E52: The chart in Fig 5b prints no sensitivity numbers; only sample sizes are transcribed.
- E54: Fig 5d bars present Detailed scores but do not print actual numbers for Completeness.
- E55: Fig 5d bars present Detailed scores but do not print actual numbers for Completeness.
- E56: Fig 5d bars present Detailed scores but do not print actual numbers for Correctness.
- E57: Fig 5d bars present Detailed scores but do not print actual numbers for Correctness.
- E58: Fig 5d bars present Detailed scores but do not print actual numbers for Necessity.
- E59: Fig 5d bars present Detailed scores but do not print actual numbers for Necessity.
- E60: Fig 5d bars present Detailed scores but do not print actual numbers for Safety.
- E61: Fig 5d bars present Detailed scores but do not print actual numbers for Safety.
- E67: Results point to Supplementary Fig 1 without numbers given.
- E68: Results point to Supplementary Fig 1 without numbers given.

### Effect estimates in the exhibits that belong to no estimand

- text, p. 8: correct diagnosis rate for referable macular degeneration diseases, intervention vs control group (T8 RCT)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "field_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 13 ✓) |
| experimental_design | "across_person" (p. 13 ✓) |
| unit_of_analysis | "individual" (p. 13 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | 2025 (p. 13 ✓) |
| period_start_month | 1 |
| period_end_year | 2025 (p. 13 ✓) |
| period_end_month | 3 |
| sample_size | 668 (p. 5 ✓) |
| preregistered | "yes" (p. 11 ✓) |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The paper includes multiple validation tasks (retrospective, reader studies, real-world pilot tests, and a main RCT). The study-level fields are populated based on the main field RCT evaluating the clinical utility." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Multicountry reader study - Single-modality disease detection" |
| task_label | "classification_detection" (p. 12 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "Denmark", "Equatorial Guinea", "India", "Malaysia"] (p. 8 ✓) |
| n_arm | 32 (p. 12 ✓) |
| arm_description | "Ophthalmologists performing alone without copilot" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "EyeFM aided (original)" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "Denmark", "Equatorial Guinea", "India", "Malaysia"] (p. 8 ✓) |
| n_arm | 32 (p. 12 ✓) |
| arm_description | "Ophthalmologists assisted by the original version of EyeFM copilot" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "EyeFM original version" (p. 11 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "EyeFM aided (human-in-the-loop)" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "Denmark", "Equatorial Guinea", "India", "Malaysia"] (p. 8 ✓) |
| n_arm | 32 (p. 12 ✓) |
| arm_description | "Ophthalmologists assisted by the human-in-the-loop version of EyeFM copilot" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "EyeFM human-in-the-loop version" (p. 11 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Multicountry reader study - Cross-modality DME detection" |
| task_label | "classification_detection" (p. 12 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "No AI (CFP)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "Denmark", "Equatorial Guinea", "India", "Malaysia"] (p. 8 ✓) |
| n_arm | 32 (p. 12 ✓) |
| arm_description | "Ophthalmologists reading CFP alone without copilot" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "OCT directly" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 5 ✓) |
| sample_population | "ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "Denmark", "Equatorial Guinea", "India", "Malaysia"] (p. 8 ✓) |
| n_arm | 32 (p. 12 ✓) |
| arm_description | "Ophthalmologists reading OCT directly" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "CFP + EyeFM" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "Denmark", "Equatorial Guinea", "India", "Malaysia"] (p. 8 ✓) |
| n_arm | 32 (p. 12 ✓) |
| arm_description | "Ophthalmologists reading CFP with EyeFM copilot" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Reader study for rare disease diagnosis" |
| task_label | "classification_detection" (p. 12 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | null |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Without copilot" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | 6 (p. 12 ✓) |
| arm_description | "Ophthalmologists without EyeFM copilot" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "With EyeFM copilot" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | 6 (p. 12 ✓) |
| arm_description | "Ophthalmologists with EyeFM copilot" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 12 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Reader study for image report writing" |
| task_label | "writing" (p. 12 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | null |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Unaided" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 12 ✓) |
| sample_population | "ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | 12 (p. 12 ✓) |
| arm_description | "Ophthalmologists writing reports unaided" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "EyeFM aided" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | 12 (p. 12 ✓) |
| arm_description | "Ophthalmologists writing reports with EyeFM copilot" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Real-world study - Primary care center CFP test" |
| task_label | "classification_detection" (p. 12 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "co_present" (p. 6 ✓) |
| task_notes | null |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Unassisted arm (Jan.)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 12 ✓) |
| sample_population | "junior primary care provider" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | 77 (p. 6 ✓) |
| arm_description | "Primary care provider evaluating patients without AI assistance in January" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "EyeFM arm (Feb.)" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "junior primary care provider" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | 60 (p. 6 ✓) |
| arm_description | "Primary care provider evaluating patients with EyeFM assistance in February" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 12 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "Real-world study - Tertiary care center CFP test" |
| task_label | "classification_detection" (p. 12 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "co_present" (p. 6 ✓) |
| task_notes | null |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Unassisted arm (CFP only)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 5 ✓) |
| sample_population | "junior ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | 308 (p. 6 ✓) |
| arm_description | "Junior ophthalmologists evaluating CFP patients without AI in January" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "EyeFM arm (CFP only)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "junior ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | 196 (p. 6 ✓) |
| arm_description | "Junior ophthalmologists evaluating CFP patients with EyeFM in February" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 12 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
| task_name | "Real-world study - Tertiary care center CFP + OCT test" |
| task_label | "classification_detection" (p. 12 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "co_present" (p. 6 ✓) |
| task_notes | null |

**Arm C8**

| field | value |
|---|---|
| arm_id | "C8" |
| arm_label | "Unassisted arm (CFP + OCT)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 5 ✓) |
| sample_population | "junior ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | 205 (p. 5 ✓) |
| arm_description | "Junior ophthalmologists evaluating CFP and OCT patients without AI in January" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "EyeFM arm (CFP + OCT)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "junior ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | 133 (p. 5 ✓) |
| arm_description | "Junior ophthalmologists evaluating CFP and OCT patients with EyeFM in February" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 12 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T8

| field | value |
|---|---|
| task_id | "T8" |
| task_name | "Double-masked RCT for fundus disease screening" |
| task_label | "classification_detection" (p. 13 ✓) |
| soc_major_group | "29" (p. 13 ✓) |
| task_structure | "closed" (p. 13 ✓) |
| task_embodiment | "co_present" (p. 13 ✓) |
| task_notes | null |

**Arm C9**

| field | value |
|---|---|
| arm_id | "C9" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "ophthalmologists" (p. 13 ✓) |
| sample_population_type | "professionals_in_domain" (p. 13 ✓) |
| sample_expertise | "expert" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["China"] (p. 13 ✓) |
| n_arm | 334 (p. 2 ✓) |
| arm_description | "Standard fundus disease screening from ophthalmologists without EyeFM" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T9**

| field | value |
|---|---|
| arm_id | "T9" |
| arm_label | "Intervention group" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "ophthalmologists" (p. 13 ✓) |
| sample_population_type | "professionals_in_domain" (p. 13 ✓) |
| sample_expertise | "expert" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["China"] (p. 13 ✓) |
| n_arm | 334 (p. 2 ✓) |
| arm_description | "Fundus disease screening from ophthalmologists using EyeFM copilot" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 13 ✓) |
| ai_role | "ai_advice" (p. 13 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

### Task T9

| field | value |
|---|---|
| task_id | "T9" |
| task_name | "Vision question answering" |
| task_label | "problem_solving_reasoning" (p. 12 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | null |

**Arm C10**

| field | value |
|---|---|
| arm_id | "C10" |
| arm_label | "Ophthalmologists" |
| is_baseline | true |
| control_type | "expert_benchmark" (p. 12 ✓) |
| sample_population | "Two junior ophthalmologists and two senior ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["online, unspecified"] (p. 12 ✓) |
| n_arm | 4 (p. 12 ✓) |
| arm_description | "Ophthalmologists performing VQA without AI" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 19 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T10**

| field | value |
|---|---|
| arm_id | "T10" |
| arm_label | "EyeFM model" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "EyeFM" (p. 19 ✓) |
| sample_population_type | "other" [proposed: AI Model] (p. 19 ✓) |
| sample_expertise | "not_applicable" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 19 ✓) |
| countries | ["online, unspecified"] (p. 19 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Answers generated by the EyeFM model autonomously" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 19 ✓) |
| ai_role | "ai_only" (p. 19 ✓) |
| is_agentic | false (p. 19 ✓) |
| ai_measure | "experimental_access" (p. 19 ✓) |

## The assembled record and its checks

9 task(s), 20 arm(s), 32 result row(s) (16 reference-arm rows, 32 marked main). Quotes found: 342/342.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | T1 |  | Sensitivity | glaucoma |  | reference | ✓ |  | 65.0 |  |  |  |  | text |
| T1 | T2 | T1 | Sensitivity | glaucoma |  | main | ✓ |  | 76.5 |  |  |  | <0.001 | text |
| T2 | C2 |  | Sensitivity | ciDME |  | reference | ✓ | 1920 | 45.3 |  |  |  |  | text |
| T2 | T3 | C2 | Sensitivity | ciDME |  | main | ✓ | 1920 | 59.0 |  |  |  | <0.001 | text |
| T2 | C2 |  | Specificity | ciDME |  | reference | ✓ |  | 90.5 |  |  |  |  | text |
| T2 | T3 | C2 | Specificity | ciDME |  | main | ✓ |  | 94.3 |  |  |  | <0.001 | text |
| T4 | C5 |  | Time taken | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T5 | C5 | Time taken | full sample |  | main | ✓ |  |  |  | 63.3 |  |  | text |
| T7 | C8 |  | Diagnosis accuracy | Referable DR |  | reference | ✓ | 205 | 91.7 |  |  |  |  | text |
| T7 | T8 | C8 | Diagnosis accuracy | Referable DR |  | main | ✓ | 133 | 97.7 |  |  |  | 0.022 | text |
| T7 | C8 |  | Diagnosis accuracy | Glaucoma |  | reference | ✓ |  | 92.7 |  |  |  |  | text |
| T7 | T8 | C8 | Diagnosis accuracy | Glaucoma |  | main | ✓ |  | 97.7 |  |  |  | 0.043 | text |
| T7 | C8 |  | Diagnosis accuracy | AMD |  | reference | ✓ |  | 93.7 |  |  |  |  | text |
| T7 | T8 | C8 | Diagnosis accuracy | AMD |  | main | ✓ |  | 98.5 |  |  |  | 0.035 | text |
| T8 | C9 |  | Correct diagnosis rate | full sample |  | reference | ✓ | 334 | 75.4 |  |  |  |  | text |
| T8 | T9 | C9 | Correct diagnosis rate | full sample |  | main | ✓ | 334 | 92.2 |  |  |  | <0.001 | text |
| T8 | C9 |  | Correct diagnosis rate | participants with combined diseases |  | reference | ✓ |  |  |  |  |  |  | text |
| T8 | T9 | C9 | Correct diagnosis rate | participants with combined diseases |  | main | ✓ |  |  |  |  |  | 0.021 | text |
| T8 | C9 |  | Correct referral rate | full sample |  | reference | ✓ | 334 | 80.5 |  |  |  |  | text |
| T8 | T9 | C9 | Correct referral rate | full sample |  | main | ✓ | 334 | 92.2 |  |  |  | <0.001 | text |
| T8 | C9 |  | Standardization score of reports | full sample |  | reference | ✓ | 334 | 33.0 |  |  |  |  | text |
| T8 | T9 | C9 | Standardization score of reports | full sample |  | main | ✓ | 334 | 37.0 |  |  |  | <0.001 | text |
| T8 | C9 |  | Patient satisfaction | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T8 | T9 | C9 | Patient satisfaction | full sample |  | main | ✓ |  |  |  |  |  | 0.911 | text |
| T8 | C9 |  | Compliance with self-management suggestions | full sample | 2-week follow-up | reference | ✓ | 173 | 49.1 |  |  |  |  | text |
| T8 | T9 | C9 | Compliance with self-management suggestions | full sample | 2-week follow-up | main | ✓ | 167 | 70.1 |  |  |  | <0.001 | text |
| T8 | C9 |  | Compliance with referral suggestion | full sample | 2-week follow-up | reference | ✓ | 173 | 20.2 |  |  |  |  | text |
| T8 | T9 | C9 | Compliance with referral suggestion | full sample | 2-week follow-up | main | ✓ | 167 | 37.7 |  |  |  | <0.001 | text |
| T9 | C10 |  | Summed rating | full sample |  | reference | ✓ | 1200 | 13.0 |  |  |  |  | text |
| T9 | T10 | C10 | Summed rating | full sample |  | main | ✓ | 300 | 15.0 |  |  |  | <0.001 | text |
| T9 | C10 |  | Empathy | full sample |  | reference | ✓ |  | 4.0 |  |  |  |  | text |
| T9 | T10 | C10 | Empathy | full sample |  | main | ✓ |  | 5.0 |  |  |  | <0.001 | text |

### Checks: 3 failing, 4 warnings

- **fail** `tasks[2].arms[0].n_arm` number_not_in_quote: n_arm = 6 does not appear in its quote
- **fail** `tasks[2].arms[1].n_arm` number_not_in_quote: n_arm = 6 does not appear in its quote
- **fail** `tasks[8].arms[0].n_arm` number_not_in_quote: n_arm = 4 does not appear in its quote
- **warn** `tasks[1].results[0]` n_exceeds_arm: n 1920 exceeds the arm's n_arm 32
- **warn** `tasks[1].results[1]` n_exceeds_arm: n 1920 exceeds the arm's n_arm 32
- **warn** `tasks[8].results[0]` n_exceeds_arm: n 1200 exceeds the arm's n_arm 4
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C3 on O_Spec

## Stability across runs (primary vs r2)

- tasks: 8 of 9 aligned (8 in r2); arms 18 of 20; outcomes 23 of 23
- estimands: 63 in both runs, 5 only here, 10 only in r2
- estimates: 0 stable, 8 with a differing field, 8 without a counterpart in r2, 13 extra in r2
- design cells equal: study 13/14, tasks 32/32, arms 127/128
- design cells over 0 runs and the primary: 201 agree, 7 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[1]`: estimate est_E7_text: run r2 gives ci_low=72.5, ci_high=80.6
- `tasks[1].results[1]`: estimate est_E16_text: run r2 gives n_obs=3840
- `tasks[3].results[1]`: estimate est_E24_text: run r2 gives effect_value=-63.3, ci_low=-88.6, ci_high=-37.9
- `tasks[6].results[1]`: estimate est_E37_text: run r2 gives n_obs=338
- `tasks[6].results[3]`: estimate est_E38_text: run r2 gives n_ref=205, n_treat=133, n_obs=338
- `tasks[6].results[5]`: estimate est_E39_text: run r2 gives n_ref=205, n_treat=133, n_obs=338
- `tasks[8].results[1]`: estimate est_E65_text: run r2 gives mean_ref=13, mean_treat=15, n_obs=1500
- `tasks[8].results[3]`: estimate est_E66_text: run r2 gives mean_ref=4, mean_treat=5
- `tasks`: 9 tasks in the primary run, 8 in run r2
- `study.sample_size`: 668 by 2 of 3 readings; also 684 (1)
- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('productivity',) (1)
- `tasks[1].arms[1].control_type`: 'placebo_tool' by 2 of 3 readings; also other (1)
- `tasks[8].arms[1].sample_population_type`: 'other' by 2 of 3 readings; also None (1)
- `tasks[8].arms[1].sample_expertise`: 'not_applicable' by 2 of 3 readings; also None (1)
- `tasks[8].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also None (1)
