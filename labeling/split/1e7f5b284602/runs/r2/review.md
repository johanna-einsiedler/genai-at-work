# Split extraction, a trial — An eyecare foundation model for clinical assistance: a randomized controlled trial (1e7f5b284602)

Four passes run 2026-11-02 06:39 with gemini-3.1-pro-preview, prompt version 6c23d30a34+368cfbc623; 152,779 input and 135,759 output tokens, about $1.93. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Retrospective single-modality disease detection | Validation of EyeFM on single-modality retrospective datasets for common retinal diseases. | Retrospective multiethnic datasets | p. 3 ✓ “Compared to the existing FMs, EyeFM achieved similar or better performance than the prior benchmarking models in single-modality disease detection” |
| T2 | Retrospective lesion segmentation | Validation of EyeFM on lesion segmentation tasks on CFP and OCT. | Retrospective multiethnic datasets | p. 3 ✓ “EyeFM showed higher Dice similarity coefficients in lesion segmentation tasks on both CFP and OCT compared to MedSAM” |
| T3 | Retrospective cross-modality disease detection | Validation of EyeFM on cross-modality disease detection. | Retrospective multiethnic datasets | p. 3 ✗ “Using central-involved diabetic macular edema... as an example, EyeFM achieved the best performance compared to ImageNET and RETFound” |
| T4 | Retrospective integrated-modality disease diagnosis | Validation of EyeFM on integrated-modality disease diagnosis. | Retrospective multiethnic datasets | p. 3 ✓ “The performance of EyeFM in detecting AMD with integrated input... was better than single-modality input” |
| T5 | Retrospective image report generation | Validation of EyeFM on image report generation. | Retrospective multiethnic datasets | p. 3 ✓ “For image report generation using original clinical reports as reference, EyeFM achieved higher automatic metrics scores than LLaVA and Llama 3.2” |
| T6 | Retrospective vision question answering (VQA) | Head-to-head comparison for VQA with ophthalmologists. | 4 ophthalmologists | p. 3 ✓ “In the head-to-head comparison for 300 pairs of VQA with ophthalmologists, EyeFM-generated answers scored higher summed rating” |
| T7 | Retrospective rare disease diagnosis | Zero-shot rare disease diagnosis test. | Retrospective dataset of rare diseases | p. 3 ✓ “We also tested zero-shot rare disease diagnosis as a special use case of VQA, where EyeFM achieved significantly higher accuracy than LLaVA” |
| T8 | Multicountry reader study for single-modality disease detection | Reader study evaluating sensitivity and specificity of ophthalmologists with and without EyeFM. | 32 ophthalmologists | p. 3 ✓ “Compared to performing alone, ophthalmologists with EyeFM copilot showed a significant increase in sensitivity for detecting common eye diseases” |
| T9 | Multicountry reader study for cross-modality disease detection | Reader study for detecting DME using CFP with or without EyeFM, compared to OCT. | 32 ophthalmologists | p. 3 ✓ “For cross-modality disease detection, compared to ophthalmologists alone... ophthalmologists with EyeFM copilot showed increased sensitivity” |
| T10 | Reader study for rare disease diagnosis | Reader study for diagnosing rare diseases with or without EyeFM copilot. | 6 ophthalmologists | p. 5 ✓ “ophthalmologists with EyeFM copilot also showed increased accuracy in rare disease diagnosis test when compared to ophthalmologists without copilot” |
| T11 | Reader study for image report writing | Reader study evaluating the quality of image reports written with or without EyeFM copilot. | 12 ophthalmologists | p. 5 ✓ “image reports written by ophthalmologists with EyeFM copilot showed higher summed rating... compared to those written by ophthalmologists alone” |
| T12 | Multicenter real-world study | Prospective real-world study evaluating disease detection by junior eyecare providers. | 4 junior eyecare providers | p. 5 ✓ “A total of 821 participants... were allocated into two arms, with the unassisted arm assessed by junior eyecare providers alone and the EyeFM arm assessed by junior eyecare providers with EyeFM copilot.” |
| T13 | Double-masked RCT for disease screening | RCT validating the real-world clinical utility of EyeFM copilot in disease screening and management. | 16 ophthalmologists and 668 participants | p. 5 ✓ “we conducted a double-masked RCT in the scenario of fundus disease screening among a high-risk population. A total of 668 participants were included in the trial.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | Prior benchmarking models | Existing foundation models | Retrospective datasets |  |  | p. 3 ✓ “Compared to the existing FMs, EyeFM achieved similar or better performance than the prior benchmarking models in single-modality disease detection” |
| T1 | T1 |  |  | EyeFM | EyeFM model | Retrospective datasets |  |  | p. 3 ✓ “Compared to the existing FMs, EyeFM achieved similar or better performance than the prior benchmarking models in single-modality disease detection” |
| T2 | T2 | yes | other_ai | MedSAM | MedSAM model | Retrospective datasets |  |  | p. 3 ✓ “EyeFM showed higher Dice similarity coefficients in lesion segmentation tasks on both CFP and OCT compared to MedSAM” |
| T3 | T2 |  |  | EyeFM | EyeFM model | Retrospective datasets |  |  | p. 3 ✓ “EyeFM showed higher Dice similarity coefficients in lesion segmentation tasks on both CFP and OCT compared to MedSAM” |
| T4 | T3 | yes | other_ai | ImageNET and RETFound | ImageNET and RETFound models | Retrospective datasets |  |  | p. 3 ✓ “EyeFM achieved the best performance compared to ImageNET and RETFound (P < 0.001).” |
| T5 | T3 |  |  | EyeFM | EyeFM model | Retrospective datasets |  |  | p. 3 ✓ “EyeFM achieved the best performance compared to ImageNET and RETFound (P < 0.001).” |
| T6 | T4 | yes | other_ai | Single-modality input | Single-modality AI input | Retrospective datasets |  |  | p. 3 ✓ “The performance of EyeFM in detecting AMD with integrated input... was better than single-modality input” |
| T7 | T4 |  |  | EyeFM with integrated input | EyeFM with integrated input | Retrospective datasets |  |  | p. 3 ✓ “The performance of EyeFM in detecting AMD with integrated input... was better than single-modality input” |
| T8 | T5 | yes | other_ai | LLaVA and Llama 3.2 | LLaVA and Llama 3.2 models | Retrospective datasets |  |  | p. 3 ✓ “EyeFM achieved higher automatic metrics scores than LLaVA and Llama 3.2” |
| T9 | T5 |  |  | EyeFM | EyeFM model | Retrospective datasets |  |  | p. 3 ✓ “EyeFM achieved higher automatic metrics scores than LLaVA and Llama 3.2” |
| T10 | T6 | yes | expert_benchmark | Ophthalmologists | Unassisted experts | 4 ophthalmologists |  |  | p. 3 ✓ “In the head-to-head comparison for 300 pairs of VQA with ophthalmologists, EyeFM-generated answers scored higher summed rating” |
| T11 | T6 |  |  | EyeFM | EyeFM model | Retrospective datasets |  |  | p. 3 ✓ “In the head-to-head comparison for 300 pairs of VQA with ophthalmologists, EyeFM-generated answers scored higher summed rating” |
| T12 | T7 | yes | other_ai | LLaVA | LLaVA model | Retrospective datasets |  |  | p. 3 ✓ “where EyeFM achieved significantly higher accuracy than LLaVA” |
| T13 | T7 |  |  | EyeFM | EyeFM model | Retrospective datasets |  |  | p. 3 ✓ “where EyeFM achieved significantly higher accuracy than LLaVA” |
| T14 | T8 | yes | no_ai_concurrent | Ophthalmologists alone | Performing alone | 32 ophthalmologists | 32 | p. 12 ✓ “we invited 32 ophthalmologists from six countries” | p. 3 ✓ “Compared to performing alone, ophthalmologists with EyeFM copilot showed a significant increase in sensitivity” |
| T15 | T8 |  |  | EyeFM aided (original) | EyeFM copilot (original version) | 32 ophthalmologists | 32 | p. 12 ✓ “we invited 32 ophthalmologists from six countries” | p. 3 ✓ “Compared to performing alone, ophthalmologists with EyeFM copilot showed a significant increase in sensitivity” |
| T16 | T8 |  |  | EyeFM aided (human-in-the-loop) | EyeFM copilot (human-in-the-loop version) | 32 ophthalmologists | 32 | p. 12 ✓ “we invited 32 ophthalmologists from six countries” | p. 3 ✓ “increased sensitivity was found when ophthalmologists were copiloted by the human-in-the-loop version of EyeFM compared to the original version.” |
| T17 | T8 | yes | ai_alone | EyeFM model (original) | EyeFM model output without human | Retrospective datasets |  |  | p. 8 ✓ “the human-in-the-loop feedback allows EyeFM to evolve continually (65.0% versus 57.1% for glaucoma, P < 0.001) by learning from clinicians in practice.” |
| T18 | T8 |  |  | EyeFM model (human-in-the-loop) | EyeFM human-in-the-loop model output | Retrospective datasets |  |  | p. 8 ✓ “the human-in-the-loop feedback allows EyeFM to evolve continually (65.0% versus 57.1% for glaucoma, P < 0.001) by learning from clinicians in practice.” |
| T19 | T9 | yes | no_ai_concurrent | Ophthalmologists reading CFP alone | Reading CFP alone | 32 ophthalmologists | 32 | p. 12 ✓ “we invited 32 ophthalmologists from six countries” | p. 3 ✓ “For cross-modality disease detection, compared to ophthalmologists alone... ophthalmologists with EyeFM copilot showed increased sensitivity” |
| T20 | T9 |  |  | EyeFM aided (reading CFP) | Reading CFP with EyeFM copilot | 32 ophthalmologists | 32 | p. 12 ✓ “we invited 32 ophthalmologists from six countries” | p. 3 ✓ “For cross-modality disease detection, compared to ophthalmologists alone... ophthalmologists with EyeFM copilot showed increased sensitivity” |
| T21 | T9 | yes | no_ai_concurrent | Ophthalmologists reading OCT alone | Reading OCT alone | 32 ophthalmologists | 32 | p. 12 ✓ “we invited 32 ophthalmologists from six countries” | p. 5 ✓ “ophthalmologists reading CFP with EyeFM copilot showed higher specificity... and spent less time comparing with reading OCT alone” |
| T22 | T10 | yes | no_ai_concurrent | Ophthalmologists without copilot | Without copilot | 6 ophthalmologists | 6 | p. 12 ✓ “inviting six ophthalmologists (three junior and three senior) to give diagnoses” | p. 5 ✓ “ophthalmologists with EyeFM copilot also showed increased accuracy in rare disease diagnosis test when compared to ophthalmologists without copilot” |
| T23 | T10 |  |  | Ophthalmologists with EyeFM copilot | EyeFM copilot | 6 ophthalmologists | 6 | p. 12 ✓ “inviting six ophthalmologists (three junior and three senior) to give diagnoses” | p. 5 ✓ “ophthalmologists with EyeFM copilot also showed increased accuracy in rare disease diagnosis test when compared to ophthalmologists without copilot” |
| T24 | T11 | yes | no_ai_concurrent | Ophthalmologists alone | Writing reports alone | 12 ophthalmologists | 12 | p. 12 ✓ “The reader study for image report invited 12 ophthalmologists” | p. 5 ✓ “image reports written by ophthalmologists with EyeFM copilot showed higher summed rating... compared to those written by ophthalmologists alone” |
| T25 | T11 |  |  | Ophthalmologists with EyeFM copilot | Writing reports with EyeFM copilot | 12 ophthalmologists | 12 | p. 12 ✓ “The reader study for image report invited 12 ophthalmologists” | p. 5 ✓ “image reports written by ophthalmologists with EyeFM copilot showed higher summed rating... compared to those written by ophthalmologists alone” |
| T26 | T12 | yes | no_ai_prior | Unassisted arm (Jan.) | Assessed by junior eyecare providers alone | 4 junior eyecare providers |  |  | p. 5 ✓ “with the unassisted arm assessed by junior eyecare providers alone and the EyeFM arm assessed by junior eyecare providers with EyeFM copilot.” |
| T27 | T12 |  |  | EyeFM arm (Feb.) | Assessed by junior eyecare providers with EyeFM copilot | 4 junior eyecare providers |  |  | p. 5 ✓ “with the unassisted arm assessed by junior eyecare providers alone and the EyeFM arm assessed by junior eyecare providers with EyeFM copilot.” |
| T28 | T13 | yes | no_ai_concurrent | Control group | Standard screening by ophthalmologists alone | Participants in the RCT | 334 | p. 2 ✓ “Allocated to control group and received fundus disease screening from ophthalmologists (n = 334)” | p. 2 ✓ “allocated to control group and received fundus disease screening from ophthalmologists” |
| T29 | T13 |  |  | Intervention group | Screening with EyeFM copilot | Participants in the RCT | 334 | p. 2 ✓ “Allocated to intervention group and received fundus disease screening from ophthalmologists with EyeFM copilot (n = 334)” | p. 2 ✓ “Allocated to intervention group and received fundus disease screening from ophthalmologists with EyeFM copilot” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_auroc | AUROC |  | up | performance | other | productivity_quality | output | Model prediction evaluated against ground truth | p. 3 ✓ “area under the receiver operating characteristic curve (AUROC): 0.883” |
| out_dice | Dice similarity coefficient |  | up | performance | other | productivity_quality | output | Comparison of predicted mask to ground truth | p. 3 ✓ “EyeFM showed higher Dice similarity coefficients in lesion segmentation tasks on both CFP and OCT” |
| out_auto_metric | Automatic metrics scores |  | up | performance | rating | productivity_quality | output | Computed using METEOR and ROUGE | p. 3 ✓ “EyeFM achieved higher automatic metrics scores than LLaVA and Llama 3.2” |
| out_summed_rating | Summed rating | points | up | performance | rating | productivity_quality | output | Evaluation by expert panel on Likert scales | p. 3 ✓ “EyeFM-generated answers scored higher summed rating... owing to higher empathy... and similar quality and potential harm” |
| out_empathy | Empathy | points | up | performance | rating | productivity_quality | output | Graded on a five-class Likert scale | p. 3 ✓ “EyeFM-generated answers scored higher summed rating... owing to higher empathy... and similar quality and potential harm” |
| out_quality | Quality | points | up | performance | rating | productivity_quality | output | Graded on a five-class Likert scale | p. 3 ✓ “EyeFM-generated answers scored higher summed rating... owing to higher empathy... and similar quality and potential harm” |
| out_harm | Potential harm | points | down | performance | rating | productivity_quality | output | Graded on a five-class Likert scale | p. 3 ✓ “EyeFM-generated answers scored higher summed rating... owing to higher empathy... and similar quality and potential harm” |
| out_accuracy | Accuracy | share | up | performance | pass_rate | productivity_quality | output | Proportion of correct diagnosis | p. 3 ✓ “where EyeFM achieved significantly higher accuracy than LLaVA” |
| out_sens | Sensitivity | share | up | performance | pass_rate | productivity_quality | output | Comparison against ground truth ICD-10 codes | p. 3 ✓ “ophthalmologists with EyeFM copilot showed a significant increase in sensitivity for detecting common eye diseases” |
| out_spec | Specificity | share | up | performance | pass_rate | productivity_quality | output | Comparison against ground truth ICD-10 codes | p. 3 ✓ “ophthalmologists with EyeFM copilot showed a significant increase in sensitivity for detecting common eye diseases... with no significant difference in specificity” |
| out_time | Time taken | seconds | down | performance | duration | productivity_time | worker | Time recorded | p. 5 ✓ “with an average of 63.3... fewer seconds taken for each report.” |
| out_diag_rate | Correct diagnosis rate | share | up | performance | pass_rate | productivity_quality | output | Compared with consultant-level reviewer based on CFP+OCT | p. 6 ✓ “the correct diagnosis rate was significantly higher in the intervention group... compared to the control group” |
| out_ref_rate | Correct referral rate | share | up | performance | pass_rate | productivity_quality | output | Compared with consultant-level reviewer | p. 6 ✓ “and the correct referral rate showed the same trend” |
| out_score_overall | Standardization score of reports | points | up | performance | rating | productivity_quality | output | Graded according to clinical guidelines on four axes | p. 6 ✓ “the standardization score of reports was significantly higher in the intervention group compared to the control group” |
| out_score_comp | Score for completeness | points | up | performance | rating | productivity_quality | output | Graded according to clinical guidelines on a Likert scale | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| out_score_corr | Score for correctness | points | up | performance | rating | productivity_quality | output | Graded according to clinical guidelines on a Likert scale | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| out_score_nec | Score for necessity | points | up | performance | rating | productivity_quality | output | Graded according to clinical guidelines on a Likert scale | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| out_score_safe | Score for safety | points | up | performance | rating | productivity_quality | output | Graded according to clinical guidelines on a Likert scale | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| out_sat | Patient satisfaction |  | up | subjective |  | secondary_outcome | recipient | Self-reported on a five-class Likert scale | p. 6 ✓ “Participants in the intervention and control groups expressed similar satisfaction regarding the screening experience” |
| out_comp_mgt | Compliance with self-management suggestions | share | up | behaviour |  | secondary_outcome | recipient | Self-reported compliance during telephone follow-up | p. 6 ✓ “Participants in the intervention group showed significantly higher compliance with self-management suggestions compared to the control group” |
| out_comp_ref | Compliance with referral suggestion | share | up | behaviour |  | secondary_outcome | recipient | Self-reported compliance during telephone follow-up | p. 6 ✓ “as well as higher compliance with referral suggestion” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | T1 | T1 vs C | out_auroc | full sample |  | ai_vs_ai | not_applicable | Extended Data Fig. 4 | In Retrospective single-modality disease detection, EyeFM versus Prior benchmarking models on AUROC | p. 3 ✓ “Compared to the existing FMs, EyeFM achieved similar or better performance than the prior benchmarking models in single-modality disease detection” |
| est_2 | T2 | T3 vs T2 | out_dice | full sample |  | ai_vs_ai | not_applicable | Extended Data Fig. 4 | In Retrospective lesion segmentation, EyeFM versus MedSAM on Dice similarity coefficient | p. 3 ✓ “EyeFM showed higher Dice similarity coefficients in lesion segmentation tasks on both CFP and OCT compared to MedSAM” |
| est_3 | T3 | T5 vs T4 | out_auroc | full sample |  | ai_vs_ai | not_applicable | Extended Data Fig. 4 | In Retrospective cross-modality disease detection, EyeFM versus ImageNET and RETFound on AUROC | p. 3 ✗ “Using central-involved diabetic macular edema... as an example, EyeFM achieved the best performance compared to ImageNET and RETFound” |
| est_4 | T4 | T7 vs T6 | out_auroc | full sample |  | ai_vs_ai | not_applicable |  | In Retrospective integrated-modality disease diagnosis, EyeFM with integrated input versus Single-modality input on AUROC | p. 3 ✓ “The performance of EyeFM in detecting AMD with integrated input... was better than single-modality input” |
| est_5 | T5 | T9 vs T8 | out_auto_metric | full sample |  | ai_vs_ai | not_applicable | Extended Data Fig. 4 | In Retrospective image report generation, EyeFM versus LLaVA and Llama 3.2 on Automatic metrics scores | p. 3 ✓ “For image report generation using original clinical reports as reference, EyeFM achieved higher automatic metrics scores than LLaVA and Llama 3.2” |
| est_6 | T6 | T11 vs T10 | out_summed_rating | full sample |  | vs_benchmark | not_applicable | Extended Data Fig. 4 | In Retrospective vision question answering (VQA), EyeFM versus Ophthalmologists on Summed rating | p. 3 ✓ “In the head-to-head comparison for 300 pairs of VQA with ophthalmologists, EyeFM-generated answers scored higher summed rating” |
| est_7 | T6 | T11 vs T10 | out_empathy | full sample |  | vs_benchmark | not_applicable | Extended Data Fig. 4 | In Retrospective vision question answering (VQA), EyeFM versus Ophthalmologists on Empathy | p. 3 ✓ “EyeFM-generated answers scored higher summed rating... owing to higher empathy... and similar quality and potential harm” |
| est_8 | T6 | T11 vs T10 | out_quality | full sample |  | vs_benchmark | not_applicable | Extended Data Fig. 4 | In Retrospective vision question answering (VQA), EyeFM versus Ophthalmologists on Quality | p. 3 ✓ “EyeFM-generated answers scored higher summed rating... owing to higher empathy... and similar quality and potential harm” |
| est_9 | T6 | T11 vs T10 | out_harm | full sample |  | vs_benchmark | not_applicable | Extended Data Fig. 4 | In Retrospective vision question answering (VQA), EyeFM versus Ophthalmologists on Potential harm | p. 3 ✓ “EyeFM-generated answers scored higher summed rating... owing to higher empathy... and similar quality and potential harm” |
| est_10 | T7 | T13 vs T12 | out_accuracy | full sample |  | ai_vs_ai | not_applicable |  | In Retrospective rare disease diagnosis, EyeFM versus LLaVA on Accuracy | p. 3 ✓ “where EyeFM achieved significantly higher accuracy than LLaVA” |
| est_11 | T8 | T15 vs T14 | out_sens | full sample |  | ai_vs_no_ai | itt | Fig. 3 | In Multicountry reader study for single-modality disease detection, EyeFM aided (original) versus Ophthalmologists alone on Sensitivity | p. 3 ✓ “Compared to performing alone, ophthalmologists with EyeFM copilot showed a significant increase in sensitivity for detecting common eye diseases” |
| est_12 | T8 | T15 vs T14 | out_spec | full sample |  | ai_vs_no_ai | itt | Fig. 3 | In Multicountry reader study for single-modality disease detection, EyeFM aided (original) versus Ophthalmologists alone on Specificity | p. 3 ✓ “Compared to performing alone, ophthalmologists with EyeFM copilot showed a significant increase in sensitivity for detecting common eye diseases... with no significant difference in specificity” |
| est_13 | T8 | T15 vs T14 | out_time | full sample |  | ai_vs_no_ai | itt | Fig. 3 | In Multicountry reader study for single-modality disease detection, EyeFM aided (original) versus Ophthalmologists alone on Time taken | p. 3 ✓ “Compared to performing alone, ophthalmologists with EyeFM copilot showed a significant increase in sensitivity for detecting common eye diseases” |
| est_14 | T8 | T16 vs T15 | out_sens | full sample |  | ai_variant | itt | Fig. 3 | In Multicountry reader study for single-modality disease detection, EyeFM aided (human-in-the-loop) versus EyeFM aided (original) on Sensitivity | p. 3 ✓ “increased sensitivity was found when ophthalmologists were copiloted by the human-in-the-loop version of EyeFM compared to the original version.” |
| est_15 | T8 | T18 vs T17 | out_sens | full sample |  | ai_variant | not_applicable | Fig. 3 | In Multicountry reader study for single-modality disease detection, EyeFM model (human-in-the-loop) versus EyeFM model (original) on Sensitivity | p. 8 ✓ “the human-in-the-loop feedback allows EyeFM to evolve continually (65.0% versus 57.1% for glaucoma, P < 0.001) by learning from clinicians in practice.” |
| est_16 | T9 | T20 vs T19 | out_sens | full sample |  | ai_vs_no_ai | itt | Fig. 3 | In Multicountry reader study for cross-modality disease detection, EyeFM aided (reading CFP) versus Ophthalmologists reading CFP alone on Sensitivity | p. 3 ✓ “For cross-modality disease detection, compared to ophthalmologists alone... ophthalmologists with EyeFM copilot showed increased sensitivity” |
| est_17 | T9 | T20 vs T19 | out_spec | full sample |  | ai_vs_no_ai | itt | Fig. 3 | In Multicountry reader study for cross-modality disease detection, EyeFM aided (reading CFP) versus Ophthalmologists reading CFP alone on Specificity | p. 3 ✓ “For cross-modality disease detection, compared to ophthalmologists alone... ophthalmologists with EyeFM copilot showed increased sensitivity” |
| est_18 | T9 | T20 vs T21 | out_spec | full sample |  | ai_vs_no_ai | itt |  | In Multicountry reader study for cross-modality disease detection, EyeFM aided (reading CFP) versus Ophthalmologists reading OCT alone on Specificity | p. 5 ✓ “ophthalmologists reading CFP with EyeFM copilot showed higher specificity... and spent less time comparing with reading OCT alone” |
| est_19 | T9 | T20 vs T21 | out_time | full sample |  | ai_vs_no_ai | itt |  | In Multicountry reader study for cross-modality disease detection, EyeFM aided (reading CFP) versus Ophthalmologists reading OCT alone on Time taken | p. 5 ✓ “ophthalmologists reading CFP with EyeFM copilot showed higher specificity... and spent less time comparing with reading OCT alone” |
| est_20 | T10 | T23 vs T22 | out_accuracy | full sample |  | ai_vs_no_ai | itt |  | In Reader study for rare disease diagnosis, Ophthalmologists with EyeFM copilot versus Ophthalmologists without copilot on Accuracy | p. 5 ✓ “ophthalmologists with EyeFM copilot also showed increased accuracy in rare disease diagnosis test when compared to ophthalmologists without copilot” |
| est_21 | T11 | T25 vs T24 | out_summed_rating | full sample |  | ai_vs_no_ai | itt | Fig. 3 | In Reader study for image report writing, Ophthalmologists with EyeFM copilot versus Ophthalmologists alone on Summed rating | p. 5 ✓ “image reports written by ophthalmologists with EyeFM copilot showed higher summed rating... compared to those written by ophthalmologists alone” |
| est_22 | T11 | T25 vs T24 | out_time | full sample |  | ai_vs_no_ai | itt | Fig. 3 | In Reader study for image report writing, Ophthalmologists with EyeFM copilot versus Ophthalmologists alone on Time taken | p. 5 ✓ “with an average of 63.3... fewer seconds taken for each report.” |
| est_23 | T12 | T27 vs T26 | out_sens | Primary care center with CFP test |  | ai_vs_no_ai | itt | Fig. 4 | In Multicenter real-world study, EyeFM arm (Feb.) versus Unassisted arm (Jan.) on Sensitivity, for Primary care center with CFP test | p. 5 ✓ “Among participants who underwent CFP examination only, the sensitivity for common eye diseases was higher in the EyeFM arm than in the unassisted arm at both centers” |
| est_24 | T12 | T27 vs T26 | out_sens | Tertiary care center with CFP test |  | ai_vs_no_ai | itt | Fig. 4 | In Multicenter real-world study, EyeFM arm (Feb.) versus Unassisted arm (Jan.) on Sensitivity, for Tertiary care center with CFP test | p. 5 ✓ “Among participants who underwent CFP examination only, the sensitivity for common eye diseases was higher in the EyeFM arm than in the unassisted arm at both centers” |
| est_25 | T12 | T27 vs T26 | out_diag_rate | Tertiary care center with both CFP and OCT tests |  | ai_vs_no_ai | itt | Fig. 4 | In Multicenter real-world study, EyeFM arm (Feb.) versus Unassisted arm (Jan.) on Correct diagnosis rate, for Tertiary care center with both CFP and OCT tests | p. 5 ✓ “those in the EyeFM arm... had higher diagnosis accuracy for all three diseases when compared to those in the unassisted arm” |
| est_26 | T12 | T27 vs T26 | out_time | full sample |  | ai_vs_no_ai | itt |  | In Multicenter real-world study, EyeFM arm (Feb.) versus Unassisted arm (Jan.) on Time taken | p. 5 ✓ “Decreased time consumption was found in both conditions... providing further evidence of EyeFM copilot's improvement to the efficiency” |
| est_27 | T13 | T29 vs T28 | out_diag_rate | full sample |  | ai_vs_no_ai | itt | Fig. 5 | In Double-masked RCT for disease screening, Intervention group versus Control group on Correct diagnosis rate | p. 6 ✓ “the correct diagnosis rate was significantly higher in the intervention group... compared to the control group” |
| est_28 | T13 | T29 vs T28 | out_diag_rate | sex subgroups |  | ai_vs_no_ai | itt |  | In Double-masked RCT for disease screening, Intervention group versus Control group on Correct diagnosis rate, for sex subgroups | p. 6 ✓ “These results remained consistent across sex and age subgroups” |
| est_29 | T13 | T29 vs T28 | out_diag_rate | age subgroups |  | ai_vs_no_ai | itt |  | In Double-masked RCT for disease screening, Intervention group versus Control group on Correct diagnosis rate, for age subgroups | p. 6 ✓ “These results remained consistent across sex and age subgroups” |
| est_30 | T13 | T29 vs T28 | out_diag_rate | referable macular diseases |  | ai_vs_no_ai | itt | Fig. 5 | In Double-masked RCT for disease screening, Intervention group versus Control group on Correct diagnosis rate, for referable macular diseases | p. 6 ✓ “The intervention group showed significant improvement in diagnostic accuracy, especially for referable macular diseases” |
| est_31 | T13 | T29 vs T28 | out_diag_rate | participants with combined diseases |  | ai_vs_no_ai | itt |  | In Double-masked RCT for disease screening, Intervention group versus Control group on Correct diagnosis rate, for participants with combined diseases | p. 6 ✓ “the intervention group showed a higher correct diagnosis rate for participants with combined diseases” |
| est_32 | T13 | T29 vs T28 | out_ref_rate | full sample |  | ai_vs_no_ai | itt | Fig. 5 | In Double-masked RCT for disease screening, Intervention group versus Control group on Correct referral rate | p. 6 ✓ “and the correct referral rate showed the same trend” |
| est_33 | T13 | T29 vs T28 | out_ref_rate | sex subgroups |  | ai_vs_no_ai | itt |  | In Double-masked RCT for disease screening, Intervention group versus Control group on Correct referral rate, for sex subgroups | p. 6 ✓ “These results remained consistent across sex and age subgroups” |
| est_34 | T13 | T29 vs T28 | out_ref_rate | age subgroups |  | ai_vs_no_ai | itt |  | In Double-masked RCT for disease screening, Intervention group versus Control group on Correct referral rate, for age subgroups | p. 6 ✓ “These results remained consistent across sex and age subgroups” |
| est_35 | T13 | T29 vs T28 | out_score_overall | full sample |  | ai_vs_no_ai | itt | Fig. 5 | In Double-masked RCT for disease screening, Intervention group versus Control group on Standardization score of reports | p. 6 ✓ “the standardization score of reports was significantly higher in the intervention group compared to the control group” |
| est_36 | T13 | T29 vs T28 | out_score_comp | full sample |  | ai_vs_no_ai | itt | Fig. 5 | In Double-masked RCT for disease screening, Intervention group versus Control group on Score for completeness | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| est_37 | T13 | T29 vs T28 | out_score_corr | full sample |  | ai_vs_no_ai | itt | Fig. 5 | In Double-masked RCT for disease screening, Intervention group versus Control group on Score for correctness | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| est_38 | T13 | T29 vs T28 | out_score_nec | full sample |  | ai_vs_no_ai | itt | Fig. 5 | In Double-masked RCT for disease screening, Intervention group versus Control group on Score for necessity | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| est_39 | T13 | T29 vs T28 | out_score_safe | full sample |  | ai_vs_no_ai | itt | Fig. 5 | In Double-masked RCT for disease screening, Intervention group versus Control group on Score for safety | p. 6 ✓ “Improvement was significant for both examination suggestions and management suggestions in all four grading axes, including completeness, correctness, necessity and safety” |
| est_40 | T13 | T29 vs T28 | out_sat | full sample |  | ai_vs_no_ai | itt |  | In Double-masked RCT for disease screening, Intervention group versus Control group on Patient satisfaction | p. 6 ✓ “Participants in the intervention and control groups expressed similar satisfaction regarding the screening experience” |
| est_41 | T13 | T29 vs T28 | out_comp_mgt | full sample | 2-week follow-up | ai_vs_no_ai | itt | Fig. 5 | In Double-masked RCT for disease screening, Intervention group versus Control group on Compliance with self-management suggestions, at 2-week follow-up | p. 6 ✓ “Participants in the intervention group showed significantly higher compliance with self-management suggestions compared to the control group” |
| est_42 | T13 | T29 vs T28 | out_comp_ref | full sample | 2-week follow-up | ai_vs_no_ai | itt | Fig. 5 | In Double-masked RCT for disease screening, Intervention group versus Control group on Compliance with referral suggestion, at 2-week follow-up | p. 6 ✓ “as well as higher compliance with referral suggestion” |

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

