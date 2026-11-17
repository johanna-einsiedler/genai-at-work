# The abstract's claims — Utilizing AI-Generated Plain Language Summaries to Enhance Interdisciplinary Understanding of Ophthalmology Notes: A Randomized Trial (46a3e819c691)

Two calls run 2026-11-17 12:39 with gemini-3.1-pro-preview, prompt version de773e57b5; 8,494 input and 7,751 output tokens, about $0.11. The abstract as printed in the PDF (p. 3, anchored); the introduction pp. 4–5 (1,675 characters, ending at heading: Methods), 8 sentences.

17 sentences, 8 results: 8 with a number, 0 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 4 exact, 0 consistent, 4 partial, 0 none; 13/17 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Background Specialized terminology employed by ophthalmologists creates a comprehension barrier for non-ophthalmology providers, compromising interdisciplinary communication and patient care. |  |  |  |  |  |  |
| A2 | background | Current solutions such as manual note simplification are impractical or inadequate. |  |  |  |  |  |  |
| A3 | background | Large language models (LLMs) present a potential low-burden approach to translating ophthalmology documentation into accessible language. |  |  |  |  |  |  |
| A4 | method | Methods This prospective, randomized trial evaluated the addition of LLM-generated plain language summaries (PLSs) to standard ophthalmology notes (SONs). |  |  |  |  |  |  |
| A5 | method | Participants included non-ophthalmology providers and ophthalmologists. |  |  |  |  |  |  |
| A6 | method | The study assessed: (1) non-ophthalmology providers’ comprehension and satisfaction with either the SON (control) or SON+PLS (intervention), (2) ophthalmologists' evaluation of PLS accuracy, safety, and time burden, and (3) objective semantic and linguistic quality of PLSs. | 1, 2, 3 |  |  |  |  |  |
| A7 | result | Results 85% of non-ophthalmology providers (n=362, 33% response rate) preferred the PLS to SON. | 85% |  | est_E21_1 | exact | 85% (abstract): exact in est_E21_1.mean_treat | 85.0 in overall preference for note type (est_E21_1) |
| A8 | result | Non-ophthalmology providers reported enhanced diagnostic understanding (p=0.012), increased note detail satisfaction (p<0.001), and improved explanation clarity (p<0.001) for notes containing a PLS. | 0.012, 0.001, 0.001 |  | est_E2_1, est_E5_1, est_E7_1 | exact | 0.012 (abstract): exact in est_E2_1.p_value; 0.001 (abstract): exact in est_E5_1.p_reported | 0.012 in diagnostic understanding (est_E2_1), and <0.001 in satisfaction with level of detail (est_E5_1) and clarity of explanation (est_E7_1) |
| A9 | result | The addition of a PLS narrowed comprehension gaps between providers who were comfortable and uncomfortable with ophthalmology terminology at baseline (intergroup difference p<0.001 to p>0.05). | 0.001, 0.05 |  | est_E13_1, est_E14_1, est_E15_1, est_E16_1, est_E17_1, est_E18_1 | partial | 0.001 (abstract): exact in est_E13_1.p_value; 0.05 (abstract): not printed | The record contains p<0.001 for control group differences, but for the intervention group it reports p=0.062 and p=0.070, rather than printing the >0.05 boundary stated in the claim |
| A10 | result | PLS semantic analysis demonstrated high meaning preservation (BERTScore mean F1 score: 0.85) with greater readability (Flesch Reading Ease: 51.8 vs. 43.6, Flesch-Kincaid Grade All rights reserved. | 0.85, 51.8, 43.6 |  | est_E38_1, est_E42_1 | exact | 0.85 (abstract): exact in est_E38_1.mean_treat; 51.8 (abstract): exact in est_E42_1.mean_treat; 43.6 (abstract): exact in est_E42_1.mean_ref | 0.85 in BERTScore F1 (est_E38_1), and 51.8 vs 43.6 in Flesch Reading Ease (est_E42_1) (note: The sentence is truncated by a medRxiv copyright insertion.) |
| A11 | other | No reuse allowed without permission. preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. |  |  |  |  |  |  (note: MedRxiv metadata/copyright text mistakenly included in the abstract.) |
| A12 | result | The copyright holder for thisthis version posted September 13, 2024. ; https://doi.org/10.1101/2024.09.12.24313551doi: medRxiv preprint Level: 10.7 vs. 11.9). | 10.7, 11.9 |  | est_E43_1 | exact | 10.7 (abstract): exact in est_E43_1.mean_treat; 11.9 (abstract): exact in est_E43_1.mean_ref | 10.7 and 11.9 in Flesch-Kincaid Grade Level (est_E43_1) (note: Contains the remainder of the finding from A10 amidst scrambled metadata.) |
| A13 | result | Ophthalmologists (n=489, 84% response rate) reported high PLS accuracy (90% "a great deal") with minimal review time burden (94.9% ≤ 1 minute). | 90%, 94.9%, 1 |  | est_E23_1, est_E25_1 | partial | 90% (abstract): exact in est_E23_1.mean_treat; 94.9% (abstract): not printed; 1 (abstract): exact in est_E25_1.text_quote | The record confirms 90% for high PLS accuracy, but reports 72.4% rather than 94.9% for review time burden under 1 minute |
| A14 | result | PLS error rate on initial ophthalmologist review and editing was 26%, and 15% on independent ophthalmologist over-read of edited PLSs. | 26%, 15% |  | est_E26_1, est_E46_1 | partial | 26% (abstract): exact in est_E26_1.text_quote; 15% (abstract): exact in est_E46_1.mean_treat | The record confirms 15% for the overread error rate, but reports 25.8% for the initial review error rate, not the rounded 26% stated in the claim ⚑ every stated number printed, but not called exact |
| A15 | result | 84.9% of identified errors were deemed low risk for patient harm and 0% had a risk of severe harm/death. | 84.9%, 0% |  | est_E28_1 | partial | 84.9% (abstract): not printed; 0% (abstract): not printed | The record reports 83.9% for low risk of harm, not the 84.9% stated, and does not contain the 0% figure for severe harm or death |
| A16 | implication | Conclusions LLM-generated plain language summaries enhance accessibility and utility of ophthalmology notes for non-ophthalmology providers while maintaining high semantic fidelity and improving readability. |  |  |  |  |  |  |
| A17 | implication | PLS error rates underscore the need for careful implementation and ongoing safety monitoring in clinical practice. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A9** (partial): “The addition of a PLS narrowed comprehension gaps between providers who were comfortable and uncomfortable with ophthalmology terminology at baseline (intergroup difference p<0.001 to p>0.05).” — The record contains p<0.001 for control group differences, but for the intervention group it reports p=0.062 and p=0.070, rather than printing the >0.05 boundary stated in the claim
- **A13** (partial): “Ophthalmologists (n=489, 84% response rate) reported high PLS accuracy (90% "a great deal") with minimal review time burden (94.9% ≤ 1 minute).” — The record confirms 90% for high PLS accuracy, but reports 72.4% rather than 94.9% for review time burden under 1 minute
- **A14** (partial): “PLS error rate on initial ophthalmologist review and editing was 26%, and 15% on independent ophthalmologist over-read of edited PLSs.” — The record confirms 15% for the overread error rate, but reports 25.8% for the initial review error rate, not the rounded 26% stated in the claim
- **A15** (partial): “84.9% of identified errors were deemed low risk for patient harm and 0% had a risk of severe harm/death.” — The record reports 83.9% for low risk of harm, not the 84.9% stated, and does not contain the 0% figure for severe harm or death

## Main estimates no claim rests on

- est_E6_1: In Task 1, Arm T1 versus Arm C1 on Satisfaction with conciseness, for Full sample — None (text)
- est_E10_1: In Task 1, Arm T1 versus Arm C1 on Improved understanding of ophthalmology diagnosis, for Residents/Fellows — None (text)
- est_E11_1: In Task 1, Arm T1 versus Arm C1 on Satisfaction with level of detail, for Attending Physicians — None (text)
- est_E12_1: In Task 1, Arm T1 versus Arm C1 on Clarity of explanation of eye condition, for Attending Physicians — None (text)
- est_E19_1: In Task 1, Arm T1 versus Arm C1 on Preference for version easier to understand, for Full sample — None (text)
- est_E20_1: In Task 1, Arm T1 versus Arm C1 on Preference for version providing clearer guidance, for Full sample — None (text)
- est_E22_1: In Task 1, Arm T1 versus Arm C2 on Preference for version easier to understand, for Comfortable vs Uncomfortable — None (Table 1, col p value, row Which version did you find easier to understand?)
- est_E24_1: In Task 2, Arm T2 versus Arm C2 on Accuracy reflecting treatment plan, for Full sample — None (Table 2, col All Respondents, row A great deal)
- est_E27_1: In Task 2, Arm T2 versus Arm C2 on Components of PLS containing errors, for Full sample — None (Table 2, col All Respondents, row Plan)
- est_E29_1: In Task 2, Arm T2 versus Arm C2 on Extent of possible harm from errors, for Full sample — None (Table 2, col All Respondents, row Mild or moderate harm)
- est_E30_1: In Task 2, Arm T2 versus Arm C2 on Clinical significance of errors, for Full sample — None (Table 2, col All Respondents, row No clinical significance)
- est_E31_1: In Task 2, Arm T2 versus Arm C2 on Time to correct errors, for Full sample — None (Table 2, col All Respondents, row < 1 minute)
- est_E32_1: In Task 2, Arm T2 versus Arm C2 on Presence of missing pertinent information, for Full sample — None (Table 2, col All Respondents, row Yes)
- est_E33_1: In Task 2, Arm T2 versus Arm C2 on Clinical significance of missing content, for Full sample — None (Table 2, col All Respondents, row Some clinical significance)
- est_E34_1: In Task 2, Arm T2 versus Arm C2 on Satisfaction with PLS, for Resident/Fellow vs Attending Physician — None (Table 2, col p-value, row How satisfied or unsatisfied were you with the Plain Language Ophthalmology Summary?)
- est_E35_1: In Task 2, Arm T2 versus Arm C2 on Perceived additional burden of reviewing PLS, for Resident/Fellow vs Attending Physician — None (Table 2, col p-value, row How much of an additional burden if any was the reading and/or editing of the Plain Language Ophthalmology Summary?)
- est_E36_1: In Task 2, Arm T2 versus Arm C2 on Components of PLS containing errors, for Resident/Fellow vs Attending Physician — None (Table 2, col p-value, row Exam findings)
- est_E37_1: In Task 2, Arm T2 versus Arm C2 on Time to correct errors, for Resident/Fellow vs Attending Physician — None (Table 2, col p-value, row How long did it take you to correct any error(s) in the Plain Language Ophthalmology Summary?)
- est_E39_1: In Task 3, Arm T3 versus Arm C2 on Meaning preservation (SBERT cosine similarity), for Full sample — None (text)
- est_E40_1: In Task 3, Arm T3 versus Arm C2 on Lexical overlap (BLEU-4), for Full sample — None (text)
- est_E41_1: In Task 3, Arm T3 versus Arm C2 on Lexical overlap (ROUGE-1 F-score), for Full sample — None (text)
- est_E44_1: In Task 3, Arm T3 versus Arm C3 on Simple Measure of Gobbledygook (SMOG) Index, for Full sample — None (text)
- est_E45_1: In Task 3, Arm T3 versus Arm C3 on Word count of note, for Full sample — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_E21_1 | main | In Task 1, Arm T1 versus Arm C1 on Overall preference for note type, for Full sample |  | A7 |
| est_E2_1 | main | In Task 1, Arm T1 versus Arm C1 on Improved understanding of ophthalmology diagnosis, for Full sample |  | A8 |
| est_E5_1 | main | In Task 1, Arm T1 versus Arm C1 on Satisfaction with level of detail, for Full sample |  | A8 |
| est_E7_1 | main | In Task 1, Arm T1 versus Arm C1 on Clarity of explanation of eye condition, for Full sample |  | A8 |
| est_E13_1 | main | In Task 1, Arm C1 versus Arm C2 on Improved understanding of patient's eye health, for Comfortable vs Uncomfortable |  | A9 |
| est_E14_1 | main | In Task 1, Arm T1 versus Arm C2 on Improved understanding of patient's eye health, for Comfortable vs Uncomfortable |  | A9 |
| est_E15_1 | main | In Task 1, Arm C1 versus Arm C2 on Satisfaction with level of detail, for Comfortable vs Uncomfortable |  | A9 |
| est_E16_1 | main | In Task 1, Arm T1 versus Arm C2 on Satisfaction with level of detail, for Comfortable vs Uncomfortable |  | A9 |
| est_E17_1 | main | In Task 1, Arm T1 versus Arm C2 on Presence of difficult medical terms or concepts, for Comfortable vs Uncomfortable |  | A9 |
| est_E18_1 | main | In Task 1, Arm C1 versus Arm C2 on Presence of difficult medical terms or concepts, for Comfortable vs Uncomfortable |  | A9 |
| est_E38_1 | main | In Task 3, Arm T3 versus Arm C2 on Semantic correspondence (BERTScore F1), for Full sample |  | A10 |
| est_E42_1 | main | In Task 3, Arm T3 versus Arm C3 on Flesch Reading Ease (FRE) score, for Full sample |  | A10 |
| est_E43_1 | main | In Task 3, Arm T3 versus Arm C3 on Flesch-Kincaid Grade Level (FKGL), for Full sample |  | A12 |
| est_E23_1 | main | In Task 2, Arm T2 versus Arm C2 on Accuracy reflecting findings and diagnosis, for Full sample |  | A13 |
| est_E25_1 | main | In Task 2, Arm T2 versus Arm C2 on Time taken to read and edit PLS, for Full sample |  | A13 |
| est_E26_1 | main | In Task 2, Arm T2 versus Arm C2 on Presence of errors in PLS, for Full sample |  | A14 |
| est_E46_1 | main | In Task 4, Arm T4 versus Arm C2 on Error rate found during independent overread, for Full sample |  | A14 |
| est_E28_1 | main | In Task 2, Arm T2 versus Arm C2 on Likelihood of harm from errors, for Full sample |  | A15 |
