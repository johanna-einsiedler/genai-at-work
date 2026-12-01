# Split extraction, a trial — An eyecare foundation model for clinical assistance: a randomized controlled trial (1e7f5b284602)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 124,061 input and 98,546 output tokens, about $1.43. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | VQA head-to-head comparison | Head-to-head comparison of vision question answering (VQA) between EyeFM and ophthalmologists. | Two junior ophthalmologists and two senior ophthalmologists | p. 12 ✓ “The VQA task consists of 15 questions designed according to previous studies, including disease definitions, etiology, visual impact, prevention measures, further examinations, treatment options, prognosis, complications and post-test instructions” |
| T2 | Multicountry reader study for vision-threatening eye disease screening | Ophthalmologists evaluated CFPs to screen for referable diabetic retinopathy, glaucoma suspect, and AMD suspect. | 32 ophthalmologists from six countries | p. 12 ✓ “Task 1 is to conduct vision-threatening eye disease screening (including referable diabetic retinopathy, glaucoma suspect and AMD suspect) for each CFP” |
| T3 | Multicountry reader study for cross-modality detection of DME | Ophthalmologists detected diabetic macular edema (ciDME) from CFPs, which typically requires OCT. | 32 ophthalmologists from six countries | p. 12 ✓ “task 2 is for detection of DME base on CFP with paired OCT.” |
| T4 | Reader study for rare disease diagnosis | Ophthalmologists provided the top two possible diagnoses for rare eye diseases. | six ophthalmologists | p. 12 ✓ “Reader study for rare disease was conducted in PUMCH and SSPH, inviting six ophthalmologists (three junior and three senior) to give diagnoses with or without EyeFM copilot.” |
| T5 | Reader study for image report writing | Ophthalmologists wrote FFA reports with or without the assistance of EyeFM. | 12 ophthalmologists | p. 12 ✓ “The reader study for image report invited 12 ophthalmologists (six junior and six senior) from seven Chinese centers ... to write FFA reports.” |
| T6 | Real-world study at primary care center | A junior primary care provider screened patients for vision-threatening eye diseases using CFPs. | One junior primary care provider and patients with known diabetes | p. 6 ✓ “participants at primary care center undergoing CFP examination for vision-threatening eye disease screening by a junior PCP” |
| T7 | Real-world study at tertiary care center (CFP only) | Junior ophthalmologists screened patients using only CFPs. | three junior ophthalmologists and patients with known diabetes | p. 6 ✓ “participants at tertiary care center receiving CFP examination by junior ophthalmologists.” |
| T8 | Real-world study at tertiary care center (CFP and OCT) | Junior ophthalmologists screened patients using both CFPs and OCT. | three junior ophthalmologists and patients with known diabetes | p. 6 ✓ “participants at tertiary care center undergoing both CFP and OCT examination by junior ophthalmologists.” |
| T9 | Double-masked RCT for fundus disease screening | Ophthalmologists performed fundus disease screening and management among a high-risk population in a randomized controlled trial. | 668 participants and 16 ophthalmologists | p. 6 ✓ “conducted a double-masked RCT in the scenario of fundus disease screening among a high-risk population.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Ophthalmologists alone | invited to participate in the head-to-head comparison with EyeFM. | Two junior ophthalmologists and two senior ophthalmologists | 4 | p. 12 ✓ “Two junior ophthalmologists and two senior ophthalmologists were invited” | p. 12 ✓ “Two junior ophthalmologists and two senior ophthalmologists were invited to participate in the head-to-head comparison with EyeFM.” |
| T1 | T1 |  |  | EyeFM | EyeFM-generated answers | EyeFM model |  |  | p. 3 ✓ “EyeFM-generated answers scored higher summed rating” |
| C2 | T2 | yes | no_ai_concurrent | Without copilot | performing alone | ophthalmologists |  |  | p. 3 ✓ “Compared to performing alone, ophthalmologists with EyeFM copilot showed a significant increase in sensitivity” |
| T2 | T2 |  |  | EyeFM copilot | ophthalmologists with EyeFM copilot | ophthalmologists |  |  | p. 3 ✓ “ophthalmologists with EyeFM copilot showed a significant increase in sensitivity” |
| T3 | T2 |  |  | EyeFM human-in-the-loop | copiloted by the human-in-the-loop version of EyeFM | ophthalmologists |  |  | p. 3 ✓ “ophthalmologists were copiloted by the human-in-the-loop version of EyeFM compared to the original version.” |
| C3 | T3 | yes | no_ai_concurrent | CFP alone | ophthalmologists alone | ophthalmologists |  |  | p. 3 ✓ “Compared to ophthalmologists alone (45.3% (95% CI: 43.0–47.5%), n = 1,920), ophthalmologists with EyeFM copilot showed increased sensitivity” |
| C4 | T3 | yes | no_ai_concurrent | OCT alone | reading OCT directly | ophthalmologists |  |  | p. 5 ✓ “Although this sensitivity was still lower than reading OCT directly, ophthalmologists reading CFP with EyeFM copilot showed higher specificity” |
| T4 | T3 |  |  | CFP with EyeFM | reading CFP with EyeFM copilot | ophthalmologists |  |  | p. 5 ✓ “ophthalmologists reading CFP with EyeFM copilot showed higher specificity” |
| C5 | T4 | yes | no_ai_concurrent | Without copilot | ophthalmologists without copilot | ophthalmologists |  |  | p. 5 ✓ “increased accuracy in rare disease diagnosis test when compared to ophthalmologists without copilot” |
| T5 | T4 |  |  | With EyeFM copilot | diagnoses with EyeFM copilot | ophthalmologists |  |  | p. 12 ✓ “inviting six ophthalmologists (three junior and three senior) to give diagnoses with or without EyeFM copilot.” |
| C6 | T5 | yes | no_ai_concurrent | Unaided | left unaided | ophthalmologists |  |  | p. 12 ✓ “the other 20 were left unaided.” |
| T6 | T5 |  |  | EyeFM-aided | provided with EyeFM-generated reports as facilitation | ophthalmologists |  |  | p. 12 ✓ “20 were randomly chosen to be provided with EyeFM-generated reports as facilitation” |
| C7 | T6, T7, T8 | yes | no_ai_prior | Unassisted arm | receiving diagnosis by junior eyecare providers alone | Participants evaluated from 1 January to 31 January 2024 |  |  | p. 12 ✓ “Participants evaluated from 1 January to 31 January 2024 (the first month of the study period) were included in the unassisted arm, receiving diagnosis by junior eyecare providers alone” |
| T7 | T6, T7, T8 |  |  | EyeFM arm | receiving diagnosis by junior eyecare providers with EyeFM copilot | Participants evaluated from 1 February to 29 February 2024 |  |  | p. 12 ✓ “Participants evaluated from 1 February to 29 February 2024 (the later month of the study period) were included in the EyeFM arm, receiving diagnosis by junior eyecare providers with EyeFM copilot.” |
| C8 | T9 | yes | no_ai_concurrent | Control group | standard screening by ophthalmologists alone | participants | 334 | p. 2 ✓ “Number of participants 334” | p. 13 ✓ “the control group (standard screening by ophthalmologists alone)” |
| T8 | T9 |  |  | Intervention group | perform screening with EyeFM copilot | participants | 334 | p. 2 ✓ “Number of participants 334” | p. 13 ✓ “the intervention group (perform screening with EyeFM copilot)” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_VQA_sum | summed rating | points | up | performance | rating | productivity_quality | output | summed rating ... owing to higher empathy ..., and similar quality and potential harm | p. 3 ✓ “EyeFM-generated answers scored higher summed rating” |
| O_VQA_emp | empathy | points | up | performance | rating | productivity_quality | output | Evaluation utilized five-class Likert scales on quality, empathy and potential harm. | p. 12 ✓ “Evaluation utilized five-class Likert scales on quality, empathy and potential harm.” |
| O_VQA_qual | quality | points | up | performance | rating | productivity_quality | output | Evaluation utilized five-class Likert scales on quality, empathy and potential harm. | p. 3 ✓ “similar quality and potential harm” |
| O_VQA_harm | potential harm | points | down | performance | rating | productivity_quality | output | Evaluation utilized five-class Likert scales on quality, empathy and potential harm. | p. 12 ✓ “The grading was anchored to four axes: the extent of unrelated information, factual errors, incomplete information and potential harm.” |
| O_Sens | sensitivity | proportion | up | performance | pass_rate | productivity_quality | worker | performance of ophthalmologists was analyzed at eye level for sensitivity, specificity and accuracy | p. 13 ✓ “performance of ophthalmologists was analyzed at eye level for sensitivity, specificity and accuracy” |
| O_Spec | specificity | proportion | up | performance | pass_rate | productivity_quality | worker | performance of ophthalmologists was analyzed at eye level for sensitivity, specificity and accuracy | p. 3 ✓ “with no significant difference in specificity” |
| O_Time | Time taken | seconds | down | performance | duration | productivity_time | worker | Time taken for each ophthalmologist to assess each eye | p. 5 ✓ “Time taken for each ophthalmologist to assess each eye” |
| O_Acc_Rare | accuracy | proportion | up | performance | pass_rate | productivity_quality | worker | Top-N (N = 1, 2, 5) accuracy was diagnosed as the proportion of correct diagnosis across all cases | p. 12 ✓ “Top-N (N = 1, 2, 5) accuracy was diagnosed as the proportion of correct diagnosis across all cases” |
| O_Rep_Sum | summed rating | points | up | performance | rating | productivity_quality | worker | image reports written by ophthalmologists with EyeFM copilot showed higher summed rating | p. 5 ✓ “image reports written by ophthalmologists with EyeFM copilot showed higher summed rating” |
| O_Rep_Fac | factual errors | points | down | performance | rating | productivity_quality | output | The grading was anchored to four axes: the extent of unrelated information, factual errors, incomplete information and potential harm. | p. 5 ✓ “Quality of image reports was measured in four axes as shown in the x axis, and each axis was graded into three classes.” |
| O_Rep_Inc | incomplete information | points | down | performance | rating | productivity_quality | output | The grading was anchored to four axes: the extent of unrelated information, factual errors, incomplete information and potential harm. | p. 12 ✓ “Each axis was graded into three classes (‘no’ , 3 points; ‘yes with little clinical significance’ , 2 points; and ‘yes with important clinical significance’ , 1 point).” |
| O_Rep_Unr | unrelated information | points | down | performance | rating | productivity_quality | output | The grading was anchored to four axes: the extent of unrelated information, factual errors, incomplete information and potential harm. | p. 12 ✓ “The grading was anchored to four axes: the extent of unrelated information, factual errors, incomplete information and potential harm.” |
| O_Rep_Harm | potential harm | points | down | performance | rating | productivity_quality | output | The grading was anchored to four axes: the extent of unrelated information, factual errors, incomplete information and potential harm. | p. 12 ✓ “The grading was anchored to four axes: the extent of unrelated information, factual errors, incomplete information and potential harm.” |
| O_Rep_Time | Time taken | seconds | down | performance | duration | productivity_time | worker | Time taken for each ophthalmologist to write each report | p. 5 ✓ “Time taken for each ophthalmologist to write each report” |
| O_RW_Sens | sensitivity | proportion | up | performance | pass_rate | productivity_quality | worker | sensitivity for common eye diseases was higher in the EyeFM arm than in the unassisted arm | p. 5 ✓ “sensitivity for common eye diseases was higher in the EyeFM arm than in the unassisted arm” |
| O_RW_Acc | diagnosis accuracy | proportion | up | performance | pass_rate | productivity_quality | worker | had higher diagnosis accuracy for all three diseases when compared to those in the unassisted arm | p. 5 ✓ “had higher diagnosis accuracy for all three diseases when compared to those in the unassisted arm” |
| O_RW_Time | time consumption | seconds | down | performance | duration | productivity_time | worker | Decreased time consumption was found in both conditions | p. 5 ✓ “Decreased time consumption was found in both conditions” |
| O_RCT_Diag | correct diagnosis rate | proportion | up | performance | pass_rate | productivity_quality | worker | Primary endpoint 1 was the correct diagnosis rate, defined as the rate of participants having correct diagnosis for all seven major eye diseases among all participants. | p. 13 ✓ “Primary endpoint 1 was the correct diagnosis rate, defined as the rate of participants having correct diagnosis for all seven major eye diseases among all participants.” |
| O_RCT_Ref | correct referral rate | proportion | up | performance | pass_rate | productivity_quality | worker | Primary endpoint 2 was the correct referral rate. | p. 13 ✓ “Primary endpoint 2 was the correct referral rate.” |
| O_RCT_Sens | diagnosis sensitivity | proportion | up | performance | pass_rate | productivity_quality | worker | Detailed diagnosis sensitivity for the seven major eye diseases among all participants in the control and intervention groups. | p. 7 ✓ “Detailed diagnosis sensitivity for the seven major eye diseases among all participants in the control and intervention groups.” |
| O_RCT_Score | standardization score of reports | points | up | performance | rating | productivity_quality | worker | the standardization score of reports was significantly higher in the intervention group compared to the control group | p. 6 ✓ “the standardization score of reports was significantly higher in the intervention group compared to the control group” |
| O_RCT_Comp | completeness | points | up | performance | rating | productivity_quality | worker | Five-class Likert scales with four axes focusing on completeness, correctness, necessity and safety were utilized | p. 13 ✓ “Five-class Likert scales with four axes focusing on completeness, correctness, necessity and safety were utilized” |
| O_RCT_Corr | correctness | points | up | performance | rating | productivity_quality | worker | Five-class Likert scales with four axes focusing on completeness, correctness, necessity and safety were utilized | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| O_RCT_Nec | necessity | points | up | performance | rating | productivity_quality | worker | Detailed scores for each axis of the two parts of the report. Four axes, including completeness, correctness, necessity and safety, were graded | p. 7 ✓ “Detailed scores for each axis of the two parts of the report. Four axes, including completeness, correctness, necessity and safety, were graded” |
| O_RCT_Saf | safety | points | up | performance | rating | productivity_quality | worker | Four axes, including completeness, correctness, necessity and safety, were graded for each part of the report, and each axis was graded in a five-class Likert scale. | p. 7 ✓ “Four axes, including completeness, correctness, necessity and safety, were graded for each part of the report, and each axis was graded in a five-class Likert scale.” |
| O_RCT_Sat | satisfaction | scale | up | subjective |  | secondary_outcome | recipient | Secondary outcome 2 was patient satisfaction with the screening experience, self-reported on a five-class Likert scale. | p. 13 ✓ “Secondary outcome 2 was patient satisfaction with the screening experience, self-reported on a five-class Likert scale.” |
| O_RCT_Compl_Man | compliance with self-management | proportion | up | behaviour |  | other | recipient | self-reported compliance with (1) referral and (2) self-management. | p. 13 ✓ “self-reported compliance with (1) referral and (2) self-management.” |
| O_RCT_Compl_Ref | compliance with referral | proportion | up | behaviour |  | other | recipient | self-reported compliance with (1) referral and (2) self-management. | p. 6 ✓ “higher compliance with referral suggestion” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | T1 | T1 vs C | O_VQA_sum | full sample |  | ai_vs_no_ai |  |  | In VQA head-to-head comparison, EyeFM versus Ophthalmologists alone on summed rating | p. 3 ✓ “In the head-to-head comparison for 300 pairs of VQA with ophthalmologists, EyeFM-generated answers scored higher summed rating” |
| E1_2 | T1 | T1 vs C | O_VQA_emp | full sample |  | ai_vs_no_ai |  |  | In VQA head-to-head comparison, EyeFM versus Ophthalmologists alone on empathy | p. 3 ✓ “scored higher summed rating ... owing to higher empathy ..., and similar quality and potential harm” |
| E1_3 | T1 | T1 vs C | O_VQA_qual | full sample |  | ai_vs_no_ai |  |  | In VQA head-to-head comparison, EyeFM versus Ophthalmologists alone on quality | p. 3 ✓ “scored higher summed rating ... owing to higher empathy ..., and similar quality and potential harm” |
| E1_4 | T1 | T1 vs C | O_VQA_harm | full sample |  | ai_vs_no_ai |  |  | In VQA head-to-head comparison, EyeFM versus Ophthalmologists alone on potential harm | p. 3 ✓ “scored higher summed rating ... owing to higher empathy ..., and similar quality and potential harm” |
| E2_1 | T2 | T2 vs C2 | O_Sens | referable diabetic retinopathy |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study for vision-threatening eye disease screening, EyeFM copilot versus Without copilot on sensitivity, for referable diabetic retinopathy | p. 5 ✓ “Sensitivity and specificity of ophthalmologists conducting reader study with or without EyeFM aided” |
| E2_2 | T2 | T2 vs C2 | O_Sens | glaucoma suspect |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study for vision-threatening eye disease screening, EyeFM copilot versus Without copilot on sensitivity, for glaucoma suspect | p. 5 ✓ “Sensitivity and specificity of ophthalmologists conducting reader study with or without EyeFM aided” |
| E2_3 | T2 | T2 vs C2 | O_Sens | AMD suspect |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study for vision-threatening eye disease screening, EyeFM copilot versus Without copilot on sensitivity, for AMD suspect | p. 5 ✓ “Sensitivity and specificity of ophthalmologists conducting reader study with or without EyeFM aided” |
| E2_4 | T2 | T2 vs C2 | O_Spec | referable diabetic retinopathy |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study for vision-threatening eye disease screening, EyeFM copilot versus Without copilot on specificity, for referable diabetic retinopathy | p. 5 ✓ “Sensitivity and specificity of ophthalmologists conducting reader study with or without EyeFM aided” |
| E2_5 | T2 | T2 vs C2 | O_Spec | glaucoma suspect |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study for vision-threatening eye disease screening, EyeFM copilot versus Without copilot on specificity, for glaucoma suspect | p. 5 ✓ “Sensitivity and specificity of ophthalmologists conducting reader study with or without EyeFM aided” |
| E2_6 | T2 | T2 vs C2 | O_Spec | AMD suspect |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study for vision-threatening eye disease screening, EyeFM copilot versus Without copilot on specificity, for AMD suspect | p. 5 ✓ “Sensitivity and specificity of ophthalmologists conducting reader study with or without EyeFM aided” |
| E2_7 | T2 | T2 vs C2 | O_Time | full sample |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study for vision-threatening eye disease screening, EyeFM copilot versus Without copilot on Time taken | p. 5 ✓ “Time taken for each ophthalmologist to assess each eye (bar representing mean and error bar representing 95% CI) was compared with paired two-sided t-test.” |
| E2_8 | T2 | T3 vs C2 | O_Sens | referable diabetic retinopathy |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study for vision-threatening eye disease screening, EyeFM human-in-the-loop versus Without copilot on sensitivity, for referable diabetic retinopathy | p. 5 ✓ “Sensitivity and specificity of ophthalmologists conducting reader study with or without EyeFM aided” |
| E2_9 | T2 | T3 vs C2 | O_Sens | glaucoma suspect |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study for vision-threatening eye disease screening, EyeFM human-in-the-loop versus Without copilot on sensitivity, for glaucoma suspect | p. 5 ✓ “Sensitivity and specificity of ophthalmologists conducting reader study with or without EyeFM aided” |
| E2_10 | T2 | T3 vs C2 | O_Sens | AMD suspect |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study for vision-threatening eye disease screening, EyeFM human-in-the-loop versus Without copilot on sensitivity, for AMD suspect | p. 5 ✓ “Sensitivity and specificity of ophthalmologists conducting reader study with or without EyeFM aided” |
| E2_11 | T2 | T3 vs C2 | O_Spec | referable diabetic retinopathy |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study for vision-threatening eye disease screening, EyeFM human-in-the-loop versus Without copilot on specificity, for referable diabetic retinopathy | p. 5 ✓ “Sensitivity and specificity of ophthalmologists conducting reader study with or without EyeFM aided” |
| E2_12 | T2 | T3 vs C2 | O_Spec | glaucoma suspect |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study for vision-threatening eye disease screening, EyeFM human-in-the-loop versus Without copilot on specificity, for glaucoma suspect | p. 5 ✓ “Sensitivity and specificity of ophthalmologists conducting reader study with or without EyeFM aided” |
| E2_13 | T2 | T3 vs C2 | O_Spec | AMD suspect |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study for vision-threatening eye disease screening, EyeFM human-in-the-loop versus Without copilot on specificity, for AMD suspect | p. 5 ✓ “Sensitivity and specificity of ophthalmologists conducting reader study with or without EyeFM aided” |
| E2_14 | T2 | T3 vs T2 | O_Sens | full sample |  | ai_variant |  | Fig. 3 | In Multicountry reader study for vision-threatening eye disease screening, EyeFM human-in-the-loop versus EyeFM copilot on sensitivity | p. 3 ✓ “increased sensitivity was found when ophthalmologists were copiloted by the human-in-the-loop version of EyeFM compared to the original version.” |
| E3_1 | T3 | T4 vs C3 | O_Sens | DME |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study for cross-modality detection of DME, CFP with EyeFM versus CFP alone on sensitivity, for DME | p. 3 ✓ “Compared to ophthalmologists alone (45.3% (95% CI: 43.0–47.5%), n = 1,920), ophthalmologists with EyeFM copilot showed increased sensitivity” |
| E3_2 | T3 | T4 vs C3 | O_Spec | DME |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study for cross-modality detection of DME, CFP with EyeFM versus CFP alone on specificity, for DME | p. 5 ✓ “ophthalmologists reading CFP with EyeFM copilot showed higher specificity (94.3% (95% CI: 93.6–95.0%) versus 90.5% (95% CI: 89.6–91.4%), n = 4,060, P < 0.001) and spent less time” |
| E3_3 | T3 | T4 vs C3 | O_Time | full sample |  | ai_vs_no_ai |  | Fig. 3 | In Multicountry reader study for cross-modality detection of DME, CFP with EyeFM versus CFP alone on Time taken | p. 5 ✓ “ophthalmologists reading CFP with EyeFM copilot showed higher specificity ... and spent less time comparing with reading OCT alone” |
| E3_4 | T3 | T4 vs C4 | O_Sens | DME |  | ai_vs_no_ai |  |  | In Multicountry reader study for cross-modality detection of DME, CFP with EyeFM versus OCT alone on sensitivity, for DME | p. 5 ✓ “Although this sensitivity was still lower than reading OCT directly, ophthalmologists reading CFP with EyeFM copilot showed higher specificity” |
| E3_5 | T3 | T4 vs C4 | O_Time | full sample |  | ai_vs_no_ai |  |  | In Multicountry reader study for cross-modality detection of DME, CFP with EyeFM versus OCT alone on Time taken | p. 5 ✓ “ophthalmologists reading CFP with EyeFM copilot showed higher specificity ... and spent less time comparing with reading OCT alone” |
| E4_1 | T4 | T5 vs C5 | O_Acc_Rare | full sample |  | ai_vs_no_ai |  |  | In Reader study for rare disease diagnosis, With EyeFM copilot versus Without copilot on accuracy | p. 5 ✓ “increased accuracy in rare disease diagnosis test when compared to ophthalmologists without copilot” |
| E5_1 | T5 | T6 vs C6 | O_Rep_Sum | full sample |  | ai_vs_no_ai |  | Fig. 3 | In Reader study for image report writing, EyeFM-aided versus Unaided on summed rating | p. 5 ✓ “image reports written by ophthalmologists with EyeFM copilot showed higher summed rating (Fig. 3b and Supplementary Table 10) compared to those written by ophthalmologists alone” |
| E5_2 | T5 | T6 vs C6 | O_Rep_Fac | full sample |  | ai_vs_no_ai |  | Fig. 3 | In Reader study for image report writing, EyeFM-aided versus Unaided on factual errors | p. 5 ✓ “Quality of image reports was measured in four axes as shown in the x axis, and each axis was graded into three classes.” |
| E5_3 | T5 | T6 vs C6 | O_Rep_Inc | full sample |  | ai_vs_no_ai |  | Fig. 3 | In Reader study for image report writing, EyeFM-aided versus Unaided on incomplete information | p. 5 ✓ “Quality of image reports was measured in four axes as shown in the x axis, and each axis was graded into three classes.” |
| E5_4 | T5 | T6 vs C6 | O_Rep_Unr | full sample |  | ai_vs_no_ai |  | Fig. 3 | In Reader study for image report writing, EyeFM-aided versus Unaided on unrelated information | p. 5 ✓ “Quality of image reports was measured in four axes as shown in the x axis, and each axis was graded into three classes.” |
| E5_5 | T5 | T6 vs C6 | O_Rep_Harm | full sample |  | ai_vs_no_ai |  | Fig. 3 | In Reader study for image report writing, EyeFM-aided versus Unaided on potential harm | p. 5 ✓ “Quality of image reports was measured in four axes as shown in the x axis, and each axis was graded into three classes.” |
| E5_6 | T5 | T6 vs C6 | O_Rep_Time | full sample |  | ai_vs_no_ai |  | Fig. 3 | In Reader study for image report writing, EyeFM-aided versus Unaided on Time taken | p. 5 ✓ “with an average of 63.3 (95% CI: 37.9–88.6, n = 5,980) fewer seconds taken for each report.” |
| E6_1 | T6 | T7 vs C7 | O_RW_Sens | referable diabetic retinopathy |  | pre_vs_post |  | Fig. 4 | In Real-world study at primary care center, EyeFM arm versus Unassisted arm on sensitivity, for referable diabetic retinopathy | p. 5 ✓ “sensitivity for common eye diseases was higher in the EyeFM arm than in the unassisted arm at both centers” |
| E6_2 | T6 | T7 vs C7 | O_RW_Sens | glaucoma suspect |  | pre_vs_post |  | Fig. 4 | In Real-world study at primary care center, EyeFM arm versus Unassisted arm on sensitivity, for glaucoma suspect | p. 5 ✓ “sensitivity for common eye diseases was higher in the EyeFM arm than in the unassisted arm at both centers” |
| E6_3 | T6 | T7 vs C7 | O_RW_Sens | AMD suspect |  | pre_vs_post |  | Fig. 4 | In Real-world study at primary care center, EyeFM arm versus Unassisted arm on sensitivity, for AMD suspect | p. 5 ✓ “sensitivity for common eye diseases was higher in the EyeFM arm than in the unassisted arm at both centers” |
| E6_4 | T6 | T7 vs C7 | O_RW_Time | full sample |  | pre_vs_post |  |  | In Real-world study at primary care center, EyeFM arm versus Unassisted arm on time consumption | p. 5 ✓ “Decreased time consumption was found in both conditions” |
| E7_1 | T7 | T7 vs C7 | O_RW_Sens | referable diabetic retinopathy |  | pre_vs_post |  | Fig. 4 | In Real-world study at tertiary care center (CFP only), EyeFM arm versus Unassisted arm on sensitivity, for referable diabetic retinopathy | p. 5 ✓ “sensitivity for common eye diseases was higher in the EyeFM arm than in the unassisted arm at both centers” |
| E7_2 | T7 | T7 vs C7 | O_RW_Sens | glaucoma suspect |  | pre_vs_post |  | Fig. 4 | In Real-world study at tertiary care center (CFP only), EyeFM arm versus Unassisted arm on sensitivity, for glaucoma suspect | p. 5 ✓ “sensitivity for common eye diseases was higher in the EyeFM arm than in the unassisted arm at both centers” |
| E7_3 | T7 | T7 vs C7 | O_RW_Sens | AMD suspect |  | pre_vs_post |  | Fig. 4 | In Real-world study at tertiary care center (CFP only), EyeFM arm versus Unassisted arm on sensitivity, for AMD suspect | p. 5 ✓ “sensitivity for common eye diseases was higher in the EyeFM arm than in the unassisted arm at both centers” |
| E7_4 | T7 | T7 vs C7 | O_RW_Time | full sample |  | pre_vs_post |  |  | In Real-world study at tertiary care center (CFP only), EyeFM arm versus Unassisted arm on time consumption | p. 5 ✓ “Decreased time consumption was found in both conditions” |
| E8_1 | T8 | T7 vs C7 | O_RW_Acc | referable diabetic retinopathy |  | pre_vs_post |  | Fig. 4 | In Real-world study at tertiary care center (CFP and OCT), EyeFM arm versus Unassisted arm on diagnosis accuracy, for referable diabetic retinopathy | p. 5 ✓ “those in the EyeFM arm (n = 133) had higher diagnosis accuracy for all three diseases when compared to those in the unassisted arm (n = 205)” |
| E8_2 | T8 | T7 vs C7 | O_RW_Acc | glaucoma suspect |  | pre_vs_post |  | Fig. 4 | In Real-world study at tertiary care center (CFP and OCT), EyeFM arm versus Unassisted arm on diagnosis accuracy, for glaucoma suspect | p. 5 ✓ “those in the EyeFM arm (n = 133) had higher diagnosis accuracy for all three diseases when compared to those in the unassisted arm (n = 205)” |
| E8_3 | T8 | T7 vs C7 | O_RW_Acc | AMD suspect |  | pre_vs_post |  | Fig. 4 | In Real-world study at tertiary care center (CFP and OCT), EyeFM arm versus Unassisted arm on diagnosis accuracy, for AMD suspect | p. 5 ✓ “those in the EyeFM arm (n = 133) had higher diagnosis accuracy for all three diseases when compared to those in the unassisted arm (n = 205)” |
| E8_4 | T8 | T7 vs C7 | O_RW_Time | full sample |  | pre_vs_post |  |  | In Real-world study at tertiary care center (CFP and OCT), EyeFM arm versus Unassisted arm on time consumption | p. 5 ✓ “Decreased time consumption was found in both conditions” |
| E9_1 | T9 | T8 vs C8 | O_RCT_Diag | full sample |  | ai_vs_no_ai |  | Fig. 5 | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on correct diagnosis rate | p. 6 ✓ “the correct diagnosis rate was significantly higher in the intervention group (92.2% (95% CI: 89.8–94.6%), n = 334) compared to the control group” |
| E9_2 | T9 | T8 vs C8 | O_RCT_Diag | participants with combined diseases |  | ai_vs_no_ai |  |  | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on correct diagnosis rate, for participants with combined diseases | p. 6 ✓ “additional analysis revealed that the intervention group showed a higher correct diagnosis rate for participants with combined diseases” |
| E9_3 | T9 | T8 vs C8 | O_RCT_Diag | male |  | ai_vs_no_ai |  |  | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on correct diagnosis rate, for male | p. 6 ✓ “These results remained consistent across sex and age subgroups” |
| E9_4 | T9 | T8 vs C8 | O_RCT_Diag | female |  | ai_vs_no_ai |  |  | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on correct diagnosis rate, for female | p. 6 ✓ “These results remained consistent across sex and age subgroups” |
| E9_5 | T9 | T8 vs C8 | O_RCT_Ref | full sample |  | ai_vs_no_ai |  | Fig. 5 | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on correct referral rate | p. 6 ✓ “and the correct referral rate showed the same trend” |
| E9_6 | T9 | T8 vs C8 | O_RCT_Sens | DME |  | ai_vs_no_ai |  | Fig. 5 | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on diagnosis sensitivity, for DME | p. 7 ✓ “Detailed diagnosis sensitivity for the seven major eye diseases among all participants in the control and intervention groups.” |
| E9_7 | T9 | T8 vs C8 | O_RCT_Sens | GLA |  | ai_vs_no_ai |  | Fig. 5 | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on diagnosis sensitivity, for GLA | p. 7 ✓ “Detailed diagnosis sensitivity for the seven major eye diseases among all participants in the control and intervention groups.” |
| E9_8 | T9 | T8 vs C8 | O_RCT_Sens | MMD |  | ai_vs_no_ai |  | Fig. 5 | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on diagnosis sensitivity, for MMD | p. 7 ✓ “Detailed diagnosis sensitivity for the seven major eye diseases among all participants in the control and intervention groups.” |
| E9_9 | T9 | T8 vs C8 | O_RCT_Sens | EM |  | ai_vs_no_ai |  | Fig. 5 | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on diagnosis sensitivity, for EM | p. 7 ✓ “Detailed diagnosis sensitivity for the seven major eye diseases among all participants in the control and intervention groups.” |
| E9_10 | T9 | T8 vs C8 | O_RCT_Sens | MH |  | ai_vs_no_ai |  | Fig. 5 | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on diagnosis sensitivity, for MH | p. 7 ✓ “Detailed diagnosis sensitivity for the seven major eye diseases among all participants in the control and intervention groups.” |
| E9_11 | T9 | T8 vs C8 | O_RCT_Sens | referable diabetic retinopathy |  | ai_vs_no_ai |  | Fig. 5 | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on diagnosis sensitivity, for referable diabetic retinopathy | p. 7 ✓ “Detailed diagnosis sensitivity for the seven major eye diseases among all participants in the control and intervention groups.” |
| E9_12 | T9 | T8 vs C8 | O_RCT_Sens | AMD suspect |  | ai_vs_no_ai |  | Fig. 5 | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on diagnosis sensitivity, for AMD suspect | p. 7 ✓ “Detailed diagnosis sensitivity for the seven major eye diseases among all participants in the control and intervention groups.” |
| E9_13 | T9 | T8 vs C8 | O_RCT_Score | full sample |  | ai_vs_no_ai |  | Fig. 5 | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on standardization score of reports | p. 6 ✓ “the standardization score of reports was significantly higher in the intervention group compared to the control group” |
| E9_14 | T9 | T8 vs C8 | O_RCT_Comp | examination suggestions |  | ai_vs_no_ai |  | Fig. 5 | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on completeness, for examination suggestions | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| E9_15 | T9 | T8 vs C8 | O_RCT_Comp | management suggestions |  | ai_vs_no_ai |  | Fig. 5 | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on completeness, for management suggestions | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| E9_16 | T9 | T8 vs C8 | O_RCT_Corr | examination suggestions |  | ai_vs_no_ai |  | Fig. 5 | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on correctness, for examination suggestions | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| E9_17 | T9 | T8 vs C8 | O_RCT_Corr | management suggestions |  | ai_vs_no_ai |  | Fig. 5 | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on correctness, for management suggestions | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| E9_18 | T9 | T8 vs C8 | O_RCT_Nec | examination suggestions |  | ai_vs_no_ai |  | Fig. 5 | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on necessity, for examination suggestions | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| E9_19 | T9 | T8 vs C8 | O_RCT_Nec | management suggestions |  | ai_vs_no_ai |  | Fig. 5 | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on necessity, for management suggestions | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| E9_20 | T9 | T8 vs C8 | O_RCT_Saf | examination suggestions |  | ai_vs_no_ai |  | Fig. 5 | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on safety, for examination suggestions | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| E9_21 | T9 | T8 vs C8 | O_RCT_Saf | management suggestions |  | ai_vs_no_ai |  | Fig. 5 | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on safety, for management suggestions | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| E9_22 | T9 | T8 vs C8 | O_RCT_Sat | full sample |  | ai_vs_no_ai |  |  | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on satisfaction | p. 6 ✓ “Participants in the intervention and control groups expressed similar satisfaction regarding the screening experience (P = 0.911).” |
| E9_23 | T9 | T8 vs C8 | O_RCT_Compl_Man | full sample | 2-week follow-up | ai_vs_no_ai |  | Fig. 5 | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on compliance with self-management, at 2-week follow-up | p. 6 ✓ “Participants in the intervention group showed significantly higher compliance with self-management suggestions compared to the control group” |
| E9_24 | T9 | T8 vs C8 | O_RCT_Compl_Ref | full sample | 2-week follow-up | ai_vs_no_ai |  | Fig. 5 | In Double-masked RCT for fundus disease screening, Intervention group versus Control group on compliance with referral, at 2-week follow-up | p. 6 ✓ “as well as higher compliance with referral suggestion (37.7% (95% CI: 30.2–45.3%, n = 167) versus 20.2% (95% CI: 13.6–26.8%, n = 173), P < 0.001)” |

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

