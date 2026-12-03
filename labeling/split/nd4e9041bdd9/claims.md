# The abstract's claims — Effectiveness of Informed AI Use on Clinical Competence of General Practitioners and Internists: Pre-Post Intervention Study (nd4e9041bdd9)

Two calls run 2026-12-03 16:00 with gemini-3.1-pro-preview, prompt version de773e57b5; 5,359 input and 6,301 output tokens, about $0.09. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–2 (5,247 characters, ending at heading: Methods), 27 sentences.

14 sentences, 4 results: 2 with a number, 2 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 1 exact, 0 consistent, 2 partial, 1 none; 11/12 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Background: Artificial intelligence (AI) shows promise in clinical diagnosis, treatment support, and health care efficiency. |  |  |  |  |  |  |
| A2 | background | However, its adoption in real-world practice remains limited due to insufficient clinical validation and an unclear impact on practitioners’ competence. |  |  |  |  |  |  |
| A3 | background | Addressing these gaps is essential for effective, confident, and ethical integration of AI into modern health care settings. |  |  |  |  |  |  |
| A4 | background | Objective: This study aimed to evaluate the effectiveness of informed AI use, following a tailored AI training course, on the performance of general practitioners (GPs) and internists in test-based clinical competence assessments and their attitudes toward clinical AI applications. |  |  |  |  |  |  |
| A5 | method | Methods: A pre-post intervention study was conducted with 326 physicians from 39 countries. | 326, 39 |  |  |  |  |  |
| A6 | method | Participants completed a baseline test of clinical decision-making skills, covering diagnosis, treatment planning, and patient counseling; attended a 1.5-hour online training on effective AI use; and then took a similar postcourse test with AI assistance permitted (GPT-4.0). | 1.5-hour |  |  |  |  |  (note: Excluded '4.0' from GPT-4.0 as it is a version identifier, not a quantity.) |
| A7 | method | Test performance and time per question were compared before and after the training. |  |  |  |  |  |  |
| A8 | method | Participants also rated AI accuracy, efficiency, perceived need for structured AI training, and their willingness to use AI in clinical practice before and after the course. |  |  |  |  |  |  |
| A9 | result | Results: The average test scores improved from 56.9% (SD 15.7%) to 77.6% (SD 12.7%; P<.001), and the pass rate increased from 6.4% (21/326) to 58.6% (191/326), with larger gains observed among GPs and younger physicians. | 56.9%, 15.7%, 77.6%, 12.7%, .001, 6.4%, 21, 58.6%, 191 |  | est_E1, est_E2, est_E3 | partial | 56.9% (abstract): rounded in est_E2.mean_ref; 15.7% (abstract): rounded in est_E2.sd_ref; 77.6% (abstract): rounded in est_E2.mean_treat; 12.7% (abstract): rounded in est_E2.sd_treat; 6.4% (abstract): exact in est_E1.mean_ref; 21 (abstract): rounded in est_E2.effect_reported; 58.6% (abstract): exact in est_E1.mean_treat; 191 (abstract): not printed | The record contains exact matches for the percentages, means, standard deviations, and p-values for average test scores and pass rates, as well as the subgroup comparison for GPs vs internists, but it lacks the exact counts (21, 191) for the pass rate and any estimate for the "younger physicians" subgroup. (note: Excluded 326 as it represents the sample size.) |
| A10 | result | All skill domains (diagnosis, treatment planning, and patient counseling) improved significantly (all P<.001), while time taken to complete the test increased slightly from before to after the course (mean 40.25, SD 16.14 min vs 42.29, SD 14.02 min; P=.03). | .001, 40.25, 16.14, 42.29, 14.02, .03 |  | est_E4, est_E5, est_E6, est_E7 | exact | 40.25 (abstract): exact in est_E4.mean_ref; 16.14 (abstract): exact in est_E4.sd_ref; 42.29 (abstract): exact in est_E4.mean_treat; 14.02 (abstract): exact in est_E4.sd_treat | The stated p-values for all three skill domains match est_E5, est_E6, and est_E7; the means, SDs, and p-value for the time taken match est_E4. |
| A11 | result | By the end of the intervention, physicians viewed AI more favorably, reporting increased confidence in its accuracy and time efficiency, greater appreciation for the need for structured AI training, and increased confidence and willingness to integrate AI into patient care. |  |  |  | none |  | The record lacks printed estimates for the changes in perception of AI accuracy, time efficiency, need for structured training, and willingness to integrate AI for the full sample, as the paper reported these visually. |
| A12 | result | Conclusions: Informed use of AI, based on tailored training, was associated with higher performance in test-based clinical decision-making assessments and greater confidence in using AI among GPs and internists. |  |  | est_E1, est_E2, est_E5, est_E6, est_E7 | partial |  | The record contains estimates supporting higher performance in test-based clinical decision-making assessments, but it lacks estimates for the full sample's greater confidence in using AI, which was reported visually without extractable numbers. |
| A13 | other | Building on previous research that often lacked structured training, focused primarily on model performance, or was limited in clinical scope, this study provides empirical evidence of both competence and perceptual improvement following informed AI use in a large, multinational cohort, enhancing the generalizability. |  |  |  |  |  |  |
| A14 | implication | These findings support the integration of structured AI training into medical education and continuing professional development to improve clinical performance and promote competent use of AI in clinical practice. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A9** (partial): “Results: The average test scores improved from 56.9% (SD 15.7%) to 77.6% (SD 12.7%; P<.001), and the pass rate increased from 6.4% (21/326) to 58.6% (191/326), with larger gains observed among GPs and younger physicians.” — The record contains exact matches for the percentages, means, standard deviations, and p-values for average test scores and pass rates, as well as the subgroup comparison for GPs vs internists, but it lacks the exact counts (21, 191) for the pass rate and any estimate for the "younger physicians" subgroup.
- **A11** (none): “By the end of the intervention, physicians viewed AI more favorably, reporting increased confidence in its accuracy and time efficiency, greater appreciation for the need for structured AI training, and increased confidence and willingness to integrate AI into patient care.” — The record lacks printed estimates for the changes in perception of AI accuracy, time efficiency, need for structured training, and willingness to integrate AI for the full sample, as the paper reported these visually.
- **A12** (partial): “Conclusions: Informed use of AI, based on tailored training, was associated with higher performance in test-based clinical decision-making assessments and greater confidence in using AI among GPs and internists.” — The record contains estimates supporting higher performance in test-based clinical decision-making assessments, but it lacks estimates for the full sample's greater confidence in using AI, which was reported visually without extractable numbers.

## Main estimates no claim rests on

- est_E10: In T1, T1 versus C on Perception of AI accuracy in diagnosis, for Unfamiliar vs familiar with AI — None (text)
- est_E15: In T1, T1 versus C on Willingness and confidence to incorporate AI into clinical practice, for Unfamiliar vs familiar with AI — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_E1 | main | In T1, T1 versus C on Test results, for full sample |  | A9, A12 |
| est_E2 | main | In T1, T1 versus C on Score, for full sample | 20.69 | A9, A12 |
| est_E3 | main | In T1, T1 versus C on Score, for GPs vs internists |  | A9 |
| est_E4 | main | In T1, T1 versus C on Time taken, for full sample | 2.04 | A10 |
| est_E5 | main | In T1, T1 versus C on Diagnosis score, for full sample | 0.738 | A10, A12 |
| est_E6 | main | In T1, T1 versus C on Treatment planning score, for full sample | 0.686 | A10, A12 |
| est_E7 | main | In T1, T1 versus C on Patient counseling score, for full sample | 0.420 | A10, A12 |