### Extended Data Table 1 (p. 21) — Demographic characteristics of eyecare providers who participated in EyeFM validation Detailed information of our large EyeFM global ophthalmologist group involved in comprehensive validation experiments. The number, origin and clinical experience of participating ophthalmologists are listed for each experiment. aExact number is listed when the participant number was less than 3.

Cells found on the page: 0/0 (empty).



### Fig. 1 (p. 2) — CONSORT diagram of the RCT . A total of 689 participants were assessed for eligibility, of whom 668 were enrolled as participants and randomly allocated into control and intervention groups. All participants received screening reports and were analyzed for primary outcomes and secondary outcomes 1 and 2. In total, 318 of the participants ended the trial after that because they had no retinal diseases for further referral or management. T en of the remaining 350 participants were lost to follow-up. All 340 participants who received follow-up were analyzed for secondary outcome 3.

CONSORT flowchart mapping arms and attrition.

| label | value |
|---|---|
| Assessed for eligibility | n = 689 |
| Excluded | n = 21 |
| Not meeting inclusion criteria | n = 15 |
| Declined to participate | n = 6 |
| Allocated to control group | n = 334 |
| Did not receive allocated intervention (control) | n = 0 |
| Randomization in patient level | N = 668 |
| Allocated to intervention group | n = 334 |
| Did not receive allocated intervention (intervention) | n = 0 |
| Follow-up (control) | n = 178 |
| End the trial (control) | n = 156 |
| Without fundus abnormality (control) | n = 156 |
| Lost to follow-up (control) | n = 5 |
| Received follow-up (control) | n = 173 |
| Follow-up (intervention) | n = 172 |
| End the trial (intervention) | n = 162 |
| Without fundus abnormality (intervention) | n = 162 |
| Lost to follow-up (intervention) | n = 5 |
| Received follow-up (intervention) | n = 167 |
| Analyzed (control primary) | n = 334 |
| Excluded from analysis (control primary) | n = 0 |
| Analyzed (intervention primary) | n = 334 |
| Excluded from analysis (intervention primary) | n = 0 |
| Analyzed (control secondary) | n = 173 |
| Excluded from analysis (control secondary) | n = 0 |
| Analyzed (intervention secondary) | n = 167 |
| Excluded from analysis (intervention secondary) | n = 0 |
| assessed for eligibility (caption) | 689 |
| enrolled as participants (caption) | 668 |
| ended the trial (caption) | 318 |
| remaining participants (caption) | 350 |
| lost to follow-up (caption) | Ten |
| received follow-up (caption) | 340 |
| analyzed for secondary outcome 3 (caption) | 340 |