### E1_1 — In VQA head-to-head comparison, EyeFM versus Ophthalmologists alone on summed rating

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1_text | main | text | Comparison of summed rating | 1200 | 13 |  | 300 | 15 |  | 1500 |  |  |  |  |  |  | 0.001 | < 0.001 |  |  | p. 3 ✓ “In the head-to-head comparison for 300 pairs of VQA with ophthalmologists, EyeFM-generated answers scored higher summed rating (15 (interquartile range (IQR) 12–15), n = 300 versus 13 (IQR 11–15), n = 1200; P < 0.001)” |  |

*Why E1_1_text is the main estimate:* Main result reported in text for VQA head-to-head comparison

### E1_2 — In VQA head-to-head comparison, EyeFM versus Ophthalmologists alone on empathy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_2_text | main | text | Comparison of empathy rating |  | 4 |  |  | 5 |  |  |  |  |  |  |  |  | 0.001 | < 0.001 |  |  | p. 3 ✓ “owing to higher empathy (5 (IQR 5–5) versus 4 (IQR 3–5), P < 0.001)” |  |

*Why E1_2_text is the main estimate:* Main result reported in text for VQA head-to-head comparison on empathy

### E1_3 — In VQA head-to-head comparison, EyeFM versus Ophthalmologists alone on quality

