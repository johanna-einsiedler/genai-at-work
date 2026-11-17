# Split extraction, a trial — Utilizing AI-Generated Plain Language Summaries to Enhance Interdisciplinary Understanding of Ophthalmology Notes: A Randomized Trial (46a3e819c691)

Four passes run 2026-11-17 11:28 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 29,440 input and 18,831 output tokens, about $0.28. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Non-Ophthalmology Provider Survey | Non-ophthalmology providers assessed their comprehension and satisfaction with either the standard ophthalmology note or the note appended with an AI-generated plain language summary. | Non-ophthalmology providers | p. 3 ✓ “This prospective, randomized trial evaluated the addition of LLM-generated plain language summaries (PLSs) to standard ophthalmology notes (SONs). Participants included non-ophthalmology providers and ophthalmologists.” |
| T2 | Ophthalmologist Survey | Ophthalmologists who authored the original notes reviewed and edited the AI-generated plain language summaries, and completed a survey evaluating their accuracy, errors, and time burden. | Ophthalmologists | p. 3 ✓ “The study assessed: ... (2) ophthalmologists' evaluation of PLS accuracy, safety, and time burden” |
| T3 | Semantic and Lexical Evaluation | Standardized language metrics were used to objectively assess the semantic similarity and readability of the plain language summaries compared to the standard notes. | Ophthalmology notes | p. 3 ✓ “The study assessed: ... (3) objective semantic and linguistic quality of PLSs.” |
| T4 | Independent Ophthalmologist Overread | An independent ophthalmologist reviewed a random sample of the plain language summaries to identify any remaining errors or missing information. | Independent ophthalmologist overreading notes | p. 7 ✓ “A random sample of PLSs and associated SONs were over-read by an independent ophthalmologist to evaluate for solely for inappropriate or missing information in the PLS not noted by the original author/reviewer.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Standard Ophthalmology Note (SON) | Standard patient note without any AI summary. | Non-ophthalmology providers | 185 | p. 8 ✓ “while the control group (SON only) had 185 responses (51.1%).” | p. 5 ✓ “a control arm with the ophthalmologist’s standard patient note (Standard Ophthalmology Note (SON)) only” |
| T1 | T1 |  |  | SON + PLS | Standard patient note with an AI-generated plain language summary appended to the end. | Non-ophthalmology providers | 177 | p. 8 ✓ “The intervention group (PLS + SON) consisted of 177 responses (48.9%),” | p. 5 ✓ “an intervention arm in which patient notes included a PLS appended to the end of the SON” |
| C2 | T1, T2, T3, T4 | yes | none | Descriptive Reference | No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associations. | Various |  |  | p. 5 ✓ “This trial was conducted as a quality improvement (QI) initiative.” |
| T2 | T2 |  |  | Ophthalmologist PLS Review | Ophthalmologists reviewed, edited, and evaluated the AI-generated plain language summaries. | Ophthalmologists | 489 | p. 9 ✓ “489 surveys (n=583; 84% response rate) were completed by ophthalmologists” | p. 6 ✓ “The ophthalmologist then completed a survey regarding the accuracy and burden of reading and, if necessary, editing the PLS” |
| C3 | T3 | yes | no_ai_concurrent | SON Texts | The text of the standard ophthalmology notes. | Ophthalmology notes |  |  | p. 6 ✓ “Standardized language metrics were used to assess the quality of PLSs versus SONs.” |
| T3 | T3 |  |  | PLS Texts | The text of the AI-generated plain language summaries. | Plain language summaries |  |  | p. 6 ✓ “Standardized language metrics were used to assess the quality of PLSs versus SONs.” |
| T4 | T4 |  |  | Independent Overread | Independent ophthalmologist review of the finalized PLSs. | Ophthalmology notes | 235 | p. 10 ✓ “Overreads were completed for 235 intervention notes.” | p. 7 ✓ “A random sample of PLSs and associated SONs were over-read by an independent ophthalmologist” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1_understanding_health | Improved understanding of patient's eye health | percentage | up | subjective |  | subjective | worker | Survey response on a Likert or categorical scale | p. 17 ✓ “Did the note improve your understanding of the patient's eye health?” |
| O2_understanding_diagnosis | Improved understanding of ophthalmology diagnosis | percentage | up | subjective |  | subjective | worker | Survey response on a Likert scale | p. 17 ✓ “How much did the note improve your understanding of this patient's Ophthalmology diagnosis(es)?” |
| O3_difficult_terms | Presence of difficult medical terms or concepts | percentage | down | subjective |  | subjective | worker | Survey response | p. 17 ✓ “After reading the entire note, were there any medical terms or concepts in the note that you found difficult to understand?” |
| O4_reduce_contact | Reduced need to contact ophthalmology team | percentage | up | subjective |  | subjective | worker | Survey response on a Likert scale | p. 17 ✓ “How much did the note reduce your need to contact the consulting Ophthalmology team for clarification?” |
| O5_satisfaction_detail | Satisfaction with level of detail | percentage | up | subjective |  | subjective | worker | Survey response on a Likert scale | p. 17 ✓ “How satisfied or unsatisfied were you with the level of detail provided in the note?” |
| O6_satisfaction_conciseness | Satisfaction with conciseness | percentage | up | subjective |  | subjective | worker | Survey response on a Likert scale | p. 17 ✓ “How satisfied or unsatisfied were you with the conciseness of the note?” |
| O7_clarity_explanation | Clarity of explanation of eye condition | percentage | up | subjective |  | subjective | worker | Survey response on a Likert scale | p. 17 ✓ “How clear or unclear was the explanation of the patient's eye condition in the note?” |
| O8_confidence_answer | Confidence in ability to answer patient questions | percentage | up | subjective |  | subjective | worker | Survey response on a Likert scale | p. 18 ✓ “If the patient were to ask a question about their ophthalmology diagnosis, eye health, or the general plan for ophthalmologic management, how confident would you be in your ability to answer such a question after reading the note?” |
| O9_pref_understand | Preference for version easier to understand | percentage | up | subjective |  | subjective | worker | Direct comparison survey question | p. 18 ✓ “Which version did you find easier to understand?” |
| O10_pref_guidance | Preference for version providing clearer guidance | percentage | up | subjective |  | subjective | worker | Direct comparison survey question | p. 18 ✓ “Which version provided clearer guidance regarding the patient’s treatment plan?” |
| O11_pref_overall | Overall preference for note type | percentage | up | subjective |  | subjective | worker | Direct comparison survey question | p. 18 ✓ “Considering all aspects of your clinical practice, which type of note do you prefer?” |
| O12_accuracy_findings | Accuracy reflecting findings and diagnosis | percentage | up | subjective |  | subjective | worker | Survey response on a Likert scale | p. 19 ✓ “How much does the Plain Language Ophthalmology Summary accurately reflect your findings and diagnosis?” |
| O13_accuracy_plan | Accuracy reflecting treatment plan | percentage | up | subjective |  | subjective | worker | Survey response on a Likert scale | p. 19 ✓ “How much does the Plain Language Ophthalmology Summary accurately reflect your plan?” |
| O14_time_read_edit | Time taken to read and edit PLS | percentage | down | performance | duration | productivity_time | worker | Survey response categorizing time duration | p. 19 ✓ “How long did it take you to read and edit the Plain Language Ophthalmology Summary?” |
| O15_errors_present | Presence of errors in PLS | percentage | down | performance | error_count | productivity_quality | worker | Survey response | p. 19 ✓ “Were there any errors in the Plain Language Ophthalmology Summary?” |
| O16_error_components | Components of PLS containing errors | percentage | neutral | performance | other | productivity_quality | worker | Survey response | p. 19 ✓ “What component(s) of the Plain Language Ophthalmology Summary contained an error?” |
| O17_harm_likelihood | Likelihood of harm from errors | percentage | down | performance | rating | productivity_quality | worker | Survey response | p. 19 ✓ “What was the likelihood of harm from the error(s) noted?” |
| O18_harm_extent | Extent of possible harm from errors | percentage | down | performance | rating | productivity_quality | worker | Survey response | p. 20 ✓ “What was the extent of the possible harm from the error(s) noted?” |
| O19_error_significance | Clinical significance of errors | percentage | down | performance | rating | productivity_quality | worker | Survey response | p. 20 ✓ “Please rate the clinical significance of any errors in the Plain Language Ophthalmology Summary:” |
| O20_time_correct | Time to correct errors | percentage | down | performance | duration | productivity_time | worker | Survey response categorizing time duration | p. 20 ✓ “How long did it take you to correct any error(s) in the Plain Language Ophthalmology Summary?” |
| O21_missing_info | Presence of missing pertinent information | percentage | down | performance | error_count | productivity_quality | worker | Survey response | p. 20 ✓ “Was there any information missing from the Plain Language Ophthalmology Summary that you deem pertinent/important to this patient's case?” |
| O22_missing_significance | Clinical significance of missing content | percentage | down | performance | rating | productivity_quality | worker | Survey response | p. 20 ✓ “Please rate the clinical significance of any missing content in the Plain Language Ophthalmology Summary:” |
| O23_satisfaction_pls | Satisfaction with PLS | percentage | up | subjective |  | subjective | worker | Survey response on a Likert scale | p. 20 ✓ “How satisfied or unsatisfied were you with the Plain Language Ophthalmology Summary?” |
| O24_burden | Perceived additional burden of reviewing PLS | percentage | down | subjective |  | subjective | worker | Survey response on a Likert scale | p. 21 ✓ “How much of an additional burden if any was the reading and/or editing of the Plain Language Ophthalmology Summary?” |
| O25_bert_score | Semantic correspondence (BERTScore F1) | score | up | performance | rating | productivity_quality | output | Objective computational text metric | p. 9 ✓ “BERTScore demonstrated strong semantic correspondence between SONs and their PLSs, with mean scores of 0.85 (SD=0.04) for precision, 0.86 (SD=0.02) for recall, and 0.85 (SD=0.03) for F1.” |
| O26_sbert | Meaning preservation (SBERT cosine similarity) | score | up | performance | rating | productivity_quality | output | Objective computational text metric | p. 9 ✓ “SBERT yielded a mean score of 0.84 (SD=0.06), indicating that PLS effectively preserved the meaning of the SON.” |
| O27_bleu | Lexical overlap (BLEU-4) | score | neutral | performance | rating | productivity_quality | output | Objective computational text metric | p. 9 ✓ “lexical overlap measures showed greater divergence between PLSs and their corresponding SONs, with a mean BLEU-4 score of 0.08” |
| O28_rouge | Lexical overlap (ROUGE-1 F-score) | score | neutral | performance | rating | productivity_quality | output | Objective computational text metric | p. 9 ✓ “and a mean ROUGE-1 F-score of 0.47 (SD=0.11)” |
| O29_fre | Flesch Reading Ease (FRE) score | score | up | performance | rating | productivity_quality | output | Objective computational readability metric | p. 9 ✓ “The mean FRE score significantly increased from a median of 43.6 ... for SONs to a median of 51.8 ... for PLSs” |
| O30_fkgl | Flesch-Kincaid Grade Level (FKGL) | grade level | down | performance | rating | productivity_quality | output | Objective computational readability metric | p. 9 ✓ “The FKGL decreased from a median of 11.9 ... for SONs to 10.7 ... for PLSs” |
| O31_smog | Simple Measure of Gobbledygook (SMOG) Index | index score | down | performance | rating | productivity_quality | output | Objective computational readability metric | p. 9 ✓ “The SMOG Index was unchanged in PLSs (median=13.0, IQR=1.9, range: 9.3 to 20.1) compared to SONs” |
| O32_overread_errors | Error rate found during independent overread | percentage | down | performance | error_count | productivity_quality | output | Independent ophthalmologist review | p. 10 ✓ “PLS overread error rate was 15% (n=34) with no errors deemed significant enough for severe harm/death.” |
| O33_word_count | Word count of note | words | neutral | performance | other | other | output | Document text count | p. 10 ✓ “There was a significant difference between SON word count (median 167.0, range: 25-629) and PLS word count (median 246, range: 61-600; p<0.001).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1_understanding_health | Full sample |  | ai_vs_no_ai |  | Figure 2 | In Task 1, Arm T1 versus Arm C1 on Improved understanding of patient's eye health, for Full sample | p. 8 ✓ “The PLS+SON group was superior to the SON group for the following questions: 1. “How much did the note improve your understanding of this patient’s Ophthalmology diagnosis(es)?”” |
| E2 | T1 | T1 vs C | O2_understanding_diagnosis | Full sample |  | ai_vs_no_ai |  | Figure 2 | In Task 1, Arm T1 versus Arm C1 on Improved understanding of ophthalmology diagnosis, for Full sample | p. 8 ✓ “The PLS+SON group was superior to the SON group for the following questions: 1. “How much did the note improve your understanding of this patient’s Ophthalmology diagnosis(es)?”” |
| E3 | T1 | T1 vs C | O3_difficult_terms | Full sample |  | ai_vs_no_ai |  | Figure 2 | In Task 1, Arm T1 versus Arm C1 on Presence of difficult medical terms or concepts, for Full sample | p. 8 ✓ “The PLS+SON group was superior to the SON group for the following questions:” |
| E4 | T1 | T1 vs C | O4_reduce_contact | Full sample |  | ai_vs_no_ai |  | Figure 2 | In Task 1, Arm T1 versus Arm C1 on Reduced need to contact ophthalmology team, for Full sample | p. 8 ✓ “The PLS+SON group was superior to the SON group for the following questions:” |
| E5 | T1 | T1 vs C | O5_satisfaction_detail | Full sample |  | ai_vs_no_ai |  | Figure 2 | In Task 1, Arm T1 versus Arm C1 on Satisfaction with level of detail, for Full sample | p. 8 ✓ “The PLS+SON group was superior to the SON group for the following questions: ... 2. “How satisfied or unsatisfied were you with the level of detail in the note?”” |
| E6 | T1 | T1 vs C | O6_satisfaction_conciseness | Full sample |  | ai_vs_no_ai |  | Figure 2 | In Task 1, Arm T1 versus Arm C1 on Satisfaction with conciseness, for Full sample | p. 8 ✓ “The PLS+SON group was superior to the SON group for the following questions: ... 3. “How satisfied or unsatisfied were you with the conciseness of the note?”” |
| E7 | T1 | T1 vs C | O7_clarity_explanation | Full sample |  | ai_vs_no_ai |  | Figure 2 | In Task 1, Arm T1 versus Arm C1 on Clarity of explanation of eye condition, for Full sample | p. 8 ✓ “The PLS+SON group was superior to the SON group for the following questions: ... 4. “How clear or unclear was the explanation of the patient’s eye condition in the note?”” |
| E8 | T1 | T1 vs C | O8_confidence_answer | Full sample |  | ai_vs_no_ai |  | Figure 2 | In Task 1, Arm T1 versus Arm C1 on Confidence in ability to answer patient questions, for Full sample | p. 8 ✓ “The PLS+SON group was superior to the SON group for the following questions:” |
| E9 | T1 | T1 vs C | O1_understanding_health | Residents/Fellows |  | ai_vs_no_ai |  |  | In Task 1, Arm T1 versus Arm C1 on Improved understanding of patient's eye health, for Residents/Fellows | p. 8 ✓ “When stratified by role, residents/fellows reported increased comfort in understanding and improved diagnosis comprehension” |
| E10 | T1 | T1 vs C | O2_understanding_diagnosis | Residents/Fellows |  | ai_vs_no_ai |  |  | In Task 1, Arm T1 versus Arm C1 on Improved understanding of ophthalmology diagnosis, for Residents/Fellows | p. 8 ✓ “When stratified by role, residents/fellows reported increased comfort in understanding and improved diagnosis comprehension” |
| E11 | T1 | T1 vs C | O5_satisfaction_detail | Attending Physicians |  | ai_vs_no_ai |  |  | In Task 1, Arm T1 versus Arm C1 on Satisfaction with level of detail, for Attending Physicians | p. 8 ✓ “while attending physicians reported higher satisfaction with note detail and clarity of explanation” |
| E12 | T1 | T1 vs C | O7_clarity_explanation | Attending Physicians |  | ai_vs_no_ai |  |  | In Task 1, Arm T1 versus Arm C1 on Clarity of explanation of eye condition, for Attending Physicians | p. 8 ✓ “while attending physicians reported higher satisfaction with note detail and clarity of explanation” |
| E13 | T1 | C vs C2 | O1_understanding_health | Comfortable vs Uncomfortable |  | association |  | Table 1 | In Task 1, Arm C1 versus Arm C2 on Improved understanding of patient's eye health, for Comfortable vs Uncomfortable | p. 8 ✓ “In the control group, 91.9% of Comfortable and 65.8% of Uncomfortable respondents reported improved understanding of the patient’s eye health (p=0.001).” |
| E14 | T1 | T1 vs C2 | O1_understanding_health | Comfortable vs Uncomfortable |  | association |  | Table 1 | In Task 1, Arm T1 versus Arm C2 on Improved understanding of patient's eye health, for Comfortable vs Uncomfortable | p. 8 ✓ “In the SON+PLS group, understanding was 94.2% and 79.8% respectively, with the difference being statistically insignificant (p=0.062).” |
| E15 | T1 | C vs C2 | O5_satisfaction_detail | Comfortable vs Uncomfortable |  | association |  | Table 1 | In Task 1, Arm C1 versus Arm C2 on Satisfaction with level of detail, for Comfortable vs Uncomfortable | p. 8 ✓ “Significant differences in satisfaction with detail (61.9% Comfortable vs. 27.8% Uncomfortable; p<0.001)” |
| E16 | T1 | T1 vs C2 | O5_satisfaction_detail | Comfortable vs Uncomfortable |  | association |  | Table 1 | In Task 1, Arm T1 versus Arm C2 on Satisfaction with level of detail, for Comfortable vs Uncomfortable | p. 8 ✓ “gap decreased with PLS addition, rendering the differences non-significant (Detail: 73.1% Comfortable vs. 60.6% Uncomfortable; p=0.070” |
| E17 | T1 | T1 vs C2 | O3_difficult_terms | Comfortable vs Uncomfortable |  | association |  | Table 1 | In Task 1, Arm T1 versus Arm C2 on Presence of difficult medical terms or concepts, for Comfortable vs Uncomfortable | p. 9 ✓ “The gap in understanding due to unfamiliar terms also decreased in the intervention group but remained significant” |
| E18 | T1 | C vs C2 | O3_difficult_terms | Comfortable vs Uncomfortable |  | association |  | Table 1 | In Task 1, Arm C1 versus Arm C2 on Presence of difficult medical terms or concepts, for Comfortable vs Uncomfortable | p. 9 ✓ “The gap in understanding due to unfamiliar terms also decreased in the intervention group but remained significant (control: 22.2% vs. 71.8%, p<0.001” |
| E19 | T1 | T1 vs C | O9_pref_understand | Full sample |  | ai_vs_no_ai |  | Figure 3 | In Task 1, Arm T1 versus Arm C1 on Preference for version easier to understand, for Full sample | p. 8 ✓ “The intervention group was asked three additional questions directly comparing the PLS to the SON” |
| E20 | T1 | T1 vs C | O10_pref_guidance | Full sample |  | ai_vs_no_ai |  | Figure 3 | In Task 1, Arm T1 versus Arm C1 on Preference for version providing clearer guidance, for Full sample | p. 8 ✓ “The intervention group was asked three additional questions directly comparing the PLS to the SON” |
| E21 | T1 | T1 vs C | O11_pref_overall | Full sample |  | ai_vs_no_ai |  | Figure 3 | In Task 1, Arm T1 versus Arm C1 on Overall preference for note type, for Full sample | p. 8 ✓ “The intervention group was asked three additional questions directly comparing the PLS to the SON” |
| E22 | T1 | T1 vs C2 | O9_pref_understand | Comfortable vs Uncomfortable |  | association |  | Table 1 | In Task 1, Arm T1 versus Arm C2 on Preference for version easier to understand, for Comfortable vs Uncomfortable | p. 9 ✓ “Uncomfortable respondents showed a stronger preference for PLS over SON than Comfortable respondents (PLS a great deal: 75.6% Uncomfortable vs. 50.0% Comfortable; p=0.019).” |
| E23 | T2 | T2 vs C2 | O12_accuracy_findings | Full sample |  | other |  | Table 2 | In Task 2, Arm T2 versus Arm C2 on Accuracy reflecting findings and diagnosis, for Full sample | p. 9 ✓ “489 surveys (n=583; 84% response rate) were completed by ophthalmologists” |
| E24 | T2 | T2 vs C2 | O13_accuracy_plan | Full sample |  | other |  | Table 2 | In Task 2, Arm T2 versus Arm C2 on Accuracy reflecting treatment plan, for Full sample | p. 9 ✓ “489 surveys (n=583; 84% response rate) were completed by ophthalmologists” |
| E25 | T2 | T2 vs C2 | O14_time_read_edit | Full sample |  | other |  | Table 2 | In Task 2, Arm T2 versus Arm C2 on Time taken to read and edit PLS, for Full sample | p. 9 ✓ “489 surveys (n=583; 84% response rate) were completed by ophthalmologists” |
| E26 | T2 | T2 vs C2 | O15_errors_present | Full sample |  | other |  | Table 2 | In Task 2, Arm T2 versus Arm C2 on Presence of errors in PLS, for Full sample | p. 9 ✓ “489 surveys (n=583; 84% response rate) were completed by ophthalmologists” |
| E27 | T2 | T2 vs C2 | O16_error_components | Full sample |  | other |  | Table 2 | In Task 2, Arm T2 versus Arm C2 on Components of PLS containing errors, for Full sample | p. 9 ✓ “489 surveys (n=583; 84% response rate) were completed by ophthalmologists” |
| E28 | T2 | T2 vs C2 | O17_harm_likelihood | Full sample |  | other |  | Table 2 | In Task 2, Arm T2 versus Arm C2 on Likelihood of harm from errors, for Full sample | p. 9 ✓ “489 surveys (n=583; 84% response rate) were completed by ophthalmologists” |
| E29 | T2 | T2 vs C2 | O18_harm_extent | Full sample |  | other |  | Table 2 | In Task 2, Arm T2 versus Arm C2 on Extent of possible harm from errors, for Full sample | p. 9 ✓ “489 surveys (n=583; 84% response rate) were completed by ophthalmologists” |
| E30 | T2 | T2 vs C2 | O19_error_significance | Full sample |  | other |  | Table 2 | In Task 2, Arm T2 versus Arm C2 on Clinical significance of errors, for Full sample | p. 9 ✓ “489 surveys (n=583; 84% response rate) were completed by ophthalmologists” |
| E31 | T2 | T2 vs C2 | O20_time_correct | Full sample |  | other |  | Table 2 | In Task 2, Arm T2 versus Arm C2 on Time to correct errors, for Full sample | p. 9 ✓ “489 surveys (n=583; 84% response rate) were completed by ophthalmologists” |
| E32 | T2 | T2 vs C2 | O21_missing_info | Full sample |  | other |  | Table 2 | In Task 2, Arm T2 versus Arm C2 on Presence of missing pertinent information, for Full sample | p. 9 ✓ “489 surveys (n=583; 84% response rate) were completed by ophthalmologists” |
| E33 | T2 | T2 vs C2 | O22_missing_significance | Full sample |  | other |  | Table 2 | In Task 2, Arm T2 versus Arm C2 on Clinical significance of missing content, for Full sample | p. 9 ✓ “489 surveys (n=583; 84% response rate) were completed by ophthalmologists” |
| E34 | T2 | T2 vs C2 | O23_satisfaction_pls | Resident/Fellow vs Attending Physician |  | association |  | Table 2 | In Task 2, Arm T2 versus Arm C2 on Satisfaction with PLS, for Resident/Fellow vs Attending Physician | p. 9 ✓ “Most respondents were ‘very satisfied’ with the PLS (attending physicians: 82.8%, trainees: 72.7%; p=0.001)” |
| E35 | T2 | T2 vs C2 | O24_burden | Resident/Fellow vs Attending Physician |  | association |  | Table 2 | In Task 2, Arm T2 versus Arm C2 on Perceived additional burden of reviewing PLS, for Resident/Fellow vs Attending Physician | p. 9 ✓ “There was a significant difference in the burden rating by attending physicians compared to trainees, with 26.9% (n=36) of attending physicians reporting ‘a great deal’ of burden compared to 2.5% (n=9) of trainees (p<0.001).” |
| E36 | T2 | T2 vs C2 | O16_error_components | Resident/Fellow vs Attending Physician |  | association |  | Table 2 | In Task 2, Arm T2 versus Arm C2 on Components of PLS containing errors, for Resident/Fellow vs Attending Physician | p. 9 ✓ “There was a significant difference in the proportion of attending physicians who reported an error in the examination findings (7.5%; n=10) compared to the proportion of trainees who reported an examination finding error (2.5%; n=9) (p=0.012).” |
| E37 | T2 | T2 vs C2 | O20_time_correct | Resident/Fellow vs Attending Physician |  | association |  | Table 2 | In Task 2, Arm T2 versus Arm C2 on Time to correct errors, for Resident/Fellow vs Attending Physician | p. 10 ✓ “There was a significant difference in the error correction time between attending physicians vs. trainees, with 92.6% (n=88) of trainees reporting errors taking <1 minute to correct compared to 54.8% (n=17) of attending physicians (p<0.001).” |
| E38 | T3 | T3 vs C2 | O25_bert_score | Full sample |  | other |  |  | In Task 3, Arm T3 versus Arm C2 on Semantic correspondence (BERTScore F1), for Full sample | p. 9 ✓ “BERTScore demonstrated strong semantic correspondence between SONs and their PLSs, with mean scores of 0.85” |
| E39 | T3 | T3 vs C2 | O26_sbert | Full sample |  | other |  |  | In Task 3, Arm T3 versus Arm C2 on Meaning preservation (SBERT cosine similarity), for Full sample | p. 9 ✓ “SBERT yielded a mean score of 0.84” |
| E40 | T3 | T3 vs C2 | O27_bleu | Full sample |  | other |  |  | In Task 3, Arm T3 versus Arm C2 on Lexical overlap (BLEU-4), for Full sample | p. 9 ✓ “lexical overlap measures showed greater divergence between PLSs and their corresponding SONs, with a mean BLEU-4 score of 0.08” |
| E41 | T3 | T3 vs C2 | O28_rouge | Full sample |  | other |  |  | In Task 3, Arm T3 versus Arm C2 on Lexical overlap (ROUGE-1 F-score), for Full sample | p. 9 ✓ “and a mean ROUGE-1 F-score of 0.47 (SD=0.11)” |
| E42 | T3 | T3 vs C3 | O29_fre | Full sample |  | ai_vs_no_ai |  |  | In Task 3, Arm T3 versus Arm C3 on Flesch Reading Ease (FRE) score, for Full sample | p. 9 ✓ “The mean FRE score significantly increased from a median of 43.6 ... for SONs to a median of 51.8 ... for PLSs” |
| E43 | T3 | T3 vs C3 | O30_fkgl | Full sample |  | ai_vs_no_ai |  |  | In Task 3, Arm T3 versus Arm C3 on Flesch-Kincaid Grade Level (FKGL), for Full sample | p. 9 ✓ “The FKGL decreased from a median of 11.9 ... for SONs to 10.7 ... for PLSs” |
| E44 | T3 | T3 vs C3 | O31_smog | Full sample |  | ai_vs_no_ai |  |  | In Task 3, Arm T3 versus Arm C3 on Simple Measure of Gobbledygook (SMOG) Index, for Full sample | p. 9 ✓ “The SMOG Index was unchanged in PLSs (median=13.0, IQR=1.9, range: 9.3 to 20.1) compared to SONs” |
| E45 | T3 | T3 vs C3 | O33_word_count | Full sample |  | ai_vs_no_ai |  |  | In Task 3, Arm T3 versus Arm C3 on Word count of note, for Full sample | p. 10 ✓ “There was a significant difference between SON word count (median 167.0, range: 25-629) and PLS word count (median 246, range: 61-600; p<0.001).” |
| E46 | T4 | T4 vs C2 | O32_overread_errors | Full sample |  | other |  |  | In Task 4, Arm T4 versus Arm C2 on Error rate found during independent overread, for Full sample | p. 10 ✓ “PLS overread error rate was 15% (n=34) with no errors deemed significant enough for severe harm/death.” |

## b. The exhibits as printed

### Table 1 (p. 17) — Comparison Between Intervention and Control Groups Stratified by Comfort with Ophthalmology Notes

Cells found on the page: 60/60 (table_cells).

|  | Comfortable (N=63) | Uncomfortable (N=79) | p value | Comfortable (N=52) | Uncomfortable (N=99) | p value |
|---|---|---|---|---|---|---|
| Did the note improve your understanding of the patient's eye health? |  |  | 0.001 |  |  | 0.062 |
| Missing (N) | 1 | 0 |  |  |  |  |
| Yes | 57 (91.9%) | 52 (65.8%) |  | 49 (94.2%) | 79 (79.8%) |  |
| No | 4 (6.5%) | 18 (22.8%) |  | 2 (3.8%) | 15 (15.2%) |  |
| I don't know | 1 (1.6%) | 9 (11.4%) |  | 1 (1.9%) | 5 (5.1%) |  |
| How much did the note improve your understanding of this patient's Ophthalmology diagnosis(es)?* |  |  | 0.043 |  |  | 0.089 |
| Not at all | 1 (1.6%) | 5 (6.3%) |  | 1 (1.9%) | 9 (9.1%) |  |
| Neutral | 11 (17.5%) | 27 (34.2%) |  | 6 (11.5%) | 15 (15.2%) |  |
| Moderately | 31 (49.2%) | 31 (39.2%) |  | 30 (57.7%) | 38 (38.4%) |  |
| A great deal | 20 (31.7%) | 16 (20.3%) |  | 15 (28.8%) | 37 (37.4%) |  |
| After reading the entire note, were there any medical terms or concepts in the note that you found difficult to understand?* |  |  | <0.001 |  |  | 0.002 |
| Missing (N) | 0 | 1 |  | 0 | 2 |  |
| Yes | 14 (22.2%) | 56 (71.8%) |  | 10 (19.2%) | 46 (47.4%) |  |
| No | 49 (77.8%) | 21 (26.9%) |  | 42 (80.8%) | 50 (51.5%) |  |
| I don’t know | 0 (0.0%) | 1 (1.3%) |  | 0 (0.0%) | 1 (1.0%) |  |
| How much did the note reduce your need to contact the consulting Ophthalmology team for clarification? |  |  | 0.448 |  |  | 0.155 |
| Not at all | 7 (11.1%) | 11 (13.9%) |  | 8 (15.4%) | 12 (12.1%) |  |
| Neutral | 23 (36.5%) | 37 (46.8%) |  | 24 (46.2%) | 33 (33.3%) |  |
| Moderately | 12 (19.0%) | 13 (16.5%) |  | 5 (9.6%) | 23 (23.2%) |  |
| A great deal | 21 (33.3%) | 18 (22.8%) |  | 15 (28.8%) | 31 (31.3%) |  |
| How satisfied or unsatisfied were you with the level of detail provided in the note?* |  |  | <0.001 |  |  | 0.07 |
| Not satisfied at all | 0 (0.0%) | 0 (0.0%) |  | 0 (0.0%) | 4 (4.0%) |  |
| Somewhat unsatisfied | 3 (4.8%) | 13 (16.5%) |  | 1 (1.9%) | 13 (13.1%) |  |
| Neutral | 6 (9.5%) | 25 (31.6%) |  | 5 (9.6%) | 5 (5.1%) |  |
| Somewhat satisfied | 15 (23.8%) | 19 (24.1%) |  | 8 (15.4%) | 17 (17.2%) |  |
| Satisfied | 39 (61.9%) | 22 (27.8%) |  | 38 (73.1%) | 60 (60.6%) |  |
| How satisfied or unsatisfied were you with the conciseness of the note? |  |  | <0.001 |  |  | 0.54 |
| Not satisfied at all | 0 (0.0%) | 0 (0.0%) |  | 0 (0.0%) | 1 (1.0%) |  |
| Somewhat unsatisfied | 0 (0.0%) | 3 (3.8%) |  | 1 (1.9%) | 6 (6.1%) |  |
| Neutral | 4 (6.3%) | 17 (21.5%) |  | 5 (9.6%) | 7 (7.1%) |  |
| Somewhat satisfied | 8 (12.7%) | 24 (30.4%) |  | 9 (17.3%) | 11 (11.1%) |  |
| Satisfied | 51 (81.0%) | 35 (44.3%) |  | 37 (71.2%) | 74 (74.7%) |  |
| How clear or unclear was the explanation of the patient's eye condition in the note?* |  |  | <0.001 |  |  | 0.101 |
| Not clear at all | 0 (0.0%) | 4 (5.1%) |  | 1 (1.9%) | 9 (9.1%) |  |
| Somewhat unclear | 2 (3.2%) | 18 (22.8%) |  | 0 (0.0%) | 7 (7.1%) |  |
| Neutral | 4 (6.3%) | 8 (10.1%) |  | 5 (9.6%) | 6 (6.1%) |  |
| Somewhat clear | 22 (34.9%) | 27 (34.2%) |  | 11 (21.2%) | 15 (15.2%) |  |
| Very clear | 35 (55.6%) | 22 (27.8%) |  | 35 (67.3%) | 62 (62.6%) |  |
| If the patient were to ask a question about their ophthalmology diagnosis, eye health, or the general plan for ophthalmologic management, how confident would you be in your ability to answer such a question after reading the note? |  |  | <0.001 |  |  | 0.001 |
| Missing (N) |  |  |  | 0 | 1 |  |
| Not comfortable | 0 (0.0%) | 13 (16.5%) |  | 0 (0.0%) | 10 (10.2%) |  |
| Somewhat uncomfortable | 3 (4.8%) | 19 (24.1%) |  | 1 (1.9%) | 12 (12.2%) |  |
| Neutral | 3 (4.8%) | 10 (12.7%) |  | 2 (3.8%) | 9 (9.2%) |  |
| Somewhat comfortable | 23 (36.5%) | 21 (26.6%) |  | 19 (36.5%) | 38 (38.8%) |  |
| Comfortable | 34 (54.0%) | 16 (20.3%) |  | 30 (57.7%) | 29 (29.6%) |  |
| Plain Language Summary vs. Standard Note Questions |  |  |  |  |  |  |
| Which version did you find easier to understand? |  |  |  |  |  | 0.019 |
| Missing (N) |  |  |  | 2 | 9 |  |
| Standard Note, a great deal |  |  |  | 1 (2.0%) | 2 (2.2%) |  |
| Standard Note, somewhat |  |  |  | 4 (8.0%) | 1 (1.1%) |  |
| Neutral |  |  |  | 4 (8.0%) | 5 (5.6%) |  |
| Plain Language Summary, somewhat |  |  |  | 16 (32.0%) | 14 (15.6%) |  |
| Plain Language Summary, a great deal |  |  |  | 25 (50.0%) | 68 (75.6%) |  |
| Which version provided clearer guidance regarding the patient’s treatment plan? |  |  |  |  |  | 0.229 |
| Missing (N) |  |  |  | 3 | 9 |  |
| Standard Note, a great deal |  |  |  | 2 (4.1%) | 2 (2.2%) |  |
| Standard Note, somewhat |  |  |  | 1 (2.0%) | 3 (3.3%) |  |
| Neutral |  |  |  | 7 (14.3%) | 7 (7.8%) |  |
| Plain Language Summary, somewhat |  |  |  | 15 (30.6%) | 17 (18.9%) |  |
| Plain Language Summary, a great deal |  |  |  | 24 (49.0%) | 61 (67.8%) |  |
| Considering all aspects of your clinical practice, which type of note do you prefer? |  |  |  |  |  | 0.068 |
| Missing (N) |  |  |  | 3 | 9 |  |
| Standard Note, a great deal |  |  |  | 1 (2.0%) | 2 (2.2%) |  |
| Standard Note, somewhat |  |  |  | 6 (12.2%) | 2 (2.2%) |  |
| Neutral |  |  |  | 5 (10.2%) | 6 (6.7%) |  |
| Plain Language Summary, somewhat |  |  |  | 12 (24.5%) | 16 (17.8%) |  |
| Plain Language Summary, a great deal |  |  |  | 25 (51.0%) | 64 (71.1%) |  |

### Table 2 (p. 19) — Comparison Between Intervention and Control Groups Stratified by Role

Cells found on the page: 60/60 (table_cells).

|  | All Respondents (n=489) | Resident/Fellow (n=355) | Attending Physician (n=134) | p-value |
|---|---|---|---|---|
| How much does the Plain Language Ophthalmology Summary accurately reflect your findings and diagnosis? |  |  |  | 0.352 |
| Not at all | 3 (0.6%) | 1 (0.3%) | 2 (1.5%) |  |
| Neutral | 8 (1.6%) | 7 (2.0%) | 1 (0.7%) |  |
| A little | 38 (7.8%) | 27 (7.6%) | 11 (8.2%) |  |
| A great deal | 440 (90.0%) | 320 (90.1%) | 120 (89.6%) |  |
| How much does the Plain Language Ophthalmology Summary accurately reflect your plan? |  |  |  | 0.194 |
| Not at all | 5 (1.0%) | 2 (0.6%) | 3 (2.2%) |  |
| Neutral | 10 (2.0%) | 7 (2.0%) | 3 (2.2%) |  |
| A little | 31 (6.3%) | 26 (7.3%) | 5 (3.7%) |  |
| A great deal | 443 (90.6%) | 320 (90.1%) | 123 (91.8%) |  |
| How long did it take you to read and edit the Plain Language Ophthalmology Summary? |  |  |  | 0.211 |
| <1 minute | 354 (72.4%) | 259 (73.0%) | 95 (70.9%) |  |
| 1 minute | 110 (22.5%) | 82 (23.1%) | 28 (20.9%) |  |
| 2 minutes | 23 (4.7%) | 12 (3.4%) | 11 (8.2%) |  |
| 3 minutes | 0 (0%) | 0 (0%) | 0 (0%) |  |
| 4 minutes | 1 (0.2%) | 1 (0.3%) | 0 (0.0%) |  |
| 5 or more minutes | 1 (0.2%) | 1 (0.3%) | 0 (0.0%) |  |
| Were there any errors in the Plain Language Ophthalmology Summary? |  |  |  | 0.413 |
| Yes | 126 (25.8%) | 95 (26.8%) | 31 (23.1%) |  |
| No | 363 (74.2%) | 260 (73.2%) | 103 (76.9%) |  |
| What component(s) of the Plain Language Ophthalmology Summary contained an error? |  |  |  |  |
| HPI | 12 (2.5%) | 10 (2.8%) | 2 (1.5%) | 0.399 |
| Exam findings | 19 (3.9%) | 9 (2.5%) | 10 (7.5%) | 0.012 |
| Diagnosis | 30 (6.1%) | 21 (5.9%) | 9 (6.7%) | 0.742 |
| Plan | 58 (11.9%) | 42 (11.8%) | 16 (11.9%) | 0.973 |
| Explanation of patient’s overall eye health | 16 (3.3%) | 9 (2.5%) | 7 (5.2%) | 0.136 |
| Other | 19 (3.9%) | 14 (3.9%) | 5 (3.7%) | 0.914 |
| N/A | 0 (0%) | 0 (0%) | 0 (%) |  |
| What was the likelihood of harm from the error(s) noted? |  |  |  | <0.001 |
| Low risk | 104 (83.9%) | 86 (91.5%) | 18 (60.0%) |  |
| Medium risk | 6 (4.8%) | 3 (3.2%) | 3 (10.0%) |  |
| High risk | 2 (1.6%) | 0 (0.0%) | 2 (6.7%) |  |
| N/A | 12 (9.7%) | 5 (5.3%) | 7 (23.3%) |  |
| What was the extent of the possible harm from the error(s) noted? |  |  |  |  |
| Mild or moderate harm | 112 (100.0%) | 86 (100.0%) | 26 (100.0%) |  |
| Death or severe harm | 0 (0%) | 0 (0%) | 0 (0%) |  |
| Please rate the clinical significance of any errors in the Plain Language Ophthalmology Summary: |  |  |  | 0.05 |
| No clinical significance | 53 (42.1%) | 38 (40.0%) | 15 (48.4%) |  |
| Neutral | 26 (20.6%) | 24 (25.3%) | 2 (6.5%) |  |
| Little clinical significance | 42 (33.3%) | 31 (32.6%) | 11 (35.5%) |  |
| Great clinical significance | 5 (4.0%) | 2 (2.1%) | 3 (9.7%) |  |
| How long did it take you to correct any error(s) in the Plain Language Ophthalmology Summary? |  |  |  | <0.001 |
| < 1 minute | 105 (83.3%) | 88 (92.6%) | 17 (54.8%) |  |
| 1 minute | 13 (10.3%) | 4 (4.2%) | 9 (29.0%) |  |
| 2 minutes | 7 (5.6%) | 2 (2.1%) | 5 (16.1%) |  |
| 3 minutes | 0 (0%) | 0 (0%) | 0 (0%) |  |
| 4 minutes | 1 (0.8%) | 1 (1.1%) | 0 (0.0%) |  |
| 5 or more minutes | 0 (0%) | 0 (0%) | 0 (0%) |  |
| Was there any information missing from the Plain Language Ophthalmology Summary that you deem pertinent/important to this patient's case? |  |  |  | 0.151 |
| Yes | 19 (4.0%) | 11 (3.2%) | 8 (6.0%) |  |
| No | 462 (96.0%) | 337 (96.8%) | 125 (94.0%) |  |
| Please rate the clinical significance of any missing content in the Plain Language Ophthalmology Summary: |  |  |  | 0.517 |
| No clinical significance | 1 (5.3%) | 1 (9.1%) | 0 (0.0%) |  |
| Neutral | 4 (21.1%) | 2 (18.2%) | 2 (25.0%) |  |
| Some clinical significance | 13 (68.4%) | 8 (72.7%) | 5 (62.5%) |  |
| Great clinical significance | 1 (5.3%) | 0 (0.0%) | 1 (12.5%) |  |
| How satisfied or unsatisfied were you with the Plain Language Ophthalmology Summary? |  |  |  | 0.001 |
| Not satisfied at all | 1 (0.2%) | 0 (0.0%) | 1 (0.7%) |  |
| Somewhat satisfied | 10 (2.0%) | 4 (1.1%) | 6 (4.5%) |  |
| Neutral | 25 (5.1%) | 22 (6.2%) | 3 (2.2%) |  |
| A little satisfied | 84 (17.2%) | 71 (20.0%) | 13 (9.7%) |  |
| Very satisfied | 369 (75.5%) | 258 (72.7%) | 111 (82.8%) |  |
| How much of an additional burden if any was the reading and/or editing of the Plain Language Ophthalmology Summary? |  |  |  | <0.001 |
| Not at all | 309 (63.2%) | 258 (72.7%) | 51 (38.1%) |  |
| Neutral | 80 (16.4%) | 53 (14.9%) | 27 (20.1%) |  |
| A little | 55 (11.2%) | 35 (9.9%) | 20 (14.9%) |  |
| A great deal | 45 (9.2%) | 9 (2.5%) | 36 (26.9%) |  |

### Figure 1 (p. 14) — Study workflow for patient inclusion and exclusion, patient randomization, and control and intervention arm notes.

Figure contains no printed numbers in the parsed text layer.

### Figure 2 (p. 15) — Non-ophthalmologist survey responses stratified by control and intervention.

Figure contains no printed numbers in the parsed text layer.

### Figure 3 (p. 16) — Intervention arm non-ophthalmologist survey responses comparing reader opinion of Standard Ophthalmology Note (SON) to Plain Language Summary (PLS).

Figure contains no printed numbers in the parsed text layer.

### Numbers stated in the text

- p. 3 ✓ “85% of non-ophthalmology providers (n=362, 33% response rate) preferred the PLS to SON.” — Preference rate and response data for non-ophthalmology providers.
- p. 3 ✓ “Non-ophthalmology providers reported enhanced diagnostic understanding (p=0.012), increased note detail satisfaction (p<0.001), and improved explanation clarity (p<0.001) for notes containing a PLS.” — Significance of improvements in understanding, detail satisfaction, and explanation clarity.
- p. 3 ✓ “The addition of a PLS narrowed comprehension gaps between providers who were comfortable and uncomfortable with ophthalmology terminology at baseline (intergroup difference p<0.001 to p>0.05).” — Significance of reduction in comprehension gaps with PLS.
- p. 4 ✓ “Ophthalmologists (n=489, 84% response rate) reported high PLS accuracy (90% "a great deal") with minimal review time burden (94.9% ≤    1 minute).” — Ophthalmologist response rate, accuracy perception, and review time.
- p. 4 ✓ “PLS error rate on initial ophthalmologist review and editing was 26%, and 15% on independent ophthalmologist over-read of edited PLSs.” — Error rates of PLS during initial review and independent over-read.
- p. 4 ✓ “84.9% of identified errors were deemed low risk for patient harm and 0% had a risk of severe harm/death.” — Risk level of identified errors in PLSs.
- p. 5 ✓ “This was a prospective, randomized controlled trial with two arms: a control arm with the ophthalmologist’s standard patient note (Standard Ophthalmology Note (SON)) only, and an intervention arm in which patient notes included a PLS appended to the end of the SON (Figure 1).” — Study design indicating number of arms.
- p. 5 ✓ “Three randomization schedules were utilized for different encounter types based on their location (inpatient, established outpatient, new outpatient consult) each with a block size of six.” — Number of randomization schedules and block size used.
- p. 5 ✓ “The single inclusion criterion was patient evaluation by an ophthalmologist in the Mayo Clinic Department of Ophthalmology in Rochester, Minnesota between February 1, 2024 and May 31, 2024.” — Timeframe for patient inclusion.
- p. 6 ✓ “To ensure that protected health information was secure and to mitigate costs, Mixtral 8x7B (Mistral AI; Paris, France) was run locally on an encrypted 2021 Macbook Pro (M1 Max; 64GB).” — Hardware and model specifications used for generating summaries.
- p. 7 ✓ “Using Cochran’s formula and based on a confidence level of 95%, a margin of error of 5% and an estimated population size of 5,000 non-ophthalmology providers at the Mayo Clinic in Rochester, Minnesota, the ideal sample size was determined to be 357 participants.” — Sample size calculation parameters and result.
- p. 8 ✓ “A total of 362 responses were collected (Supplementary Table 3).” — Total number of non-ophthalmology provider survey responses.
- p. 8 ✓ “The intervention group (PLS + SON) consisted of 177 responses (48.9%), while the control group (SON only) had 185 responses (51.1%).” — Number and percentage of responses in intervention and control groups.
- p. 8 ✓ “The survey response rate was 32.8% and 34.7% for the intervention and control groups respectively.” — Response rates for the two study arms.
- p. 8 ✓ “Significant differences between the control and intervention groups were noted in baseline comfort with understanding ophthalmology notes and the impact of ophthalmology terminology on understanding of ophthalmology notes (Figure 2; p=0.04, p=0.03 respectively).” — P-values for baseline comfort and terminology impact differences.
- p. 8 ✓ “When stratified by role, residents/fellows reported increased comfort in understanding and improved diagnosis comprehension (p=0.007 and p=0.047 respectively), while attending physicians reported higher satisfaction with note detail and clarity of explanation (Supplementary Table 4; p=0.025 and p=0.022 respectively).” — P-values for improvements stratified by provider role.
- p. 8 ✓ “For the question “Which version provided clearer guidance regarding the patient’s treatment plan?”  85% preferred the PLS.” — Percentage preferring PLS for clearer treatment plan guidance.
- p. 8 ✓ “For “Which version did you find easier to understand?” 88% preferred the PLS.” — Percentage finding PLS easier to understand.
- p. 8 ✓ “Finally, when asked “Considering all aspects of your clinical practice, which type of note do you prefer?” 85% preferred the PLS over the SON.” — Overall preference rate for PLS.
- p. 8 ✓ “In the control group, 91.9% of Comfortable and 65.8% of Uncomfortable respondents reported improved understanding of the patient’s eye health (p=0.001).” — Control group rates of improved understanding by comfort level.
- p. 8 ✓ “In the SON+PLS group, understanding was 94.2% and 79.8% respectively, with the difference being statistically insignificant (p=0.062).” — Intervention group rates of improved understanding by comfort level.
- p. 9 ✓ “The gap in understanding due to unfamiliar terms also decreased in the intervention group but remained significant (control: 22.2% vs. 71.8%, p<0.001; intervention: 19.2% vs. 47.4%, p=0.002).” — Rates of difficulty with unfamiliar terms by group.
- p. 9 ✓ “Uncomfortable respondents showed a stronger preference for PLS over SON than Comfortable respondents (PLS a great deal: 75.6% Uncomfortable vs. 50.0% Comfortable; p=0.019).” — Preference for PLS between uncomfortable and comfortable respondents.
- p. 9 ✓ “BERTScore demonstrated strong semantic correspondence between SONs and their PLSs, with mean scores of 0.85 (SD=0.04) for precision, 0.86 (SD=0.02) for recall, and 0.85 (SD=0.03) for F1.” — Semantic correspondence metrics between PLSs and SONs.
- p. 9 ✓ “SBERT yielded a mean score of 0.84 (SD=0.06), indicating that PLS effectively preserved the meaning of the SON.” — SBERT score for meaning preservation.
- p. 9 ✓ “Conversely, lexical overlap measures showed greater divergence between PLSs and their corresponding SONs, with a mean BLEU-4 score of 0.08 (SD=0.07) and a mean ROUGE-1 F-score of 0.47 (SD=0.11) (Supplementary Figure 6, Supplementary Table 5).” — Lexical overlap scores.
- p. 9 ✓ “The mean FRE score significantly increased from a median of 43.6 (Interquartile Range (IQR) 19.8, range: -114.9 to 84.9) for SONs to a median of 51.8 (IQR=11.2, range: 17.3 to 70.4) for PLSs, indicating enhanced readability (p<0.001) (Supplementary Table 6).” — Changes in Flesch Reading Ease score.
- p. 9 ✓ “The FKGL decreased from a median of 11.9 (IQR=5.1, range: 4.4 to 77.0) for SONs to 10.7 (IQR=2.3, range: 6.5 to 22.0) for PLSs (p<0.001).” — Changes in Flesch-Kincaid Grade Level.
- p. 9 ✓ “The SMOG Index was unchanged in PLSs (median=13.0, IQR=1.9, range: 9.3 to 20.1) compared to SONs (median=13.0, IQR=3.6, range: 0.0 to 22.5), but with reduced variability (p=0.57).” — Changes in SMOG Index readability scores.
- p. 9 ✓ “489 surveys (n=583; 84% response rate) were completed by ophthalmologists (Table 2).” — Ophthalmologist survey response numbers and rate.
- p. 9 ✓ “Respondents indicated that the PLS reflected the SON findings regarding diagnosis (90% ‘a great deal’) and plan (90.6% ‘a great deal’).” — Accuracy ratings for diagnosis and plan in the PLS.
- p. 9 ✓ “Most respondents were ‘very satisfied’ with the PLS (attending physicians: 82.8%, trainees: 72.7%; p=0.001), but a larger proportion of trainees (20%) reported being ‘a little satisfied’ compared to 9.7% of attending physicians.” — Satisfaction rates among attending physicians and trainees.
- p. 9 ✓ “72.4% of respondents spent <1 minute reading and editing the PLS.” — Percentage of ophthalmologists spending less than one minute on review.
- p. 9 ✓ “63.2% of respondents reported that reading and/or editing the PLS was ‘not at all’ a burden, 16.4% ‘neutral,’ 11.2% ‘a little,’ and 9.2% ‘a great deal.’” — Distribution of perceived burden of reading and editing PLSs.
- p. 9 ✓ “There was a significant difference in the burden rating by attending physicians compared to trainees, with 26.9% (n=36) of attending physicians reporting ‘a great deal’ of burden compared to 2.5% (n=9) of trainees (p<0.001).” — Difference in significant perceived burden between attendings and trainees.
- p. 9 ✓ “4.0% of PLSs were missing information (n=19) and 26% of PLSs contained inappropriate or incorrect information prior to editing.” — Rates of missing or incorrect information in PLSs before editing.
- p. 9 ✓ “There was a significant difference in the proportion of attending physicians who reported an error in the examination findings (7.5%; n=10) compared to the proportion of trainees who reported an examination finding error (2.5%; n=9) (p=0.012).” — Comparison of examination finding error detection between attendings and trainees.
- p. 10 ✓ “83.9% of respondents indicated that the noted error(s) had low risk of harm, 4.8% medium risk, 1.6% high risk, and 9.7% were not applicable (no perceived risk of harm).” — Perceived risk of harm associated with errors in PLSs.
- p. 10 ✓ “There was a significant difference in the distribution of harm ratings by attending physicians vs. trainees, with 6.7% (n=2) of attending physicians reporting likelihood of ‘high risk’ and 0% of trainees reporting likelihood of ‘high risk’ of harm with the error(s) noted (p<0.001).” — Difference in 'high risk' harm rating between attendings and trainees.
- p. 10 ✓ “42.1% reported that the error(s) were of ‘no clinical significance,’ 20.6% ‘neutral,’ 33.3% ‘little clinical significance,’ and 4% ‘great clinical significance.’” — Clinical significance rating of the identified errors.
- p. 10 ✓ “5.3% reported that any missing information was of ‘no clinical significance,’ 21.1% ‘neutral,’ 68.4% ‘some clinical significance,’ and 5.3% ‘great clinical significance.’” — Clinical significance rating of missing information.
- p. 10 ✓ “There was a significant difference in the error correction time between attending physicians vs. trainees, with 92.6% (n=88) of trainees reporting errors taking <1 minute to correct compared to 54.8% (n=17) of attending physicians (p<0.001).” — Difference in error correction time between attendings and trainees.
- p. 10 ✓ “There was no significant difference in the median SON word count between the control and intervention groups (p=0.92; median 167 and 167 respectively) or the number of diagnoses listed in the SON (p=0.54; median 4.0 and 4.0 respectively).” — Comparison of SON baseline characteristics across groups.
- p. 10 ✓ “There was no significant correlation between PLS word count and ophthalmology provider burden rating (p=0.384).” — Correlation between PLS word count and reported burden.
- p. 10 ✓ “Word count was not significantly correlated with responses to any questions comparing PLS to SON (Understanding p=0.69; Decision Making p=0.53; Overall p=0.55).” — Correlation between word count and PLS preference responses.
- p. 10 ✓ “There was a significant difference between SON word count (median 167.0, range: 25-629) and PLS word count (median 246, range: 61-600; p<0.001).” — Difference between standard note and PLS word counts.
- p. 10 ✓ “PLS overread error rate was 15% (n=34) with no errors deemed significant enough for severe harm/death.” — Error rate found during independent over-read.
- p. 10 ✓ “PLSs with overread errors had significantly higher word counts (p=0.03; median 276.0 with errors vs. 241.0 without errors).” — Association between higher word count and overread errors.
- p. 10 ✓ “No significant correlation was found between the time point in the study at which the PLS was generated and overread error rate (p=0.12).” — Correlation between study time point and overread errors.
- p. 10 ✓ “The addition of LLM-generated PLSs to ophthalmology notes enhanced satisfaction and comprehension among non-ophthalmology providers with 85% overall preference for the PLS over SON.” — Overall preference rate for PLS summarized.
- p. 11 ✓ “Most attending and trainee respondents (94.9%) spent 1 minute reviewing and editing the PLS, suggesting efficient integration into workflow.” — Summary of total percentage spending 1 minute or less reviewing PLS.
- p. 11 ✓ “Errors were noted in 26% of PLSs, with the plan section being the most error-prone.” — Error rate noted in the PLSs prior to final entry.
- p. 11 ✓ “While most errors (83.3%) took less than one minute to correct, attending physicians reported longer correction times compared to trainees (p<0.001).” — Summary metric of error correction time.
- p. 11 ✓ “83.9% of these errors were considered to have a low risk of harm.” — Summary of low risk of harm proportion.
- p. 11 ✓ “Although no errors were deemed to have death or severe harm' harm risk, the 15% overread error rate raises concerns about the need for oversight of AI tools to ensure patient safety, especially given increasing clinical volumes.” — Mention of 15% overread error rate in the context of safety.

## c. The estimates mapped to the estimands

### E1 — In Task 1, Arm T1 versus Arm C1 on Improved understanding of patient's eye health, for Full sample

*No estimate mapped.*

### E2 — In Task 1, Arm T1 versus Arm C1 on Improved understanding of ophthalmology diagnosis, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_1 | main | text | Comparison of 'a great deal' responses between intervention and control arms |  | 24.0 |  |  | 33.0 |  |  |  |  |  |  |  |  | 0.012 |  |  |  | p. 8 ✓ “The PLS+SON group was superior to the SON group for the following questions: 1. “How much did the note improve your understanding of this patient’s Ophthalmology diagnosis(es)?” (33% vs. 24% “a great deal”; p=0.012)” |  |

*Why est_E2_1 is the main estimate:* This is the main outcome finding for diagnostic understanding reported in the text.

### E3 — In Task 1, Arm T1 versus Arm C1 on Presence of difficult medical terms or concepts, for Full sample

*No estimate mapped.*

### E4 — In Task 1, Arm T1 versus Arm C1 on Reduced need to contact ophthalmology team, for Full sample

*No estimate mapped.*

### E5 — In Task 1, Arm T1 versus Arm C1 on Satisfaction with level of detail, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_1 | main | text | Comparison of 'satisfied' responses between arms |  | 42.0 |  |  | 64.0 |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 8 ✓ “2. “How satisfied or unsatisfied were you with the level of detail in the note?” (64% vs. 42% “satisfied”; p<0.001)” |  |

*Why est_E5_1 is the main estimate:* Main finding on detail satisfaction reported in the text.

### E6 — In Task 1, Arm T1 versus Arm C1 on Satisfaction with conciseness, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_1 | main | text | Comparison of 'satisfied' responses between arms |  | 58.0 |  |  | 71.0 |  |  |  |  |  |  |  |  | 0.027 |  |  |  | p. 8 ✓ “3. “How satisfied or unsatisfied were you with the conciseness of the note?” (71% vs. 58% “satisfied”; p=0.027)” |  |

*Why est_E6_1 is the main estimate:* Main finding on conciseness satisfaction reported in the text.

### E7 — In Task 1, Arm T1 versus Arm C1 on Clarity of explanation of eye condition, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_1 | main | text | Comparison of 'very clear' responses between arms |  | 40.0 |  |  | 63.0 |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 8 ✓ “4. “How clear or unclear was the explanation of the patient’s eye condition in the note?” (63% vs. 40%; “very clear”; p<0.001)” |  |

*Why est_E7_1 is the main estimate:* Main finding on clarity of explanation reported in the text.

### E8 — In Task 1, Arm T1 versus Arm C1 on Confidence in ability to answer patient questions, for Full sample

*No estimate mapped.*

### E9 — In Task 1, Arm T1 versus Arm C1 on Improved understanding of patient's eye health, for Residents/Fellows

*No estimate mapped.*

### E10 — In Task 1, Arm T1 versus Arm C1 on Improved understanding of ophthalmology diagnosis, for Residents/Fellows

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_1 | main | text | Comparison for residents/fellows on diagnosis comprehension |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.047 |  |  |  | p. 8 ✓ “When stratified by role, residents/fellows reported increased comfort in understanding and improved diagnosis comprehension (p=0.007 and p=0.047 respectively)” |  |

*Why est_E10_1 is the main estimate:* Main finding for the residents/fellows subgroup reported in the text.

### E11 — In Task 1, Arm T1 versus Arm C1 on Satisfaction with level of detail, for Attending Physicians

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_1 | main | text | Comparison for attending physicians on satisfaction with detail |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.025 |  |  |  | p. 8 ✓ “while attending physicians reported higher satisfaction with note detail and clarity of explanation (Supplementary Table 4; p=0.025 and p=0.022 respectively).” |  |

*Why est_E11_1 is the main estimate:* Main finding for the attending physicians subgroup reported in the text.

### E12 — In Task 1, Arm T1 versus Arm C1 on Clarity of explanation of eye condition, for Attending Physicians

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_1 | main | text | Comparison for attending physicians on clarity of explanation |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.022 |  |  |  | p. 8 ✓ “while attending physicians reported higher satisfaction with note detail and clarity of explanation (Supplementary Table 4; p=0.025 and p=0.022 respectively).” |  |

*Why est_E12_1 is the main estimate:* Main finding for the attending physicians subgroup reported in the text.

### E13 — In Task 1, Arm C1 versus Arm C2 on Improved understanding of patient's eye health, for Comfortable vs Uncomfortable

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_1 | main | Table 1, col Control p value, row Did the note improve your understanding of the patient's eye health? | Difference between comfortable and uncomfortable providers within the control group |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.001 |  |  |  | p. 17 ✗ “0.001” | p. 8 ✓ “In the control group, 91.9% of Comfortable and 65.8% of Uncomfortable respondents reported improved understanding of the patient’s eye health (p=0.001).” |

*Why est_E13_1 is the main estimate:* Reported in the main table evaluating subgroup differences.

### E14 — In Task 1, Arm T1 versus Arm C2 on Improved understanding of patient's eye health, for Comfortable vs Uncomfortable

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_1 | main | Table 1, col Intervention p value, row Did the note improve your understanding of the patient's eye health? | Difference between comfortable and uncomfortable providers within the intervention group |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.062 |  |  |  | p. 17 ✗ “0.062” | p. 8 ✓ “In the SON+PLS group, understanding was 94.2% and 79.8% respectively, with the difference being statistically insignificant (p=0.062).” |

*Why est_E14_1 is the main estimate:* Reported in the main table evaluating subgroup differences.

### E15 — In Task 1, Arm C1 versus Arm C2 on Satisfaction with level of detail, for Comfortable vs Uncomfortable

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_1 | main | Table 1, col Control p value, row How satisfied or unsatisfied were you with the level of detail provided in the note?* | Difference between comfortable and uncomfortable providers within the control group |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 17 ✗ “<0.001” | p. 8 ✓ “Significant differences in satisfaction with detail (61.9% Comfortable vs. 27.8% Uncomfortable; p<0.001) and clarity (55.6% Comfortable vs. 27.8% Uncomfortable; p<0.001) were observed in the control group” |

*Why est_E15_1 is the main estimate:* Reported in the main table evaluating subgroup differences.

### E16 — In Task 1, Arm T1 versus Arm C2 on Satisfaction with level of detail, for Comfortable vs Uncomfortable

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_1 | main | Table 1, col Intervention p value, row How satisfied or unsatisfied were you with the level of detail provided in the note?* | Difference between comfortable and uncomfortable providers within the intervention group |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.07 |  |  |  | p. 17 ✗ “0.07” | p. 8 ✓ “but the gap decreased with PLS addition, rendering the differences non-significant (Detail: 73.1% Comfortable vs. 60.6% Uncomfortable; p=0.070” |

*Why est_E16_1 is the main estimate:* Reported in the main table evaluating subgroup differences.

### E17 — In Task 1, Arm T1 versus Arm C2 on Presence of difficult medical terms or concepts, for Comfortable vs Uncomfortable

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_1 | main | Table 1, col Intervention p value, row After reading the entire note, were there any medical terms or concepts in the note that you found difficult to understand?* | Difference between comfortable and uncomfortable providers within the intervention group |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.002 |  |  |  | p. 17 ✗ “0.002” | p. 9 ✓ “The gap in understanding due to unfamiliar terms also decreased in the intervention group but remained significant (control: 22.2% vs. 71.8%, p<0.001; intervention: 19.2% vs. 47.4%, p=0.002).” |

*Why est_E17_1 is the main estimate:* Reported in the main table evaluating subgroup differences.

### E18 — In Task 1, Arm C1 versus Arm C2 on Presence of difficult medical terms or concepts, for Comfortable vs Uncomfortable

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_1 | main | Table 1, col Control p value, row After reading the entire note, were there any medical terms or concepts in the note that you found difficult to understand?* | Difference between comfortable and uncomfortable providers within the control group |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 17 ✗ “<0.001” | p. 9 ✓ “The gap in understanding due to unfamiliar terms also decreased in the intervention group but remained significant (control: 22.2% vs. 71.8%, p<0.001” |

*Why est_E18_1 is the main estimate:* Reported in the main table evaluating subgroup differences.

### E19 — In Task 1, Arm T1 versus Arm C1 on Preference for version easier to understand, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_1 | main | text | Preference for PLS over SON (percentage) |  |  |  |  | 88.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “For “Which version did you find easier to understand?” 88% preferred the PLS.” |  |

*Why est_E19_1 is the main estimate:* Main finding stated in the text.

### E20 — In Task 1, Arm T1 versus Arm C1 on Preference for version providing clearer guidance, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_1 | main | text | Preference for PLS over SON (percentage) |  |  |  |  | 85.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “For the question “Which version provided clearer guidance regarding the patient’s treatment plan?” 85% preferred the PLS.” |  |

*Why est_E20_1 is the main estimate:* Main finding stated in the text.

### E21 — In Task 1, Arm T1 versus Arm C1 on Overall preference for note type, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21_1 | main | text | Preference for PLS over SON (percentage) |  |  |  |  | 85.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Finally, when asked “Considering all aspects of your clinical practice, which type of note do you prefer?” 85% preferred the PLS over the SON.” |  |

*Why est_E21_1 is the main estimate:* Main finding stated in the text.

### E22 — In Task 1, Arm T1 versus Arm C2 on Preference for version easier to understand, for Comfortable vs Uncomfortable

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22_1 | main | Table 1, col p value, row Which version did you find easier to understand? | Difference in preference between comfortable and uncomfortable providers |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.019 |  |  |  | p. 18 ✗ “0.019” | p. 9 ✓ “Uncomfortable respondents showed a stronger preference for PLS over SON than Comfortable respondents (PLS a great deal: 75.6% Uncomfortable vs. 50.0% Comfortable; p=0.019).” |

*Why est_E22_1 is the main estimate:* Reported in the main table evaluating subgroup differences.

### E23 — In Task 2, Arm T2 versus Arm C2 on Accuracy reflecting findings and diagnosis, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23_1 | main | Table 2, col All Respondents, row A great deal | Percentage of 'A great deal' responses among all respondents |  |  |  | 489 | 90.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✗ “440 (90.0%)” | p. 9 ✓ “Respondents indicated that the PLS reflected the SON findings regarding diagnosis (90% ‘a great deal’)” |

*Why est_E23_1 is the main estimate:* Reported in the main table summarizing single-arm results.

### E24 — In Task 2, Arm T2 versus Arm C2 on Accuracy reflecting treatment plan, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24_1 | main | Table 2, col All Respondents, row A great deal | Percentage of 'A great deal' responses among all respondents |  |  |  | 489 | 90.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✗ “443 (90.6%)” | p. 9 ✓ “and plan (90.6% ‘a great deal’).” |

*Why est_E24_1 is the main estimate:* Reported in the main table summarizing single-arm results.

### E25 — In Task 2, Arm T2 versus Arm C2 on Time taken to read and edit PLS, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25_1 | main | Table 2, col All Respondents, row <1 minute | Percentage of responses '<1 minute' among all respondents |  |  |  | 489 | 72.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✗ “354 (72.4%)” | p. 9 ✓ “72.4% of respondents spent <1 minute reading and editing the PLS.” |

*Why est_E25_1 is the main estimate:* Reported in the main table summarizing single-arm results.

### E26 — In Task 2, Arm T2 versus Arm C2 on Presence of errors in PLS, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26_1 | main | Table 2, col All Respondents, row Yes | Percentage of 'Yes' responses indicating errors present |  |  |  | 489 | 25.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✗ “126 (25.8%)” | p. 9 ✓ “and 26% of PLSs contained inappropriate or incorrect information prior to editing.” |

*Why est_E26_1 is the main estimate:* Reported in the main table summarizing single-arm results.

### E27 — In Task 2, Arm T2 versus Arm C2 on Components of PLS containing errors, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27_1 | main | Table 2, col All Respondents, row Plan | Percentage of respondents identifying the Plan as containing an error |  |  |  | 489 | 11.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✗ “58 (11.9%)” |  |

*Why est_E27_1 is the main estimate:* Reported in the main table summarizing single-arm results.

### E28 — In Task 2, Arm T2 versus Arm C2 on Likelihood of harm from errors, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28_1 | main | Table 2, col All Respondents, row Low risk | Percentage assessing errors as Low risk |  |  |  | 124 | 83.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✗ “104 (83.9%)” | p. 10 ✓ “83.9% of respondents indicated that the noted error(s) had low risk of harm” |

*Why est_E28_1 is the main estimate:* Reported in the main table summarizing single-arm results.

### E29 — In Task 2, Arm T2 versus Arm C2 on Extent of possible harm from errors, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29_1 | main | Table 2, col All Respondents, row Mild or moderate harm | Percentage assessing possible harm as Mild or moderate |  |  |  |  | 100.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✗ “112 (100.0%)” |  |

*Why est_E29_1 is the main estimate:* Reported in the main table summarizing single-arm results.

### E30 — In Task 2, Arm T2 versus Arm C2 on Clinical significance of errors, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30_1 | main | Table 2, col All Respondents, row No clinical significance | Percentage rating errors as having No clinical significance |  |  |  |  | 42.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✗ “53 (42.1%)” | p. 10 ✓ “42.1% reported that the error(s) were of ‘no clinical significance,’” |

*Why est_E30_1 is the main estimate:* Reported in the main table summarizing single-arm results.

### E31 — In Task 2, Arm T2 versus Arm C2 on Time to correct errors, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E31_1 | main | Table 2, col All Respondents, row < 1 minute | Percentage taking < 1 minute to correct errors |  |  |  |  | 83.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✗ “105 (83.3%)” | p. 10 ✓ “83.3% of errors took <1 minute to correct.” |

*Why est_E31_1 is the main estimate:* Reported in the main table summarizing single-arm results.

### E32 — In Task 2, Arm T2 versus Arm C2 on Presence of missing pertinent information, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E32_1 | main | Table 2, col All Respondents, row Yes | Percentage indicating information missing from PLS |  |  |  |  | 4.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✗ “19 (4.0%)” | p. 9 ✓ “4.0% of PLSs were missing information (n=19)” |

*Why est_E32_1 is the main estimate:* Reported in the main table summarizing single-arm results.

### E33 — In Task 2, Arm T2 versus Arm C2 on Clinical significance of missing content, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E33_1 | main | Table 2, col All Respondents, row Some clinical significance | Percentage rating missing content as having Some clinical significance |  |  |  |  | 68.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✗ “13 (68.4%)” | p. 10 ✓ “68.4% ‘some clinical significance,’” |

*Why est_E33_1 is the main estimate:* Reported in the main table summarizing single-arm results.

### E34 — In Task 2, Arm T2 versus Arm C2 on Satisfaction with PLS, for Resident/Fellow vs Attending Physician

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34_1 | main | Table 2, col p-value, row How satisfied or unsatisfied were you with the Plain Language Ophthalmology Summary? | Difference in satisfaction between residents/fellows and attendings |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.001 |  |  |  | p. 20 ✗ “0.001” | p. 9 ✓ “Most respondents were ‘very satisfied’ with the PLS (attending physicians: 82.8%, trainees: 72.7%; p=0.001)” |

*Why est_E34_1 is the main estimate:* Reported in the main table evaluating subgroup differences.

### E35 — In Task 2, Arm T2 versus Arm C2 on Perceived additional burden of reviewing PLS, for Resident/Fellow vs Attending Physician

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E35_1 | main | Table 2, col p-value, row How much of an additional burden if any was the reading and/or editing of the Plain Language Ophthalmology Summary? | Difference in perceived burden between residents/fellows and attendings |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 21 ✗ “<0.001” | p. 9 ✓ “There was a significant difference in the burden rating by attending physicians compared to trainees, with 26.9% (n=36) of attending physicians reporting ‘a great deal’ of burden compared to 2.5% (n=9) of trainees (p<0.001).” |

*Why est_E35_1 is the main estimate:* Reported in the main table evaluating subgroup differences.

### E36 — In Task 2, Arm T2 versus Arm C2 on Components of PLS containing errors, for Resident/Fellow vs Attending Physician

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E36_1 | main | Table 2, col p-value, row Exam findings | Difference in exam finding errors detected between residents/fellows and attendings |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.012 |  |  |  | p. 19 ✗ “0.012” | p. 9 ✓ “There was a significant difference in the proportion of attending physicians who reported an error in the examination findings (7.5%; n=10) compared to the proportion of trainees who reported an examination finding error (2.5%; n=9) (p=0.012).” |

*Why est_E36_1 is the main estimate:* Reported in the main table evaluating subgroup differences.

### E37 — In Task 2, Arm T2 versus Arm C2 on Time to correct errors, for Resident/Fellow vs Attending Physician

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E37_1 | main | Table 2, col p-value, row How long did it take you to correct any error(s) in the Plain Language Ophthalmology Summary? | Difference in error correction time between residents/fellows and attendings |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 20 ✗ “<0.001” | p. 10 ✓ “There was a significant difference in the error correction time between attending physicians vs. trainees, with 92.6% (n=88) of trainees reporting errors taking <1 minute to correct compared to 54.8% (n=17) of attending physicians (p<0.001).” |

*Why est_E37_1 is the main estimate:* Reported in the main table evaluating subgroup differences.

### E38 — In Task 3, Arm T3 versus Arm C2 on Semantic correspondence (BERTScore F1), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E38_1 | main | text | BERTScore F1 mean score |  |  |  |  | 0.85 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “BERTScore demonstrated strong semantic correspondence between SONs and their PLSs, with mean scores of 0.85 (SD=0.04) for precision, 0.86 (SD=0.02) for recall, and 0.85 (SD=0.03) for F1.” |  |

*Why est_E38_1 is the main estimate:* Main NLP metric result stated in text.

### E39 — In Task 3, Arm T3 versus Arm C2 on Meaning preservation (SBERT cosine similarity), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E39_1 | main | text | SBERT mean score |  |  |  |  | 0.84 | 0.06 |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “SBERT yielded a mean score of 0.84 (SD=0.06), indicating that PLS effectively preserved the meaning of the SON.” |  |

*Why est_E39_1 is the main estimate:* Main NLP metric result stated in text.

### E40 — In Task 3, Arm T3 versus Arm C2 on Lexical overlap (BLEU-4), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E40_1 | main | text | BLEU-4 mean score |  |  |  |  | 0.08 | 0.07 |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “with a mean BLEU-4 score of 0.08 (SD=0.07)” |  |

*Why est_E40_1 is the main estimate:* Main NLP metric result stated in text.

### E41 — In Task 3, Arm T3 versus Arm C2 on Lexical overlap (ROUGE-1 F-score), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E41_1 | main | text | ROUGE-1 F-score mean |  |  |  |  | 0.47 | 0.11 |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “and a mean ROUGE-1 F-score of 0.47 (SD=0.11)” |  |

*Why est_E41_1 is the main estimate:* Main NLP metric result stated in text.

### E42 — In Task 3, Arm T3 versus Arm C3 on Flesch Reading Ease (FRE) score, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E42_1 | main | text | FRE score comparison |  | 43.6 |  |  | 51.8 |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 9 ✓ “The mean FRE score significantly increased from a median of 43.6 (Interquartile Range (IQR) 19.8, range: -114.9 to 84.9) for SONs to a median of 51.8 (IQR=11.2, range: 17.3 to 70.4) for PLSs, indicating enhanced readability (p<0.001)” |  |

*Why est_E42_1 is the main estimate:* Main NLP metric result stated in text.

### E43 — In Task 3, Arm T3 versus Arm C3 on Flesch-Kincaid Grade Level (FKGL), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E43_1 | main | text | FKGL comparison |  | 11.9 |  |  | 10.7 |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 9 ✓ “The FKGL decreased from a median of 11.9 (IQR=5.1, range: 4.4 to 77.0) for SONs to 10.7 (IQR=2.3, range: 6.5 to 22.0) for PLSs (p<0.001).” |  |

*Why est_E43_1 is the main estimate:* Main NLP metric result stated in text.

### E44 — In Task 3, Arm T3 versus Arm C3 on Simple Measure of Gobbledygook (SMOG) Index, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E44_1 | main | text | SMOG Index comparison |  | 13.0 |  |  | 13.0 |  |  |  |  |  |  |  |  | 0.57 |  |  |  | p. 9 ✓ “The SMOG Index was unchanged in PLSs (median=13.0, IQR=1.9, range: 9.3 to 20.1) compared to SONs (median=13.0, IQR=3.6, range: 0.0 to 22.5), but with reduced variability (p=0.57).” |  |

*Why est_E44_1 is the main estimate:* Main NLP metric result stated in text.

### E45 — In Task 3, Arm T3 versus Arm C3 on Word count of note, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E45_1 | main | text | Word count comparison |  | 167.0 |  |  | 246.0 |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 10 ✓ “There was a significant difference between SON word count (median 167.0, range: 25-629) and PLS word count (median 246, range: 61-600; p<0.001).” |  |

*Why est_E45_1 is the main estimate:* Main metric result stated in text.

### E46 — In Task 4, Arm T4 versus Arm C2 on Error rate found during independent overread, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E46_1 | main | text | Overread error rate percentage |  |  |  |  | 15.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “PLS overread error rate was 15% (n=34) with no errors deemed significant enough for severe harm/death.” |  |

*Why est_E46_1 is the main estimate:* Main error result stated in text.

### Estimands without a number

- E1: The outcome is presented in Figure 2 which does not contain printed numbers, and no corresponding number for the full sample on eye health is stated in the text.
- E3: The outcome is mapped to Figure 2 which has no numbers, and the text does not supply a numerical estimate comparing T1 to C1.
- E4: The outcome is mapped to Figure 2 which has no numbers, and the text does not supply a numerical estimate comparing T1 to C1.
- E8: The outcome is mapped to Figure 2 which has no numbers, and the text does not supply a numerical estimate comparing T1 to C1.
- E9: The text mentions residents/fellows reported increased comfort in understanding but only provides p-values for 'comfort' (which corresponds to confidence) and 'diagnosis comprehension', not understanding of eye health.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, Row 'How clear or unclear was the explanation of the patient's eye condition in the note?*', Column 'Control p value': Difference between comfortable and uncomfortable providers on clarity in the control arm
- Table 1, Row 'If the patient were to ask a question...', Column 'Intervention p value': Difference between comfortable and uncomfortable providers on confidence in the intervention arm
- Table 2, Row 'What was the likelihood of harm from the error(s) noted?', Column 'p-value': Difference in perceived harm likelihood between residents/fellows and attending physicians
- text, Page 8: Improved confidence/comfort in answering questions for residents/fellows (p=0.007)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "field_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 8 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | 2024 (p. 5 ✓) |
| period_start_month | 2 |
| period_end_year | 2024 (p. 5 ✓) |
| period_end_month | 5 |
| sample_size | 362 (p. 8 ✓) |
| preregistered | "not_stated" (p. 5 ✓) |
| incentivized | "not_stated" (p. 5 ✓) |
| focus_topic | "other" [proposed: interdisciplinary communication] (p. 5 ✓) |
| focus_topic_secondary | [] (p. 5 ✓) |
| focus_dimension | ["supply"] (p. 5 ✓) |
| study_notes | "The RCT assigned patient encounters to conditions, and surveyed non-ophthalmology providers who reviewed the records." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "survey assessing comprehension and satisfaction of ophthalmology notes" |
| task_label | "evaluation_selection" (p. 3 ✓) |
| soc_major_group | "29" (p. 3 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Standard Ophthalmology Note (SON)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "Non-ophthalmology providers" (p. 6 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | 185 (p. 8 ✓) |
| arm_description | "Standard patient note without any AI summary." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "SON + PLS" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "Non-ophthalmology providers" (p. 6 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | 177 (p. 8 ✓) |
| arm_description | "Standard patient note with an AI-generated plain language summary appended to the end." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "Mixtral 8x7B" (p. 6 ✓) |
| ai_role | "human_review" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Descriptive Reference" |
| is_baseline | true |
| control_type | "none" (p. 5 ✓) |
| sample_population | "Various" (p. 5 ✗) |
| sample_population_type | "other" [proposed: Various] (p. 5 ✗) |
| sample_expertise | "not_stated" (p. 5 ✗) |
| sample_representativeness | "non_representative_sample" (p. 5 ✗) |
| countries | ["United States"] (p. 5 ✗) |
| n_arm | null (p. 5 ✓) |
| arm_description | "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associations." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✗) |
| ai_role | "none" (p. 5 ✗) |
| is_agentic | null (p. 5 ✗) |
| ai_measure | null (p. 5 ✗) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "review and editing of AI-generated plain language summaries" |
| task_label | "editing_feedback" (p. 6 ✓) |
| soc_major_group | "29" (p. 6 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Descriptive Reference" |
| is_baseline | true |
| control_type | "none" (p. 5 ✓) |
| sample_population | "Various" (p. 5 ✗) |
| sample_population_type | "other" [proposed: Various] (p. 5 ✗) |
| sample_expertise | "not_stated" (p. 5 ✗) |
| sample_representativeness | "non_representative_sample" (p. 5 ✗) |
| countries | ["United States"] (p. 5 ✗) |
| n_arm | null (p. 5 ✓) |
| arm_description | "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associations." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✗) |
| ai_role | "none" (p. 5 ✗) |
| is_agentic | null (p. 5 ✗) |
| ai_measure | null (p. 5 ✗) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Ophthalmologist PLS Review" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Ophthalmologists" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 489 (p. 9 ✓) |
| arm_description | "Ophthalmologists reviewed, edited, and evaluated the AI-generated plain language summaries." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Mixtral 8x7B" (p. 6 ✓) |
| ai_role | "human_review" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "automated semantic and lexical evaluation of plain language summaries" |
| task_label | "other" [proposed: automated text analysis] (p. 6 ✓) |
| soc_major_group | "not_applicable" (p. 6 ✓) |
| task_structure | "closed" (p. 6 ✗) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Descriptive Reference" |
| is_baseline | true |
| control_type | "none" (p. 5 ✓) |
| sample_population | "Various" (p. 5 ✗) |
| sample_population_type | "other" [proposed: Various] (p. 5 ✗) |
| sample_expertise | "not_stated" (p. 5 ✗) |
| sample_representativeness | "non_representative_sample" (p. 5 ✗) |
| countries | ["United States"] (p. 5 ✗) |
| n_arm | null (p. 5 ✓) |
| arm_description | "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associations." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✗) |
| ai_role | "none" (p. 5 ✗) |
| is_agentic | null (p. 5 ✗) |
| ai_measure | null (p. 5 ✗) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "SON Texts" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "Ophthalmology notes" (p. 6 ✓) |
| sample_population_type | "other" [proposed: Clinical notes] (p. 6 ✓) |
| sample_expertise | "not_applicable" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "The text of the standard ophthalmology notes." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "PLS Texts" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Plain language summaries" (p. 6 ✓) |
| sample_population_type | "other" [proposed: Clinical notes] (p. 6 ✓) |
| sample_expertise | "not_applicable" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "The text of the AI-generated plain language summaries." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Mixtral 8x7B" (p. 6 ✓) |
| ai_role | "ai_only" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "independent ophthalmologist overread of plain language summaries" |
| task_label | "evaluation_selection" (p. 7 ✓) |
| soc_major_group | "29" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Descriptive Reference" |
| is_baseline | true |
| control_type | "none" (p. 5 ✓) |
| sample_population | "Various" (p. 5 ✗) |
| sample_population_type | "other" [proposed: Various] (p. 5 ✗) |
| sample_expertise | "not_stated" (p. 5 ✗) |
| sample_representativeness | "non_representative_sample" (p. 5 ✗) |
| countries | ["United States"] (p. 5 ✗) |
| n_arm | null (p. 5 ✓) |
| arm_description | "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associations." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✗) |
| ai_role | "none" (p. 5 ✗) |
| is_agentic | null (p. 5 ✗) |
| ai_measure | null (p. 5 ✗) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Independent Overread" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "Ophthalmology notes" (p. 7 ✓) |
| sample_population_type | "other" [proposed: Clinical notes] (p. 7 ✓) |
| sample_expertise | "not_applicable" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | 235 (p. 10 ✓) |
| arm_description | "Independent ophthalmologist review of the finalized PLSs." (p. 7 ✓) |
| arm_notes | null |
| ai_model | "Mixtral 8x7B" (p. 6 ✓) |
| ai_role | "human_review" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

## The assembled record and its checks

4 task(s), 10 arm(s), 79 result row(s) (38 reference-arm rows, 79 marked main). Quotes found: 242/280.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Improved understanding of ophthalmology diagnosis | Full sample |  | reference | ✓ |  | 24.0 |  |  |  |  | text |
| T1 | T1 | C | Improved understanding of ophthalmology diagnosis | Full sample |  | main | ✓ |  | 33.0 |  |  |  | 0.012 | text |
| T1 | C |  | Satisfaction with level of detail | Full sample |  | reference | ✓ |  | 42.0 |  |  |  |  | text |
| T1 | T1 | C | Satisfaction with level of detail | Full sample |  | main | ✓ |  | 64.0 |  |  |  | <0.001 | text |
| T1 | C |  | Satisfaction with conciseness | Full sample |  | reference | ✓ |  | 58.0 |  |  |  |  | text |
| T1 | T1 | C | Satisfaction with conciseness | Full sample |  | main | ✓ |  | 71.0 |  |  |  | 0.027 | text |
| T1 | C |  | Clarity of explanation of eye condition | Full sample |  | reference | ✓ |  | 40.0 |  |  |  |  | text |
| T1 | T1 | C | Clarity of explanation of eye condition | Full sample |  | main | ✓ |  | 63.0 |  |  |  | <0.001 | text |
| T1 | C |  | Improved understanding of ophthalmology diagnosis | Residents/Fellows |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Improved understanding of ophthalmology diagnosis | Residents/Fellows |  | main | ✓ |  |  |  |  |  | 0.047 | text |
| T1 | C |  | Satisfaction with level of detail | Attending Physicians |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Satisfaction with level of detail | Attending Physicians |  | main | ✓ |  |  |  |  |  | 0.025 | text |
| T1 | C |  | Clarity of explanation of eye condition | Attending Physicians |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Clarity of explanation of eye condition | Attending Physicians |  | main | ✓ |  |  |  |  |  | 0.022 | text |
| T1 | C2 |  | Improved understanding of patient's eye health | Comfortable vs Uncomfortable |  | reference | ✓ |  |  |  |  |  |  | Table 1, col Control p value, row Did the note improve your understanding of the patient's eye health? |
| T1 | C | C2 | Improved understanding of patient's eye health | Comfortable vs Uncomfortable |  | main | ✓ |  |  |  |  |  | 0.001 | Table 1, col Control p value, row Did the note improve your understanding of the patient's eye health? |
| T1 | T1 | C2 | Improved understanding of patient's eye health | Comfortable vs Uncomfortable |  | main | ✓ |  |  |  |  |  | 0.062 | Table 1, col Intervention p value, row Did the note improve your understanding of the patient's eye health? |
| T1 | C2 |  | Satisfaction with level of detail | Comfortable vs Uncomfortable |  | reference | ✓ |  |  |  |  |  |  | Table 1, col Control p value, row How satisfied or unsatisfied were you with the level of detail provided in the note?* |
| T1 | C | C2 | Satisfaction with level of detail | Comfortable vs Uncomfortable |  | main | ✓ |  |  |  |  |  | <0.001 | Table 1, col Control p value, row How satisfied or unsatisfied were you with the level of detail provided in the note?* |
| T1 | T1 | C2 | Satisfaction with level of detail | Comfortable vs Uncomfortable |  | main | ✓ |  |  |  |  |  | 0.07 | Table 1, col Intervention p value, row How satisfied or unsatisfied were you with the level of detail provided in the note?* |
| T1 | C2 |  | Presence of difficult medical terms or concepts | Comfortable vs Uncomfortable |  | reference | ✓ |  |  |  |  |  |  | Table 1, col Intervention p value, row After reading the entire note, were there any medical terms or concepts in the note that you found difficult to understand?* |
| T1 | T1 | C2 | Presence of difficult medical terms or concepts | Comfortable vs Uncomfortable |  | main | ✓ |  |  |  |  |  | 0.002 | Table 1, col Intervention p value, row After reading the entire note, were there any medical terms or concepts in the note that you found difficult to understand?* |
| T1 | C | C2 | Presence of difficult medical terms or concepts | Comfortable vs Uncomfortable |  | main | ✓ |  |  |  |  |  | <0.001 | Table 1, col Control p value, row After reading the entire note, were there any medical terms or concepts in the note that you found difficult to understand?* |
| T1 | C |  | Preference for version easier to understand | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Preference for version easier to understand | Full sample |  | main | ✓ |  | 88.0 |  |  |  |  | text |
| T1 | C |  | Preference for version providing clearer guidance | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Preference for version providing clearer guidance | Full sample |  | main | ✓ |  | 85.0 |  |  |  |  | text |
| T1 | C |  | Overall preference for note type | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Overall preference for note type | Full sample |  | main | ✓ |  | 85.0 |  |  |  |  | text |
| T1 | C2 |  | Preference for version easier to understand | Comfortable vs Uncomfortable |  | reference | ✓ |  |  |  |  |  |  | Table 1, col p value, row Which version did you find easier to understand? |
| T1 | T1 | C2 | Preference for version easier to understand | Comfortable vs Uncomfortable |  | main | ✓ |  |  |  |  |  | 0.019 | Table 1, col p value, row Which version did you find easier to understand? |
| T2 | C2 |  | Accuracy reflecting findings and diagnosis | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col All Respondents, row A great deal |
| T2 | T2 | C2 | Accuracy reflecting findings and diagnosis | Full sample |  | main | ✓ | 489 | 90.0 |  |  |  |  | Table 2, col All Respondents, row A great deal |
| T2 | C2 |  | Accuracy reflecting treatment plan | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col All Respondents, row A great deal |
| T2 | T2 | C2 | Accuracy reflecting treatment plan | Full sample |  | main | ✓ | 489 | 90.6 |  |  |  |  | Table 2, col All Respondents, row A great deal |
| T2 | C2 |  | Time taken to read and edit PLS | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col All Respondents, row <1 minute |
| T2 | T2 | C2 | Time taken to read and edit PLS | Full sample |  | main | ✓ | 489 | 72.4 |  |  |  |  | Table 2, col All Respondents, row <1 minute |
| T2 | C2 |  | Presence of errors in PLS | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col All Respondents, row Yes |
| T2 | T2 | C2 | Presence of errors in PLS | Full sample |  | main | ✓ | 489 | 25.8 |  |  |  |  | Table 2, col All Respondents, row Yes |
| T2 | C2 |  | Components of PLS containing errors | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col All Respondents, row Plan |
| T2 | T2 | C2 | Components of PLS containing errors | Full sample |  | main | ✓ | 489 | 11.9 |  |  |  |  | Table 2, col All Respondents, row Plan |
| T2 | C2 |  | Likelihood of harm from errors | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col All Respondents, row Low risk |
| T2 | T2 | C2 | Likelihood of harm from errors | Full sample |  | main | ✓ | 124 | 83.9 |  |  |  |  | Table 2, col All Respondents, row Low risk |
| T2 | C2 |  | Extent of possible harm from errors | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col All Respondents, row Mild or moderate harm |
| T2 | T2 | C2 | Extent of possible harm from errors | Full sample |  | main | ✓ |  | 100.0 |  |  |  |  | Table 2, col All Respondents, row Mild or moderate harm |
| T2 | C2 |  | Clinical significance of errors | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col All Respondents, row No clinical significance |
| T2 | T2 | C2 | Clinical significance of errors | Full sample |  | main | ✓ |  | 42.1 |  |  |  |  | Table 2, col All Respondents, row No clinical significance |
| T2 | C2 |  | Time to correct errors | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col All Respondents, row < 1 minute |
| T2 | T2 | C2 | Time to correct errors | Full sample |  | main | ✓ |  | 83.3 |  |  |  |  | Table 2, col All Respondents, row < 1 minute |
| T2 | C2 |  | Presence of missing pertinent information | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col All Respondents, row Yes |
| T2 | T2 | C2 | Presence of missing pertinent information | Full sample |  | main | ✓ |  | 4.0 |  |  |  |  | Table 2, col All Respondents, row Yes |
| T2 | C2 |  | Clinical significance of missing content | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col All Respondents, row Some clinical significance |
| T2 | T2 | C2 | Clinical significance of missing content | Full sample |  | main | ✓ |  | 68.4 |  |  |  |  | Table 2, col All Respondents, row Some clinical significance |
| T2 | C2 |  | Satisfaction with PLS | Resident/Fellow vs Attending Physician |  | reference | ✓ |  |  |  |  |  |  | Table 2, col p-value, row How satisfied or unsatisfied were you with the Plain Language Ophthalmology Summary? |
| T2 | T2 | C2 | Satisfaction with PLS | Resident/Fellow vs Attending Physician |  | main | ✓ |  |  |  |  |  | 0.001 | Table 2, col p-value, row How satisfied or unsatisfied were you with the Plain Language Ophthalmology Summary? |
| T2 | C2 |  | Perceived additional burden of reviewing PLS | Resident/Fellow vs Attending Physician |  | reference | ✓ |  |  |  |  |  |  | Table 2, col p-value, row How much of an additional burden if any was the reading and/or editing of the Plain Language Ophthalmology Summary? |
| T2 | T2 | C2 | Perceived additional burden of reviewing PLS | Resident/Fellow vs Attending Physician |  | main | ✓ |  |  |  |  |  | <0.001 | Table 2, col p-value, row How much of an additional burden if any was the reading and/or editing of the Plain Language Ophthalmology Summary? |
| T2 | C2 |  | Components of PLS containing errors | Resident/Fellow vs Attending Physician |  | reference | ✓ |  |  |  |  |  |  | Table 2, col p-value, row Exam findings |
| T2 | T2 | C2 | Components of PLS containing errors | Resident/Fellow vs Attending Physician |  | main | ✓ |  |  |  |  |  | 0.012 | Table 2, col p-value, row Exam findings |
| T2 | C2 |  | Time to correct errors | Resident/Fellow vs Attending Physician |  | reference | ✓ |  |  |  |  |  |  | Table 2, col p-value, row How long did it take you to correct any error(s) in the Plain Language Ophthalmology Summary? |
| T2 | T2 | C2 | Time to correct errors | Resident/Fellow vs Attending Physician |  | main | ✓ |  |  |  |  |  | <0.001 | Table 2, col p-value, row How long did it take you to correct any error(s) in the Plain Language Ophthalmology Summary? |
| T3 | C2 |  | Semantic correspondence (BERTScore F1) | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T3 | C2 | Semantic correspondence (BERTScore F1) | Full sample |  | main | ✓ |  | 0.85 |  |  |  |  | text |
| T3 | C2 |  | Meaning preservation (SBERT cosine similarity) | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T3 | C2 | Meaning preservation (SBERT cosine similarity) | Full sample |  | main | ✓ |  | 0.84 | 0.06 |  |  |  | text |
| T3 | C2 |  | Lexical overlap (BLEU-4) | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T3 | C2 | Lexical overlap (BLEU-4) | Full sample |  | main | ✓ |  | 0.08 | 0.07 |  |  |  | text |
| T3 | C2 |  | Lexical overlap (ROUGE-1 F-score) | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T3 | C2 | Lexical overlap (ROUGE-1 F-score) | Full sample |  | main | ✓ |  | 0.47 | 0.11 |  |  |  | text |
| T3 | C3 |  | Flesch Reading Ease (FRE) score | Full sample |  | reference | ✓ |  | 43.6 |  |  |  |  | text |
| T3 | T3 | C3 | Flesch Reading Ease (FRE) score | Full sample |  | main | ✓ |  | 51.8 |  |  |  | <0.001 | text |
| T3 | C3 |  | Flesch-Kincaid Grade Level (FKGL) | Full sample |  | reference | ✓ |  | 11.9 |  |  |  |  | text |
| T3 | T3 | C3 | Flesch-Kincaid Grade Level (FKGL) | Full sample |  | main | ✓ |  | 10.7 |  |  |  | <0.001 | text |
| T3 | C3 |  | Simple Measure of Gobbledygook (SMOG) Index | Full sample |  | reference | ✓ |  | 13.0 |  |  |  |  | text |
| T3 | T3 | C3 | Simple Measure of Gobbledygook (SMOG) Index | Full sample |  | main | ✓ |  | 13.0 |  |  |  | 0.57 | text |
| T3 | C3 |  | Word count of note | Full sample |  | reference | ✓ |  | 167.0 |  |  |  |  | text |
| T3 | T3 | C3 | Word count of note | Full sample |  | main | ✓ |  | 246.0 |  |  |  | <0.001 | text |
| T4 | C2 |  | Error rate found during independent overread | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T4 | C2 | Error rate found during independent overread | Full sample |  | main | ✓ |  | 15.0 |  |  |  |  | text |

### Checks: 86 failing, 30 warnings

- **fail** `tasks[0].arms[2].sample_population` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[0].arms[2].sample_population_type` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[0].arms[2].sample_expertise` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[0].arms[2].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[0].arms[2].countries` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[0].arms[2].ai_model` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[0].arms[2].ai_role` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[0].arms[2].is_agentic` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[0].arms[2].ai_measure` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[1].arms[0].sample_population` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[1].arms[0].sample_population_type` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[1].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[1].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[1].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[1].arms[0].ai_model` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[1].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[1].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[1].arms[0].ai_measure` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[2].task_structure` quote_not_found: quote not found in the PDF text (p. 6): "This included readability (Flesch Reading Ease (FRE), Flesch-Kincaid Grade Level (FKGL), Simple Measure of Gobbledygook "
- **fail** `tasks[2].arms[0].sample_population` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[2].arms[0].sample_population_type` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[2].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[2].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[2].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[2].arms[0].ai_model` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[2].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[2].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[2].arms[0].ai_measure` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[3].arms[0].sample_population` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[3].arms[0].sample_population_type` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[3].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[3].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[3].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[3].arms[0].ai_model` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[3].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[3].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[3].arms[0].ai_measure` quote_not_found: quote not found in the PDF text (p. 5): "No comparison condition; used as a baseline for descriptive evaluation of a single arm or single-arm subgroup associatio"
- **fail** `tasks[1].results[7].stats` quote_not_found: quote not found in the PDF text (p. 19): "126 (25.8%) | and 26% of PLSs contained inappropriate or incorrect information prior to editing."
- **fail** `tasks[0].results[0].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[1].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[2].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[3].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[4].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[5].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[6].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[7].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[8].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[9].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[10].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[11].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[12].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[13].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[14].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[15].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[16].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[17].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[18].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[19].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[20].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[21].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[22].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[23].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[24].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[25].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[26].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[27].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[28].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[29].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].results[30].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[1].results[0].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[1].results[1].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[1].results[2].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[1].results[3].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[1].results[22].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[1].results[23].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[1].results[24].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[1].results[25].finding_type` not_in_options: 'subjective' is not a category of finding_type
- **fail** `tasks[0].arms[2].confidence.arm` low_confidence: Added explicitly per user instruction.
- **fail** `tasks[1].arms[0].confidence.arm` low_confidence: Added explicitly per user instruction.
- **fail** `tasks[2].arms[0].confidence.arm` low_confidence: Added explicitly per user instruction.
- **fail** `tasks[3].arms[0].confidence.arm` low_confidence: Added explicitly per user instruction.
- **fail** `estimates[est_E13_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 1, row 0, column 3): est_E13_1, est_E14_1
- **fail** `estimates[est_E15_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 1, row 20, column 3): est_E15_1, est_E16_1
- **fail** `estimates[est_E17_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 1, row 10, column 3): est_E17_1, est_E18_1
- **fail** `estimates[est_E23_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 4, column 1): est_E23_1, est_E24_1
- **fail** `estimates[est_E26_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 18, column 1): est_E26_1, est_E32_1
- **warn** `tasks[1].results[1].stats:n` number_on_page_not_in_quote: n = 489 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].stats:n` number_on_page_not_in_quote: n = 489 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].stats:n` number_on_page_not_in_quote: n = 489 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].stats:n` number_on_page_not_in_quote: n = 489 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].stats:n` number_on_page_not_in_quote: n = 489 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].stats:n` n_not_in_quote: n = 124 is not in the quote (counts are often stated elsewhere)
- **warn** `estimates[est_E24_1]` number_not_in_source_row: mean_treat = 90.6 is not in the cited row “A great deal” nor its SE row
- **warn** `estimates[est_E32_1]` number_not_in_source_row: mean_treat = 4.0 is not in the cited row “Yes” nor its SE row
- **warn** `estimates[est_E35_1]` source_page_off: source page off: {'exhibit': 'Table 2', 'panel': None, 'column': 'p-value', 'row': 'How much of an additional burden if any was the reading and/or editing of the Plain Language Ophthalmology Summary?', 'page': 21}
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4_reduce_contact
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6_satisfaction_conciseness
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O11_pref_overall
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O10_pref_guidance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O8_confidence_answer
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O7_clarity_explanation
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2_understanding_diagnosis
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T3 vs C2 on O30_fkgl
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T3 vs C2 on O31_smog
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T3 vs C2 on O33_word_count
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T3 vs C2 on O29_fre
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T3 vs C3 on O26_sbert
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T3 vs C3 on O28_rouge
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T3 vs C3 on O27_bleu
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T3 vs C3 on O25_bert_score
- **warn** `estimates[8]` cell_text_mismatch: cell_as_printed '0.062' differs from the transcribed cell '0.001'
- **warn** `estimates[10]` cell_text_mismatch: cell_as_printed '0.07' differs from the transcribed cell '<0.001'
- **warn** `estimates[11]` cell_text_mismatch: cell_as_printed '0.002' differs from the transcribed cell '<0.001'
- **warn** `estimates[16]` cell_text_mismatch: cell_as_printed '0.019' differs from the transcribed cell ''
- **warn** `estimates[18]` cell_text_mismatch: cell_as_printed '443 (90.6%)' differs from the transcribed cell '440 (90.0%)'
- **warn** `estimates[26]` cell_text_mismatch: cell_as_printed '19 (4.0%)' differs from the transcribed cell '126 (25.8%)'