Numbers found on the page: 33/33.

### Fig. 2 (p. 3) — Overview of EyeFM model structure and validation experiments.

Study arms diagram spanning pages 3 and 4.

| label | value |
|---|---|
| C o n t r o l g r o u p | n = 334 |
| I n t e r v e n t i o n g r o u p | n = 334 |
| Masked a n d r a n d o m i z e d | n = 668 |
| images of five modalities | 14.5 million |
| clinical texts | 0.4 million |
| images in five modalities (caption) | 14.5 million |
| ophthalmologists from six countries (caption) | 44 |
| participants (caption) | 688 |
| ophthalmologists (caption) | 16 |

Numbers found on the page: 9/9.

### Fig. 3 (p. 5) — Experiment 2a: reader studies to validate the EyeFM copilot.

Bar charts depicting reader study performances.

| label | value |
|---|---|
| Sensitivity / Specificity rate | 39.6 |
| Sensitivity / Specificity rate | 47.5 |
| Sensitivity / Specificity rate | 90.4 |
| Sensitivity / Specificity rate | 95.0 |
| Sensitivity / Specificity rate | 67.9 |
| Sensitivity / Specificity rate | 76.6 |
| Sensitivity / Specificity rate | 51.7 |
| Sensitivity / Specificity rate | 69.2 |
| Sensitivity / Specificity rate | 44.2 |
| Sensitivity / Specificity rate | 50.4 |
| Time (s) | 16.3 |
| Time (s) | 2.1 |
| Time (s) | 2.1 |
| Time (s) | 0.8 |
| Time (s) | 11.3 |
| Time (s) | 3.8 |
| Time (s) | 18.8 |
| Time (s) | 3.3 |
| Time (s) | 7.5 |
| Time (s) | 4.3 |
| Time (s) | 20.8 |
| Time (s) | 19.6 |
| Time (s) | 29.6 |
| Time (s) | 27.5 |
| Proportion (%) | 0 |
| Proportion (%) | 50 |
| Proportion (%) | 100 |
| sample size referable DR sensitivity (caption) | 1,856 |
| sample size glaucoma suspect sensitivity (caption) | 374 |
| sample size AMD suspect sensitivity (caption) | 464 |
| sample size referable DR specificity (caption) | 3,944 |
| sample size glaucoma suspect specificity (caption) | 5,426 |
| sample size AMD suspect specificity (caption) | 5,336 |
| sample size cross-modality sensitivity (caption) | 1,920 |
| sample size cross-modality specificity (caption) | 4,060 |
| total reports per group (caption) | 240 |

Numbers found on the page: 36/36.

### Fig. 4 (p. 6) — Experiment 2b: multicenter real-world study to validate EyeFM copilot.

Confusion matrices for disease detection.