*No estimate mapped.*

### E1_4 — In VQA head-to-head comparison, EyeFM versus Ophthalmologists alone on potential harm

*No estimate mapped.*

### E2_1 — In Multicountry reader study for vision-threatening eye disease screening, EyeFM copilot versus Without copilot on sensitivity, for referable diabetic retinopathy

*No estimate mapped.*

### E2_2 — In Multicountry reader study for vision-threatening eye disease screening, EyeFM copilot versus Without copilot on sensitivity, for glaucoma suspect

*No estimate mapped.*

### E2_3 — In Multicountry reader study for vision-threatening eye disease screening, EyeFM copilot versus Without copilot on sensitivity, for AMD suspect

*No estimate mapped.*

### E2_4 — In Multicountry reader study for vision-threatening eye disease screening, EyeFM copilot versus Without copilot on specificity, for referable diabetic retinopathy

*No estimate mapped.*

### E2_5 — In Multicountry reader study for vision-threatening eye disease screening, EyeFM copilot versus Without copilot on specificity, for glaucoma suspect

*No estimate mapped.*

### E2_6 — In Multicountry reader study for vision-threatening eye disease screening, EyeFM copilot versus Without copilot on specificity, for AMD suspect

*No estimate mapped.*

### E2_7 — In Multicountry reader study for vision-threatening eye disease screening, EyeFM copilot versus Without copilot on Time taken

