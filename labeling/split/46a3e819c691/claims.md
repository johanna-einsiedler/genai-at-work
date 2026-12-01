# The abstract's claims — Utilizing AI-Generated Plain Language Summaries to Enhance Interdisciplinary Understanding of Ophthalmology Notes: A Randomized Trial (46a3e819c691)

Two calls run 2026-11-30 23:25 with gemini-3.1-pro-preview, prompt version de773e57b5; 9,583 input and 8,088 output tokens, about $0.12. The abstract as printed in the PDF (p. 3, anchored); the introduction pp. 4–5 (1,675 characters, ending at heading: Methods), 8 sentences.

17 sentences, 8 results: 8 with a number, 0 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 4 exact, 0 consistent, 3 partial, 1 none; 12/17 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Background Specialized terminology employed by ophthalmologists creates a comprehension barrier for non-ophthalmology providers, compromising interdisciplinary communication and patient care. |  |  |  |  |  |  |
| A2 | background | Current solutions such as manual note simplification are impractical or inadequate. |  |  |  |  |  |  |
| A3 | background | Large language models (LLMs) present a potential low-burden approach to translating ophthalmology documentation into accessible language. |  |  |  |  |  |  |
| A4 | method | Methods This prospective, randomized trial evaluated the addition of LLM-generated plain language summaries (PLSs) to standard ophthalmology notes (SONs). |  |  |  |  |  |  |
| A5 | method | Participants included non-ophthalmology providers and ophthalmologists. |  |  |  |  |  |  |
| A6 | method | The study assessed: (1) non-ophthalmology providers’ comprehension and satisfaction with either the SON (control) or SON+PLS (intervention), (2) ophthalmologists' evaluation of PLS accuracy, safety, and time burden, and (3) objective semantic and linguistic quality of PLSs. | 1, 2, 3 |  |  |  |  |  |
| A7 | result | Results 85% of non-ophthalmology providers (n=362, 33% response rate) preferred the PLS to SON. | 85% |  | est_24 | exact | 85% (abstract): exact in est_24.mean_treat | 85 matches est_24 mean_treat. |
| A8 | result | Non-ophthalmology providers reported enhanced diagnostic understanding (p=0.012), increased note detail satisfaction (p<0.001), and improved explanation clarity (p<0.001) for notes containing a PLS. | 0.012, 0.001, 0.001 |  | est_1, est_2, est_4 | exact | 0.012 (abstract): exact in est_1.p_value; 0.001 (abstract): exact in est_2.p_value | 0.012 matches est_1 p_value, and 0.001 matches the p_values of est_2 and est_4. |
| A9 | result | The addition of a PLS narrowed comprehension gaps between providers who were comfortable and uncomfortable with ophthalmology terminology at baseline (intergroup difference p<0.001 to p>0.05). | 0.001, 0.05 |  | est_9, est_10 | partial | 0.001 (abstract): exact in est_9.p_value; 0.05 (abstract): not printed | 0.001 matches est_9 p_value, but 0.05 is not printed in the record (est_10 reports 0.062 for the >0.05 statement). |
| A10 | result | PLS semantic analysis demonstrated high meaning preservation (BERTScore mean F1 score: 0.85) with greater readability (Flesch Reading Ease: 51.8 vs. 43.6, Flesch-Kincaid Grade All rights reserved. | 0.85, 51.8, 43.6 |  | est_37, est_40 | exact | 0.85 (abstract): exact in est_40.mean_treat; 51.8 (abstract): exact in est_37.mean_treat; 43.6 (abstract): exact in est_37.mean_ref | 0.85 matches est_40 mean_treat, and 51.8 and 43.6 match est_37 mean_treat and mean_ref. (note: The sentence is truncated by a medRxiv copyright insertion.) |
| A11 | other | No reuse allowed without permission. preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. |  |  |  |  |  |  (note: MedRxiv metadata/copyright text mistakenly included in the abstract.) |
| A12 | result | The copyright holder for thisthis version posted September 13, 2024. ; https://doi.org/10.1101/2024.09.12.24313551doi: medRxiv preprint Level: 10.7 vs. 11.9). | 10.7, 11.9 |  | est_38 | exact | 10.7 (abstract): exact in est_38.mean_treat; 11.9 (abstract): exact in est_38.mean_ref | 10.7 and 11.9 match est_38 mean_treat and mean_ref. (note: Contains the remainder of the finding from A10 amidst scrambled metadata.) |
| A13 | result | Ophthalmologists (n=489, 84% response rate) reported high PLS accuracy (90% "a great deal") with minimal review time burden (94.9% ≤ 1 minute). | 90%, 94.9%, 1 |  | est_27, est_29 | partial | 90% (abstract): exact in est_27.mean_treat; 94.9% (abstract): not printed; 1 (abstract): not printed | 90 matches est_27 mean_treat, but 94.9 is not in the record (est_29 reports 72.4 for <1 minute). |
| A14 | result | PLS error rate on initial ophthalmologist review and editing was 26%, and 15% on independent ophthalmologist over-read of edited PLSs. | 26%, 15% |  | est_30, est_36 | partial | 26% (abstract): rounded in est_30.mean_treat; 15% (abstract): exact in est_36.mean_treat | 15 matches est_36 mean_treat, but 26 is not printed in the record (est_30 reports 25.8). ⚑ every stated number printed, but not called exact |
| A15 | result | 84.9% of identified errors were deemed low risk for patient harm and 0% had a risk of severe harm/death. | 84.9%, 0% |  |  | none | 84.9% (abstract): not printed; 0% (abstract): not printed | The record lacks the descriptive percentages for patient harm risk, providing only subgroup comparison p-values instead. |
| A16 | implication | Conclusions LLM-generated plain language summaries enhance accessibility and utility of ophthalmology notes for non-ophthalmology providers while maintaining high semantic fidelity and improving readability. |  |  |  |  |  |  |
| A17 | implication | PLS error rates underscore the need for careful implementation and ongoing safety monitoring in clinical practice. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A9** (partial): “The addition of a PLS narrowed comprehension gaps between providers who were comfortable and uncomfortable with ophthalmology terminology at baseline (intergroup difference p<0.001 to p>0.05).” — 0.001 matches est_9 p_value, but 0.05 is not printed in the record (est_10 reports 0.062 for the >0.05 statement).
- **A13** (partial): “Ophthalmologists (n=489, 84% response rate) reported high PLS accuracy (90% "a great deal") with minimal review time burden (94.9% ≤ 1 minute).” — 90 matches est_27 mean_treat, but 94.9 is not in the record (est_29 reports 72.4 for <1 minute).
- **A14** (partial): “PLS error rate on initial ophthalmologist review and editing was 26%, and 15% on independent ophthalmologist over-read of edited PLSs.” — 15 matches est_36 mean_treat, but 26 is not printed in the record (est_30 reports 25.8).
- **A15** (none): “84.9% of identified errors were deemed low risk for patient harm and 0% had a risk of severe harm/death.” — The record lacks the descriptive percentages for patient harm risk, providing only subgroup comparison p-values instead.

## Main estimates no claim rests on

- est_3: In t1, T_t1 versus C_t1 on o_t1_concise, for full sample — None (text)
- est_5: In t1, T_t1 versus C_t1 on o_t1_conf, for Resident/Fellow — None (text)
- est_6: In t1, T_t1 versus C_t1 on o_t1_diag, for Resident/Fellow — None (text)
- est_7: In t1, T_t1 versus C_t1 on o_t1_detail, for Attending Physician — None (text)
- est_8: In t1, T_t1 versus C_t1 on o_t1_clear, for Attending Physician — None (text)
- est_11: In t1, C_t1 versus C_none_t1 on o_t1_terms, for Uncomfortable vs Comfortable — None (Table 1, col p value, row After reading the entire note, were there any medical terms or concepts in the note that you found difficult to understand?*)
- est_12: In t1, T_t1 versus C_none_t1 on o_t1_terms, for Uncomfortable vs Comfortable — None (Table 1, col p value, row After reading the entire note, were there any medical terms or concepts in the note that you found difficult to understand?*)
- est_13: In t1, T_t1 versus C_none_t1 on o_t1_easier, for Uncomfortable vs Comfortable — None (Table 1, col p value, row Which version did you find easier to understand?)
- est_14: In t1, C_t1 versus C_none_t1 on o_t1_health, for Comfortable — None (Table 1, col Comfortable (N=63), row Yes)
- est_15: In t1, C_t1 versus C_none_t1 on o_t1_health, for Uncomfortable — None (Table 1, col Uncomfortable (N=79), row Yes)
- est_16: In t1, T_t1 versus C_none_t1 on o_t1_health, for Comfortable — None (Table 1, col Comfortable (N=52), row Yes)
- est_17: In t1, T_t1 versus C_none_t1 on o_t1_health, for Uncomfortable — None (Table 1, col Uncomfortable (N=99), row Yes)
- est_18: In t1, C_t1 versus C_none_t1 on o_t1_terms, for Comfortable — None (Table 1, col Comfortable (N=63), row Yes)
- est_19: In t1, C_t1 versus C_none_t1 on o_t1_terms, for Uncomfortable — None (Table 1, col Uncomfortable (N=79), row Yes)
- est_20: In t1, T_t1 versus C_none_t1 on o_t1_terms, for Comfortable — None (Table 1, col Comfortable (N=52), row Yes)
- est_21: In t1, T_t1 versus C_none_t1 on o_t1_terms, for Uncomfortable — None (Table 1, col Uncomfortable (N=99), row Yes)
- est_22: In t1, T_t1 versus C_none_t1 on o_t1_easier, for full sample — None (text)
- est_23: In t1, T_t1 versus C_none_t1 on o_t1_guidance, for full sample — None (text)
- est_25: In t1, T_t1 versus C_t1 on o_t1_wc, for full sample — None (text)
- est_26: In t1, T_t1 versus C_t1 on o_t1_diag_count, for full sample — None (text)
- est_28: In t2, T_t2 versus C_none_t2 on o_t2_acc_plan, for full sample — None (Table 2, panel How much does the Plain Language Ophthalmology Summary accurately reflect your plan?, col All Respondents (n=489), row A great deal)
- est_31: In t2, T_t2 versus C_none_t2 on o_t2_comp, for Resident/Fellow vs Attending Physician — None (Table 2, panel What component(s) of the Plain Language Ophthalmology Summary contained an error?, col p-value, row Exam findings)
- est_32: In t2, T_t2 versus C_none_t2 on o_t2_harm, for Resident/Fellow vs Attending Physician — None (Table 2, panel What was the likelihood of harm from the error(s) noted?, col p-value, row Low risk)
- est_33: In t2, T_t2 versus C_none_t2 on o_t2_time_corr, for Resident/Fellow vs Attending Physician — None (Table 2, panel How long did it take you to correct any error(s) in the Plain Language Ophthalmology Summary?, col p-value, row < 1 minute)
- est_34: In t2, T_t2 versus C_none_t2 on o_t2_sat, for Resident/Fellow vs Attending Physician — None (Table 2, panel How satisfied or unsatisfied were you with the Plain Language Ophthalmology Summary?, col p-value, row Very satisfied)
- est_35: In t2, T_t2 versus C_none_t2 on o_t2_burden, for Resident/Fellow vs Attending Physician — None (Table 2, panel How much of an additional burden if any was the reading and/or editing of the Plain Language Ophthalmology Summary?, col p-value, row Not at all)
- est_39: In t3, T_t3 versus C_t3 on o_t3_smog, for full sample — None (text)
- est_41: In t3, T_t3 versus C_none_t3 on o_t3_sbert, for full sample — None (text)
- est_42: In t3, T_t3 versus C_none_t3 on o_t3_bleu, for full sample — None (text)
- est_43: In t3, T_t3 versus C_none_t3 on o_t3_rouge, for full sample — None (text)
- est_44: In t3, T_t3 versus C_t3 on o_t3_wc, for full sample — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_24 | main | In t1, T_t1 versus C_none_t1 on o_t1_prefer, for full sample |  | A7 |
| est_1 | main | In t1, T_t1 versus C_t1 on o_t1_diag, for full sample |  | A8 |
| est_2 | main | In t1, T_t1 versus C_t1 on o_t1_detail, for full sample |  | A8 |
| est_4 | main | In t1, T_t1 versus C_t1 on o_t1_clear, for full sample |  | A8 |
| est_9 | main | In t1, C_t1 versus C_none_t1 on o_t1_health, for Uncomfortable vs Comfortable |  | A9 |
| est_10 | main | In t1, T_t1 versus C_none_t1 on o_t1_health, for Uncomfortable vs Comfortable |  | A9 |
| est_37 | main | In t3, T_t3 versus C_t3 on o_t3_fre, for full sample |  | A10 |
| est_40 | main | In t3, T_t3 versus C_none_t3 on o_t3_bert, for full sample |  | A10 |
| est_38 | main | In t3, T_t3 versus C_t3 on o_t3_fkgl, for full sample |  | A12 |
| est_27 | main | In t2, T_t2 versus C_none_t2 on o_t2_acc_diag, for full sample |  | A13 |
| est_29 | main | In t2, T_t2 versus C_none_t2 on o_t2_time, for full sample |  | A13 |
| est_30 | main | In t2, T_t2 versus C_none_t2 on o_t2_errors, for full sample |  | A14 |
| est_36 | main | In t2, T_t2 versus C_none_t2 on o_t2_overread, for full sample |  | A14 |