| label | value |
|---|---|
| Unassisted arm (Jan.) participants (Primary) | 77 |
| Unassisted arm (Jan.) eyes (Primary) | 133 |
| EyeFM arm (Feb.) participants (Primary) | 60 |
| EyeFM arm (Feb.) eyes (Primary) | 98 |
| Unassisted arm (Jan.) participants (Tertiary) | 418 |
| Unassisted arm (Jan.) eyes (Tertiary) | 709 |
| EyeFM arm (Feb.) participants (Tertiary) | 266 |
| EyeFM arm (Feb.) eyes (Tertiary) | 458 |
| CFP only participants (Unassisted Tertiary) | 308 |
| CFP only eyes (Unassisted Tertiary) | 504 |
| CFP + OCT participants (Unassisted Tertiary) | 110 |
| CFP + OCT eyes (Unassisted Tertiary) | 205 |
| CFP only participants (EyeFM Tertiary) | 196 |
| CFP only eyes (EyeFM Tertiary) | 325 |
| CFP + OCT participants (EyeFM Tertiary) | 70 |
| CFP + OCT eyes (EyeFM Tertiary) | 133 |
| Referable DR (Unassisted, Primary) Yes/Yes % | 81.58% |
| Referable DR (Unassisted, Primary) Yes/Yes n | n = 31 |
| Referable DR (Unassisted, Primary) Yes/No % | 18.42% |
| Referable DR (Unassisted, Primary) Yes/No n | n = 7 |
| Referable DR (Unassisted, Primary) No/No % | 96.84% |
| Referable DR (Unassisted, Primary) No/No n | n = 92 |
| Referable DR (Unassisted, Primary) No/Yes % | 3.16% |
| Referable DR (Unassisted, Primary) No/Yes n | n = 3 |
| Referable DR (EyeFM, Primary) Yes/Yes % | 97.06% |
| Referable DR (EyeFM, Primary) Yes/Yes n | n = 33 |
| Referable DR (EyeFM, Primary) Yes/No % | 2.94% |
| Referable DR (EyeFM, Primary) Yes/No n | n = 1 |
| Referable DR (EyeFM, Primary) No/No % | 100.00% |
| Referable DR (EyeFM, Primary) No/No n | n = 64 |
| Referable DR (EyeFM, Primary) No/Yes % | 0.00% |
| Referable DR (EyeFM, Primary) No/Yes n | n = 0 |
| Glaucoma suspect (Unassisted, Primary) Yes/Yes % | 52.94% |
| Glaucoma suspect (Unassisted, Primary) Yes/Yes n | n = 9 |
| Glaucoma suspect (Unassisted, Primary) Yes/No % | 47.06% |
| Glaucoma suspect (Unassisted, Primary) Yes/No n | n = 8 |
| Glaucoma suspect (Unassisted, Primary) No/No % | 87.93% |
| Glaucoma suspect (Unassisted, Primary) No/No n | n = 102 |
| Glaucoma suspect (Unassisted, Primary) No/Yes % | 12.07% |
| Glaucoma suspect (Unassisted, Primary) No/Yes n | n = 14 |
| Glaucoma suspect (EyeFM, Primary) Yes/Yes % | 81.25% |
| Glaucoma suspect (EyeFM, Primary) Yes/Yes n | n = 13 |
| Glaucoma suspect (EyeFM, Primary) Yes/No % | 18.75% |
| Glaucoma suspect (EyeFM, Primary) Yes/No n | n = 3 |
| Glaucoma suspect (EyeFM, Primary) No/No % | 87.80% |
| Glaucoma suspect (EyeFM, Primary) No/No n | n = 72 |
| Glaucoma suspect (EyeFM, Primary) No/Yes % | 12.20% |
| Glaucoma suspect (EyeFM, Primary) No/Yes n | n = 10 |
| AMD suspect (Unassisted, Primary) Yes/Yes % | 22.22% |
| AMD suspect (Unassisted, Primary) Yes/Yes n | n = 2 |
| AMD suspect (Unassisted, Primary) Yes/No % | 77.78% |
| AMD suspect (Unassisted, Primary) Yes/No n | n = 7 |
| AMD suspect (Unassisted, Primary) No/No % | 97.58% |
| AMD suspect (Unassisted, Primary) No/No n | n = 121 |
| AMD suspect (Unassisted, Primary) No/Yes % | 2.42% |
| AMD suspect (Unassisted, Primary) No/Yes n | n = 3 |
| AMD suspect (EyeFM, Primary) Yes/Yes % | 71.43% |
| AMD suspect (EyeFM, Primary) Yes/Yes n | n = 5 |
| AMD suspect (EyeFM, Primary) Yes/No % | 28.57% |
| AMD suspect (EyeFM, Primary) Yes/No n | n = 2 |
| AMD suspect (EyeFM, Primary) No/No % | 97.80% |
| AMD suspect (EyeFM, Primary) No/No n | n = 89 |
| AMD suspect (EyeFM, Primary) No/Yes % | 2.20% |
| AMD suspect (EyeFM, Primary) No/Yes n | n = 2 |
| Referable DR (Unassisted, Tertiary CFP) Yes/Yes % | 72.73% |
| Referable DR (Unassisted, Tertiary CFP) Yes/Yes n | n = 32 |
| Referable DR (Unassisted, Tertiary CFP) Yes/No % | 27.27% |
| Referable DR (Unassisted, Tertiary CFP) Yes/No n | n = 12 |
| Referable DR (Unassisted, Tertiary CFP) No/No % | 98.91% |
| Referable DR (Unassisted, Tertiary CFP) No/No n | n = 455 |
| Referable DR (Unassisted, Tertiary CFP) No/Yes % | 1.09% |
| Referable DR (Unassisted, Tertiary CFP) No/Yes n | n = 5 |
| Referable DR (EyeFM, Tertiary CFP) Yes/Yes % | 89.74% |
| Referable DR (EyeFM, Tertiary CFP) Yes/Yes n | n = 35 |
| Referable DR (EyeFM, Tertiary CFP) Yes/No % | 10.26% |
| Referable DR (EyeFM, Tertiary CFP) Yes/No n | n = 4 |
| Referable DR (EyeFM, Tertiary CFP) No/No % | 97.55% |
| Referable DR (EyeFM, Tertiary CFP) No/No n | n = 279 |
| Referable DR (EyeFM, Tertiary CFP) No/Yes % | 2.45% |
| Referable DR (EyeFM, Tertiary CFP) No/Yes n | n = 7 |
| Glaucoma suspect (Unassisted, Tertiary CFP) Yes/Yes % | 63.33% |
| Glaucoma suspect (Unassisted, Tertiary CFP) Yes/Yes n | n = 19 |
| Glaucoma suspect (Unassisted, Tertiary CFP) Yes/No % | 36.67% |
| Glaucoma suspect (Unassisted, Tertiary CFP) Yes/No n | n = 11 |
| Glaucoma suspect (Unassisted, Tertiary CFP) No/No % | 97.68% |
| Glaucoma suspect (Unassisted, Tertiary CFP) No/No n | n = 463 |
| Glaucoma suspect (Unassisted, Tertiary CFP) No/Yes % | 2.32% |
| Glaucoma suspect (Unassisted, Tertiary CFP) No/Yes n | n = 11 |
| Glaucoma suspect (EyeFM, Tertiary CFP) Yes/Yes % | 90.91% |
| Glaucoma suspect (EyeFM, Tertiary CFP) Yes/Yes n | n = 20 |
| Glaucoma suspect (EyeFM, Tertiary CFP) Yes/No % | 9.09% |
| Glaucoma suspect (EyeFM, Tertiary CFP) Yes/No n | n = 2 |
| Glaucoma suspect (EyeFM, Tertiary CFP) No/No % | 99.34% |
| Glaucoma suspect (EyeFM, Tertiary CFP) No/No n | n = 301 |
| Glaucoma suspect (EyeFM, Tertiary CFP) No/Yes % | 0.66% |
| Glaucoma suspect (EyeFM, Tertiary CFP) No/Yes n | n = 2 |
| AMD suspect (Unassisted, Tertiary CFP) Yes/Yes % | 46.15% |
| AMD suspect (Unassisted, Tertiary CFP) Yes/Yes n | n = 6 |
| AMD suspect (Unassisted, Tertiary CFP) Yes/No % | 53.85% |
| AMD suspect (Unassisted, Tertiary CFP) Yes/No n | n = 7 |
| AMD suspect (Unassisted, Tertiary CFP) No/No % | 98.57% |
| AMD suspect (Unassisted, Tertiary CFP) No/No n | n = 484 |
| AMD suspect (Unassisted, Tertiary CFP) No/Yes % | 1.43% |
| AMD suspect (Unassisted, Tertiary CFP) No/Yes n | n = 7 |
| AMD suspect (EyeFM, Tertiary CFP) Yes/Yes % | 81.82% |
| AMD suspect (EyeFM, Tertiary CFP) Yes/Yes n | n = 9 |
| AMD suspect (EyeFM, Tertiary CFP) Yes/No % | 18.18% |
| AMD suspect (EyeFM, Tertiary CFP) Yes/No n | n = 2 |
| AMD suspect (EyeFM, Tertiary CFP) No/No % | 99.36% |
| AMD suspect (EyeFM, Tertiary CFP) No/No n | n = 312 |
| AMD suspect (EyeFM, Tertiary CFP) No/Yes % | 0.64% |
| AMD suspect (EyeFM, Tertiary CFP) No/Yes n | n = 2 |
| Referable DR (Unassisted, Tertiary CFP+OCT) Yes/Yes % | 74.07% |
| Referable DR (Unassisted, Tertiary CFP+OCT) Yes/Yes n | n = 20 |
| Referable DR (Unassisted, Tertiary CFP+OCT) Yes/No % | 25.93% |
| Referable DR (Unassisted, Tertiary CFP+OCT) Yes/No n | n = 7 |
| Referable DR (Unassisted, Tertiary CFP+OCT) No/No % | 94.38% |
| Referable DR (Unassisted, Tertiary CFP+OCT) No/No n | n = 168 |
| Referable DR (Unassisted, Tertiary CFP+OCT) No/Yes % | 5.62% |
| Referable DR (Unassisted, Tertiary CFP+OCT) No/Yes n | n = 10 |
| Referable DR (EyeFM, Tertiary CFP+OCT) Yes/Yes % | 95.45% |
| Referable DR (EyeFM, Tertiary CFP+OCT) Yes/Yes n | n = 21 |
| Referable DR (EyeFM, Tertiary CFP+OCT) Yes/No % | 4.55% |
| Referable DR (EyeFM, Tertiary CFP+OCT) Yes/No n | n = 1 |
| Referable DR (EyeFM, Tertiary CFP+OCT) No/No % | 98.20% |
| Referable DR (EyeFM, Tertiary CFP+OCT) No/No n | n = 109 |
| Referable DR (EyeFM, Tertiary CFP+OCT) No/Yes % | 1.80% |
| Referable DR (EyeFM, Tertiary CFP+OCT) No/Yes n | n = 2 |
| Glaucoma suspect (Unassisted, Tertiary CFP+OCT) Yes/Yes % | 65.22% |
| Glaucoma suspect (Unassisted, Tertiary CFP+OCT) Yes/Yes n | n = 15 |
| Glaucoma suspect (Unassisted, Tertiary CFP+OCT) Yes/No % | 34.78% |
| Glaucoma suspect (Unassisted, Tertiary CFP+OCT) Yes/No n | n = 8 |
| Glaucoma suspect (Unassisted, Tertiary CFP+OCT) No/No % | 96.15% |
| Glaucoma suspect (Unassisted, Tertiary CFP+OCT) No/No n | n = 175 |
| Glaucoma suspect (Unassisted, Tertiary CFP+OCT) No/Yes % | 3.85% |
| Glaucoma suspect (Unassisted, Tertiary CFP+OCT) No/Yes n | n = 7 |
| Glaucoma suspect (EyeFM, Tertiary CFP+OCT) Yes/Yes % | 93.33% |
| Glaucoma suspect (EyeFM, Tertiary CFP+OCT) Yes/Yes n | n = 14 |
| Glaucoma suspect (EyeFM, Tertiary CFP+OCT) Yes/No % | 6.67% |
| Glaucoma suspect (EyeFM, Tertiary CFP+OCT) Yes/No n | n = 1 |
| Glaucoma suspect (EyeFM, Tertiary CFP+OCT) No/No % | 98.31% |
| Glaucoma suspect (EyeFM, Tertiary CFP+OCT) No/No n | n = 116 |
| Glaucoma suspect (EyeFM, Tertiary CFP+OCT) No/Yes % | 1.69% |
| Glaucoma suspect (EyeFM, Tertiary CFP+OCT) No/Yes n | n = 2 |
| AMD suspect (Unassisted, Tertiary CFP+OCT) Yes/Yes % | 45.45% |
| AMD suspect (Unassisted, Tertiary CFP+OCT) Yes/Yes n | n = 5 |
| AMD suspect (Unassisted, Tertiary CFP+OCT) Yes/No % | 54.55% |
| AMD suspect (Unassisted, Tertiary CFP+OCT) Yes/No n | n = 6 |
| AMD suspect (Unassisted, Tertiary CFP+OCT) No/No % | 96.39% |
| AMD suspect (Unassisted, Tertiary CFP+OCT) No/No n | n = 187 |
| AMD suspect (Unassisted, Tertiary CFP+OCT) No/Yes % | 3.61% |
| AMD suspect (Unassisted, Tertiary CFP+OCT) No/Yes n | n = 7 |
| AMD suspect (EyeFM, Tertiary CFP+OCT) Yes/Yes % | 88.89% |
| AMD suspect (EyeFM, Tertiary CFP+OCT) Yes/Yes n | n = 8 |
| AMD suspect (EyeFM, Tertiary CFP+OCT) Yes/No % | 11.11% |
| AMD suspect (EyeFM, Tertiary CFP+OCT) Yes/No n | n = 1 |
| AMD suspect (EyeFM, Tertiary CFP+OCT) No/No % | 99.19% |
| AMD suspect (EyeFM, Tertiary CFP+OCT) No/No n | n = 123 |
| AMD suspect (EyeFM, Tertiary CFP+OCT) No/Yes % | 0.81% |
| AMD suspect (EyeFM, Tertiary CFP+OCT) No/Yes n | n = 1 |

Numbers found on the page: 40/40.

### Fig. 5 (p. 7) — Experiment 3: RCT for clinical evidence of EyeFM copilot.

Clinical outcomes comparison in the RCT.

| label | value |
|---|---|
| sample size for each group (a, c, d) | 334 |
| sample size control group sensitivity | 52, 34, 38, 17, 10, 24 and 13 |
| sample size intervention group sensitivity | 47, 38, 33, 16, 10, 28 and 15 |
| sample size control group compliance | 173 |
| sample size intervention group compliance | 167 |

Numbers found on the page: 5/5.

### Extended Data Fig. 2 (p. 17) — The structural diagram of human-knowledge encoding in pretraining and application phase for EyeFM.

Model architecture description.

| label | value |
|---|---|
| parameters | 7 billion |

Numbers found on the page: 1/1.

### Extended Data Fig. 4 (p. 19) — Experiment 1 – Retrospective validation of EyeFM on multi-ethnic datasets.

Statistics from extended data validation.

| label | value |
|---|---|
| DR sample size | n=1501 |
| DR P value | P=0.042 |
| glaucoma suspect sample size | n=405 |
| glaucoma suspect P value | P=0.533 |
| AMD suspect sample size | n=370 |
| AMD suspect P value | P=0.627 |
| MMD sample size | n=643 |
| MMD P value | P=0.030 |
| ciDME sample size | n=523 |
| ciDME P value | P=0.002 |
| glaucoma sample size | n=412 |
| glaucoma P value | P=0.333 |
| AMD sample size | n=379 |
| AMD P value | n=0.036 |
| cataract detection sample size | n=198 |
| cataract detection P value | P=0.102 |
| HE segmentation sample size | n=13 |
| SE segmentation sample size | n=14 |
| HM segmentation sample size | n=27 |
| MA segmentation sample size | n=27 |
| haemorrhages segmentation P value | P=0.083 |
| OCT segmentation sample size | n=759 |
| cross-modality disease detection of ciDME sample size | n=405 |
| cross-modality disease detection of ciDME P value | P<0.001 |
| cross-modality disease detection of wet-AMD sample size | n=332 |
| cross-modality disease detection of wet-AMD P value | P=0.583 |
| Image-report generation sample size | n=500 |
| EyeFM VQA sample size | n=300 |
| ophthalmologists VQA sample size | n=1200 |

Numbers found on the page: 29/29.

### Numbers stated in the text