*No estimate mapped.*

### E2_8 — In Multicountry reader study for vision-threatening eye disease screening, EyeFM human-in-the-loop versus Without copilot on sensitivity, for referable diabetic retinopathy

*No estimate mapped.*

### E2_9 — In Multicountry reader study for vision-threatening eye disease screening, EyeFM human-in-the-loop versus Without copilot on sensitivity, for glaucoma suspect

*No estimate mapped.*

### E2_10 — In Multicountry reader study for vision-threatening eye disease screening, EyeFM human-in-the-loop versus Without copilot on sensitivity, for AMD suspect

*No estimate mapped.*

### E2_11 — In Multicountry reader study for vision-threatening eye disease screening, EyeFM human-in-the-loop versus Without copilot on specificity, for referable diabetic retinopathy

*No estimate mapped.*

### E2_12 — In Multicountry reader study for vision-threatening eye disease screening, EyeFM human-in-the-loop versus Without copilot on specificity, for glaucoma suspect

*No estimate mapped.*

### E2_13 — In Multicountry reader study for vision-threatening eye disease screening, EyeFM human-in-the-loop versus Without copilot on specificity, for AMD suspect

*No estimate mapped.*

### E2_14 — In Multicountry reader study for vision-threatening eye disease screening, EyeFM human-in-the-loop versus EyeFM copilot on sensitivity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_14_text | main | text | Comparison of sensitivity |  | 65.0 |  |  | 76.5 |  |  |  |  |  |  |  |  | 0.001 | < 0.001 |  |  | p. 8 ✓ “On the other hand, ophthalmologists with the assistance of EyeFM human-in-the-loop version (76.5%, 95% CI: 72.5–80.6% for glaucoma) showed tendency to be higher than ophthalmologists with the assistance of the EyeFM original version (65.0%, 95% CI: 60.3–69.6%, P < 0.001).” |  |

*Why E2_14_text is the main estimate:* Text states the improvement of human-in-the-loop over original copilot

### E3_1 — In Multicountry reader study for cross-modality detection of DME, CFP with EyeFM versus CFP alone on sensitivity, for DME

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1_text | main | text | Comparison of sensitivity |  | 45.3 |  |  | 59.0 |  | 1920 |  |  |  |  |  | [56.8, 61.2] | 0.001 | < 0.001 |  |  | p. 3 ✓ “For cross-modality disease detection, compared to ophthalmologists alone (45.3% (95% CI: 43.0–47.5%), n = 1,920), ophthalmologists with EyeFM copilot showed increased sensitivity (59.0% (95% CI: 56.8–61.2%), n = 1,920; P < 0.001) for ciDME” |  |

*Why E3_1_text is the main estimate:* Main result in text for cross-modality ciDME

### E3_2 — In Multicountry reader study for cross-modality detection of DME, CFP with EyeFM versus CFP alone on specificity, for DME

*No estimate mapped.*

### E3_3 — In Multicountry reader study for cross-modality detection of DME, CFP with EyeFM versus CFP alone on Time taken

*No estimate mapped.*

### E3_4 — In Multicountry reader study for cross-modality detection of DME, CFP with EyeFM versus OCT alone on sensitivity, for DME

*No estimate mapped.*

### E3_5 — In Multicountry reader study for cross-modality detection of DME, CFP with EyeFM versus OCT alone on Time taken

*No estimate mapped.*

### E4_1 — In Reader study for rare disease diagnosis, With EyeFM copilot versus Without copilot on accuracy

*No estimate mapped.*

### E5_1 — In Reader study for image report writing, EyeFM-aided versus Unaided on summed rating

*No estimate mapped.*

### E5_2 — In Reader study for image report writing, EyeFM-aided versus Unaided on factual errors

*No estimate mapped.*

### E5_3 — In Reader study for image report writing, EyeFM-aided versus Unaided on incomplete information

*No estimate mapped.*

### E5_4 — In Reader study for image report writing, EyeFM-aided versus Unaided on unrelated information

*No estimate mapped.*

### E5_5 — In Reader study for image report writing, EyeFM-aided versus Unaided on potential harm

*No estimate mapped.*

### E5_6 — In Reader study for image report writing, EyeFM-aided versus Unaided on Time taken

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_6_text | main | text | Comparison of time taken |  |  |  |  |  |  | 5980 | 63.3 | 63.3 | mean_difference | seconds |  | [37.9, 88.6] |  |  |  |  | p. 5 ✓ “with an average of 63.3 (95% CI: 37.9–88.6, n = 5,980) fewer seconds taken for each report.” |  |

*Why E5_6_text is the main estimate:* Main result in text for report writing time

### E6_1 — In Real-world study at primary care center, EyeFM arm versus Unassisted arm on sensitivity, for referable diabetic retinopathy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1_fig4 | main | Fig. 4, panel b, col Referable DR, row Reference diagnosis Yes | Comparison of sensitivity |  | 81.58 |  |  | 96.84 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “81.58% n = 31” |  |

*Why E6_1_fig4 is the main estimate:* Main result for primary care DR screening

### E6_2 — In Real-world study at primary care center, EyeFM arm versus Unassisted arm on sensitivity, for glaucoma suspect

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_2_fig4 | main | Fig. 4, panel b, col Glaucoma suspect, row Reference diagnosis Yes | Comparison of sensitivity |  | 97.06 |  |  | 100.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “97.06% n = 33” |  |

*Why E6_2_fig4 is the main estimate:* Main result for primary care glaucoma suspect screening

### E6_3 — In Real-world study at primary care center, EyeFM arm versus Unassisted arm on sensitivity, for AMD suspect

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_3_fig4 | main | Fig. 4, panel b, col AMD suspect, row Reference diagnosis Yes | Comparison of sensitivity |  | 52.94 |  |  | 87.93 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “52.94% n = 9” |  |

*Why E6_3_fig4 is the main estimate:* Main result for primary care AMD suspect screening

### E6_4 — In Real-world study at primary care center, EyeFM arm versus Unassisted arm on time consumption

*No estimate mapped.*

### E7_1 — In Real-world study at tertiary care center (CFP only), EyeFM arm versus Unassisted arm on sensitivity, for referable diabetic retinopathy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1_fig4 | main | Fig. 4, panel c, col Referable DR, row Reference diagnosis Yes | Comparison of sensitivity |  | 81.25 |  |  | 87.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “81.25% n = 13” |  |

*Why E7_1_fig4 is the main estimate:* Main result for tertiary care DR screening using CFP only

### E7_2 — In Real-world study at tertiary care center (CFP only), EyeFM arm versus Unassisted arm on sensitivity, for glaucoma suspect

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_2_fig4 | main | Fig. 4, panel c, col Glaucoma suspect, row Reference diagnosis Yes | Comparison of sensitivity |  | 22.22 |  |  | 97.58 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “22.22% n = 2” |  |

*Why E7_2_fig4 is the main estimate:* Main result for tertiary care glaucoma suspect screening using CFP only

### E7_3 — In Real-world study at tertiary care center (CFP only), EyeFM arm versus Unassisted arm on sensitivity, for AMD suspect

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_3_fig4 | main | Fig. 4, panel c, col AMD suspect, row Reference diagnosis Yes | Comparison of sensitivity |  | 71.43 |  |  | 97.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “71.43% n = 5” |  |

*Why E7_3_fig4 is the main estimate:* Main result for tertiary care AMD suspect screening using CFP only

### E7_4 — In Real-world study at tertiary care center (CFP only), EyeFM arm versus Unassisted arm on time consumption

*No estimate mapped.*

### E8_1 — In Real-world study at tertiary care center (CFP and OCT), EyeFM arm versus Unassisted arm on diagnosis accuracy, for referable diabetic retinopathy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1_text | main | text | Comparison of diagnosis accuracy | 205 | 91.7 |  | 133 | 97.7 |  | 338 |  |  |  |  |  |  | 0.022 | P = 0.022 |  |  | p. 5 ✓ “Among participants who underwent both CFP and OCT examination at the tertiary care center, those in the EyeFM arm (n = 133) had higher diagnosis accuracy for all three diseases when compared to those in the unassisted arm (n = 205) (97.7% (95% CI: 96.3–99.2%) versus 91.7% (95% CI 88.7–94.8%), P = 0.022 for referable diabetic retinopathy” |  |

*Why E8_1_text is the main estimate:* Main result in text for tertiary care accurate diagnosis