- p. 2 ✓ “Specifically, EyeFM used 14.5 million ocular images from five imaging modalities and 0.4 million correlated clinical texts sourced from multiethnic datasets for development (Extended Data Fig. 2 and Supplementary Table 1).” — Training dataset size
- p. 3 ✓ “Using central-involved diabetic macular edema (ciDME) (area under the receiver operating characteristic curve (AUROC): 0.883, 95% confidence interval (CI): 0.872–0.893, n = 405) as an example (Extended Data Fig. 4c), EyeFM achieved the best performance compared to ImageNET and RETFound (P < 0.001).” — Model performance on ciDME cross-modality detection
- p. 3 ✓ “The performance of EyeFM in detecting AMD with integrated input (AUROC: 0.932, 95% CI: 0.927–0.937, n = 243) was better than single-modality input (P < 0.001), with the results for ciDME (AUROC: 0.845, 95% CI: 0.833–0.857, n = 291) and glaucoma (AUROC: 0.821, 95% CI: 0.810–0.833, n = 245) showing the same trend (Supplementary Fig. 1).” — Model performance with integrated multi-modality input
- p. 3 ✓ “EyeFM showed good performance (AUROC: 0.907, 95% CI: 0.890–0.925, n = 386).” — Model performance on unseen modality
- p. 3 ✓ “For image report generation using original clinical reports as reference, EyeFM achieved higher automatic metrics scores than LLaVA and Llama 3.2 (all P < 0.001).” — Statistical significance of report generation comparison
- p. 3 ✓ “In the head-to-head comparison for 300 pairs of VQA with ophthalmologists, EyeFM-generated answers scored higher summed rating (15 (interquartile range (IQR) 12–15), n = 300 versus 13 (IQR 11–15), n = 1200; P < 0.001), owing to higher empathy (5 (IQR 5–5) versus 4 (IQR 3–5), P < 0.001), and similar quality and potential harm (Supplementary Fig. 1).” — VQA task performance compared with ophthalmologists
- p. 3 ✓ “A total of 44 ophthalmologists from six countries across Asia, Africa, Europe and North America were invited for the multicountry reader studies (Experiment 2a).” — Sample size for multicountry reader studies
- p. 5 ✓ “Although this sensitivity was still lower than reading OCT directly, ophthalmologists reading CFP with EyeFM copilot showed higher specificity (94.3% (95% CI: 93.6–95.0%) versus 90.5% (95% CI: 89.6–91.4%), n = 4,060, P < 0.001) and spent less time comparing with reading OCT alone (Fig. 3a).” — Specificity and efficiency improvements with EyeFM copilot
- p. 5 ✓ “For the vision–language task, image reports written by ophthalmologists with EyeFM copilot showed higher summed rating (Fig. 3b and Supplementary Table 10) compared to those written by ophthalmologists alone, with an average of 63.3 (95% CI: 37.9–88.6, n = 5,980) fewer seconds taken for each report.” — Efficiency improvement in writing image reports
- p. 5 ✓ “A total of 821 participants (Fig. 4a and Supplementary Table 13) were allocated into two arms, with the unassisted arm assessed by junior eyecare providers alone and the EyeFM arm assessed by junior eyecare providers with EyeFM copilot.” — Sample size for the real-world study
- p. 5 ✓ “Among participants who underwent both CFP and OCT examination at the tertiary care center, those in the EyeFM arm (n = 133) had higher diagnosis accuracy for all three diseases when compared to those in the unassisted arm (n = 205) (97.7% (95% CI: 96.3–99.2%) versus 91.7% (95% CI 88.7–94.8%), P = 0.022 for referable diabetic retinopathy; 97.7% (95% CI: 96.3–99.2%) versus 92.7% (95% CI: 89.8–95.5%), P = 0.043 for glaucoma; 98.5% (95% CI: 97.4–99.6%) versus 93.7% (95% CI: 91.1–96.3%), P = 0.035 for AMD) (Fig. 4d).” — Diagnosis accuracy in the real-world study
- p. 5 ✓ “A total of 668 participants were included in the trial.” — Sample size for the double-masked RCT
- p. 6 ✓ “For the primary outcomes, the correct diagnosis rate was significantly higher in the intervention group (92.2% (95% CI: 89.8–94.6%), n = 334) compared to the control group (75.4% (95% CI: 71.1–79.8%, n = 334), P < 0.001), and the correct referral rate showed the same trend (92.2% (95% CI: 89.8–94.6%, n = 334) versus 80.5% (95% CI: 76.7–84.4%, n = 334), P < 0.001) (Fig. 5a).” — Primary outcomes of correct diagnosis and correct referral rate
- p. 6 ✓ “Moreover, additional analysis revealed that the intervention group showed a higher correct diagnosis rate for participants with combined diseases (16/22 for the intervention group versus 7/19 for the control group, P = 0.021).” — Diagnosis rate for complex cases with combined diseases
- p. 6 ✓ “For secondary outcomes, the standardization score of reports was significantly higher in the intervention group compared to the control group (37 (IQR 33–40), n = 334 versus 33 (IQR 27.25–40), n = 334, P < 0.001) (Fig. 5c).” — Improvement in report standardization scores
- p. 6 ✓ “Participants in the intervention and control groups expressed similar satisfaction regarding the screening experience (P = 0.911).” — Patient satisfaction score comparison
- p. 6 ✓ “Mobile follow-up was conducted among the 350 participants with retinal abnormalities, and 340 received the follow-up, resulting in a 2.9% (95% CI: 0.5–5.2%) loss rate.” — Follow-up rate among participants with abnormalities
- p. 6 ✓ “Participants in the intervention group showed significantly higher compliance with self-management suggestions compared to the control group (70.1% (95% CI: 63.6–76.5%, n = 167) versus 49.1% (95% CI: 41.7–56.5%, n = 173), P < 0.001) as well as higher compliance with referral suggestion (37.7% (95% CI: 30.2–45.3%, n = 167) versus 20.2% (95% CI: 13.6–26.8%, n = 173), P < 0.001) (Fig. 5e and Supplementary Table 25).” — Patient compliance with management and referral suggestions
- p. 6 ✓ “Exploratory analysis revealed that the overall score of report was correlated with compliance among all participants with follow-up (r = 0.24, P < 0.001 for compliance with referral and further examination; r = 0.32, P < 0.001 for compliance with treatment and management).” — Correlation between report score and patient compliance
- p. 7 ✗ “Especially for participants with follow-up in the intervention group, completeness of the suggestions for management was found significantly correlated with compliance to management (r = 0.27, P = 0.001) (Supplementary Table 26).” — Correlation of suggestion completeness with management compliance
- p. 7 ✓ “Among 334 cases, ophthalmologists made 25 diagnoses that differed from the EyeFM copilot’s results (Supplementary Table 27).” — Disagreement cases between clinicians and copilot
- p. 7 ✓ “Of these, ophthalmologists were correct in 11 cases, which were primarily no fundus abnormalities, whereas EyeFM copilot was correct in 12 cases, which involved fundus diseases.” — Correctness breakdown of differing diagnoses
- p. 7 ✓ “Moreover, in the post-deployment interview (Supplementary Tables 28 and 29), ophthalmologists graded 92.5 out of 100 for EyeFM in the Standard Usability Scale, which demonstrates good usability and acceptability of EyeFM as a clinical copilot when implemented in this trial.” — Standard Usability Scale score
- p. 8 ✓ “In prospective validations involving ophthalmologists from the United States, China, Denmark, Equatorial Guinea, India and Malaysia, the human-in-the-loop feedback allows EyeFM to evolve continually (65.0% versus 57.1% for glaucoma, P < 0.001) by learning from clinicians in practice.” — Model improvement through human-in-the-loop feedback
- p. 8 ✓ “On the other hand, ophthalmologists with the assistance of EyeFM human-in-the-loop version (76.5%, 95% CI: 72.5–80.6% for glaucoma) showed tendency to be higher than ophthalmologists with the assistance of the EyeFM original version (65.0%, 95% CI: 60.3–69.6%, P < 0.001).” — Ophthalmologist performance comparison between copilot versions
- p. 8 ✓ “Particularly for the detection of referable macular degeneration diseases20 where OCTs are usually required, the cross-modality capabilities of EyeFM significantly increased the correct diagnosis rate of clinicians using CFPs alone (57.5% (95% CI: 47.8–66.5%) for the control group and 85.9% (95% CI: 80.2–91.6%) for the intervention group, P < 0.001).” — Increase in diagnosis rate by cross-modality capabilities
- p. 11 ✓ “The pretraining datasets for the image module were from four community-derived cohorts from China, six hospital-derived cohorts from China, one hospital-derived cohort from Thailand, one hospital-derived cohort from India and four open-source datasets from the United States, Brazil, France and Spain, respectively.” — Cohorts utilized for the pretraining datasets
- p. 12 ✓ “Rare disease diagnosis was tested on an independent dataset consisting of 200 cases randomly chosen from cases collected in Peking Union Medical College Hospital (PUMCH) and Shanghai Sixth People’s Hospital (SSPH) during June 2012 and June 2023 for rare diseases with clinical ground truth diagnosis.” — Dataset size for testing rare disease diagnosis
- p. 12 ✓ “For the multicountry reader study for common diseases, we invited 32 ophthalmologists from six countries, covering both developed countries and low- to middle-income countries (LMICs) (Extended Data Table 1).” — Ophthalmologist recruitment for the reader study
- p. 12 ✓ “Three junior ophthalmologists with fewer than 5 years of retinal image reading experience and three senior ophthalmologists with more than 5 years of retinal image reading experience were recruited from the following centers: The Ohio State University Wexner Medical Center, United States; Shanghai Health and Medical Centre, China; Sankara Nethralaya, India; and University of Malaya Medical Centre, Malaysia.” — Detailed ophthalmologist distribution across centers
- p. 12 ✓ “Four junior ophthalmologists and two senior ophthalmologists were recruited from Odense University Hospital, Denmark.” — Additional participant recruitment from Denmark
- p. 12 ✓ “Owing to the limited number of ophthalmologists, one junior ophthalmologist and one senior ophthalmologist were recruited from Malabo Regional Hospital, Equatorial Guinea.” — Additional participant recruitment from Equatorial Guinea
- p. 12 ✓ “The dataset used in this experiment included 400 CFPs and 200 paired OCTs randomly chosen from the UK Biobank from patients with diabetes (Supplementary Fig. 3).” — Dataset composition for the experiment
- p. 12 ✓ “In both tasks, each ophthalmologist was required to give a diagnosis to the same 200 eyes for three rounds, with washout periods designed to avoid memory effects.” — Trial tasks and repetition scheme
- p. 12 ✓ “Reader study for rare disease was conducted in PUMCH and SSPH, inviting six ophthalmologists (three junior and three senior) to give diagnoses with or without EyeFM copilot.” — Participation size for the rare disease reader study
- p. 12 ✓ “Ophthalmologists were not informed of the included diseases list and were required to give the top two possible diagnoses in an open-ended question way for 40 cases (Supplementary Table 8) for two rounds with a washout period of 2 weeks in between.” — Design conditions for the rare disease reader study
- p. 12 ✓ “The reader study for image report invited 12 ophthalmologists (six junior and six senior) from seven Chinese centers (Shanghai Health and Medical Centre, Zhongshan Ophthalmic Centre; Peking University Third Hospital; the Seventh Affiliated Hospital of Sun Yat-sen University; the Eighth Affiliated Hospital of Sun Yat-sen University; Jiangmen People’s Hospital; the First Affiliated Hospital of Guangzhou Medical University; and Guangzhou Women and Children’s Medical Centre) to write FFA reports.” — Participant recruitment for the image report reader study
- p. 12 ✓ “Forty cases were randomly chosen from our hospital-derived retrospective cohort from Wuhan Bright Eye Hospital.” — Sample sizes for evaluating the image report reader study
- p. 12 ✓ “Among the 40 cases required to be assessed by each ophthalmologist, 20 were randomly chosen to be provided with EyeFM-generated reports as facilitation, whereas the other 20 were left unaided.” — Case allocation scheme for report facilitation
- p. 12 ✓ “Reports were subsequently assessed by a panel consisting of four senior ophthalmologists as graders and a fifth grader from the expert panel as referee for the final decision.” — Grader panel setup for assessing written reports
- p. 12 ✓ “One junior primary care provider and three junior ophthalmologists participated, respectively.” — Clinical provider types involved in real-world study
- p. 13 ✓ “Sixteen ophthalmologists received training and baseline assessment before being stratified in a randomized manner into the intervention group (perform screening with EyeFM copilot) or the control group (standard screening by ophthalmologists alone) in a 1:1 ratio according to clinical experience, and 668 participants were randomly assigned to each ophthalmologist by central randomization, blocked with a random block size of 4.” — Randomization process and sample allocations in RCT
- p. 13 ✓ “The sample size was calculated according to the assumed overall correct diagnosis rate of ophthalmologists with or without EyeFM copilot in our pilot real-world studies to achieve 90% power at a 0.05 level of significance.” — Sample size power calculation parameters

## c. The estimates mapped to the estimands

### est_1 — In Retrospective single-modality disease detection, EyeFM versus Prior benchmarking models on AUROC

*No estimate mapped.*

### est_2 — In Retrospective lesion segmentation, EyeFM versus MedSAM on Dice similarity coefficient

*No estimate mapped.*

### est_3 — In Retrospective cross-modality disease detection, EyeFM versus ImageNET and RETFound on AUROC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_1 | main | text | Cross-modality disease detection for ciDME |  |  |  |  | 0.883 |  | 405 |  |  | other | AUROC |  | [0.872, 0.893] |  | <0.001 |  |  | p. 3 ✓ “Using central-involved diabetic macular edema (ciDME) (area under the receiver operating characteristic curve (AUROC): 0.883, 95% confidence interval (CI): 0.872–0.893, n = 405) as an example (Extended Data Fig. 4c), EyeFM achieved the best performance compared to ImageNET and RETFound (P < 0.001).” |  |

*Why est_3_1 is the main estimate:* Highlighted in the text to demonstrate EyeFM's superior performance in cross-modality disease detection.

### est_4 — In Retrospective integrated-modality disease diagnosis, EyeFM with integrated input versus Single-modality input on AUROC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_1 | main | text | Integrated-modality input for AMD |  |  |  |  | 0.932 |  | 243 |  |  | other | AUROC |  | [0.927, 0.937] |  | <0.001 |  |  | p. 3 ✓ “The performance of EyeFM in detecting AMD with integrated input (AUROC: 0.932, 95% CI: 0.927–0.937, n = 243) was better than single-modality input (P < 0.001)...” |  |

*Why est_4_1 is the main estimate:* Main result showcasing the advantage of integrated-modality input.

### est_5 — In Retrospective image report generation, EyeFM versus LLaVA and Llama 3.2 on Automatic metrics scores

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_1 | main | text | Image report generation versus LLaVA and Llama 3.2 |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  |  | <0.001 |  |  | p. 3 ✓ “For image report generation using original clinical reports as reference, EyeFM achieved higher automatic metrics scores than LLaVA and Llama 3.2 (all P < 0.001).” |  |

*Why est_5_1 is the main estimate:* Main statistical comparison reported in the text for image report generation.

### est_6 — In Retrospective vision question answering (VQA), EyeFM versus Ophthalmologists on Summed rating

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_1 | main | text | VQA head-to-head comparison summed rating | 1200 | 13.0 |  | 300 | 15.0 |  |  |  |  | mean_difference | points |  |  |  | <0.001 |  |  | p. 3 ✓ “In the head-to-head comparison for 300 pairs of VQA with ophthalmologists, EyeFM-generated answers scored higher summed rating (15 (interquartile range (IQR) 12–15), n = 300 versus 13 (IQR 11–15), n = 1200; P < 0.001)...” |  |

*Why est_6_1 is the main estimate:* Primary metric for the VQA head-to-head comparison.

### est_7 — In Retrospective vision question answering (VQA), EyeFM versus Ophthalmologists on Empathy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_1 | main | text | VQA empathy score |  | 4.0 |  |  | 5.0 |  |  |  |  | mean_difference | points |  |  |  | <0.001 |  |  | p. 3 ✓ “owing to higher empathy (5 (IQR 5–5) versus 4 (IQR 3–5), P < 0.001)” |  |

*Why est_7_1 is the main estimate:* Highlighting empathy as the main driver of the score difference in VQA.

### est_8 — In Retrospective vision question answering (VQA), EyeFM versus Ophthalmologists on Quality

*No estimate mapped.*

### est_9 — In Retrospective vision question answering (VQA), EyeFM versus Ophthalmologists on Potential harm

*No estimate mapped.*