### E8_2 — In Real-world study at tertiary care center (CFP and OCT), EyeFM arm versus Unassisted arm on diagnosis accuracy, for glaucoma suspect

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_2_text | main | text | Comparison of diagnosis accuracy | 205 | 92.7 |  | 133 | 97.7 |  | 338 |  |  |  |  |  |  | 0.043 | P = 0.043 |  |  | p. 5 ✓ “97.7% (95% CI: 96.3–99.2%) versus 92.7% (95% CI: 89.8–95.5%), P = 0.043 for glaucoma” |  |

*Why E8_2_text is the main estimate:* Main result in text for tertiary care accurate diagnosis of glaucoma

### E8_3 — In Real-world study at tertiary care center (CFP and OCT), EyeFM arm versus Unassisted arm on diagnosis accuracy, for AMD suspect

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_3_text | main | text | Comparison of diagnosis accuracy | 205 | 93.7 |  | 133 | 98.5 |  | 338 |  |  |  |  |  |  | 0.035 | P = 0.035 |  |  | p. 5 ✓ “98.5% (95% CI: 97.4–99.6%) versus 93.7% (95% CI: 91.1–96.3%), P = 0.035 for AMD” |  |

*Why E8_3_text is the main estimate:* Main result in text for tertiary care accurate diagnosis of AMD

### E8_4 — In Real-world study at tertiary care center (CFP and OCT), EyeFM arm versus Unassisted arm on time consumption

*No estimate mapped.*

### E9_1 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on correct diagnosis rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1_text | main | text | Comparison of correct diagnosis rate | 334 | 75.4 |  | 334 | 92.2 |  | 668 |  |  |  |  |  |  | 0.001 | < 0.001 |  |  | p. 6 ✓ “the correct diagnosis rate was significantly higher in the intervention group (92.2% (95% CI: 89.8–94.6%), n = 334) compared to the control group (75.4% (95% CI: 71.1–79.8%, n = 334), P < 0.001)” |  |

*Why E9_1_text is the main estimate:* Main text report for the primary outcome of the RCT

### E9_2 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on correct diagnosis rate, for participants with combined diseases

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_2_text | main | text | Comparison of correct diagnosis rate | 19 |  |  | 22 |  |  | 41 |  |  |  |  |  |  | 0.021 | P = 0.021 |  |  | p. 6 ✓ “Moreover, additional analysis revealed that the intervention group showed a higher correct diagnosis rate for participants with combined diseases (16/22 for the intervention group versus 7/19 for the control group, P = 0.021).” |  |

*Why E9_2_text is the main estimate:* Main text report for combined diseases subgroup

### E9_3 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on correct diagnosis rate, for male

*No estimate mapped.*

### E9_4 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on correct diagnosis rate, for female

*No estimate mapped.*

### E9_5 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on correct referral rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_5_text | main | text | Comparison of correct referral rate | 334 | 80.5 |  | 334 | 92.2 |  | 668 |  |  |  |  |  |  | 0.001 | < 0.001 |  |  | p. 6 ✓ “and the correct referral rate showed the same trend (92.2% (95% CI: 89.8–94.6%, n = 334) versus 80.5% (95% CI: 76.7–84.4%, n = 334), P < 0.001)” |  |

*Why E9_5_text is the main estimate:* Main text report for the correct referral rate of the RCT

### E9_6 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on diagnosis sensitivity, for DME

*No estimate mapped.*

### E9_7 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on diagnosis sensitivity, for GLA

*No estimate mapped.*

### E9_8 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on diagnosis sensitivity, for MMD

*No estimate mapped.*

### E9_9 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on diagnosis sensitivity, for EM

*No estimate mapped.*

### E9_10 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on diagnosis sensitivity, for MH

*No estimate mapped.*

### E9_11 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on diagnosis sensitivity, for referable diabetic retinopathy

*No estimate mapped.*

### E9_12 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on diagnosis sensitivity, for AMD suspect

*No estimate mapped.*

### E9_13 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on standardization score of reports

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_13_text | main | text | Comparison of standardization score | 334 | 33 |  | 334 | 37 |  | 668 |  |  |  |  |  |  | 0.001 | < 0.001 |  |  | p. 6 ✓ “the standardization score of reports was significantly higher in the intervention group compared to the control group (37 (IQR 33–40), n = 334 versus 33 (IQR 27.25–40), n = 334, P < 0.001)” |  |

*Why E9_13_text is the main estimate:* Main text report for the report standardization score in RCT

### E9_14 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on completeness, for examination suggestions

*No estimate mapped.*

### E9_15 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on completeness, for management suggestions

*No estimate mapped.*

### E9_16 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on correctness, for examination suggestions

*No estimate mapped.*

### E9_17 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on correctness, for management suggestions

*No estimate mapped.*

### E9_18 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on necessity, for examination suggestions

*No estimate mapped.*

### E9_19 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on necessity, for management suggestions

*No estimate mapped.*

### E9_20 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on safety, for examination suggestions

*No estimate mapped.*

### E9_21 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on safety, for management suggestions

*No estimate mapped.*

### E9_22 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on satisfaction

*No estimate mapped.*

### E9_23 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on compliance with self-management, at 2-week follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_23_text | main | text | Comparison of compliance with management | 173 | 49.1 |  | 167 | 70.1 |  | 340 |  |  |  |  |  |  | 0.001 | < 0.001 |  |  | p. 6 ✓ “Participants in the intervention group showed significantly higher compliance with self-management suggestions compared to the control group (70.1% (95% CI: 63.6–76.5%, n = 167) versus 49.1% (95% CI: 41.7–56.5%, n = 173), P < 0.001)” |  |

*Why E9_23_text is the main estimate:* Main text report for patient compliance with self-management

### E9_24 — In Double-masked RCT for fundus disease screening, Intervention group versus Control group on compliance with referral, at 2-week follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_24_text | main | text | Comparison of compliance with referral | 173 | 20.2 |  | 167 | 37.7 |  | 340 |  |  |  |  |  |  | 0.001 | < 0.001 |  |  | p. 6 ✓ “as well as higher compliance with referral suggestion (37.7% (95% CI: 30.2–45.3%, n = 167) versus 20.2% (95% CI: 13.6–26.8%, n = 173), P < 0.001)” |  |

*Why E9_24_text is the main estimate:* Main text report for patient compliance with referral

### Estimands without a number

- E1_3: The text states 'similar quality' but prints no number.
- E1_4: The text states 'similar potential harm' but prints no number.
- E2_1: Figure 3a shows bar charts for sensitivity of this subgroup but prints no exact numbers.
- E2_2: Figure 3a shows bar charts for sensitivity of this subgroup but prints no exact numbers.
- E2_3: Figure 3a shows bar charts for sensitivity of this subgroup but prints no exact numbers.
- E2_4: Figure 3a shows bar charts for specificity of this subgroup but prints no exact numbers.
- E2_5: Figure 3a shows bar charts for specificity of this subgroup but prints no exact numbers.
- E2_6: Figure 3a shows bar charts for specificity of this subgroup but prints no exact numbers.
- E2_7: Figure 3a shows a bar chart for time taken but prints no exact number.
- E2_8: Figure 3a shows bar charts for human-in-the-loop performance but prints no exact numbers.
- E2_9: Figure 3a shows bar charts for human-in-the-loop performance but prints no exact numbers.
- E2_10: Figure 3a shows bar charts for human-in-the-loop performance but prints no exact numbers.
- E2_11: Figure 3a shows bar charts for human-in-the-loop performance but prints no exact numbers.
- E2_12: Figure 3a shows bar charts for human-in-the-loop performance but prints no exact numbers.
- E2_13: Figure 3a shows bar charts for human-in-the-loop performance but prints no exact numbers.
- E3_2: Figure 3a shows a bar chart for specificity of this subgroup but prints no exact numbers.
- E3_3: Figure 3a shows a bar chart for time taken but prints no exact numbers.
- E3_4: Text mentions comparing with OCT alone but provides no exact numbers for the OCT alone arm on sensitivity.
- E3_5: Text mentions comparing with OCT alone but provides no exact numbers for the OCT alone arm on time consumption.
- E4_1: Supplementary Table 9 is referenced for the rare disease diagnosis test.
- E5_1: Figure 3b shows stacked bars for report summed rating but prints no exact numbers.
- E5_2: Figure 3b shows stacked bars for report factual errors but prints no exact numbers.
- E5_3: Figure 3b shows stacked bars for report incomplete information but prints no exact numbers.
- E5_4: Figure 3b shows stacked bars for report unrelated information but prints no exact numbers.
- E5_5: Figure 3b shows stacked bars for report potential harm but prints no exact numbers.
- E6_4: Supplementary Table 14 is referenced for time consumption in the real-world study.
- E7_4: Supplementary Table 14 is referenced for time consumption in the real-world study.
- E8_4: Supplementary Table 14 is referenced for time consumption in the real-world study.
- E9_3: Supplementary Table 19 is referenced for diagnosis accuracy by sex subgroups.
- E9_4: Supplementary Table 19 is referenced for diagnosis accuracy by sex subgroups.
- E9_6: Figure 5b shows bar charts for detailed diagnosis sensitivity but prints no exact numbers.
- E9_7: Figure 5b shows bar charts for detailed diagnosis sensitivity but prints no exact numbers.
- E9_8: Figure 5b shows bar charts for detailed diagnosis sensitivity but prints no exact numbers.
- E9_9: Figure 5b shows bar charts for detailed diagnosis sensitivity but prints no exact numbers.
- E9_10: Figure 5b shows bar charts for detailed diagnosis sensitivity but prints no exact numbers.
- E9_11: Figure 5b shows bar charts for detailed diagnosis sensitivity but prints no exact numbers.
- E9_12: Figure 5b shows bar charts for detailed diagnosis sensitivity but prints no exact numbers.
- E9_14: Figure 5d shows point plots for detailed report scores but prints no exact numbers.
- E9_15: Figure 5d shows point plots for detailed report scores but prints no exact numbers.
- E9_16: Figure 5d shows point plots for detailed report scores but prints no exact numbers.
- E9_17: Figure 5d shows point plots for detailed report scores but prints no exact numbers.
- E9_18: Figure 5d shows point plots for detailed report scores but prints no exact numbers.
- E9_19: Figure 5d shows point plots for detailed report scores but prints no exact numbers.
- E9_20: Figure 5d shows point plots for detailed report scores but prints no exact numbers.
- E9_21: Figure 5d shows point plots for detailed report scores but prints no exact numbers.
- E9_22: Text states 'similar satisfaction' but prints no numbers.