### est_10 — In Retrospective rare disease diagnosis, EyeFM versus LLaVA on Accuracy

*No estimate mapped.*

### est_11 — In Multicountry reader study for single-modality disease detection, EyeFM aided (original) versus Ophthalmologists alone on Sensitivity

*No estimate mapped.*

### est_12 — In Multicountry reader study for single-modality disease detection, EyeFM aided (original) versus Ophthalmologists alone on Specificity

*No estimate mapped.*

### est_13 — In Multicountry reader study for single-modality disease detection, EyeFM aided (original) versus Ophthalmologists alone on Time taken

*No estimate mapped.*

### est_14 — In Multicountry reader study for single-modality disease detection, EyeFM aided (human-in-the-loop) versus EyeFM aided (original) on Sensitivity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14_1 | main | text | Human-in-the-loop versus original EyeFM for glaucoma |  | 65.0 |  |  | 76.5 |  |  |  |  | mean_difference | percent |  |  |  | <0.001 |  |  | p. 8 ✓ “On the other hand, ophthalmologists with the assistance of EyeFM human-in-the-loop version (76.5%, 95% CI: 72.5–80.6% for glaucoma) showed tendency to be higher than ophthalmologists with the assistance of the EyeFM original version (65.0%, 95% CI: 60.3–69.6%, P < 0.001).” |  |

*Why est_14_1 is the main estimate:* Main text highlight showing the superiority of the human-in-the-loop version over the original version.

### est_15 — In Multicountry reader study for single-modality disease detection, EyeFM model (human-in-the-loop) versus EyeFM model (original) on Sensitivity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15_1 | main | text | EyeFM human-in-the-loop standalone improvement |  | 57.1 |  |  | 65.0 |  |  |  |  | mean_difference | percent |  |  |  | <0.001 |  |  | p. 8 ✓ “In prospective validations involving ophthalmologists from the United States, China, Denmark, Equatorial Guinea, India and Malaysia, the human-in-the-loop feedback allows EyeFM to evolve continually (65.0% versus 57.1% for glaucoma, P < 0.001) by learning from clinicians in practice.” |  |

*Why est_15_1 is the main estimate:* Demonstrates the standalone model's continuous evolution in performance from clinician feedback.

### est_16 — In Multicountry reader study for cross-modality disease detection, EyeFM aided (reading CFP) versus Ophthalmologists reading CFP alone on Sensitivity

*No estimate mapped.*

### est_17 — In Multicountry reader study for cross-modality disease detection, EyeFM aided (reading CFP) versus Ophthalmologists reading CFP alone on Specificity

*No estimate mapped.*

### est_18 — In Multicountry reader study for cross-modality disease detection, EyeFM aided (reading CFP) versus Ophthalmologists reading OCT alone on Specificity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18_1 | main | text | Specificity of EyeFM reading CFP versus OCT alone |  | 90.5 |  |  | 94.3 |  | 4060 |  |  | mean_difference | percent |  |  |  | <0.001 |  |  | p. 5 ✓ “Although this sensitivity was still lower than reading OCT directly, ophthalmologists reading CFP with EyeFM copilot showed higher specificity (94.3% (95% CI: 93.6–95.0%) versus 90.5% (95% CI: 89.6–91.4%), n = 4,060, P < 0.001) and spent less time comparing with reading OCT alone (Fig. 3a).” |  |

*Why est_18_1 is the main estimate:* Highlights the specificity advantage of EyeFM reading CFP over reading OCT directly.

### est_19 — In Multicountry reader study for cross-modality disease detection, EyeFM aided (reading CFP) versus Ophthalmologists reading OCT alone on Time taken

*No estimate mapped.*

### est_20 — In Reader study for rare disease diagnosis, Ophthalmologists with EyeFM copilot versus Ophthalmologists without copilot on Accuracy

*No estimate mapped.*

### est_21 — In Reader study for image report writing, Ophthalmologists with EyeFM copilot versus Ophthalmologists alone on Summed rating

*No estimate mapped.*

### est_22 — In Reader study for image report writing, Ophthalmologists with EyeFM copilot versus Ophthalmologists alone on Time taken

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22_1 | main | text | Time saved in image report writing |  |  |  |  |  |  | 5980 |  | 63.3 | mean_difference | seconds |  | [37.9, 88.6] |  |  |  |  | p. 5 ✓ “For the vision–language task, image reports written by ophthalmologists with EyeFM copilot showed higher summed rating (Fig. 3b and Supplementary Table 10) compared to those written by ophthalmologists alone, with an average of 63.3 (95% CI: 37.9–88.6, n = 5,980) fewer seconds taken for each report.” |  |

*Why est_22_1 is the main estimate:* Main efficiency evidence showing time saved in image report generation.

### est_23 — In Multicenter real-world study, EyeFM arm (Feb.) versus Unassisted arm (Jan.) on Sensitivity, for Primary care center with CFP test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23_1 | main | Fig. 4, panel b, row Referable DR (EyeFM, Primary) Yes/Yes % | Referable DR sensitivity in Primary Care CFP |  | 81.58 |  |  | 97.06 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 6 ✓ “Referable DR (EyeFM, Primary) Yes/Yes %: 97.06% Referable DR (Unassisted, Primary) Yes/Yes %: 81.58%” |  |
| est_23_2 | supporting | Fig. 4, panel b, row Glaucoma suspect (EyeFM, Primary) Yes/Yes % | Glaucoma suspect sensitivity in Primary Care CFP |  | 52.94 |  |  | 81.25 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 6 ✓ “Glaucoma suspect (EyeFM, Primary) Yes/Yes %: 81.25% Glaucoma suspect (Unassisted, Primary) Yes/Yes %: 52.94%” |  |
| est_23_3 | supporting | Fig. 4, panel b, row AMD suspect (EyeFM, Primary) Yes/Yes % | AMD suspect sensitivity in Primary Care CFP |  | 22.22 |  |  | 71.43 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 6 ✓ “AMD suspect (EyeFM, Primary) Yes/Yes %: 71.43% AMD suspect (Unassisted, Primary) Yes/Yes %: 22.22%” |  |

*Why est_23_1 is the main estimate:* Referable DR is the major clinical focus in this subgroup.

### est_24 — In Multicenter real-world study, EyeFM arm (Feb.) versus Unassisted arm (Jan.) on Sensitivity, for Tertiary care center with CFP test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24_1 | main | Fig. 4, panel c, row Referable DR (EyeFM, Tertiary CFP) Yes/Yes % | Referable DR sensitivity in Tertiary Care CFP |  | 72.73 |  |  | 89.74 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 6 ✓ “Referable DR (EyeFM, Tertiary CFP) Yes/Yes %: 89.74% Referable DR (Unassisted, Tertiary CFP) Yes/Yes %: 72.73%” |  |
| est_24_2 | supporting | Fig. 4, panel c, row Glaucoma suspect (EyeFM, Tertiary CFP) Yes/Yes % | Glaucoma suspect sensitivity in Tertiary Care CFP |  | 63.33 |  |  | 90.91 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 6 ✓ “Glaucoma suspect (EyeFM, Tertiary CFP) Yes/Yes %: 90.91% Glaucoma suspect (Unassisted, Tertiary CFP) Yes/Yes %: 63.33%” |  |
| est_24_3 | supporting | Fig. 4, panel c, row AMD suspect (EyeFM, Tertiary CFP) Yes/Yes % | AMD suspect sensitivity in Tertiary Care CFP |  | 46.15 |  |  | 81.82 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 6 ✓ “AMD suspect (EyeFM, Tertiary CFP) Yes/Yes %: 81.82% AMD suspect (Unassisted, Tertiary CFP) Yes/Yes %: 46.15%” |  |

*Why est_24_1 is the main estimate:* Referable DR is the major clinical focus in this subgroup.

### est_25 — In Multicenter real-world study, EyeFM arm (Feb.) versus Unassisted arm (Jan.) on Correct diagnosis rate, for Tertiary care center with both CFP and OCT tests

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25_1 | main | text | Diagnosis accuracy for Referable DR in Tertiary CFP+OCT | 205 | 91.7 |  | 133 | 97.7 |  |  |  |  | mean_difference | percent |  |  | 0.022 | 0.022 |  |  | p. 5 ✓ “Among participants who underwent both CFP and OCT examination at the tertiary care center, those in the EyeFM arm (n = 133) had higher diagnosis accuracy for all three diseases when compared to those in the unassisted arm (n = 205) (97.7% (95% CI: 96.3–99.2%) versus 91.7% (95% CI 88.7–94.8%), P = 0.022 for referable diabetic retinopathy...” |  |
| est_25_2 | supporting | text | Diagnosis accuracy for Glaucoma in Tertiary CFP+OCT |  | 92.7 |  |  | 97.7 |  |  |  |  | mean_difference | percent |  |  | 0.043 | 0.043 |  |  | p. 5 ✓ “... 97.7% (95% CI: 96.3–99.2%) versus 92.7% (95% CI: 89.8–95.5%), P = 0.043 for glaucoma...” |  |
| est_25_3 | supporting | text | Diagnosis accuracy for AMD in Tertiary CFP+OCT |  | 93.7 |  |  | 98.5 |  |  |  |  | mean_difference | percent |  |  | 0.035 | 0.035 |  |  | p. 5 ✓ “... 98.5% (95% CI: 97.4–99.6%) versus 93.7% (95% CI: 91.1–96.3%), P = 0.035 for AMD) (Fig. 4d).” |  |

*Why est_25_1 is the main estimate:* First disease reported for this subgroup in the text indicating diagnosis accuracy.

### est_26 — In Multicenter real-world study, EyeFM arm (Feb.) versus Unassisted arm (Jan.) on Time taken

*No estimate mapped.*

### est_27 — In Double-masked RCT for disease screening, Intervention group versus Control group on Correct diagnosis rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27_1 | main | text | Correct diagnosis rate for the full RCT sample | 334 | 75.4 |  | 334 | 92.2 |  |  |  |  | mean_difference | percent |  |  |  | <0.001 |  |  | p. 6 ✓ “For the primary outcomes, the correct diagnosis rate was significantly higher in the intervention group (92.2% (95% CI: 89.8–94.6%), n = 334) compared to the control group (75.4% (95% CI: 71.1–79.8%, n = 334), P < 0.001)...” |  |

*Why est_27_1 is the main estimate:* Stated in text as the main primary outcome result.

### est_28 — In Double-masked RCT for disease screening, Intervention group versus Control group on Correct diagnosis rate, for sex subgroups

*No estimate mapped.*

### est_29 — In Double-masked RCT for disease screening, Intervention group versus Control group on Correct diagnosis rate, for age subgroups

*No estimate mapped.*

### est_30 — In Double-masked RCT for disease screening, Intervention group versus Control group on Correct diagnosis rate, for referable macular diseases

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30_1 | main | text | Correct diagnosis rate for referable macular diseases |  | 57.5 |  |  | 85.9 |  |  |  |  | mean_difference | percent |  |  |  | <0.001 |  |  | p. 8 ✓ “Particularly for the detection of referable macular degeneration diseases20 where OCTs are usually required, the cross-modality capabilities of EyeFM significantly increased the correct diagnosis rate of clinicians using CFPs alone (57.5% (95% CI: 47.8–66.5%) for the control group and 85.9% (95% CI: 80.2–91.6%) for the intervention group, P < 0.001).” |  |

*Why est_30_1 is the main estimate:* Highlights the utility of the model's cross-modality capabilities for detecting referable macular diseases.

### est_31 — In Double-masked RCT for disease screening, Intervention group versus Control group on Correct diagnosis rate, for participants with combined diseases

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31_1 | main | text | Correct diagnosis rate for participants with combined diseases | 19 |  |  | 22 |  |  |  | 16/22 versus 7/19 |  | mean_difference |  |  |  | 0.021 | 0.021 |  |  | p. 6 ✓ “Moreover, additional analysis revealed that the intervention group showed a higher correct diagnosis rate for participants with combined diseases (16/22 for the intervention group versus 7/19 for the control group, P = 0.021).” |  |

*Why est_31_1 is the main estimate:* Demonstrates the model's advantage in complex cases as highlighted in the text.

### est_32 — In Double-masked RCT for disease screening, Intervention group versus Control group on Correct referral rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32_1 | main | text | Correct referral rate for the full RCT sample | 334 | 80.5 |  | 334 | 92.2 |  |  |  |  | mean_difference | percent |  |  |  | <0.001 |  |  | p. 6 ✓ “...and the correct referral rate showed the same trend (92.2% (95% CI: 89.8–94.6%, n = 334) versus 80.5% (95% CI: 76.7–84.4%, n = 334), P < 0.001) (Fig. 5a).” |  |

*Why est_32_1 is the main estimate:* Stated in text as the other main primary outcome result.

### est_33 — In Double-masked RCT for disease screening, Intervention group versus Control group on Correct referral rate, for sex subgroups

*No estimate mapped.*

### est_34 — In Double-masked RCT for disease screening, Intervention group versus Control group on Correct referral rate, for age subgroups

*No estimate mapped.*

### est_35 — In Double-masked RCT for disease screening, Intervention group versus Control group on Standardization score of reports

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35_1 | main | text | Standardization score of reports for the full sample | 334 | 33.0 |  | 334 | 37.0 |  |  |  |  | mean_difference | points |  |  |  | <0.001 |  |  | p. 6 ✓ “For secondary outcomes, the standardization score of reports was significantly higher in the intervention group compared to the control group (37 (IQR 33–40), n = 334 versus 33 (IQR 27.25–40), n = 334, P < 0.001) (Fig. 5c).” |  |

*Why est_35_1 is the main estimate:* Main secondary outcome finding reported in the text.

### est_36 — In Double-masked RCT for disease screening, Intervention group versus Control group on Score for completeness

*No estimate mapped.*

### est_37 — In Double-masked RCT for disease screening, Intervention group versus Control group on Score for correctness

*No estimate mapped.*

### est_38 — In Double-masked RCT for disease screening, Intervention group versus Control group on Score for necessity

*No estimate mapped.*

### est_39 — In Double-masked RCT for disease screening, Intervention group versus Control group on Score for safety

*No estimate mapped.*

### est_40 — In Double-masked RCT for disease screening, Intervention group versus Control group on Patient satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_40_1 | main | text | Patient satisfaction difference |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  | 0.911 | 0.911 |  |  | p. 6 ✓ “Participants in the intervention and control groups expressed similar satisfaction regarding the screening experience (P = 0.911).” |  |

*Why est_40_1 is the main estimate:* Only estimate of patient satisfaction.

### est_41 — In Double-masked RCT for disease screening, Intervention group versus Control group on Compliance with self-management suggestions, at 2-week follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41_1 | main | text | Compliance with self-management suggestions | 173 | 49.1 |  | 167 | 70.1 |  |  |  |  | mean_difference | percent |  |  |  | <0.001 |  |  | p. 6 ✓ “Participants in the intervention group showed significantly higher compliance with self-management suggestions compared to the control group (70.1% (95% CI: 63.6–76.5%, n = 167) versus 49.1% (95% CI: 41.7–56.5%, n = 173), P < 0.001)...” |  |

*Why est_41_1 is the main estimate:* Main finding on patient compliance with management suggestions.

### est_42 — In Double-masked RCT for disease screening, Intervention group versus Control group on Compliance with referral suggestion, at 2-week follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_42_1 | main | text | Compliance with referral suggestions | 173 | 20.2 |  | 167 | 37.7 |  |  |  |  | mean_difference | percent |  |  |  | <0.001 |  |  | p. 6 ✓ “...as well as higher compliance with referral suggestion (37.7% (95% CI: 30.2–45.3%, n = 167) versus 20.2% (95% CI: 13.6–26.8%, n = 173), P < 0.001) (Fig. 5e and Supplementary Table 25).” |  |

*Why est_42_1 is the main estimate:* Main finding on patient compliance with referral suggestions.

### Estimands without a number

- est_1: No effect values printed in the exhibits or stated in the text for single-modality disease detection comparisons; only P-values and sample sizes are provided.
- est_2: No effect values printed in the exhibits or stated in the text for lesion segmentation tasks; only a P-value is provided.
- est_8: No numbers provided for the quality outcome in the VQA head-to-head comparison.
- est_9: No numbers provided for the potential harm outcome in the VQA head-to-head comparison.
- est_10: No numbers provided in the exhibits or text for the accuracy of rare disease diagnosis comparing EyeFM vs LLaVA.
- est_11: Values in Fig 3a are printed without explicit labels connecting them to specific diseases and arms, preventing accurate mapping.
- est_12: Values in Fig 3a are printed without explicit labels connecting them to specific diseases and arms, preventing accurate mapping.
- est_13: Time values in Fig 3a are unlabelled, preventing accurate assignment to the estimand.
- est_16: The text quote containing the sensitivity numbers (45.3% and 59.0%) is not included in the 'Numbers stated in the text' section of Pass b.
- est_17: Values in Fig 3a are printed without explicit labels connecting them to specific diseases and arms, preventing accurate mapping.
- est_19: Time values in Fig 3a are unlabelled, preventing accurate assignment to the estimand.
- est_20: No numbers are provided for the accuracy of rare disease diagnosis in the reader study.
- est_21: Only proportions (0, 50, 100) are listed from Fig 3b without clear group assignment or average score values.
- est_26: No time values are printed in the exhibits or text for the real-world study.
- est_28: No numbers provided for diagnosis rates in sex subgroups.
- est_29: No numbers provided for diagnosis rates in age subgroups.
- est_33: No numbers provided for referral rates in sex subgroups.
- est_34: No numbers provided for referral rates in age subgroups.
- est_36: Only density plots are provided in Fig 5d; no specific numeric values are printed.
- est_37: Only density plots are provided in Fig 5d; no specific numeric values are printed.
- est_38: Only density plots are provided in Fig 5d; no specific numeric values are printed.
- est_39: Only density plots are provided in Fig 5d; no specific numeric values are printed.

### Effect estimates in the exhibits that belong to no estimand