### Effect estimates in the exhibits that belong to no estimand

- text, Page 5: Specificity of cross-modality detection of DME for CFP with EyeFM versus OCT alone
- text, Page 8: Correct diagnosis rate of referable macular degeneration diseases in the RCT using CFPs alone
- Fig. 3, Text transcription of Figure 3: Overall sensitivity for vision-threatening eye disease screening without and with EyeFM copilot

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 8 ✓) |
| research_design | "field_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 13 ✓) |
| data_source | ["experimental_data"] (p. 13 ✓) |
| period_start_year | 2025 (p. 13 ✓) |
| period_start_month | 1 |
| period_end_year | 2025 (p. 13 ✓) |
| period_end_month | 3 |
| sample_size | 668 (p. 5 ✓) |
| preregistered | "yes" (p. 11 ✓) |
| preregistration_id | "ChiCTR2500095518" (p. 11 ✓) |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 8 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 8 ✓) |
| study_notes | "The paper includes a large array of retrospective benchmarks, multicountry reader studies, a real-world feasibility study, and a double-masked RCT." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "vision question answering (VQA)" |
| task_label | "analytical_problem_solving" (p. 12 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Ophthalmologists alone" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 12 ✓) |
| sample_population | "Two junior ophthalmologists and two senior ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["online, unspecified"] (p. 12 ✓) |
| n_arm | 4 (p. 12 ✓) |
| arm_description | "invited to participate in the head-to-head comparison with EyeFM." (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "EyeFM" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "EyeFM model" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "not_applicable" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "EyeFM-generated answers" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 3 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| ai_use_required | "required" (p. 12 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "vision-threatening eye disease screening" |
| task_label | "evaluating_classifying" (p. 12 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Without copilot" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "32 ophthalmologists from six countries" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "India", "Malaysia", "Denmark", "Equatorial Guinea"] (p. 12 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "performing alone" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "EyeFM copilot" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "32 ophthalmologists from six countries" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "India", "Malaysia", "Denmark", "Equatorial Guinea"] (p. 12 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "ophthalmologists with EyeFM copilot" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 3 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "EyeFM human-in-the-loop" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "32 ophthalmologists from six countries" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "India", "Malaysia", "Denmark", "Equatorial Guinea"] (p. 12 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "copiloted by the human-in-the-loop version of EyeFM" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "human-in-the-loop version of EyeFM" (p. 3 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "detection of DME base on CFP" |
| task_label | "evaluating_classifying" (p. 12 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "CFP alone" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "32 ophthalmologists from six countries" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "India", "Malaysia", "Denmark", "Equatorial Guinea"] (p. 12 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "ophthalmologists alone" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "OCT alone" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "32 ophthalmologists from six countries" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "India", "Malaysia", "Denmark", "Equatorial Guinea"] (p. 12 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "reading OCT directly" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "CFP with EyeFM" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "32 ophthalmologists from six countries" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "India", "Malaysia", "Denmark", "Equatorial Guinea"] (p. 12 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "reading CFP with EyeFM copilot" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "rare disease diagnosis" |
| task_label | "analytical_problem_solving" (p. 12 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | null |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Without copilot" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "six ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "ophthalmologists without copilot" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "With EyeFM copilot" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "six ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "diagnoses with EyeFM copilot" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 3 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "image report writing" |
| task_label | "writing_editing" (p. 12 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | null |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Unaided" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 12 ✓) |
| sample_population | "12 ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "left unaided" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "EyeFM-aided" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "12 ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "provided with EyeFM-generated reports as facilitation" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 12 ✓) |
| ai_role | "human_review" (p. 12 ✓) |
| ai_use_required | "required" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "retinal examination by junior eyecare providers" |
| task_label | "evaluating_classifying" (p. 13 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "co_present" (p. 12 ✓) |
| task_notes | null |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Unassisted arm" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 12 ✓) |
| sample_population | "One junior primary care provider" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "receiving diagnosis by junior eyecare providers alone" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "EyeFM arm" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "One junior primary care provider" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "receiving diagnosis by junior eyecare providers with EyeFM copilot" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 12 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| ai_use_required | "required" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
| task_name | "retinal examination by junior eyecare providers" |
| task_label | "evaluating_classifying" (p. 13 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "co_present" (p. 12 ✓) |
| task_notes | null |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Unassisted arm" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 12 ✓) |
| sample_population | "three junior ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "receiving diagnosis by junior eyecare providers alone" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "EyeFM arm" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "three junior ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "receiving diagnosis by junior eyecare providers with EyeFM copilot" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 12 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| ai_use_required | "required" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T8

| field | value |
|---|---|
| task_id | "T8" |
| task_name | "retinal examination by junior eyecare providers" |
| task_label | "evaluating_classifying" (p. 13 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "co_present" (p. 12 ✓) |
| task_notes | null |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Unassisted arm" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 12 ✓) |
| sample_population | "three junior ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "receiving diagnosis by junior eyecare providers alone" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "EyeFM arm" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "three junior ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "receiving diagnosis by junior eyecare providers with EyeFM copilot" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 12 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| ai_use_required | "required" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T9

| field | value |
|---|---|
| task_id | "T9" |
| task_name | "fundus disease screening and management" |
| task_label | "analytical_problem_solving" (p. 13 ✓) |
| soc_major_group | "29" (p. 13 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "co_present" (p. 13 ✓) |
| task_notes | null |

**Arm C8**

| field | value |
|---|---|
| arm_id | "C8" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "participants attending ocular screening" (p. 13 ✓) |
| sample_population_type | "general_population" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["China"] (p. 13 ✓) |
| n_arm | 334 (p. 2 ✓) |
| arm_description | "standard screening by ophthalmologists alone" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 13 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "Intervention group" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "participants attending ocular screening" (p. 13 ✓) |
| sample_population_type | "general_population" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["China"] (p. 13 ✓) |
| n_arm | 334 (p. 2 ✓) |
| arm_description | "perform screening with EyeFM copilot" (p. 13 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 13 ✓) |
| ai_role | "ai_advice" (p. 13 ✓) |
| ai_use_required | "required" (p. 13 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

## The assembled record and its checks

9 task(s), 20 arm(s), 40 result row(s) (20 reference-arm rows, 40 marked main). Quotes found: 364/365.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | summed rating | full sample |  | reference | ✓ | 1200 | 13 |  |  |  |  | text |
| T1 | T1 | C | summed rating | full sample |  | main | ✓ | 300 | 15 |  |  |  | < 0.001 | text |
| T1 | C |  | empathy | full sample |  | reference | ✓ |  | 4 |  |  |  |  | text |
| T1 | T1 | C | empathy | full sample |  | main | ✓ |  | 5 |  |  |  | < 0.001 | text |
| T2 | T2 |  | sensitivity | full sample |  | reference | ✓ |  | 65.0 |  |  |  |  | text |
| T2 | T3 | T2 | sensitivity | full sample |  | main | ✓ |  | 76.5 |  |  |  | < 0.001 | text |
| T3 | C3 |  | sensitivity | DME |  | reference | ✓ |  | 45.3 |  |  |  |  | text |
| T3 | T4 | C3 | sensitivity | DME |  | main | ✓ |  | 59.0 |  |  |  | < 0.001 | text |
| T5 | C6 |  | Time taken | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T5 | T6 | C6 | Time taken | full sample |  | main | ✓ |  |  |  | 63.3 |  |  | text |
| T6 | C7 |  | sensitivity | referable diabetic retinopathy |  | reference | ✓ |  | 81.58 |  |  |  |  | Fig. 4, panel b, col Referable DR, row Reference diagnosis Yes |
| T6 | T7 | C7 | sensitivity | referable diabetic retinopathy |  | main | ✓ |  | 96.84 |  |  |  |  | Fig. 4, panel b, col Referable DR, row Reference diagnosis Yes |
| T6 | C7 |  | sensitivity | glaucoma suspect |  | reference | ✓ |  | 97.06 |  |  |  |  | Fig. 4, panel b, col Glaucoma suspect, row Reference diagnosis Yes |
| T6 | T7 | C7 | sensitivity | glaucoma suspect |  | main | ✓ |  | 100.0 |  |  |  |  | Fig. 4, panel b, col Glaucoma suspect, row Reference diagnosis Yes |
| T6 | C7 |  | sensitivity | AMD suspect |  | reference | ✓ |  | 52.94 |  |  |  |  | Fig. 4, panel b, col AMD suspect, row Reference diagnosis Yes |
| T6 | T7 | C7 | sensitivity | AMD suspect |  | main | ✓ |  | 87.93 |  |  |  |  | Fig. 4, panel b, col AMD suspect, row Reference diagnosis Yes |
| T7 | C7 |  | sensitivity | referable diabetic retinopathy |  | reference | ✓ |  | 81.25 |  |  |  |  | Fig. 4, panel c, col Referable DR, row Reference diagnosis Yes |
| T7 | T7 | C7 | sensitivity | referable diabetic retinopathy |  | main | ✓ |  | 87.8 |  |  |  |  | Fig. 4, panel c, col Referable DR, row Reference diagnosis Yes |
| T7 | C7 |  | sensitivity | glaucoma suspect |  | reference | ✓ |  | 22.22 |  |  |  |  | Fig. 4, panel c, col Glaucoma suspect, row Reference diagnosis Yes |
| T7 | T7 | C7 | sensitivity | glaucoma suspect |  | main | ✓ |  | 97.58 |  |  |  |  | Fig. 4, panel c, col Glaucoma suspect, row Reference diagnosis Yes |
| T7 | C7 |  | sensitivity | AMD suspect |  | reference | ✓ |  | 71.43 |  |  |  |  | Fig. 4, panel c, col AMD suspect, row Reference diagnosis Yes |
| T7 | T7 | C7 | sensitivity | AMD suspect |  | main | ✓ |  | 97.8 |  |  |  |  | Fig. 4, panel c, col AMD suspect, row Reference diagnosis Yes |
| T8 | C7 |  | diagnosis accuracy | referable diabetic retinopathy |  | reference | ✓ | 205 | 91.7 |  |  |  |  | text |
| T8 | T7 | C7 | diagnosis accuracy | referable diabetic retinopathy |  | main | ✓ | 133 | 97.7 |  |  |  | 0.022 | text |
| T8 | C7 |  | diagnosis accuracy | glaucoma suspect |  | reference | ✓ | 205 | 92.7 |  |  |  |  | text |
| T8 | T7 | C7 | diagnosis accuracy | glaucoma suspect |  | main | ✓ | 133 | 97.7 |  |  |  | 0.043 | text |
| T8 | C7 |  | diagnosis accuracy | AMD suspect |  | reference | ✓ | 205 | 93.7 |  |  |  |  | text |
| T8 | T7 | C7 | diagnosis accuracy | AMD suspect |  | main | ✓ | 133 | 98.5 |  |  |  | 0.035 | text |
| T9 | C8 |  | correct diagnosis rate | full sample |  | reference | ✓ | 334 | 75.4 |  |  |  |  | text |
| T9 | T8 | C8 | correct diagnosis rate | full sample |  | main | ✓ | 334 | 92.2 |  |  |  | < 0.001 | text |
| T9 | C8 |  | correct diagnosis rate | participants with combined diseases |  | reference | ✓ | 19 |  |  |  |  |  | text |
| T9 | T8 | C8 | correct diagnosis rate | participants with combined diseases |  | main | ✓ | 22 |  |  |  |  | 0.021 | text |
| T9 | C8 |  | correct referral rate | full sample |  | reference | ✓ | 334 | 80.5 |  |  |  |  | text |
| T9 | T8 | C8 | correct referral rate | full sample |  | main | ✓ | 334 | 92.2 |  |  |  | < 0.001 | text |
| T9 | C8 |  | standardization score of reports | full sample |  | reference | ✓ | 334 | 33 |  |  |  |  | text |
| T9 | T8 | C8 | standardization score of reports | full sample |  | main | ✓ | 334 | 37 |  |  |  | < 0.001 | text |
| T9 | C8 |  | compliance with self-management | full sample | 2-week follow-up | reference | ✓ | 173 | 49.1 |  |  |  |  | text |
| T9 | T8 | C8 | compliance with self-management | full sample | 2-week follow-up | main | ✓ | 167 | 70.1 |  |  |  | < 0.001 | text |
| T9 | C8 |  | compliance with referral | full sample | 2-week follow-up | reference | ✓ | 173 | 20.2 |  |  |  |  | text |
| T9 | T8 | C8 | compliance with referral | full sample | 2-week follow-up | main | ✓ | 167 | 37.7 |  |  |  | < 0.001 | text |

### Checks: 15 failing, 24 warnings

- **fail** `tasks[8].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 13): "give diagnoses and suggestions in an open-ended way"
- **fail** `tasks[0].arms[0].n_arm` number_not_in_quote: n_arm = 4 does not appear in its quote
- **fail** `tasks[5].results[0].stats:mean` number_not_in_quote: mean = 81.58 does not appear in its quote
- **fail** `tasks[5].results[1].stats:mean` number_not_in_quote: mean = 96.84 does not appear in its quote
- **fail** `tasks[5].results[2].stats:mean` number_not_in_quote: mean = 97.06 does not appear in its quote
- **fail** `tasks[5].results[3].stats:mean` number_not_in_quote: mean = 100.0 does not appear in its quote
- **fail** `tasks[5].results[4].stats:mean` number_not_in_quote: mean = 52.94 does not appear in its quote
- **fail** `tasks[5].results[5].stats:mean` number_not_in_quote: mean = 87.93 does not appear in its quote
- **fail** `tasks[6].results[0].stats:mean` number_not_in_quote: mean = 81.25 does not appear in its quote
- **fail** `tasks[6].results[1].stats:mean` number_not_in_quote: mean = 87.8 does not appear in its quote
- **fail** `tasks[6].results[2].stats:mean` number_not_in_quote: mean = 22.22 does not appear in its quote
- **fail** `tasks[6].results[3].stats:mean` number_not_in_quote: mean = 97.58 does not appear in its quote
- **fail** `tasks[6].results[4].stats:mean` number_not_in_quote: mean = 71.43 does not appear in its quote
- **fail** `tasks[6].results[5].stats:mean` number_not_in_quote: mean = 97.8 does not appear in its quote
- **fail** `tasks[0].arms[1].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **warn** `tasks[7].results[1].effect:n_obs` n_not_in_quote: n_obs = 338 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[7].results[2].stats:n` number_on_page_not_in_quote: n = 205 is on the cited page but not in the quote
- **warn** `tasks[7].results[3].stats:n` number_on_page_not_in_quote: n = 133 is on the cited page but not in the quote
- **warn** `tasks[7].results[3].effect:n_obs` n_not_in_quote: n_obs = 338 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[7].results[4].stats:n` number_on_page_not_in_quote: n = 205 is on the cited page but not in the quote
- **warn** `tasks[7].results[5].stats:n` number_on_page_not_in_quote: n = 133 is on the cited page but not in the quote
- **warn** `tasks[7].results[5].effect:n_obs` n_not_in_quote: n_obs = 338 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[8].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 668 is on the cited page but not in the quote
- **warn** `tasks[8].results[3].effect:n_obs` n_not_in_quote: n_obs = 41 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[8].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 668 is on the cited page but not in the quote
- **warn** `tasks[8].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 668 is on the cited page but not in the quote
- **warn** `tasks[8].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 340 is on the cited page but not in the quote
- **warn** `tasks[8].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 340 is on the cited page but not in the quote
- **warn** `tasks[0].results[0]` n_exceeds_arm: n 1200 exceeds the arm's n_arm 4
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C2 on O_Time
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T4 vs C4 on O_Spec
- **info** `estimates[E3_1_text]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E5_6_text]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E8_1_text]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E8_2_text]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E8_3_text]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E9_2_text]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E9_23_text]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E9_24_text]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 9 of 9 aligned (9 in r2); arms 16 of 16; outcomes 28 of 28
- estimands: 66 in both runs, 0 only here, 0 only in r2
- estimates: 20 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 34/36, arms 142/160
- design cells over 0 runs and the primary: 179 agree, 24 settled by a majority (uncertainty marker), 6 unsettled (for a coder)

Disagreements:

- `tasks[0].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[0].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[1].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[1].arms[2].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[2].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[2].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[2].arms[2].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[3].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[3].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[4].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[4].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[5].arms[0].sample_population_type`: 'recipients' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[5].arms[0].sample_expertise`: 3 readings, no majority: intermediate (1), not_applicable (1), novice (1)
- `tasks[5].arms[1].sample_population_type`: 'recipients' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[5].arms[1].sample_expertise`: 3 readings, no majority: intermediate (1), not_applicable (1), novice (1)
- `tasks[6].arms[0].sample_population_type`: 'recipients' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[6].arms[0].sample_expertise`: 3 readings, no majority: intermediate (1), not_applicable (1), novice (1)
- `tasks[6].arms[1].sample_population_type`: 'recipients' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[6].arms[1].sample_expertise`: 3 readings, no majority: intermediate (1), not_applicable (1), novice (1)
- `tasks[7].arms[0].sample_population_type`: 'recipients' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[7].arms[0].sample_expertise`: 3 readings, no majority: intermediate (1), not_applicable (1), novice (1)
- `tasks[7].arms[1].sample_population_type`: 'recipients' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[7].arms[1].sample_expertise`: 3 readings, no majority: intermediate (1), not_applicable (1), novice (1)
- `tasks[8].task_label`: 'evaluating_classifying' by 2 of 3 readings; also analytical_problem_solving (1)
- `tasks[8].task_structure`: 'closed' by 2 of 3 readings; also open_ended (1)
- `tasks[8].arms[0].sample_population_type`: 'recipients' by 2 of 3 readings; also general_population (1)
- `tasks[8].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[8].arms[1].sample_population_type`: 'recipients' by 2 of 3 readings; also general_population (1)
- `tasks[8].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