- Fig. 3, Sensitivity / Specificity rate values (e.g., 39.6, 47.5, 90.4): Sensitivity or specificity for diseases in reader studies (tasks T8/T9), unlabelled.
- Fig. 3, Time (s) values (e.g., 16.3, 2.1): Time taken in the reader studies (tasks T8/T9), unlabelled.
- Fig. 3, Proportion (%) values (e.g., 0, 50, 100): Proportions of report grades in task T11, unassigned to specific groups.
- Fig. 4, Yes/Yes % values for Tertiary CFP+OCT (e.g., 74.07%, 95.45%): Sensitivity (out_sens) for the Tertiary CFP+OCT subgroup in the real-world study (T12), which is not listed in Pass a.
- Fig. 4, No/No % values (e.g., 96.84%, 100.00%): Specificity (out_spec) for the real-world study (T12) across various subgroups, which is completely missing from Pass a.
- Extended Data Fig. 4, P values and sample sizes (e.g., DR P value: P=0.042): Statistical significance of AUROC differences for single and cross-modality tasks (T1-T4) where effect values are missing.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "field_rct" (p. 5 ✓) |
| experimental_design | "across_person" (p. 13 ✓) |
| unit_of_analysis | "individual" (p. 13 ✓) |
| data_source | ["experimental_data"] (p. 2 ✗) |
| period_start_year | 2024 (p. 12 ✓) |
| period_start_month | 1 |
| period_end_year | 2025 (p. 13 ✓) |
| period_end_month | 3 |
| sample_size | 668 (p. 5 ✓) |
| preregistered | "yes" (p. 11 ✓) |
| incentivized | "not_stated" (p. 11 ✓) |
| focus_topic | ["productivity"] (p. 5 ✓) |
| focus_dimension | ["supply"] (p. 5 ✓) |
| study_notes | "The study consists of retrospective AI model validations, reader studies, a real-world study, and an RCT." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Retrospective single-modality disease detection" |
| task_label | "classification_detection" (p. 3 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "closed" (p. 3 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "Retrospective AI-only validation task without human participants." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Prior benchmarking models" |
| is_baseline | true |
| control_type | "other_ai" (p. 3 ✓) |
| sample_population | "Retrospective datasets" (p. 3 ✓) |
| sample_population_type | "other" [proposed: retrospective dataset without human participants] (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Existing foundation models" (p. 3 ✓) |
| arm_notes | "AI-only baseline." |
| ai_model | "Existing foundation models" (p. 3 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "EyeFM" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "Retrospective datasets" (p. 3 ✓) |
| sample_population_type | "other" [proposed: retrospective dataset without human participants] (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "EyeFM model" (p. 3 ✓) |
| arm_notes | "Treatment arm." |
| ai_model | "EyeFM" (p. 3 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Retrospective lesion segmentation" |
| task_label | "classification_detection" (p. 3 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "closed" (p. 3 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "Retrospective AI-only validation task without human participants." |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "MedSAM" |
| is_baseline | true |
| control_type | "other_ai" (p. 3 ✓) |
| sample_population | "Retrospective datasets" (p. 3 ✓) |
| sample_population_type | "other" [proposed: retrospective dataset without human participants] (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "MedSAM model" (p. 3 ✓) |
| arm_notes | "AI-only baseline." |
| ai_model | "MedSAM" (p. 3 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "EyeFM" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "Retrospective datasets" (p. 3 ✓) |
| sample_population_type | "other" [proposed: retrospective dataset without human participants] (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "EyeFM model" (p. 3 ✓) |
| arm_notes | "Treatment arm." |
| ai_model | "EyeFM" (p. 3 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Retrospective cross-modality disease detection" |
| task_label | "classification_detection" (p. 3 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "closed" (p. 3 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "Retrospective AI-only validation task without human participants." |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "ImageNET and RETFound" |
| is_baseline | true |
| control_type | "other_ai" (p. 3 ✓) |
| sample_population | "Retrospective datasets" (p. 3 ✓) |
| sample_population_type | "other" [proposed: retrospective dataset without human participants] (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "ImageNET and RETFound models" (p. 3 ✓) |
| arm_notes | "AI-only baseline." |
| ai_model | "ImageNET and RETFound" (p. 3 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "EyeFM" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "Retrospective datasets" (p. 3 ✓) |
| sample_population_type | "other" [proposed: retrospective dataset without human participants] (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "EyeFM model" (p. 3 ✓) |
| arm_notes | "Treatment arm." |
| ai_model | "EyeFM" (p. 3 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Retrospective integrated-modality disease diagnosis" |
| task_label | "classification_detection" (p. 3 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "closed" (p. 3 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "Retrospective AI-only validation task without human participants." |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Single-modality input" |
| is_baseline | true |
| control_type | "other_ai" (p. 3 ✓) |
| sample_population | "Retrospective datasets" (p. 3 ✓) |
| sample_population_type | "other" [proposed: retrospective dataset without human participants] (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Single-modality AI input" (p. 3 ✓) |
| arm_notes | "AI-only baseline." |
| ai_model | "Single-modality AI" (p. 3 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "EyeFM with integrated input" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "Retrospective datasets" (p. 3 ✓) |
| sample_population_type | "other" [proposed: retrospective dataset without human participants] (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "EyeFM with integrated input" (p. 3 ✓) |
| arm_notes | "Treatment arm." |
| ai_model | "EyeFM" (p. 3 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Retrospective image report generation" |
| task_label | "writing" (p. 3 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "Retrospective AI-only validation task without human participants." |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "LLaVA and Llama 3.2" |
| is_baseline | true |
| control_type | "other_ai" (p. 3 ✓) |
| sample_population | "Retrospective datasets" (p. 3 ✓) |
| sample_population_type | "other" [proposed: retrospective dataset without human participants] (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "LLaVA and Llama 3.2 models" (p. 3 ✓) |
| arm_notes | "AI-only baseline." |
| ai_model | "LLaVA and Llama 3.2" (p. 3 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T9**

| field | value |
|---|---|
| arm_id | "T9" |
| arm_label | "EyeFM" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "Retrospective datasets" (p. 3 ✓) |
| sample_population_type | "other" [proposed: retrospective dataset without human participants] (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "EyeFM model" (p. 3 ✓) |
| arm_notes | "Treatment arm." |
| ai_model | "EyeFM" (p. 3 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "Retrospective vision question answering (VQA)" |
| task_label | "problem_solving_reasoning" (p. 3 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "AI vs Unassisted experts comparison." |

**Arm T10**

| field | value |
|---|---|
| arm_id | "T10" |
| arm_label | "Ophthalmologists" |
| is_baseline | true |
| control_type | "expert_benchmark" (p. 3 ✓) |
| sample_population | "4 ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Unassisted experts" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null (p. 12 ✓) |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null (p. 12 ✓) |
| ai_measure | null (p. 12 ✓) |

**Arm T11**

| field | value |
|---|---|
| arm_id | "T11" |
| arm_label | "EyeFM" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "Retrospective datasets" (p. 12 ✓) |
| sample_population_type | "other" [proposed: retrospective dataset without human participants] (p. 12 ✓) |
| sample_expertise | "not_applicable" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "EyeFM model" (p. 3 ✓) |
| arm_notes | "Treatment arm." |
| ai_model | "EyeFM" (p. 3 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
| task_name | "Retrospective rare disease diagnosis" |
| task_label | "classification_detection" (p. 3 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "closed" (p. 3 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "Retrospective AI-only validation task." |

**Arm T12**

| field | value |
|---|---|
| arm_id | "T12" |
| arm_label | "LLaVA" |
| is_baseline | true |
| control_type | "other_ai" (p. 3 ✓) |
| sample_population | "Retrospective dataset of rare diseases" (p. 12 ✓) |
| sample_population_type | "other" [proposed: retrospective dataset without human participants] (p. 12 ✓) |
| sample_expertise | "not_applicable" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "LLaVA model" (p. 3 ✓) |
| arm_notes | "AI-only baseline." |
| ai_model | "LLaVA" (p. 3 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T13**

| field | value |
|---|---|
| arm_id | "T13" |
| arm_label | "EyeFM" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "Retrospective dataset of rare diseases" (p. 12 ✓) |
| sample_population_type | "other" [proposed: retrospective dataset without human participants] (p. 12 ✓) |
| sample_expertise | "not_applicable" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "EyeFM model" (p. 3 ✓) |
| arm_notes | "Treatment arm." |
| ai_model | "EyeFM" (p. 3 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T8

| field | value |
|---|---|
| task_id | "T8" |
| task_name | "Multicountry reader study for single-modality disease detection" |
| task_label | "classification_detection" (p. 12 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "Reader study comparing ophthalmologists with and without EyeFM copilot." |

**Arm T14**

| field | value |
|---|---|
| arm_id | "T14" |
| arm_label | "Ophthalmologists alone" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "32 ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "India", "Malaysia", "Denmark", "Equatorial Guinea"] (p. 12 ✓) |
| n_arm | 32 (p. 12 ✓) |
| arm_description | "Performing alone" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null (p. 3 ✓) |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null (p. 3 ✓) |
| ai_measure | null (p. 3 ✓) |

**Arm T15**

| field | value |
|---|---|
| arm_id | "T15" |
| arm_label | "EyeFM aided (original)" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "32 ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "India", "Malaysia", "Denmark", "Equatorial Guinea"] (p. 12 ✓) |
| n_arm | 32 (p. 12 ✓) |
| arm_description | "EyeFM copilot (original version)" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "EyeFM (original)" (p. 3 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T16**

| field | value |
|---|---|
| arm_id | "T16" |
| arm_label | "EyeFM aided (human-in-the-loop)" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "32 ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "India", "Malaysia", "Denmark", "Equatorial Guinea"] (p. 12 ✓) |
| n_arm | 32 (p. 12 ✓) |
| arm_description | "EyeFM copilot (human-in-the-loop version)" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "EyeFM (human-in-the-loop)" (p. 3 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T17**

| field | value |
|---|---|
| arm_id | "T17" |
| arm_label | "EyeFM model (original)" |
| is_baseline | true |
| control_type | "ai_alone" (p. 8 ✓) |
| sample_population | "Retrospective datasets" (p. 12 ✓) |
| sample_population_type | "other" [proposed: retrospective dataset without human participants] (p. 12 ✓) |
| sample_expertise | "not_applicable" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "India", "Malaysia", "Denmark", "Equatorial Guinea"] (p. 12 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "EyeFM model output without human" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "EyeFM (original)" (p. 5 ✓) |
| ai_role | "ai_only" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T18**

| field | value |
|---|---|
| arm_id | "T18" |
| arm_label | "EyeFM model (human-in-the-loop)" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "Retrospective datasets" (p. 12 ✓) |
| sample_population_type | "other" [proposed: retrospective dataset without human participants] (p. 12 ✓) |
| sample_expertise | "not_applicable" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "India", "Malaysia", "Denmark", "Equatorial Guinea"] (p. 12 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "EyeFM human-in-the-loop model output" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "EyeFM (human-in-the-loop)" (p. 5 ✓) |
| ai_role | "ai_only" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T9

| field | value |
|---|---|
| task_id | "T9" |
| task_name | "Multicountry reader study for cross-modality disease detection" |
| task_label | "classification_detection" (p. 12 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "Reader study comparing ophthalmologists with and without EyeFM copilot." |

**Arm T19**

| field | value |
|---|---|
| arm_id | "T19" |
| arm_label | "Ophthalmologists reading CFP alone" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "32 ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "India", "Malaysia", "Denmark", "Equatorial Guinea"] (p. 12 ✓) |
| n_arm | 32 (p. 12 ✓) |
| arm_description | "Reading CFP alone" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null (p. 3 ✓) |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null (p. 3 ✓) |
| ai_measure | null (p. 3 ✓) |

**Arm T20**

| field | value |
|---|---|
| arm_id | "T20" |
| arm_label | "EyeFM aided (reading CFP)" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "32 ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "India", "Malaysia", "Denmark", "Equatorial Guinea"] (p. 12 ✓) |
| n_arm | 32 (p. 12 ✓) |
| arm_description | "Reading CFP with EyeFM copilot" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 3 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T21**

| field | value |
|---|---|
| arm_id | "T21" |
| arm_label | "Ophthalmologists reading OCT alone" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "32 ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "China", "India", "Malaysia", "Denmark", "Equatorial Guinea"] (p. 12 ✓) |
| n_arm | 32 (p. 12 ✓) |
| arm_description | "Reading OCT alone" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

### Task T10

| field | value |
|---|---|
| task_id | "T10" |
| task_name | "Reader study for rare disease diagnosis" |
| task_label | "classification_detection" (p. 12 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | "Reader study comparing ophthalmologists with and without EyeFM copilot." |

**Arm T22**

| field | value |
|---|---|
| arm_id | "T22" |
| arm_label | "Ophthalmologists without copilot" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "6 ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | 6 (p. 12 ✓) |
| arm_description | "Without copilot" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 12 ✓) |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null (p. 12 ✓) |
| ai_measure | null (p. 12 ✓) |

**Arm T23**

| field | value |
|---|---|
| arm_id | "T23" |
| arm_label | "Ophthalmologists with EyeFM copilot" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "6 ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | 6 (p. 12 ✓) |
| arm_description | "EyeFM copilot" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 12 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T11

| field | value |
|---|---|
| task_id | "T11" |
| task_name | "Reader study for image report writing" |
| task_label | "writing" (p. 12 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | "Reader study comparing ophthalmologists with and without EyeFM copilot." |

**Arm T24**

| field | value |
|---|---|
| arm_id | "T24" |
| arm_label | "Ophthalmologists alone" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "12 ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | 12 (p. 12 ✓) |
| arm_description | "Writing reports alone" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 12 ✓) |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null (p. 12 ✓) |
| ai_measure | null (p. 12 ✓) |

**Arm T25**

| field | value |
|---|---|
| arm_id | "T25" |
| arm_label | "Ophthalmologists with EyeFM copilot" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "12 ophthalmologists" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | 12 (p. 12 ✓) |
| arm_description | "Writing reports with EyeFM copilot" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T12

| field | value |
|---|---|
| task_id | "T12" |
| task_name | "Multicenter real-world study" |
| task_label | "classification_detection" (p. 12 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "co_present" (p. 12 ✓) |
| task_notes | "Real-world prospective study in a primary and tertiary care center." |

**Arm T26**

| field | value |
|---|---|
| arm_id | "T26" |
| arm_label | "Unassisted arm (Jan.)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 5 ✓) |
| sample_population | "4 junior eyecare providers" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Assessed by junior eyecare providers alone" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 12 ✓) |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null (p. 12 ✓) |
| ai_measure | null (p. 12 ✓) |

**Arm T27**

| field | value |
|---|---|
| arm_id | "T27" |
| arm_label | "EyeFM arm (Feb.)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "4 junior eyecare providers" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Assessed by junior eyecare providers with EyeFM copilot" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 12 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T13

| field | value |
|---|---|
| task_id | "T13" |
| task_name | "Double-masked RCT for disease screening" |
| task_label | "classification_detection" (p. 5 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "co_present" (p. 5 ✓) |
| task_notes | "Main randomized controlled trial of the study." |

**Arm T28**

| field | value |
|---|---|
| arm_id | "T28" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "Participants in the RCT" (p. 5 ✓) |
| sample_population_type | "recipients" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China"] (p. 13 ✓) |
| n_arm | 334 (p. 2 ✓) |
| arm_description | "Standard screening by ophthalmologists alone" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 13 ✓) |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null (p. 13 ✓) |
| ai_measure | null (p. 13 ✓) |

**Arm T29**

| field | value |
|---|---|
| arm_id | "T29" |
| arm_label | "Intervention group" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "Participants in the RCT" (p. 5 ✓) |
| sample_population_type | "recipients" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China"] (p. 13 ✓) |
| n_arm | 334 (p. 2 ✓) |
| arm_description | "Screening with EyeFM copilot" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "EyeFM" (p. 13 ✓) |
| ai_role | "ai_advice" (p. 13 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

## The assembled record and its checks

13 task(s), 30 arm(s), 46 result row(s) (20 reference-arm rows, 40 marked main). Quotes found: 546/548.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T3 | T4 |  | AUROC | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T5 | T4 | AUROC | full sample |  | main | ✓ |  | 0.883 |  |  |  | <0.001 | text |
| T4 | T6 |  | AUROC | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T7 | T6 | AUROC | full sample |  | main | ✓ |  | 0.932 |  |  |  | <0.001 | text |
| T5 | T8 |  | Automatic metrics scores | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T5 | T9 | T8 | Automatic metrics scores | full sample |  | main | ✓ |  |  |  |  |  | <0.001 | text |
| T6 | T10 |  | Summed rating | full sample |  | reference | ✓ | 1200 | 13.0 |  |  |  |  | text |
| T6 | T11 | T10 | Summed rating | full sample |  | main | ✓ | 300 | 15.0 |  |  |  | <0.001 | text |
| T6 | T10 |  | Empathy | full sample |  | reference | ✓ |  | 4.0 |  |  |  |  | text |
| T6 | T11 | T10 | Empathy | full sample |  | main | ✓ |  | 5.0 |  |  |  | <0.001 | text |
| T8 | T15 |  | Sensitivity | full sample |  | reference | ✓ |  | 65.0 |  |  |  |  | text |
| T8 | T16 | T15 | Sensitivity | full sample |  | main | ✓ |  | 76.5 |  |  |  | <0.001 | text |
| T8 | T17 |  | Sensitivity | full sample |  | reference | ✓ |  | 57.1 |  |  |  |  | text |
| T8 | T18 | T17 | Sensitivity | full sample |  | main | ✓ |  | 65.0 |  |  |  | <0.001 | text |
| T9 | T21 |  | Specificity | full sample |  | reference | ✓ |  | 90.5 |  |  |  |  | text |
| T9 | T20 | T21 | Specificity | full sample |  | main | ✓ |  | 94.3 |  |  |  | <0.001 | text |
| T11 | T24 |  | Time taken | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T11 | T25 | T24 | Time taken | full sample |  | main | ✓ |  |  |  |  |  |  | text |
| T12 | T26 |  | Sensitivity | Primary care center with CFP test |  | reference | ✓ |  | 81.58 |  |  |  |  | Fig. 4, panel b, row Referable DR (EyeFM, Primary) Yes/Yes % |
| T12 | T27 | T26 | Sensitivity | Primary care center with CFP test |  | main | ✓ |  | 97.06 |  |  |  |  | Fig. 4, panel b, row Referable DR (EyeFM, Primary) Yes/Yes % |
| T12 | T27 | T26 | Sensitivity | Primary care center with CFP test |  | supporting |  |  | 81.25 |  |  |  |  | Fig. 4, panel b, row Glaucoma suspect (EyeFM, Primary) Yes/Yes % |
| T12 | T27 | T26 | Sensitivity | Primary care center with CFP test |  | supporting |  |  | 71.43 |  |  |  |  | Fig. 4, panel b, row AMD suspect (EyeFM, Primary) Yes/Yes % |
| T12 | T26 |  | Sensitivity | Tertiary care center with CFP test |  | reference | ✓ |  | 72.73 |  |  |  |  | Fig. 4, panel c, row Referable DR (EyeFM, Tertiary CFP) Yes/Yes % |
| T12 | T27 | T26 | Sensitivity | Tertiary care center with CFP test |  | main | ✓ |  | 89.74 |  |  |  |  | Fig. 4, panel c, row Referable DR (EyeFM, Tertiary CFP) Yes/Yes % |
| T12 | T27 | T26 | Sensitivity | Tertiary care center with CFP test |  | supporting |  |  | 90.91 |  |  |  |  | Fig. 4, panel c, row Glaucoma suspect (EyeFM, Tertiary CFP) Yes/Yes % |
| T12 | T27 | T26 | Sensitivity | Tertiary care center with CFP test |  | supporting |  |  | 81.82 |  |  |  |  | Fig. 4, panel c, row AMD suspect (EyeFM, Tertiary CFP) Yes/Yes % |
| T12 | T26 |  | Correct diagnosis rate | Tertiary care center with both CFP and OCT tests |  | reference | ✓ | 205 | 91.7 |  |  |  |  | text |
| T12 | T27 | T26 | Correct diagnosis rate | Tertiary care center with both CFP and OCT tests |  | main | ✓ | 133 | 97.7 |  |  |  | 0.022 | text |
| T12 | T27 | T26 | Correct diagnosis rate | Tertiary care center with both CFP and OCT tests |  | supporting |  |  | 97.7 |  |  |  | 0.043 | text |
| T12 | T27 | T26 | Correct diagnosis rate | Tertiary care center with both CFP and OCT tests |  | supporting |  |  | 98.5 |  |  |  | 0.035 | text |
| T13 | T28 |  | Correct diagnosis rate | full sample |  | reference | ✓ | 334 | 75.4 |  |  |  |  | text |
| T13 | T29 | T28 | Correct diagnosis rate | full sample |  | main | ✓ | 334 | 92.2 |  |  |  | <0.001 | text |
| T13 | T28 |  | Correct diagnosis rate | referable macular diseases |  | reference | ✓ |  | 57.5 |  |  |  |  | text |
| T13 | T29 | T28 | Correct diagnosis rate | referable macular diseases |  | main | ✓ |  | 85.9 |  |  |  | <0.001 | text |
| T13 | T28 |  | Correct diagnosis rate | participants with combined diseases |  | reference | ✓ | 19 |  |  |  |  |  | text |
| T13 | T29 | T28 | Correct diagnosis rate | participants with combined diseases |  | main | ✓ | 22 |  |  | 16/22 versus 7/19 |  | 0.021 | text |
| T13 | T28 |  | Correct referral rate | full sample |  | reference | ✓ | 334 | 80.5 |  |  |  |  | text |
| T13 | T29 | T28 | Correct referral rate | full sample |  | main | ✓ | 334 | 92.2 |  |  |  | <0.001 | text |
| T13 | T28 |  | Standardization score of reports | full sample |  | reference | ✓ | 334 | 33.0 |  |  |  |  | text |
| T13 | T29 | T28 | Standardization score of reports | full sample |  | main | ✓ | 334 | 37.0 |  |  |  | <0.001 | text |
| T13 | T28 |  | Patient satisfaction | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T13 | T29 | T28 | Patient satisfaction | full sample |  | main | ✓ |  |  |  |  |  | 0.911 | text |
| T13 | T28 |  | Compliance with self-management suggestions | full sample | 2-week follow-up | reference | ✓ | 173 | 49.1 |  |  |  |  | text |
| T13 | T29 | T28 | Compliance with self-management suggestions | full sample | 2-week follow-up | main | ✓ | 167 | 70.1 |  |  |  | <0.001 | text |
| T13 | T28 |  | Compliance with referral suggestion | full sample | 2-week follow-up | reference | ✓ | 173 | 20.2 |  |  |  |  | text |
| T13 | T29 | T28 | Compliance with referral suggestion | full sample | 2-week follow-up | main | ✓ | 167 | 37.7 |  |  |  | <0.001 | text |

### Checks: 6 failing, 22 warnings

- **fail** `study.data_source` quote_not_found: quote not found in the PDF text (p. 2): "we conducted multicountry reader studies and a multicenter real-world study to validate EyeFM as a copilot in disease di"
- **fail** `tasks[6].resources_context` quote_not_found: quote not found in the PDF text (p. 3): "Retrospective dataset of rare diseases"
- **fail** `tasks[9].arms[0].n_arm` number_not_in_quote: n_arm = 6 does not appear in its quote
- **fail** `tasks[9].arms[1].n_arm` number_not_in_quote: n_arm = 6 does not appear in its quote
- **fail** `tasks[7].arms` several_baselines: more than one baseline arm
- **fail** `tasks[8].arms` several_baselines: more than one baseline arm
- **warn** `tasks[2].results[0].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[2].results[1].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[2].results[1].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[3].results[0].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[3].results[1].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[3].results[1].effect_type` other_without_term: effect_type is other without a proposed term
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T15 vs T17 on out_sens
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T15 vs T17 on out_time
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T15 vs T17 on out_spec
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T16 vs T14 on out_sens
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T16 vs T14 on out_time
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T16 vs T14 on out_spec
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T16 vs T17 on out_sens
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T16 vs T17 on out_time
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T16 vs T17 on out_spec
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T18 vs T14 on out_sens
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T18 vs T14 on out_time
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T18 vs T14 on out_spec
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T18 vs T17 on out_time
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T18 vs T17 on out_spec
- **info** `estimands[T9]` grid_gap: task T9: no estimand for T20 vs T19 on out_time
- **info** `estimands[T9]` grid_gap: task T9: no estimand for T20 vs T21 on out_sens
