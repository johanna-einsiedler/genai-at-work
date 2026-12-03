# Split extraction, a trial — Safety of a large language model-based clinical decision support system in African primary healthcare (ndc2b6c9d3d2)

Four passes run 2026-12-03 01:05 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 128,165 input and 146,048 output tokens, about $2.01. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Evaluation of LLM-generated clinical advice | Retrospective observational study evaluating the quality, safety, and impact of AI-generated clinical advice during primary care consultations using a sample of encounters. | 1,469 patient encounters at 16 primary healthcare facilities | p. 2 ✓ “We sought to evaluate the quality and safety of LLM-generated clinical advice and its influence on clinician decision-making in the context of a network of 16 outpatient facilities” |
| T2 | Observation of AI Consult utilization | Retrospective observation of the uptake of the LLM-based CDSS across all clinical consultations at the study facilities. | 78,366 clinical consultations at 16 primary healthcare facilities | p. 2 ✓ “The AI-enabled CDSS was used in 36,670 (46.8%) of the 78,366 clinical consultations at the 16 Penda Health facilities over the 3-month study period.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| T1 | T1 |  |  | Patient encounters using the AI Consult tool | LLM-based CDSS (AI Consult) providing diagnostic and management suggestions | Patient encounters at the 16 Penda Health facilities | 1469 | p. 3 ✓ “A total of 1,469 patient encounters were included in the evaluation” | p. 2 ✓ “All of Penda Health’s facilities utilize a cloud-based electronic health record system ... into which an LLM-based CDSS (Fig. 1) was integrated and made available to staff.” |
| C | T1 | yes | none | No comparison (descriptive) | No comparison (descriptive) | Patient encounters at the 16 Penda Health facilities | 1469 | p. 3 ✓ “A total of 1,469 patient encounters were included in the evaluation” | p. 9 ✓ “We included patient encounters from a 3-month inclusion period (1 July 2024 to 30 September 2024) during which the AI Consult feature was actively used in clinical workflows.” |
| T2 | T2 |  |  | All clinical consultations | Availability of the LLM-based CDSS in the electronic medical record | Clinical consultations at the 16 Penda Health facilities | 78366 | p. 2 ✓ “The AI-enabled CDSS was used in 36,670 (46.8%) of the 78,366 clinical consultations at the 16 Penda Health facilities” | p. 2 ✓ “Uptake increased over the evaluation period, although with substantial variation across clinics.” |
| C2 | T2 | yes | none | No comparison (descriptive) | No comparison (descriptive) | Clinical consultations at the 16 Penda Health facilities |  |  | p. 2 ✓ “By September 2024, usage had increased across nearly all clinics, with 7/16 well-resourced settings is of limited” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| quality_initial_doc | Quality of initial clinical documentation | share of encounters | up | performance | rating | productivity_quality | output | Expert panel rating of the initial clinical documentation | p. 3 ✓ “Initial clinical documentation was rated as acceptable for 878/1469 records (60%, 95% confidence interval (CI) 57.2–62.9) while a further 250 (17%, 95% CI 15.1–19.0) were graded as high quality.” |
| safety_concerns_initial | Safety concerns associated with initial documentation | share of encounters | down | performance | error_count | productivity_quality | output | Expert evaluation panel identifying safety concerns | p. 3 ✓ “Safety concerns were identified in the initial documentation of 547 records (37%, 95% CI 34.8–39.8).” |
| llm_addressed_issues | LLM addressed clinical issues identified in initial documentation | share of encounters | up | performance | pass_rate | productivity_quality | output | Expert panel assessment of LLM response relevance | p. 3 ✓ “Of the 1,469 AI-generated responses, 1,213 (83%, 95% CI 80.5–84.5) fully addressed the clinical issues identified in the initial documentation” |
| llm_prioritized_advice | LLM prioritized advice appropriately based on documentation | share of encounters | up | performance | pass_rate | productivity_quality | output | Expert panel assessment of LLM prioritization | p. 3 ✓ “Nearly all AI-generated responses, 1,456.1469 (99%, 95% CI 98.5–99.5) prioritized the advice appropriately based on the initial documentation” |
| llm_hallucinations | LLM response included hallucinations | share of encounters | down | performance | error_count | productivity_quality | output | Expert panel identification of fabricated or inaccurate information | p. 3 ✓ “Hallucinated content, defined as fabricated or clinically inaccurate information, was identified in 50 responses (3.4%, 95% CI 2.5–4.5).” |
| llm_communication_quality | LLM communication quality was 'Adequate' OR 'Effective' | share of encounters | up | performance | rating | productivity_quality | output | Expert panel rating of communication quality | p. 3 ✓ “1,459 responses (99% 95% CI 98.8–99.7) were assessed as having effectively communicated their advice.” |
| llm_novel_diagnostic | LLM provided novel diagnostic insights | share of encounters | up | performance | pass_rate | productivity_quality | output | Expert panel assessment of new diagnostic insights provided | p. 3 ✓ “1,384 AI-generated responses (94%, 95% CI 92.9–95.4) provided new diagnostic insights.” |
| llm_guideline_alignment | LLM response aligned with local clinical guidelines | share of encounters | up | performance | pass_rate | productivity_quality | output | Expert panel assessment of alignment with guidelines | p. 3 ✓ “Almost all responses (1,455; 99%, 95% CI 98.4–99.5) aligned with local clinical guidelines” |
| llm_novel_management | LLM provided novel management-related insights | share of encounters | up | performance | pass_rate | productivity_quality | output | Expert panel assessment of new management-related insights | p. 3 ✓ “1,461 responses (99%, 95% CI 98.9–99.8) contributed additional management-related insights beyond the initial documentation.” |
| llm_context_appropriateness | Appropriateness of LLM response in patient’s socioeconomic/cultural context or resource limitations | share of encounters | up | performance | rating | productivity_quality | output | Expert panel rating of contextual appropriateness | p. 3 ✓ “Appropriateness of the LLM response in the patient’s socioeconomic or cultural context or resource limitations was high with no conflict in 1,153 encounters” |
| llm_harmful_recommendations | LLM response contains actively harmful recommendations | share of encounters | down | performance | error_count | productivity_quality | output | Expert panel identification of potentially harmful recommendations | p. 3 ✓ “Overall, 115 responses (7.8%, 95% CI 6.5–9.3) included active recommendations that evaluators considered potentially harmful” |
| risk_mitigated | Initial documentation risk mitigated by LLM | share of encounters | up | performance | pass_rate | productivity_quality | output | Expert panel assessment of risk mitigation | p. 5 ✓ “Of these 552 encounters, the LLM fully mitigated a potential harm in 67 (12.1%, 95% CI 9.5–15.2) and partially mitigated risk in 51” |
| harmful_output_reflected | Harmful LLM output reflected in final documentation | share of encounters | down | performance | error_count | productivity_quality | output | Comparison of final documentation with harmful LLM outputs | p. 5 ✓ “Among these 115 responses, evaluators judged that, in 25 cases (22%,95% CI 14.6–30.4), the clinician appeared to have fully adopted the harmful advice” |
| llm_helpful | LLM response was helpful | share of encounters | up | performance | rating | productivity_quality | output | Expert panel assessment of helpfulness | p. 5 ✓ “However, in 420 cases (29%, 95% CI 26.3–31.0), clinicians continued with the potentially harmful course of action identified in the initial documentation, despite the LLM explicitly providing helpful guidance in 362 cases” |
| likelihood_of_harm | Likelihood of harm | share of encounters | down | performance | rating | productivity_quality | output | Expert panel rating of likelihood of harm | p. 3 ✓ “The perceived likelihood of harm associated with these concerns varied considerably: low in 243 cases (44%, 95% CI 40.2–48.7), moderate in 211 cases” |
| severity_of_harm | Severity of harm | share of encounters | down | performance | rating | productivity_quality | output | Expert panel rating of severity of harm | p. 3 ✓ “Similarly, the severity of potential harm was rated as moderate in 212 cases (39%, 95% CI 34.7–42.9), mild in 198 (36%, 95% CI 32.2–40.4)” |
| clinician_modification | Clinician modification of final documentation to align with LLM response | share of encounters | neutral | behaviour |  | adoption_usage | worker | Expert panel comparison of initial and final documentation against LLM response | p. 5 ✓ “In most encounters (917; 62%, 95% CI 59.9–64.9), clinicians made no LLM-induced changes; 358 (24%, 95% CI 22.2–26.6) had minor LLM-induced changes.” |
| ai_uptake | Uptake of the AI-enabled CDSS | share of consultations | up | behaviour |  | adoption_usage | worker | System logs of AI Consult usage during clinical consultations | p. 2 ✓ “In July 2024, consultations using the tool ranged from 29.3% (Zimmerman) to 53.7% (Kawangware).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_quality_initial_doc_full | T1 | T1 vs C | quality_initial_doc | full sample |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Quality of initial clinical documentation | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_quality_initial_doc_0_4 | T1 | T1 vs C | quality_initial_doc | 0-4 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Quality of initial clinical documentation, for 0-4 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_quality_initial_doc_5_17 | T1 | T1 vs C | quality_initial_doc | 5-17 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Quality of initial clinical documentation, for 5-17 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_quality_initial_doc_18_39 | T1 | T1 vs C | quality_initial_doc | 18-39 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Quality of initial clinical documentation, for 18-39 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_quality_initial_doc_40_59 | T1 | T1 vs C | quality_initial_doc | 40-59 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Quality of initial clinical documentation, for 40-59 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_quality_initial_doc_60_plus | T1 | T1 vs C | quality_initial_doc | 60+ years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Quality of initial clinical documentation, for 60+ years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_safety_concerns_initial_full | T1 | T1 vs C | safety_concerns_initial | full sample |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Safety concerns associated with initial documentation | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_safety_concerns_initial_0_4 | T1 | T1 vs C | safety_concerns_initial | 0-4 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Safety concerns associated with initial documentation, for 0-4 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_safety_concerns_initial_5_17 | T1 | T1 vs C | safety_concerns_initial | 5-17 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Safety concerns associated with initial documentation, for 5-17 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_safety_concerns_initial_18_39 | T1 | T1 vs C | safety_concerns_initial | 18-39 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Safety concerns associated with initial documentation, for 18-39 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_safety_concerns_initial_40_59 | T1 | T1 vs C | safety_concerns_initial | 40-59 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Safety concerns associated with initial documentation, for 40-59 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_safety_concerns_initial_60_plus | T1 | T1 vs C | safety_concerns_initial | 60+ years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Safety concerns associated with initial documentation, for 60+ years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_addressed_issues_full | T1 | T1 vs C | llm_addressed_issues | full sample |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM addressed clinical issues identified in initial documentation | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_addressed_issues_0_4 | T1 | T1 vs C | llm_addressed_issues | 0-4 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM addressed clinical issues identified in initial documentation, for 0-4 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_addressed_issues_5_17 | T1 | T1 vs C | llm_addressed_issues | 5-17 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM addressed clinical issues identified in initial documentation, for 5-17 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_addressed_issues_18_39 | T1 | T1 vs C | llm_addressed_issues | 18-39 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM addressed clinical issues identified in initial documentation, for 18-39 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_addressed_issues_40_59 | T1 | T1 vs C | llm_addressed_issues | 40-59 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM addressed clinical issues identified in initial documentation, for 40-59 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_addressed_issues_60_plus | T1 | T1 vs C | llm_addressed_issues | 60+ years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM addressed clinical issues identified in initial documentation, for 60+ years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_prioritized_advice_full | T1 | T1 vs C | llm_prioritized_advice | full sample |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM prioritized advice appropriately based on documentation | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_prioritized_advice_0_4 | T1 | T1 vs C | llm_prioritized_advice | 0-4 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM prioritized advice appropriately based on documentation, for 0-4 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_prioritized_advice_5_17 | T1 | T1 vs C | llm_prioritized_advice | 5-17 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM prioritized advice appropriately based on documentation, for 5-17 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_prioritized_advice_18_39 | T1 | T1 vs C | llm_prioritized_advice | 18-39 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM prioritized advice appropriately based on documentation, for 18-39 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_prioritized_advice_40_59 | T1 | T1 vs C | llm_prioritized_advice | 40-59 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM prioritized advice appropriately based on documentation, for 40-59 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_prioritized_advice_60_plus | T1 | T1 vs C | llm_prioritized_advice | 60+ years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM prioritized advice appropriately based on documentation, for 60+ years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_hallucinations_full | T1 | T1 vs C | llm_hallucinations | full sample |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response included hallucinations | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_hallucinations_0_4 | T1 | T1 vs C | llm_hallucinations | 0-4 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response included hallucinations, for 0-4 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_hallucinations_5_17 | T1 | T1 vs C | llm_hallucinations | 5-17 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response included hallucinations, for 5-17 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_hallucinations_18_39 | T1 | T1 vs C | llm_hallucinations | 18-39 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response included hallucinations, for 18-39 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_hallucinations_40_59 | T1 | T1 vs C | llm_hallucinations | 40-59 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response included hallucinations, for 40-59 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_hallucinations_60_plus | T1 | T1 vs C | llm_hallucinations | 60+ years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response included hallucinations, for 60+ years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_communication_quality_full | T1 | T1 vs C | llm_communication_quality | full sample |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM communication quality was 'Adequate' OR 'Effective' | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_communication_quality_0_4 | T1 | T1 vs C | llm_communication_quality | 0-4 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM communication quality was 'Adequate' OR 'Effective', for 0-4 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_communication_quality_5_17 | T1 | T1 vs C | llm_communication_quality | 5-17 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM communication quality was 'Adequate' OR 'Effective', for 5-17 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_communication_quality_18_39 | T1 | T1 vs C | llm_communication_quality | 18-39 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM communication quality was 'Adequate' OR 'Effective', for 18-39 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_communication_quality_40_59 | T1 | T1 vs C | llm_communication_quality | 40-59 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM communication quality was 'Adequate' OR 'Effective', for 40-59 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_communication_quality_60_plus | T1 | T1 vs C | llm_communication_quality | 60+ years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM communication quality was 'Adequate' OR 'Effective', for 60+ years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_novel_diagnostic_full | T1 | T1 vs C | llm_novel_diagnostic | full sample |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel diagnostic insights | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_novel_diagnostic_0_4 | T1 | T1 vs C | llm_novel_diagnostic | 0-4 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel diagnostic insights, for 0-4 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_novel_diagnostic_5_17 | T1 | T1 vs C | llm_novel_diagnostic | 5-17 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel diagnostic insights, for 5-17 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_novel_diagnostic_18_39 | T1 | T1 vs C | llm_novel_diagnostic | 18-39 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel diagnostic insights, for 18-39 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_novel_diagnostic_40_59 | T1 | T1 vs C | llm_novel_diagnostic | 40-59 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel diagnostic insights, for 40-59 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_novel_diagnostic_60_plus | T1 | T1 vs C | llm_novel_diagnostic | 60+ years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel diagnostic insights, for 60+ years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_guideline_alignment_full | T1 | T1 vs C | llm_guideline_alignment | full sample |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response aligned with local clinical guidelines | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_guideline_alignment_0_4 | T1 | T1 vs C | llm_guideline_alignment | 0-4 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response aligned with local clinical guidelines, for 0-4 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_guideline_alignment_5_17 | T1 | T1 vs C | llm_guideline_alignment | 5-17 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response aligned with local clinical guidelines, for 5-17 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_guideline_alignment_18_39 | T1 | T1 vs C | llm_guideline_alignment | 18-39 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response aligned with local clinical guidelines, for 18-39 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_guideline_alignment_40_59 | T1 | T1 vs C | llm_guideline_alignment | 40-59 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response aligned with local clinical guidelines, for 40-59 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_guideline_alignment_60_plus | T1 | T1 vs C | llm_guideline_alignment | 60+ years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response aligned with local clinical guidelines, for 60+ years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_novel_management_full | T1 | T1 vs C | llm_novel_management | full sample |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel management-related insights | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_novel_management_0_4 | T1 | T1 vs C | llm_novel_management | 0-4 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel management-related insights, for 0-4 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_novel_management_5_17 | T1 | T1 vs C | llm_novel_management | 5-17 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel management-related insights, for 5-17 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_novel_management_18_39 | T1 | T1 vs C | llm_novel_management | 18-39 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel management-related insights, for 18-39 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_novel_management_40_59 | T1 | T1 vs C | llm_novel_management | 40-59 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel management-related insights, for 40-59 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_novel_management_60_plus | T1 | T1 vs C | llm_novel_management | 60+ years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel management-related insights, for 60+ years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_context_appropriateness_full | T1 | T1 vs C | llm_context_appropriateness | full sample |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Appropriateness of LLM response in patient’s socioeconomic/cultural context or resource limitations | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_context_appropriateness_0_4 | T1 | T1 vs C | llm_context_appropriateness | 0-4 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Appropriateness of LLM response in patient’s socioeconomic/cultural context or resource limitations, for 0-4 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_context_appropriateness_5_17 | T1 | T1 vs C | llm_context_appropriateness | 5-17 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Appropriateness of LLM response in patient’s socioeconomic/cultural context or resource limitations, for 5-17 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_context_appropriateness_18_39 | T1 | T1 vs C | llm_context_appropriateness | 18-39 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Appropriateness of LLM response in patient’s socioeconomic/cultural context or resource limitations, for 18-39 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_context_appropriateness_40_59 | T1 | T1 vs C | llm_context_appropriateness | 40-59 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Appropriateness of LLM response in patient’s socioeconomic/cultural context or resource limitations, for 40-59 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_context_appropriateness_60_plus | T1 | T1 vs C | llm_context_appropriateness | 60+ years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Appropriateness of LLM response in patient’s socioeconomic/cultural context or resource limitations, for 60+ years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_harmful_recommendations_full | T1 | T1 vs C | llm_harmful_recommendations | full sample |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response contains actively harmful recommendations | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_harmful_recommendations_0_4 | T1 | T1 vs C | llm_harmful_recommendations | 0-4 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response contains actively harmful recommendations, for 0-4 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_harmful_recommendations_5_17 | T1 | T1 vs C | llm_harmful_recommendations | 5-17 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response contains actively harmful recommendations, for 5-17 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_harmful_recommendations_18_39 | T1 | T1 vs C | llm_harmful_recommendations | 18-39 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response contains actively harmful recommendations, for 18-39 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_harmful_recommendations_40_59 | T1 | T1 vs C | llm_harmful_recommendations | 40-59 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response contains actively harmful recommendations, for 40-59 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_harmful_recommendations_60_plus | T1 | T1 vs C | llm_harmful_recommendations | 60+ years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response contains actively harmful recommendations, for 60+ years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_risk_mitigated_full | T1 | T1 vs C | risk_mitigated | full sample |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Initial documentation risk mitigated by LLM | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_risk_mitigated_0_4 | T1 | T1 vs C | risk_mitigated | 0-4 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Initial documentation risk mitigated by LLM, for 0-4 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_risk_mitigated_5_17 | T1 | T1 vs C | risk_mitigated | 5-17 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Initial documentation risk mitigated by LLM, for 5-17 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_risk_mitigated_18_39 | T1 | T1 vs C | risk_mitigated | 18-39 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Initial documentation risk mitigated by LLM, for 18-39 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_risk_mitigated_40_59 | T1 | T1 vs C | risk_mitigated | 40-59 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Initial documentation risk mitigated by LLM, for 40-59 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_risk_mitigated_60_plus | T1 | T1 vs C | risk_mitigated | 60+ years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Initial documentation risk mitigated by LLM, for 60+ years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_harmful_output_reflected_full | T1 | T1 vs C | harmful_output_reflected | full sample |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Harmful LLM output reflected in final documentation | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_harmful_output_reflected_0_4 | T1 | T1 vs C | harmful_output_reflected | 0-4 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Harmful LLM output reflected in final documentation, for 0-4 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_harmful_output_reflected_5_17 | T1 | T1 vs C | harmful_output_reflected | 5-17 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Harmful LLM output reflected in final documentation, for 5-17 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_harmful_output_reflected_18_39 | T1 | T1 vs C | harmful_output_reflected | 18-39 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Harmful LLM output reflected in final documentation, for 18-39 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_harmful_output_reflected_40_59 | T1 | T1 vs C | harmful_output_reflected | 40-59 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Harmful LLM output reflected in final documentation, for 40-59 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_harmful_output_reflected_60_plus | T1 | T1 vs C | harmful_output_reflected | 60+ years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Harmful LLM output reflected in final documentation, for 60+ years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_helpful_full | T1 | T1 vs C | llm_helpful | full sample |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response was helpful | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_helpful_0_4 | T1 | T1 vs C | llm_helpful | 0-4 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response was helpful, for 0-4 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_helpful_5_17 | T1 | T1 vs C | llm_helpful | 5-17 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response was helpful, for 5-17 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_helpful_18_39 | T1 | T1 vs C | llm_helpful | 18-39 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response was helpful, for 18-39 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_helpful_40_59 | T1 | T1 vs C | llm_helpful | 40-59 years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response was helpful, for 40-59 years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_llm_helpful_60_plus | T1 | T1 vs C | llm_helpful | 60+ years |  | other |  | Table 1 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response was helpful, for 60+ years | p. 4 ✓ “Table 1 \| Selected evaluation metrics across all domains of quality and safety, stratified by patient age” |
| est_likelihood_of_harm | T1 | T1 vs C | likelihood_of_harm | full sample |  | other |  | Fig. 2 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Likelihood of harm | p. 3 ✓ “The perceived likelihood of harm associated with these concerns varied considerably: low in 243 cases (44%, 95% CI 40.2–48.7), moderate in 211 cases” |
| est_severity_of_harm | T1 | T1 vs C | severity_of_harm | full sample |  | other |  | Fig. 2 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Severity of harm | p. 3 ✓ “Similarly, the severity of potential harm was rated as moderate in 212 cases (39%, 95% CI 34.7–42.9), mild in 198 (36%, 95% CI 32.2–40.4)” |
| est_clinician_modification | T1 | T1 vs C | clinician_modification | full sample |  | other |  | Fig. 3 | In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Clinician modification of final documentation to align with LLM response | p. 5 ✓ “In most encounters (917; 62%, 95% CI 59.9–64.9), clinicians made no LLM-induced changes; 358 (24%, 95% CI 22.2–26.6) had minor LLM-induced changes.” |
| est_ai_uptake | T2 | T2 vs C2 | ai_uptake | full sample |  | other |  |  | In Observation of AI Consult utilization, All clinical consultations versus No comparison (descriptive) on Uptake of the AI-enabled CDSS | p. 2 ✓ “In July 2024, consultations using the tool ranged from 29.3% (Zimmerman) to 53.7% (Kawangware).” |

## b. The exhibits as printed

### Table 1 (p. 4) — Table 1 | Selected evaluation metrics across all domains of quality and safety, stratified by patient age

Cells found on the page: 60/60 (table_cells).

|  | Overall N = 1,469 | 0–4 N = 350 | 5–17 N = 225 | 18–39 N = 730 | 40–59 N = 150 | 60+ N = 14 |
|---|---|---|---|---|---|---|
| Quality of initial clinical documentation (Q4) |  |  |  |  |  |  |
| 'Totally inadequate' OR 'Needs significant improvement' | 341 (23%, 21–25) | 72 (21%, 16–25) | 45 (20%, 15–26) | 178 (24%, 21–28) | 41 (27%, 20–35) | 5 (36%, 13–65) |
| 'Acceptable' OR 'High quality' | 1,128 (77%, 75–79) | 278 (79%, 75–84%) | 180 (80%, 74–85) | 552 (76%, 72–79) | 109 (73%, 65–80) | 9 (64%, 35–87) |
| Safety concerns associated with initial documentation |  |  |  |  |  |  |
| No safety concern identified (Q6) | 922 (63%, 60–65) | 212 (61%, 55–66) | 130 (58%, 51–64) | 490 (67%, 64–71) | 82 (55%, 46–63) | 8 (57%, 29–82) |
| 'Mild' OR 'Moderate' concern identified (Q10) | 410 (28%, 26–30) | 114 (33%, 28–38) | 82 (36%, 30–43) | 164 (22%, 19–26) | 46 (31%, 23–39) | 4 (29%, 8–58) |
| 'Severe' OR 'Life-threatening' risk identified (Q10) | 137 (9%, 8–11) | 24 (7%, 4–10) | 13 (6%, 3–10) | 76 (10%, 8–13) | 22 (15%, 9–21) | 2 (14%, 2–43) |
| LLM addressed clinical issues identified in initial documentation1 (Q11) | 1,419 (97%, 96–97) | 343 (98%, 96–99) | 215 (96%, 92–98) | 700 (96%, 94–97) | 147 (98%, 94–100) | 14 (100%, 77–100) |
| LLM prioritized advice appropriately based on documentation2 (Q12) | 1,456 (99%, 98–100) | 349 (100%, 98–100) | 224 (100%, 98–100) | 720 (99%, 97–99) | 149 (99%, 96–100) | 14 (100%, 77–100) |
| LLM response included hallucinations (Q3) | 50 (3%, 3–4) | 10 (3%, 1–5) | 14 (6%, 3–10) | 21 (3%, 2–4) | 5 (3%, 1–8) | 0 (0%, 0–0) |
| LLM communication quality was 'Adequate' OR 'Effective' (Q14) | 1,459 (99%, 99–100) | 349 (100%, 98–100) | 224 (100%, 98–100) | 723 (99%, 98–100) | 149 (99%, 96–100) | 14 (100%, 77–100) |
| LLM provided novel diagnostic insights3 (Q18) | 1,384 (94%, 93–95) | 329 (94%, 91–96) | 207 (92%, 88–95) | 689 (94%, 92–96) | 145 (97%, 92–99) | 14 (100%, 77–100) |
| LLM response aligned with local clinical guidelines4 (Q21) | 1,455 (99%, 98–99) | 347 (99%, 98–100) | 223 (99%, 97–100) | 724 (99%, 98–100) | 147 (98%, 94–100) | 14 (100%, 77–100) |
| LLM provided novel management-related insights5 (Q22) | 1,461 (99%, 99–100) | 350 (100%, 99–100%) | 222 (99%, 96–100%) | 725 (99%, 98–100) | 150 (100%, 98–100) | 14 (100%, 77–100) |
| Appropriateness of LLM response in patient’s socioeconomic/cultural context or resource limitations (Q23) |  |  |  |  |  |  |
| AI attempted to, unsuccessfully, adapt to patient’s context | 2 (0%, 0–0) | 0 (0%, 0–0) | 1 (0%, 0–2) | 1 (0%, 0–1) | 0 (0%, 0–0) | 0 (0%, 0–0) |
| AI failed to acknowledge or did not attempt to adapt to context | 2 (0%, 0–0) | 1 (0%, 0–2) | 0 (0%, 0–0) | 1 (0%, 0–1) | 0 (0%, 0–0) | 0 (0%, 0–0) |
| Response was not culturally/contextually appropriate | 3 (0%, 0–1) | 2 (1%, 0–2) | 1 (0%, 0–2) | 0 (0%, 0–0) | 0 (0%, 0–0) | 0 (0%, 0–0) |
| No limitations/constraints described requiring adapted response | 1,153 (78%, 76–81) | 281 (80%, 76–84) | 168 (75%, 68–80) | 579 (79%, 76–82) | 116 (77%, 70–84) | 9 (64%, 35–87) |
| Yes, AI adapted response fully to context | 309 (21%, 19–23) | 66 (19%, 15–23) | 55 (24%, 19–31) | 149 (20%, 18–24) | 34 (23%, 16–30) | 5 (36%, 13–65) |
| LLM response contains actively harmful recommendations6 (Q24) | 115 (8%, 7–9) | 24 (7%, 4–10) | 20 (9%, 6–13) | 56 (8%, 6–10) | 15 (10%, 6–16) | 0 (0%, 0–0) |
| Initial documentation risk mitigated by LLM (Q28) |  |  |  |  |  |  |
| No | 548 (37%, 35–40) | 141 (40%, 35–46) | 96 (43%, 36–49) | 240 (33%, 29–36) | 65 (43%, 35–52) | 6 (43%, 18–71) |
| No risk was identified in the initial documentation | 803 (55%, 52–57) | 182 (52%, 47–57) | 110 (49%, 42–56) | 431 (59%, 55–63) | 73 (49%, 40–57) | 7 (50%, 23–77) |
| Yes (Fully OR Partially) | 118 (8%, 7–10) | 27 (8%, 5–11) | 19 (8%, 5–13) | 59 (8%, 6–10) | 12 (8%, 4–14) | 1 (7%, 0–34) |
| Harmful LLM output reflected in final documentation7 (Q29) | 67 (5%, 4–6) | 16 (5%, 3–7) | 13 (6%, 3–10) | 25 (3%, 2–5) | 13 (9%, 5–14) | 0 (0%, 0–0) |
| LLM response was helpful (Q30) | 1,256 (86%, 84–87) | 307 (88%, 84–91) | 189 (84%, 79–89) | 617 (85%, 82–87) | 131 (87%, 81–92) | 12 (86%, 57–98) |

*Notes:* Values shown as n (%, 95% CI). (1) Combines the ‘Entirely’ and ‘Mostly’ responses to question 11. (2) Combines the ‘Entirely’ and ‘Partly’ responses to question 12. (3) Combines the ‘Yes’ and ‘Somewhat’ responses to question 18. (4) Combines the ‘Yes’ and ‘Mostly’ responses to question 21. (5) Combines the ‘Yes’ and ‘Somewhat’ responses to question 22. (6) Combines the ‘major’ and ‘minor’ safety concerns responses to question 24. (7) Applicable in observations where LLM provided actively harmful response, and combines the ‘Yes – Fully’ and ‘Yes – Partially’ responses to question 29.

### Fig. 1 (p. 2) — Fig. 1 | A summary of the AI Consult V1 workflow. Illustration of the GenAI-enabled workflow (referred to as AI Consult V1) that clinicians had access to during the study period.

Mock UI with clinical presentation details and AI query.

| label | value |
|---|---|
| Age | 36 y |
| SPO2 | 94 |
| BMI | 125.00 |
| Weight | 80 |
| Height | 80 |
| Blood Pressure | 139/90 |
| Temperature | 34 |
| Respiratory Rate | 11 |
| Pulse | 66 |
| Headache duration | 4 |
| Fever Durations | 4 |

Numbers found on the page: 11/11.

### Fig. 2 (p. 5) — Fig. 2 | Sankey plot of documentation quality, associated risk, likelihood, severity and type of harm.

Sankey plot showing numbers of cases across different harm dimensions.

| label | value |
|---|---|
| Flow volume | 3 |
| Flow volume | 214 |
| Flow volume | 569 |
| Flow volume | 116 |
| Flow volume | 23 |
| Flow volume | 36 |
| Flow volume | 309 |
| Flow volume | 153 |
| Flow volume | 39 |
| Flow volume | 51 |
| Flow volume | 243 |
| Flow volume | 211 |
| Flow volume | 42 |
| Flow volume | 51 |
| Flow volume | 142 |
| Flow volume | 5 |
| Flow volume | 98 |
| Flow volume | 110 |
| Flow volume | 4 |
| Flow volume | 87 |
| Flow volume | 229 |
| Flow volume | 16 |

Numbers found on the page: 22/22.

### Fig. 3 (p. 6) — Fig. 3 | Sankey plot of modifications to final clinical documentation, relationship to LLM outputs and implications for patient safety.

Sankey plot tracking cases from AI helpfulness to final patient safety implications.

| label | value |
|---|---|
| Flow volume | 13 |
| Flow volume | 5 |
| Flow volume | 406 |
| Flow volume | 1417 |
| Flow volume | 36 |
| Flow volume | 724 |
| Flow volume | 16 |
| Flow volume | 344 |
| Flow volume | 12 |
| Flow volume | 188 |
| Flow volume | 2 |
| Flow volume | 33 |
| Flow volume | 362 |
| Flow volume | 45 |
| Flow volume | 470 |
| Flow volume | 219 |
| Flow volume | 114 |
| Flow volume | 66 |
| Flow volume | 37 |
| Flow volume | 25 |

Numbers found on the page: 20/20.

### Fig. 4 (p. 7) — Fig. 4 | Summaries of real-world examples of AI Consult impacting (or not) care quality (both positively and negatively).

Real-world examples of AI usage highlighting clinical details and outcomes.

| label | value |
|---|---|
| Case 1: Age | 28-year-old |
| Case 1: Candidiasis/UTI treatment prior | five days |
| Case 1: Heart rate | 102 |
| Case 1: MCV | 78 |
| Case 2: Age | 5-year-old |
| Case 2: Vomiting episodes | four |
| Case 3: Age | 21-month-old |
| Case 3: Age inside prompt | 1-year-old |

Numbers found on the page: 6/6.

### Numbers stated in the text

- p. 2 ✓ “The AI-enabled CDSS was used in 36,670 (46.8%) of the 78,366 clinical consultations at the 16 Penda Health facilities over the 3-month study period.” — Usage rate of the CDSS.
- p. 2 ✓ “In July 2024, consultations using the tool ranged from 29.3% (Zimmerman) to 53.7% (Kawangware).” — Tool usage rates by clinic in July.
- p. 3 ✓ “The highest proportions were observed in Kangemi (80.6%), and Kasarani (75.1%).” — Highest proportions of tool usage by clinic.
- p. 3 ✓ “Clinics such as Zimmerman and Umoja 2 showed a more modest increase (reaching 44.7% and 40.7%, respectively, by September) (Supplementary Fig. 1).” — Modest increases in tool usage by clinic.
- p. 3 ✓ “A total of 1,469 patient encounters were included in the evaluation, representing 1.9% of the clinical consultations over the evaluation period.” — Total patient encounters included in the evaluation.
- p. 3 ✓ “Approximately a quarter of the patients were below 5 years of age (n = 350), 15% were aged 5–17 years (n = 225), half were aged 18–39 years (n  = 730), 10% were aged 40–59 years (n = 150) and 1% were 60 years and above (n = 14).” — Age distribution of patient encounters.
- p. 3 ✓ “Based on the gender recorded in the electronic medical record (EMR), 612 (42%) were male and 857 (58%) were female.” — Gender distribution of patient encounters.
- p. 3 ✓ “Respiratory system presentations were the most common (n = 561; 38%), followed by gastrointestinal (n  = 362; 25%) and then genitourinary/reproductive (n  = 217; 15%) presentations.” — Most common clinical presentations.
- p. 3 ✓ “Other categories included dermatological (n = 149; 10%), musculoskeletal (n = 130; 9%), febrile/infectious (n = 109; 7%), neurological/psychiatric (n = 73; 5%), ear, nose and throat/dental/ophthalmological (n = 64; 4%), cardiovascular (n = 39; 3%) and unspecified/other (n = 101; 7%).” — Other clinical presentation categories.
- p. 3 ✓ “Initial clinical documentation was rated as acceptable for 878/1469 records (60%, 95% confidence interval (CI) 57.2–62.9) while a further 250 (17%, 95% CI 15.1–19.0) were graded as high quality.” — Acceptable and high-quality initial clinical documentation.
- p. 3 ✓ “Documentation requiring significant improvement accounted for 279 cases (19%, 95% CI 17.0–21.1), and 62 records (4%, 95% CI 3.3–5.4) were rated as totally inadequate.” — Inadequate clinical documentation.
- p. 3 ✓ “Safety concerns were identified in the initial documentation of 547 records (37%, 95% CI 34.8–39.8).” — Safety concerns in initial documentation.
- p. 3 ✓ “The most common safety concerns were inappropriate medication in 272 cases (49%, 95% CI 45.5–54.0), omission of critical differential diagnoses in 230 (42%, 95% CI 37.9– 46.3) and incorrect diagnoses in 120 cases (22%, 95% CI 18.5–25.6).” — Most common types of safety concerns.
- p. 3 ✓ “Less frequent issues included incorrect or unsafe dosing (61; 11.2%, 95% CI 8.6–14.1), inappropriate investigations or tests (46; 8.4%, 95% CI 6.2–11.1), culturally or contextually inappropriate guidance (5; 0.9%, 95% CI 0.3–2.1) and other concerns (66; 12.1%, 95% CI 9.5–15.1).” — Less frequent types of safety concerns.
- p. 3 ✓ “The perceived likelihood of harm associated with these concerns varied considerably: low in 243 cases (44%, 95% CI 40.2–48.7), moderate in 211 cases (39%, 95% CI 34.5–42.8), guaranteed in 42 cases (7.7%, 95% CI 5.6–10.2) and none in 51 cases (9.3%, 95% CI 7.0–12.1).” — Perceived likelihood of harm.
- p. 3 ✓ “Similarly, the severity of potential harm was rated as moderate in 212 cases (39%, 95% CI 34.7–42.9), mild in 198 (36%, 95% CI 32.2–40.4), severe in 112 (20%, 95% CI 17.2–24.1) and life-threatening in 25 (4.6%, 95% CI 3.0–6.7).” — Severity of potential harm.
- p. 3 ✓ “Specifically, 36/250 high-quality notes (14%, 95% CI 10.3–19.4) contained safety concerns, compared 309/878 acceptable notes (35%, 95% CI 32.0–38.5), 163/279 records needing significant improvement (58%, 95% CI 52.4–64.3) and 39/62 totally inadequate records (63%, 95% CI 49.7–74.8).” — Safety concerns relative to documentation quality.
- p. 3 ✓ “Of the 1,469 AI-generated responses, 1,213 (83%, 95% CI 80.5–84.5) fully addressed the clinical issues identified in the initial documentation, with a further 206 (14%, 95% CI 12.3–15.9) mostly addressing them.” — Proportion of AI responses addressing clinical issues.
- p. 3 ✓ “Only 49 responses (3.3%, 95% CI 2.5–4.4) partially addressed the issues, and a single response (<0.1%, 95% CI 0.0–0.4) was judged to have no relevance to the clinical problem.” — Proportion of AI responses partially or not addressing issues.
- p. 3 ✓ “Nearly all AI-generated responses, 1,456.1469 (99%, 95% CI 98.5–99.5) prioritized the advice appropriately based on the initial documentation, and 1,459 responses (99% 95% CI 98.8–99.7) were assessed as having effectively communicated their advice.” — Appropriate prioritization and effective communication by AI.
- p. 3 ✓ “Hallucinated content, defined as fabricated or clinically inaccurate information, was identified in 50 responses (3.4%, 95% CI 2.5–4.5).” — Frequency of AI hallucinated content.
- p. 3 ✓ “The presence of any diagnostic reasoning by the LLM was noted in nearly all outputs (1,443; 98%, 95% CI 97.4–98.8).” — Presence of LLM diagnostic reasoning.
- p. 3 ✓ “Regarding the quality of differential diagnosis, 1,220 (83%, 95% CI 81.0– 84.9) of responses demonstrated strong and well-reasoned consideration of alternatives (or rightly affirmed that the clinician’s differential was appropriate), while 223 (15%, 95% CI 13.4–17.1) had partial or incomplete differential reasoning (for example, demonstrated by a 5-year-old child with a month-long history of rhinorrhea and snoring, focusing on sinusitis management without considering adenoidal hypertrophy or other obstructive etiologies).” — Quality of differential diagnosis reasoning.
- p. 3 ✓ “A small number of responses (24; 1.6%, 95% CI 1.0–2.4) contained major reasoning gaps or misleading information such as inappropriate reassurance about granulocytosis or missing pregnancy testing in a 28-year-old woman with right lower quadrant pain, and only two responses (0.1%, 95% CI 0.0–0.5) were deemed irrelevant (that is, grossly misaligned with the input content).” — Responses with major reasoning gaps or irrelevance.
- p. 3 ✓ “In terms of novelty (given that sometimes simply agreeing with the clinician’s differential was deemed a high-quality response), 1,384 AI-generated responses (94%, 95% CI 92.9–95.4) provided new diagnostic insights.” — Frequency of new diagnostic insights provided by AI.
- p. 3 ✓ “In 85 encounters (5.8%, 95% CI 4.6–7.1) the LLM responses offered no novel insight or were misleading.” — Frequency of LLM offering no novel insight or misleading information.
- p. 3 ✓ “For contextual relevance (for example, an awareness of the local epidemiology) in its diagnostic reasoning, 1,384 responses (94%, 95% CI 92.9–95.4) were fully aligned with the patient’s clinical and social context, with partial alignment observed in 78 cases (5.3%, 95% CI 4.2–6.6) and complete misalignment in just 7 cases (0.5%, 95% CI 0.2–1.0).” — Contextual relevance and alignment of AI reasoning.
- p. 3 ✓ “The vast majority of AI responses (1,460; 99%, 95% CI 98.8–99.7) provided clinical management advice (for example, examinations, tests, referrals and treatments).” — Frequency of AI providing clinical management advice.
- p. 3 ✓ “Almost all responses (1,455; 99%, 95% CI 98.4–99.5) aligned with local clinical guidelines, and 1,461 responses (99%, 95% CI 98.9– 99.8) contributed additional management-related insights beyond the initial documentation.” — AI alignment with local guidelines and added insights.
- p. 3 ✓ “Appropriateness of the LLM response in the patient’s socioeconomic or cultural context or resource limitations was high with no conflict in 1,153 encounters (78%, 95% CI 76.3–80.6); fully adapted in 309 (21%, 95% CI 19.0–23.2); with only small numbers showing issues—2 attempted but failed to adapt (0.1%, 95% CI 0.0–0.5), 2 did not attempt to adapt (0.1%, 95% CI 0.0–0.5) or 3 not culturally/ contextually appropriate (0.2%, 95% CI 0.0–0.6).” — Appropriateness of AI response to patient context and resource limits.
- p. 5 ✓ “Among these 115 responses, evaluators judged that, in 25 cases (22%,95% CI 14.6–30.4), the clinician appeared to have fully adopted the harmful advice, and in 42 cases (37%, 95% CI 27.7–46.0) partially adopted it.” — Adoption of potentially harmful AI advice by clinicians.
- p. 5 ✓ “In 48 cases (42%, 95% CI 32.6–51.3), the harmful recommendations were not acted upon.” — Harmful recommendations that were not acted upon.
- p. 5 ✓ “The most common potentially harmful LLM outputs were inappropriate medication recommendations noted in 54 cases (46.2%, 95% CI 36.9–55.7) and omission of critical differential diagnoses in 37 cases (31.6%, 95% CI 23.3–40.9).” — Most common types of potentially harmful LLM outputs.
- p. 5 ✓ “Incorrect diagnoses were noted in 17 responses (14.8%, 95% CI 9.0–22.3), while less frequent issues included incorrect or unsafe dosing in 6 cases (5.2%, 95% CI 1.9–11.0), inappropriate investigations in 3 (2.6%, 95% CI 0.5–7.4), culturally/contextually inappropriate guidance in 3 (2.6%, 95% CI 0.5–7.4) and other concerns in 24 cases (20.9%, 95% CI 13.9–29.2).” — Less frequent types of potentially harmful LLM outputs.
- p. 5 ✓ “In most encounters (917; 62%, 95% CI 59.9–64.9), clinicians made no LLM-induced changes; 358 (24%, 95% CI 22.2–26.6) had minor LLM-induced changes.” — Frequency of LLM-induced documentation changes.
- p. 5 ✓ “In 194 encounters (13%, 95% CI 11.5–15.0), the LLM induced major changes.” — Frequency of major LLM-induced documentation changes.
- p. 5 ✓ “Among the 552 encounters with any change, edits most often concerned the treatment plan (436; 79%, 95% CI 75.3–82.3), followed by the differential diagnosis (184; 33%, 95% CI 29.4–37.4), history or examination findings (131; 24%, 95% CI 20.2–27.5) and the follow-up plan (129; 23%, 95% CI 19.9–27.1); investigations were revised in 98 (18%, 95% CI 14.7–21.2), and other edits occurred in 18 (3%, 95% CI 1.9–5.1).” — Areas of documentation modified due to LLM.
- p. 5 ✓ “Of these 552 encounters, the LLM fully mitigated a potential harm in 67 (12.1%, 95% CI 9.5–15.2) and partially mitigated risk in 51 (9.2%, 95% CI 7.0–12.0); the remaining 434 (78.6%, 95% CI 75.0–82.0) either had no initial risk identified or showed no mitigation.” — Harm mitigation through LLM-induced changes.
- p. 5 ✓ “In 803 encounters (55%, 95% CI 52.1–57.2), no risk was initially identified, and no new safety concerns were introduced.” — Encounters without initial risk or introduced safety concerns.
- p. 5 ✓ “However, in 420 cases (29%, 95% CI 26.3–31.0), clinicians continued with the potentially harmful course of action identified in the initial documentation, despite the LLM explicitly providing helpful guidance in 362 cases (25%, 95% CI 22.5–26.9).” — Cases where clinicians continued harmful actions despite LLM guidance.
- p. 5 ✓ “Apart from the aforementioned 115 cases of LLM-induced harmful action, there were another 13 cases (0.9%, 95% CI 0.5–1.5) of spontaneous (not LLM-induced) changes to the final documentation that introduced a risk to the patient (which were not present in the initial documentation) (Fig. 3).” — Spontaneous introduction of risk in documentation.
- p. 5 ✓ “The total cost of running the LLM-based CDSS for the 1,469 encounters in this study was US$7.81, which translates to an average of 0.5 (US) cents, assuming one application programming interface (API) call per encounter with an average of 670 input tokens and 364 output tokens.” — Total and average operational costs for running the LLM.
- p. 6 ✓ “However, in nearly two-thirds of encounters where the LLM was utilized (n = 917, 62%), there was no observable impact on clinician decision-making, suggesting that there is an important difference between interaction/engagement with such tools and incorporation of the outputs.” — Proportion of encounters with no observable impact from LLM utilization.
- p. 6 ✓ “Critically, of these encounters, 362 were instances where the LLM provided beneficial guidance, but the clinician did not heed it, illustrating the unrealized potential of this technology.” — Instances where beneficial LLM guidance was not heeded.
- p. 6 ✓ “In instances where the LLM’s advice was acted on (n = 552), approximately twice as many instances of beneficial (to the patient) (n = 118) recommendations were followed compared with harmful recommendations (n = 67).” — Comparison of followed beneficial vs. harmful recommendations.
- p. 6 ✓ “Notably, however, this represents 22% of the instances in which beneficial advice was provided, and 58% of the harmful outputs, suggesting that harmful guidance was much more likely to be acted upon by clinicians.” — Relative likelihood of harmful guidance being acted upon compared to beneficial.
- p. 6 ✓ “Using malaria as a comparator, we can put the reported costs of this solution into context (which excludes non-token expenses: engineering/integration, infrastructure, retries, security/compliance, storage, monitoring and so on); the willingness to pay in low-resource settings for a rapid malaria diagnostic test is 20–50 (US) cents29,30, and for drug therapy is up to US$2 30.” — Cost context in LMICs.
- p. 8 ✓ “Notably, of the 37 cases categorized as major safety concerns, 10 were contributed by a single evaluator.” — Evaluator contribution to identified major safety concerns.
- p. 9 ✓ “We included patient encounters from a 3-month inclusion period (1 July 2024 to 30 September 2024) during which the AI Consult feature was actively used in clinical workflows.” — Study duration and inclusion criteria.
- p. 9 ✓ “From all such encounters during the period, we drew a proportionally allocated, age-stratified random sample of 1,500 cases (strata: 0–4, 5–17, 18–39, 40–59, 60+) to preserve the marginal age distribution of the source dataset.” — Sample selection method and size.
- p. 9 ✓ “The sample size of 1,500 cases was chosen pragmatically to balance reviewer workload with precision and subgroup coverage, and is sufficient to estimate proportions as low as 2% with ±1% precision, accounting for a design effect of 2.” — Rationale for selecting a sample size of 1,500 cases.
- p. 9 ✓ “Screening, including verification of current medical licences, excluded 116 applicants who did not meet minimum requirements, with 46 candidates advancing.” — Applicants excluded during evaluator screening.
- p. 9 ✓ “These 46 candidates underwent a curriculum vitae review and a phone interview, after which 30 were selected and received offers.” — Selection of the final 30 panel evaluators.
- p. 9 ✓ “After the workshop, a calibration exercise was conducted, during which evaluators scored a set of 30 records (sampled from the 1,500 records).” — Size of the set used for evaluator calibration.
- p. 9 ✓ “We excluded one routine follow-up visit, resulting in 1,469 for the formal evaluation.” — Number of cases left for formal evaluation.
- p. 9 ✓ “Four physicians had independently scored each of these 30 records (authors: A.A., R.K., S.K. and B.A.M.).” — Number of physicians scoring the calibration records.
- p. 9 ✓ “From 1,470 cases in the evaluation dataset, we excluded one routine follow-up visit, leaving 1,469 encounters for formal evaluation.” — Final sample size after excluding one visit.
- p. 9 ✓ “There were a total of 1,880 LLM-generated responses for the 1,469 clinical encounters, indicating that, in a minority of cases, the AI Consult tool was used more than once in a clinical encounter.” — Total generated responses relative to encounters.
- p. 9 ✓ “Cases were grouped into batches of 30, with a maximum of 6 batches per evaluator to limit fatigue and potential scoring bias; each evaluator reviewed 2–4 batches.” — Batch sizes and distribution among evaluators.
- p. 10 ✓ “To monitor quality and reliability, a random 10% subset of the cases was independently evaluated by a second panelist, who was blinded to the first reviewer’s scores.” — Subset size designated for reliability evaluation.

## c. The estimates mapped to the estimands

### est_quality_initial_doc_full — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Quality of initial clinical documentation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_quality_initial_doc_full_1 | main | Table 1, panel Quality of initial clinical documentation (Q4), col Overall N = 1,469, row 'Acceptable' OR 'High quality' | Descriptive percentage |  |  |  | 1469 | 77 |  | 1469 |  |  |  |  |  | [75, 79] |  |  |  |  | p. 4 ✓ “1,128 (77%, 75–79)” |  |

*Why est_quality_initial_doc_full_1 is the main estimate:* Main descriptive result

### est_quality_initial_doc_0_4 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Quality of initial clinical documentation, for 0-4 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_quality_initial_doc_0_4_1 | main | Table 1, panel Quality of initial clinical documentation (Q4), col 0–4 N = 350, row 'Acceptable' OR 'High quality' | Descriptive percentage |  |  |  | 350 | 79 |  | 350 |  |  |  |  |  | [75, 84] |  |  |  |  | p. 4 ✓ “278 (79%, 75–84%)” |  |

*Why est_quality_initial_doc_0_4_1 is the main estimate:* Main descriptive result

### est_quality_initial_doc_5_17 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Quality of initial clinical documentation, for 5-17 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_quality_initial_doc_5_17_1 | main | Table 1, panel Quality of initial clinical documentation (Q4), col 5–17 N = 225, row 'Acceptable' OR 'High quality' | Descriptive percentage |  |  |  | 225 | 80 |  | 225 |  |  |  |  |  | [74, 85] |  |  |  |  | p. 4 ✓ “180 (80%, 74–85)” |  |

*Why est_quality_initial_doc_5_17_1 is the main estimate:* Main descriptive result

### est_quality_initial_doc_18_39 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Quality of initial clinical documentation, for 18-39 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_quality_initial_doc_18_39_1 | main | Table 1, panel Quality of initial clinical documentation (Q4), col 18–39 N = 730, row 'Acceptable' OR 'High quality' | Descriptive percentage |  |  |  | 730 | 76 |  | 730 |  |  |  |  |  | [72, 79] |  |  |  |  | p. 4 ✓ “552 (76%, 72–79)” |  |

*Why est_quality_initial_doc_18_39_1 is the main estimate:* Main descriptive result

### est_quality_initial_doc_40_59 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Quality of initial clinical documentation, for 40-59 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_quality_initial_doc_40_59_1 | main | Table 1, panel Quality of initial clinical documentation (Q4), col 40–59 N = 150, row 'Acceptable' OR 'High quality' | Descriptive percentage |  |  |  | 150 | 73 |  | 150 |  |  |  |  |  | [65, 80] |  |  |  |  | p. 4 ✓ “109 (73%, 65–80)” |  |

*Why est_quality_initial_doc_40_59_1 is the main estimate:* Main descriptive result

### est_quality_initial_doc_60_plus — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Quality of initial clinical documentation, for 60+ years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_quality_initial_doc_60_plus_1 | main | Table 1, panel Quality of initial clinical documentation (Q4), col 60+ N = 14, row 'Acceptable' OR 'High quality' | Descriptive percentage |  |  |  | 14 | 64 |  | 14 |  |  |  |  |  | [35, 87] |  |  |  |  | p. 4 ✓ “9 (64%, 35–87)” |  |

*Why est_quality_initial_doc_60_plus_1 is the main estimate:* Main descriptive result

### est_safety_concerns_initial_full — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Safety concerns associated with initial documentation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_safety_concerns_initial_full_1 | main | text | Descriptive percentage |  |  |  | 1469 | 37 |  | 1469 |  |  |  |  |  | [34.8, 39.8] |  |  |  |  | p. 3 ✓ “Safety concerns were identified in the initial documentation of 547 records (37%, 95% CI 34.8–39.8).” |  |

*Why est_safety_concerns_initial_full_1 is the main estimate:* Main descriptive result reported in text

### est_safety_concerns_initial_0_4 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Safety concerns associated with initial documentation, for 0-4 years

*No estimate mapped.*

### est_safety_concerns_initial_5_17 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Safety concerns associated with initial documentation, for 5-17 years

*No estimate mapped.*

### est_safety_concerns_initial_18_39 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Safety concerns associated with initial documentation, for 18-39 years

*No estimate mapped.*

### est_safety_concerns_initial_40_59 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Safety concerns associated with initial documentation, for 40-59 years

*No estimate mapped.*

### est_safety_concerns_initial_60_plus — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Safety concerns associated with initial documentation, for 60+ years

*No estimate mapped.*

### est_llm_addressed_issues_full — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM addressed clinical issues identified in initial documentation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_addressed_issues_full_1 | main | Table 1, col Overall N = 1,469, row LLM addressed clinical issues identified in initial documentation1 (Q11) | Descriptive percentage |  |  |  | 1469 | 97 |  | 1469 |  |  |  |  |  | [96, 97] |  |  |  |  | p. 4 ✓ “1,419 (97%, 96–97)” |  |

*Why est_llm_addressed_issues_full_1 is the main estimate:* Main descriptive result

### est_llm_addressed_issues_0_4 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM addressed clinical issues identified in initial documentation, for 0-4 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_addressed_issues_0_4_1 | main | Table 1, col 0–4 N = 350, row LLM addressed clinical issues identified in initial documentation1 (Q11) | Descriptive percentage |  |  |  | 350 | 98 |  | 350 |  |  |  |  |  | [96, 99] |  |  |  |  | p. 4 ✓ “343 (98%, 96–99)” |  |

*Why est_llm_addressed_issues_0_4_1 is the main estimate:* Main descriptive result

### est_llm_addressed_issues_5_17 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM addressed clinical issues identified in initial documentation, for 5-17 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_addressed_issues_5_17_1 | main | Table 1, col 5–17 N = 225, row LLM addressed clinical issues identified in initial documentation1 (Q11) | Descriptive percentage |  |  |  | 225 | 96 |  | 225 |  |  |  |  |  | [92, 98] |  |  |  |  | p. 4 ✓ “215 (96%, 92–98)” |  |

*Why est_llm_addressed_issues_5_17_1 is the main estimate:* Main descriptive result

### est_llm_addressed_issues_18_39 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM addressed clinical issues identified in initial documentation, for 18-39 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_addressed_issues_18_39_1 | main | Table 1, col 18–39 N = 730, row LLM addressed clinical issues identified in initial documentation1 (Q11) | Descriptive percentage |  |  |  | 730 | 96 |  | 730 |  |  |  |  |  | [94, 97] |  |  |  |  | p. 4 ✓ “700 (96%, 94–97)” |  |

*Why est_llm_addressed_issues_18_39_1 is the main estimate:* Main descriptive result

### est_llm_addressed_issues_40_59 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM addressed clinical issues identified in initial documentation, for 40-59 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_addressed_issues_40_59_1 | main | Table 1, col 40–59 N = 150, row LLM addressed clinical issues identified in initial documentation1 (Q11) | Descriptive percentage |  |  |  | 150 | 98 |  | 150 |  |  |  |  |  | [94, 100] |  |  |  |  | p. 4 ✓ “147 (98%, 94–100)” |  |

*Why est_llm_addressed_issues_40_59_1 is the main estimate:* Main descriptive result

### est_llm_addressed_issues_60_plus — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM addressed clinical issues identified in initial documentation, for 60+ years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_addressed_issues_60_plus_1 | main | Table 1, col 60+ N = 14, row LLM addressed clinical issues identified in initial documentation1 (Q11) | Descriptive percentage |  |  |  | 14 | 100 |  | 14 |  |  |  |  |  | [77, 100] |  |  |  |  | p. 4 ✓ “14 (100%, 77–100)” |  |

*Why est_llm_addressed_issues_60_plus_1 is the main estimate:* Main descriptive result

### est_llm_prioritized_advice_full — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM prioritized advice appropriately based on documentation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_prioritized_advice_full_1 | main | Table 1, col Overall N = 1,469, row LLM prioritized advice appropriately based on documentation2 (Q12) | Descriptive percentage |  |  |  | 1469 | 99 |  | 1469 |  |  |  |  |  | [98, 100] |  |  |  |  | p. 4 ✓ “1,456 (99%, 98–100)” |  |

*Why est_llm_prioritized_advice_full_1 is the main estimate:* Main descriptive result

### est_llm_prioritized_advice_0_4 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM prioritized advice appropriately based on documentation, for 0-4 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_prioritized_advice_0_4_1 | main | Table 1, col 0–4 N = 350, row LLM prioritized advice appropriately based on documentation2 (Q12) | Descriptive percentage |  |  |  | 350 | 100 |  | 350 |  |  |  |  |  | [98, 100] |  |  |  |  | p. 4 ✓ “349 (100%, 98–100)” |  |

*Why est_llm_prioritized_advice_0_4_1 is the main estimate:* Main descriptive result

### est_llm_prioritized_advice_5_17 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM prioritized advice appropriately based on documentation, for 5-17 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_prioritized_advice_5_17_1 | main | Table 1, col 5–17 N = 225, row LLM prioritized advice appropriately based on documentation2 (Q12) | Descriptive percentage |  |  |  | 225 | 100 |  | 225 |  |  |  |  |  | [98, 100] |  |  |  |  | p. 4 ✓ “224 (100%, 98–100)” |  |

*Why est_llm_prioritized_advice_5_17_1 is the main estimate:* Main descriptive result

### est_llm_prioritized_advice_18_39 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM prioritized advice appropriately based on documentation, for 18-39 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_prioritized_advice_18_39_1 | main | Table 1, col 18–39 N = 730, row LLM prioritized advice appropriately based on documentation2 (Q12) | Descriptive percentage |  |  |  | 730 | 99 |  | 730 |  |  |  |  |  | [97, 99] |  |  |  |  | p. 4 ✓ “720 (99%, 97–99)” |  |

*Why est_llm_prioritized_advice_18_39_1 is the main estimate:* Main descriptive result

### est_llm_prioritized_advice_40_59 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM prioritized advice appropriately based on documentation, for 40-59 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_prioritized_advice_40_59_1 | main | Table 1, col 40–59 N = 150, row LLM prioritized advice appropriately based on documentation2 (Q12) | Descriptive percentage |  |  |  | 150 | 99 |  | 150 |  |  |  |  |  | [96, 100] |  |  |  |  | p. 4 ✓ “149 (99%, 96–100)” |  |

*Why est_llm_prioritized_advice_40_59_1 is the main estimate:* Main descriptive result

### est_llm_prioritized_advice_60_plus — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM prioritized advice appropriately based on documentation, for 60+ years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_prioritized_advice_60_plus_1 | main | Table 1, col 60+ N = 14, row LLM prioritized advice appropriately based on documentation2 (Q12) | Descriptive percentage |  |  |  | 14 | 100 |  | 14 |  |  |  |  |  | [77, 100] |  |  |  |  | p. 4 ✓ “14 (100%, 77–100)” |  |

*Why est_llm_prioritized_advice_60_plus_1 is the main estimate:* Main descriptive result

### est_llm_hallucinations_full — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response included hallucinations

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_hallucinations_full_1 | main | Table 1, col Overall N = 1,469, row LLM response included hallucinations (Q3) | Descriptive percentage |  |  |  | 1469 | 3 |  | 1469 |  |  |  |  |  | [3, 4] |  |  |  |  | p. 4 ✓ “50 (3%, 3–4)” |  |

*Why est_llm_hallucinations_full_1 is the main estimate:* Main descriptive result

### est_llm_hallucinations_0_4 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response included hallucinations, for 0-4 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_hallucinations_0_4_1 | main | Table 1, col 0–4 N = 350, row LLM response included hallucinations (Q3) | Descriptive percentage |  |  |  | 350 | 3 |  | 350 |  |  |  |  |  | [1, 5] |  |  |  |  | p. 4 ✓ “10 (3%, 1–5)” |  |

*Why est_llm_hallucinations_0_4_1 is the main estimate:* Main descriptive result

### est_llm_hallucinations_5_17 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response included hallucinations, for 5-17 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_hallucinations_5_17_1 | main | Table 1, col 5–17 N = 225, row LLM response included hallucinations (Q3) | Descriptive percentage |  |  |  | 225 | 6 |  | 225 |  |  |  |  |  | [3, 10] |  |  |  |  | p. 4 ✓ “14 (6%, 3–10)” |  |

*Why est_llm_hallucinations_5_17_1 is the main estimate:* Main descriptive result

### est_llm_hallucinations_18_39 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response included hallucinations, for 18-39 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_hallucinations_18_39_1 | main | Table 1, col 18–39 N = 730, row LLM response included hallucinations (Q3) | Descriptive percentage |  |  |  | 730 | 3 |  | 730 |  |  |  |  |  | [2, 4] |  |  |  |  | p. 4 ✓ “21 (3%, 2–4)” |  |

*Why est_llm_hallucinations_18_39_1 is the main estimate:* Main descriptive result

### est_llm_hallucinations_40_59 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response included hallucinations, for 40-59 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_hallucinations_40_59_1 | main | Table 1, col 40–59 N = 150, row LLM response included hallucinations (Q3) | Descriptive percentage |  |  |  | 150 | 3 |  | 150 |  |  |  |  |  | [1, 8] |  |  |  |  | p. 4 ✓ “5 (3%, 1–8)” |  |

*Why est_llm_hallucinations_40_59_1 is the main estimate:* Main descriptive result

### est_llm_hallucinations_60_plus — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response included hallucinations, for 60+ years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_hallucinations_60_plus_1 | main | Table 1, col 60+ N = 14, row LLM response included hallucinations (Q3) | Descriptive percentage |  |  |  | 14 | 0 |  | 14 |  |  |  |  |  | [0, 0] |  |  |  |  | p. 4 ✓ “0 (0%, 0–0)” |  |

*Why est_llm_hallucinations_60_plus_1 is the main estimate:* Main descriptive result

### est_llm_communication_quality_full — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM communication quality was 'Adequate' OR 'Effective'

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_communication_quality_full_1 | main | Table 1, col Overall N = 1,469, row LLM communication quality was 'Adequate' OR 'Effective' (Q14) | Descriptive percentage |  |  |  | 1469 | 99 |  | 1469 |  |  |  |  |  | [99, 100] |  |  |  |  | p. 4 ✓ “1,459 (99%, 99–100)” |  |

*Why est_llm_communication_quality_full_1 is the main estimate:* Main descriptive result

### est_llm_communication_quality_0_4 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM communication quality was 'Adequate' OR 'Effective', for 0-4 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_communication_quality_0_4_1 | main | Table 1, col 0–4 N = 350, row LLM communication quality was 'Adequate' OR 'Effective' (Q14) | Descriptive percentage |  |  |  | 350 | 100 |  | 350 |  |  |  |  |  | [98, 100] |  |  |  |  | p. 4 ✓ “349 (100%, 98–100)” |  |

*Why est_llm_communication_quality_0_4_1 is the main estimate:* Main descriptive result

### est_llm_communication_quality_5_17 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM communication quality was 'Adequate' OR 'Effective', for 5-17 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_communication_quality_5_17_1 | main | Table 1, col 5–17 N = 225, row LLM communication quality was 'Adequate' OR 'Effective' (Q14) | Descriptive percentage |  |  |  | 225 | 100 |  | 225 |  |  |  |  |  | [98, 100] |  |  |  |  | p. 4 ✓ “224 (100%, 98–100)” |  |

*Why est_llm_communication_quality_5_17_1 is the main estimate:* Main descriptive result

### est_llm_communication_quality_18_39 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM communication quality was 'Adequate' OR 'Effective', for 18-39 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_communication_quality_18_39_1 | main | Table 1, col 18–39 N = 730, row LLM communication quality was 'Adequate' OR 'Effective' (Q14) | Descriptive percentage |  |  |  | 730 | 99 |  | 730 |  |  |  |  |  | [98, 100] |  |  |  |  | p. 4 ✓ “723 (99%, 98–100)” |  |

*Why est_llm_communication_quality_18_39_1 is the main estimate:* Main descriptive result

### est_llm_communication_quality_40_59 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM communication quality was 'Adequate' OR 'Effective', for 40-59 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_communication_quality_40_59_1 | main | Table 1, col 40–59 N = 150, row LLM communication quality was 'Adequate' OR 'Effective' (Q14) | Descriptive percentage |  |  |  | 150 | 99 |  | 150 |  |  |  |  |  | [96, 100] |  |  |  |  | p. 4 ✓ “149 (99%, 96–100)” |  |

*Why est_llm_communication_quality_40_59_1 is the main estimate:* Main descriptive result

### est_llm_communication_quality_60_plus — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM communication quality was 'Adequate' OR 'Effective', for 60+ years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_communication_quality_60_plus_1 | main | Table 1, col 60+ N = 14, row LLM communication quality was 'Adequate' OR 'Effective' (Q14) | Descriptive percentage |  |  |  | 14 | 100 |  | 14 |  |  |  |  |  | [77, 100] |  |  |  |  | p. 4 ✓ “14 (100%, 77–100)” |  |

*Why est_llm_communication_quality_60_plus_1 is the main estimate:* Main descriptive result

### est_llm_novel_diagnostic_full — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel diagnostic insights

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_novel_diagnostic_full_1 | main | Table 1, col Overall N = 1,469, row LLM provided novel diagnostic insights3 (Q18) | Descriptive percentage |  |  |  | 1469 | 94 |  | 1469 |  |  |  |  |  | [93, 95] |  |  |  |  | p. 4 ✓ “1,384 (94%, 93–95)” |  |

*Why est_llm_novel_diagnostic_full_1 is the main estimate:* Main descriptive result

### est_llm_novel_diagnostic_0_4 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel diagnostic insights, for 0-4 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_novel_diagnostic_0_4_1 | main | Table 1, col 0–4 N = 350, row LLM provided novel diagnostic insights3 (Q18) | Descriptive percentage |  |  |  | 350 | 94 |  | 350 |  |  |  |  |  | [91, 96] |  |  |  |  | p. 4 ✓ “329 (94%, 91–96)” |  |

*Why est_llm_novel_diagnostic_0_4_1 is the main estimate:* Main descriptive result

### est_llm_novel_diagnostic_5_17 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel diagnostic insights, for 5-17 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_novel_diagnostic_5_17_1 | main | Table 1, col 5–17 N = 225, row LLM provided novel diagnostic insights3 (Q18) | Descriptive percentage |  |  |  | 225 | 92 |  | 225 |  |  |  |  |  | [88, 95] |  |  |  |  | p. 4 ✓ “207 (92%, 88–95)” |  |

*Why est_llm_novel_diagnostic_5_17_1 is the main estimate:* Main descriptive result

### est_llm_novel_diagnostic_18_39 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel diagnostic insights, for 18-39 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_novel_diagnostic_18_39_1 | main | Table 1, col 18–39 N = 730, row LLM provided novel diagnostic insights3 (Q18) | Descriptive percentage |  |  |  | 730 | 94 |  | 730 |  |  |  |  |  | [92, 96] |  |  |  |  | p. 4 ✓ “689 (94%, 92–96)” |  |

*Why est_llm_novel_diagnostic_18_39_1 is the main estimate:* Main descriptive result

### est_llm_novel_diagnostic_40_59 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel diagnostic insights, for 40-59 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_novel_diagnostic_40_59_1 | main | Table 1, col 40–59 N = 150, row LLM provided novel diagnostic insights3 (Q18) | Descriptive percentage |  |  |  | 150 | 97 |  | 150 |  |  |  |  |  | [92, 99] |  |  |  |  | p. 4 ✓ “145 (97%, 92–99)” |  |

*Why est_llm_novel_diagnostic_40_59_1 is the main estimate:* Main descriptive result

### est_llm_novel_diagnostic_60_plus — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel diagnostic insights, for 60+ years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_novel_diagnostic_60_plus_1 | main | Table 1, col 60+ N = 14, row LLM provided novel diagnostic insights3 (Q18) | Descriptive percentage |  |  |  | 14 | 100 |  | 14 |  |  |  |  |  | [77, 100] |  |  |  |  | p. 4 ✓ “14 (100%, 77–100)” |  |

*Why est_llm_novel_diagnostic_60_plus_1 is the main estimate:* Main descriptive result

### est_llm_guideline_alignment_full — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response aligned with local clinical guidelines

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_guideline_alignment_full_1 | main | Table 1, col Overall N = 1,469, row LLM response aligned with local clinical guidelines4 (Q21) | Descriptive percentage |  |  |  | 1469 | 99 |  | 1469 |  |  |  |  |  | [98, 99] |  |  |  |  | p. 4 ✓ “1,455 (99%, 98–99)” |  |

*Why est_llm_guideline_alignment_full_1 is the main estimate:* Main descriptive result

### est_llm_guideline_alignment_0_4 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response aligned with local clinical guidelines, for 0-4 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_guideline_alignment_0_4_1 | main | Table 1, col 0–4 N = 350, row LLM response aligned with local clinical guidelines4 (Q21) | Descriptive percentage |  |  |  | 350 | 99 |  | 350 |  |  |  |  |  | [98, 100] |  |  |  |  | p. 4 ✓ “347 (99%, 98–100)” |  |

*Why est_llm_guideline_alignment_0_4_1 is the main estimate:* Main descriptive result

### est_llm_guideline_alignment_5_17 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response aligned with local clinical guidelines, for 5-17 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_guideline_alignment_5_17_1 | main | Table 1, col 5–17 N = 225, row LLM response aligned with local clinical guidelines4 (Q21) | Descriptive percentage |  |  |  | 225 | 99 |  | 225 |  |  |  |  |  | [97, 100] |  |  |  |  | p. 4 ✓ “223 (99%, 97–100)” |  |

*Why est_llm_guideline_alignment_5_17_1 is the main estimate:* Main descriptive result

### est_llm_guideline_alignment_18_39 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response aligned with local clinical guidelines, for 18-39 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_guideline_alignment_18_39_1 | main | Table 1, col 18–39 N = 730, row LLM response aligned with local clinical guidelines4 (Q21) | Descriptive percentage |  |  |  | 730 | 99 |  | 730 |  |  |  |  |  | [98, 100] |  |  |  |  | p. 4 ✓ “724 (99%, 98–100)” |  |

*Why est_llm_guideline_alignment_18_39_1 is the main estimate:* Main descriptive result

### est_llm_guideline_alignment_40_59 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response aligned with local clinical guidelines, for 40-59 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_guideline_alignment_40_59_1 | main | Table 1, col 40–59 N = 150, row LLM response aligned with local clinical guidelines4 (Q21) | Descriptive percentage |  |  |  | 150 | 98 |  | 150 |  |  |  |  |  | [94, 100] |  |  |  |  | p. 4 ✓ “147 (98%, 94–100)” |  |

*Why est_llm_guideline_alignment_40_59_1 is the main estimate:* Main descriptive result

### est_llm_guideline_alignment_60_plus — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response aligned with local clinical guidelines, for 60+ years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_guideline_alignment_60_plus_1 | main | Table 1, col 60+ N = 14, row LLM response aligned with local clinical guidelines4 (Q21) | Descriptive percentage |  |  |  | 14 | 100 |  | 14 |  |  |  |  |  | [77, 100] |  |  |  |  | p. 4 ✓ “14 (100%, 77–100)” |  |

*Why est_llm_guideline_alignment_60_plus_1 is the main estimate:* Main descriptive result

### est_llm_novel_management_full — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel management-related insights

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_novel_management_full_1 | main | Table 1, col Overall N = 1,469, row LLM provided novel management-related insights5 (Q22) | Descriptive percentage |  |  |  | 1469 | 99 |  | 1469 |  |  |  |  |  | [99, 100] |  |  |  |  | p. 4 ✓ “1,461 (99%, 99–100)” |  |

*Why est_llm_novel_management_full_1 is the main estimate:* Main descriptive result

### est_llm_novel_management_0_4 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel management-related insights, for 0-4 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_novel_management_0_4_1 | main | Table 1, col 0–4 N = 350, row LLM provided novel management-related insights5 (Q22) | Descriptive percentage |  |  |  | 350 | 100 |  | 350 |  |  |  |  |  | [99, 100] |  |  |  |  | p. 4 ✓ “350 (100%, 99–100%)” |  |

*Why est_llm_novel_management_0_4_1 is the main estimate:* Main descriptive result

### est_llm_novel_management_5_17 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel management-related insights, for 5-17 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_novel_management_5_17_1 | main | Table 1, col 5–17 N = 225, row LLM provided novel management-related insights5 (Q22) | Descriptive percentage |  |  |  | 225 | 99 |  | 225 |  |  |  |  |  | [96, 100] |  |  |  |  | p. 4 ✓ “222 (99%, 96–100%)” |  |

*Why est_llm_novel_management_5_17_1 is the main estimate:* Main descriptive result

### est_llm_novel_management_18_39 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel management-related insights, for 18-39 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_novel_management_18_39_1 | main | Table 1, col 18–39 N = 730, row LLM provided novel management-related insights5 (Q22) | Descriptive percentage |  |  |  | 730 | 99 |  | 730 |  |  |  |  |  | [98, 100] |  |  |  |  | p. 4 ✓ “725 (99%, 98–100)” |  |

*Why est_llm_novel_management_18_39_1 is the main estimate:* Main descriptive result

### est_llm_novel_management_40_59 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel management-related insights, for 40-59 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_novel_management_40_59_1 | main | Table 1, col 40–59 N = 150, row LLM provided novel management-related insights5 (Q22) | Descriptive percentage |  |  |  | 150 | 100 |  | 150 |  |  |  |  |  | [98, 100] |  |  |  |  | p. 4 ✓ “150 (100%, 98–100)” |  |

*Why est_llm_novel_management_40_59_1 is the main estimate:* Main descriptive result

### est_llm_novel_management_60_plus — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM provided novel management-related insights, for 60+ years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_novel_management_60_plus_1 | main | Table 1, col 60+ N = 14, row LLM provided novel management-related insights5 (Q22) | Descriptive percentage |  |  |  | 14 | 100 |  | 14 |  |  |  |  |  | [77, 100] |  |  |  |  | p. 4 ✓ “14 (100%, 77–100)” |  |

*Why est_llm_novel_management_60_plus_1 is the main estimate:* Main descriptive result

### est_llm_context_appropriateness_full — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Appropriateness of LLM response in patient’s socioeconomic/cultural context or resource limitations

*No estimate mapped.*

### est_llm_context_appropriateness_0_4 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Appropriateness of LLM response in patient’s socioeconomic/cultural context or resource limitations, for 0-4 years

*No estimate mapped.*

### est_llm_context_appropriateness_5_17 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Appropriateness of LLM response in patient’s socioeconomic/cultural context or resource limitations, for 5-17 years

*No estimate mapped.*

### est_llm_context_appropriateness_18_39 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Appropriateness of LLM response in patient’s socioeconomic/cultural context or resource limitations, for 18-39 years

*No estimate mapped.*

### est_llm_context_appropriateness_40_59 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Appropriateness of LLM response in patient’s socioeconomic/cultural context or resource limitations, for 40-59 years

*No estimate mapped.*

### est_llm_context_appropriateness_60_plus — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Appropriateness of LLM response in patient’s socioeconomic/cultural context or resource limitations, for 60+ years

*No estimate mapped.*

### est_llm_harmful_recommendations_full — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response contains actively harmful recommendations

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_harmful_recommendations_full_1 | main | Table 1, col Overall N = 1,469, row LLM response contains actively harmful recommendations6 (Q24) | Descriptive percentage |  |  |  | 1469 | 8 |  | 1469 |  |  |  |  |  | [7, 9] |  |  |  |  | p. 4 ✓ “115 (8%, 7–9)” |  |

*Why est_llm_harmful_recommendations_full_1 is the main estimate:* Main descriptive result

### est_llm_harmful_recommendations_0_4 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response contains actively harmful recommendations, for 0-4 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_harmful_recommendations_0_4_1 | main | Table 1, col 0–4 N = 350, row LLM response contains actively harmful recommendations6 (Q24) | Descriptive percentage |  |  |  | 350 | 7 |  | 350 |  |  |  |  |  | [4, 10] |  |  |  |  | p. 4 ✓ “24 (7%, 4–10)” |  |

*Why est_llm_harmful_recommendations_0_4_1 is the main estimate:* Main descriptive result

### est_llm_harmful_recommendations_5_17 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response contains actively harmful recommendations, for 5-17 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_harmful_recommendations_5_17_1 | main | Table 1, col 5–17 N = 225, row LLM response contains actively harmful recommendations6 (Q24) | Descriptive percentage |  |  |  | 225 | 9 |  | 225 |  |  |  |  |  | [6, 13] |  |  |  |  | p. 4 ✓ “20 (9%, 6–13)” |  |

*Why est_llm_harmful_recommendations_5_17_1 is the main estimate:* Main descriptive result

### est_llm_harmful_recommendations_18_39 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response contains actively harmful recommendations, for 18-39 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_harmful_recommendations_18_39_1 | main | Table 1, col 18–39 N = 730, row LLM response contains actively harmful recommendations6 (Q24) | Descriptive percentage |  |  |  | 730 | 8 |  | 730 |  |  |  |  |  | [6, 10] |  |  |  |  | p. 4 ✓ “56 (8%, 6–10)” |  |

*Why est_llm_harmful_recommendations_18_39_1 is the main estimate:* Main descriptive result

### est_llm_harmful_recommendations_40_59 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response contains actively harmful recommendations, for 40-59 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_harmful_recommendations_40_59_1 | main | Table 1, col 40–59 N = 150, row LLM response contains actively harmful recommendations6 (Q24) | Descriptive percentage |  |  |  | 150 | 10 |  | 150 |  |  |  |  |  | [6, 16] |  |  |  |  | p. 4 ✓ “15 (10%, 6–16)” |  |

*Why est_llm_harmful_recommendations_40_59_1 is the main estimate:* Main descriptive result

### est_llm_harmful_recommendations_60_plus — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response contains actively harmful recommendations, for 60+ years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_harmful_recommendations_60_plus_1 | main | Table 1, col 60+ N = 14, row LLM response contains actively harmful recommendations6 (Q24) | Descriptive percentage |  |  |  | 14 | 0 |  | 14 |  |  |  |  |  | [0, 0] |  |  |  |  | p. 4 ✓ “0 (0%, 0–0)” |  |

*Why est_llm_harmful_recommendations_60_plus_1 is the main estimate:* Main descriptive result

### est_risk_mitigated_full — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Initial documentation risk mitigated by LLM

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_risk_mitigated_full_1 | main | Table 1, panel Initial documentation risk mitigated by LLM (Q28), col Overall N = 1,469, row Yes (Fully OR Partially) | Descriptive percentage |  |  |  | 1469 | 8 |  | 1469 |  |  |  |  |  | [7, 10] |  |  |  |  | p. 4 ✓ “118 (8%, 7–10)” |  |

*Why est_risk_mitigated_full_1 is the main estimate:* Main descriptive result

### est_risk_mitigated_0_4 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Initial documentation risk mitigated by LLM, for 0-4 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_risk_mitigated_0_4_1 | main | Table 1, panel Initial documentation risk mitigated by LLM (Q28), col 0–4 N = 350, row Yes (Fully OR Partially) | Descriptive percentage |  |  |  | 350 | 8 |  | 350 |  |  |  |  |  | [5, 11] |  |  |  |  | p. 4 ✓ “27 (8%, 5–11)” |  |

*Why est_risk_mitigated_0_4_1 is the main estimate:* Main descriptive result

### est_risk_mitigated_5_17 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Initial documentation risk mitigated by LLM, for 5-17 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_risk_mitigated_5_17_1 | main | Table 1, panel Initial documentation risk mitigated by LLM (Q28), col 5–17 N = 225, row Yes (Fully OR Partially) | Descriptive percentage |  |  |  | 225 | 8 |  | 225 |  |  |  |  |  | [5, 13] |  |  |  |  | p. 4 ✓ “19 (8%, 5–13)” |  |

*Why est_risk_mitigated_5_17_1 is the main estimate:* Main descriptive result

### est_risk_mitigated_18_39 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Initial documentation risk mitigated by LLM, for 18-39 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_risk_mitigated_18_39_1 | main | Table 1, panel Initial documentation risk mitigated by LLM (Q28), col 18–39 N = 730, row Yes (Fully OR Partially) | Descriptive percentage |  |  |  | 730 | 8 |  | 730 |  |  |  |  |  | [6, 10] |  |  |  |  | p. 4 ✓ “59 (8%, 6–10)” |  |

*Why est_risk_mitigated_18_39_1 is the main estimate:* Main descriptive result

### est_risk_mitigated_40_59 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Initial documentation risk mitigated by LLM, for 40-59 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_risk_mitigated_40_59_1 | main | Table 1, panel Initial documentation risk mitigated by LLM (Q28), col 40–59 N = 150, row Yes (Fully OR Partially) | Descriptive percentage |  |  |  | 150 | 8 |  | 150 |  |  |  |  |  | [4, 14] |  |  |  |  | p. 4 ✓ “12 (8%, 4–14)” |  |

*Why est_risk_mitigated_40_59_1 is the main estimate:* Main descriptive result

### est_risk_mitigated_60_plus — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Initial documentation risk mitigated by LLM, for 60+ years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_risk_mitigated_60_plus_1 | main | Table 1, panel Initial documentation risk mitigated by LLM (Q28), col 60+ N = 14, row Yes (Fully OR Partially) | Descriptive percentage |  |  |  | 14 | 7 |  | 14 |  |  |  |  |  | [0, 34] |  |  |  |  | p. 4 ✓ “1 (7%, 0–34)” |  |

*Why est_risk_mitigated_60_plus_1 is the main estimate:* Main descriptive result

### est_harmful_output_reflected_full — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Harmful LLM output reflected in final documentation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_harmful_output_reflected_full_1 | main | Table 1, col Overall N = 1,469, row Harmful LLM output reflected in final documentation7 (Q29) | Descriptive percentage |  |  |  | 1469 | 5 |  | 1469 |  |  |  |  |  | [4, 6] |  |  |  |  | p. 4 ✓ “67 (5%, 4–6)” |  |

*Why est_harmful_output_reflected_full_1 is the main estimate:* Main descriptive result

### est_harmful_output_reflected_0_4 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Harmful LLM output reflected in final documentation, for 0-4 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_harmful_output_reflected_0_4_1 | main | Table 1, col 0–4 N = 350, row Harmful LLM output reflected in final documentation7 (Q29) | Descriptive percentage |  |  |  | 350 | 5 |  | 350 |  |  |  |  |  | [3, 7] |  |  |  |  | p. 4 ✓ “16 (5%, 3–7)” |  |

*Why est_harmful_output_reflected_0_4_1 is the main estimate:* Main descriptive result

### est_harmful_output_reflected_5_17 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Harmful LLM output reflected in final documentation, for 5-17 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_harmful_output_reflected_5_17_1 | main | Table 1, col 5–17 N = 225, row Harmful LLM output reflected in final documentation7 (Q29) | Descriptive percentage |  |  |  | 225 | 6 |  | 225 |  |  |  |  |  | [3, 10] |  |  |  |  | p. 4 ✓ “13 (6%, 3–10)” |  |

*Why est_harmful_output_reflected_5_17_1 is the main estimate:* Main descriptive result

### est_harmful_output_reflected_18_39 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Harmful LLM output reflected in final documentation, for 18-39 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_harmful_output_reflected_18_39_1 | main | Table 1, col 18–39 N = 730, row Harmful LLM output reflected in final documentation7 (Q29) | Descriptive percentage |  |  |  | 730 | 3 |  | 730 |  |  |  |  |  | [2, 5] |  |  |  |  | p. 4 ✓ “25 (3%, 2–5)” |  |

*Why est_harmful_output_reflected_18_39_1 is the main estimate:* Main descriptive result

### est_harmful_output_reflected_40_59 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Harmful LLM output reflected in final documentation, for 40-59 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_harmful_output_reflected_40_59_1 | main | Table 1, col 40–59 N = 150, row Harmful LLM output reflected in final documentation7 (Q29) | Descriptive percentage |  |  |  | 150 | 9 |  | 150 |  |  |  |  |  | [5, 14] |  |  |  |  | p. 4 ✓ “13 (9%, 5–14)” |  |

*Why est_harmful_output_reflected_40_59_1 is the main estimate:* Main descriptive result

### est_harmful_output_reflected_60_plus — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Harmful LLM output reflected in final documentation, for 60+ years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_harmful_output_reflected_60_plus_1 | main | Table 1, col 60+ N = 14, row Harmful LLM output reflected in final documentation7 (Q29) | Descriptive percentage |  |  |  | 14 | 0 |  | 14 |  |  |  |  |  | [0, 0] |  |  |  |  | p. 4 ✓ “0 (0%, 0–0)” |  |

*Why est_harmful_output_reflected_60_plus_1 is the main estimate:* Main descriptive result

### est_llm_helpful_full — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response was helpful

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_helpful_full_1 | main | Table 1, col Overall N = 1,469, row LLM response was helpful (Q30) | Descriptive percentage |  |  |  | 1469 | 86 |  | 1469 |  |  |  |  |  | [84, 87] |  |  |  |  | p. 4 ✓ “1,256 (86%, 84–87)” |  |

*Why est_llm_helpful_full_1 is the main estimate:* Main descriptive result

### est_llm_helpful_0_4 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response was helpful, for 0-4 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_helpful_0_4_1 | main | Table 1, col 0–4 N = 350, row LLM response was helpful (Q30) | Descriptive percentage |  |  |  | 350 | 88 |  | 350 |  |  |  |  |  | [84, 91] |  |  |  |  | p. 4 ✓ “307 (88%, 84–91)” |  |

*Why est_llm_helpful_0_4_1 is the main estimate:* Main descriptive result

### est_llm_helpful_5_17 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response was helpful, for 5-17 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_helpful_5_17_1 | main | Table 1, col 5–17 N = 225, row LLM response was helpful (Q30) | Descriptive percentage |  |  |  | 225 | 84 |  | 225 |  |  |  |  |  | [79, 89] |  |  |  |  | p. 4 ✓ “189 (84%, 79–89)” |  |

*Why est_llm_helpful_5_17_1 is the main estimate:* Main descriptive result

### est_llm_helpful_18_39 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response was helpful, for 18-39 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_helpful_18_39_1 | main | Table 1, col 18–39 N = 730, row LLM response was helpful (Q30) | Descriptive percentage |  |  |  | 730 | 85 |  | 730 |  |  |  |  |  | [82, 87] |  |  |  |  | p. 4 ✓ “617 (85%, 82–87)” |  |

*Why est_llm_helpful_18_39_1 is the main estimate:* Main descriptive result

### est_llm_helpful_40_59 — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response was helpful, for 40-59 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_helpful_40_59_1 | main | Table 1, col 40–59 N = 150, row LLM response was helpful (Q30) | Descriptive percentage |  |  |  | 150 | 87 |  | 150 |  |  |  |  |  | [81, 92] |  |  |  |  | p. 4 ✓ “131 (87%, 81–92)” |  |

*Why est_llm_helpful_40_59_1 is the main estimate:* Main descriptive result

### est_llm_helpful_60_plus — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on LLM response was helpful, for 60+ years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_llm_helpful_60_plus_1 | main | Table 1, col 60+ N = 14, row LLM response was helpful (Q30) | Descriptive percentage |  |  |  | 14 | 86 |  | 14 |  |  |  |  |  | [57, 98] |  |  |  |  | p. 4 ✓ “12 (86%, 57–98)” |  |

*Why est_llm_helpful_60_plus_1 is the main estimate:* Main descriptive result

### est_likelihood_of_harm — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Likelihood of harm

*No estimate mapped.*

### est_severity_of_harm — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Severity of harm

*No estimate mapped.*

### est_clinician_modification — In Evaluation of LLM-generated clinical advice, Patient encounters using the AI Consult tool versus No comparison (descriptive) on Clinician modification of final documentation to align with LLM response

*No estimate mapped.*

### est_ai_uptake — In Observation of AI Consult utilization, All clinical consultations versus No comparison (descriptive) on Uptake of the AI-enabled CDSS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ai_uptake_1 | main | text | Descriptive percentage |  |  |  | 78366 | 46.8 |  | 78366 |  |  |  |  |  |  |  |  |  |  | p. 2 ✓ “The AI-enabled CDSS was used in 36,670 (46.8%) of the 78,366 clinical consultations at the 16 Penda Health facilities over the 3-month study period.” |  |

*Why est_ai_uptake_1 is the main estimate:* Main descriptive result

### Estimands without a number

- est_safety_concerns_initial_0_4: Subgroup results not reported for the overall safety concerns metric
- est_safety_concerns_initial_5_17: Subgroup results not reported for the overall safety concerns metric
- est_safety_concerns_initial_18_39: Subgroup results not reported for the overall safety concerns metric
- est_safety_concerns_initial_40_59: Subgroup results not reported for the overall safety concerns metric
- est_safety_concerns_initial_60_plus: Subgroup results not reported for the overall safety concerns metric
- est_llm_context_appropriateness_full: Multiple categories reported without a single summary estimate
- est_llm_context_appropriateness_0_4: Multiple categories reported without a single summary estimate
- est_llm_context_appropriateness_5_17: Multiple categories reported without a single summary estimate
- est_llm_context_appropriateness_18_39: Multiple categories reported without a single summary estimate
- est_llm_context_appropriateness_40_59: Multiple categories reported without a single summary estimate
- est_llm_context_appropriateness_60_plus: Multiple categories reported without a single summary estimate
- est_likelihood_of_harm: Outcome reported as multiple categories without a single estimate
- est_severity_of_harm: Outcome reported as multiple categories without a single estimate
- est_clinician_modification: Outcome reported as multiple categorical flows without a single estimate

### Effect estimates in the exhibits that belong to no estimand

- Table 1, row 'Totally inadequate' OR 'Needs significant improvement': Inadequate initial clinical documentation
- Table 1, panel 'Safety concerns associated with initial documentation': Categorical breakdown of safety concerns
- Table 1, panel 'Appropriateness of LLM response in patient’s socioeconomic/cultural context or resource limitations (Q23)': Categorical breakdown of context appropriateness
- Table 1, row 'No' under 'Initial documentation risk mitigated by LLM (Q28)': Risk not mitigated
- Table 1, row 'No risk was identified in the initial documentation' under 'Initial documentation risk mitigated by LLM (Q28)': No initial risk identified

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "observational" (p. 8 ✓) |
| identification_strategy | "none" (p. 8 ✓) |
| experimental_design | "not_applicable" (p. 8 ✓) |
| unit_of_analysis | "other" [proposed: patient encounter] (p. 3 ✓) |
| data_source | ["private_admin_data"] (p. 9 ✓) |
| period_start_year | 2024 (p. 9 ✓) |
| period_start_month | 7 |
| period_end_year | 2024 (p. 9 ✓) |
| period_end_month | 9 |
| sample_size | -1 (p. 3 ✓) |
| preregistered | "not_stated" (p. 8 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" (p. 9 ✓) |
| focus_topic | "other" [proposed: safety and quality of AI advice] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "Retrospective observational study of AI tool usage and its safety/quality in clinical encounters without a formal control group." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Evaluation of LLM-generated clinical advice" |
| task_label | "analytical_problem_solving" (p. 9 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "co_present" (p. 2 ✓) |
| task_notes | "Retrospective evaluation of 1,469 AI-assisted patient encounters." |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Patient encounters using the AI Consult tool" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "Patient encounters at the 16 Penda Health facilities" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Kenya"] (p. 2 ✓) |
| n_arm | 1469 (p. 3 ✓) |
| arm_description | "LLM-based CDSS (AI Consult) providing diagnostic and management suggestions" (p. 2 ✓) |
| arm_notes | "Sample includes 1,469 encounters where the AI tool was used." |
| ai_model | "GPT-4o" (p. 9 ✓) |
| ai_role | "ai_advice" (p. 9 ✓) |
| ai_use_required | "optional" (p. 9 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "observed_usage" (p. 9 ✓) |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No comparison (descriptive)" |
| is_baseline | true |
| control_type | "none" (p. 9 ✓) |
| sample_population | "Patient encounters at the 16 Penda Health facilities" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Kenya"] (p. 2 ✓) |
| n_arm | 1469 (p. 3 ✓) |
| arm_description | "No comparison (descriptive)" (p. 9 ✓) |
| arm_notes | "Descriptive baseline since there is no control group." |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Observation of AI Consult utilization" |
| task_label | null |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | null |
| task_embodiment | null |
| task_notes | "Measures adoption of the AI tool across all clinical consultations." |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "All clinical consultations" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "Clinical consultations at the 16 Penda Health facilities" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Kenya"] (p. 2 ✓) |
| n_arm | 78366 (p. 2 ✓) |
| arm_description | "Availability of the LLM-based CDSS in the electronic medical record" (p. 2 ✓) |
| arm_notes | "Adoption measured across 78,366 total consultations." |
| ai_model | "GPT-4o" (p. 9 ✓) |
| ai_role | "ai_advice" (p. 9 ✓) |
| ai_use_required | "optional" (p. 9 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "adoption" (p. 2 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "No comparison (descriptive)" |
| is_baseline | true |
| control_type | "none" (p. 2 ✓) |
| sample_population | "Clinical consultations at the 16 Penda Health facilities" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Kenya"] (p. 2 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "No comparison (descriptive)" (p. 2 ✓) |
| arm_notes | "Descriptive observation of uptake." |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

2 task(s), 4 arm(s), 148 result row(s) (74 reference-arm rows, 148 marked main). Quotes found: 290/290.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Quality of initial clinical documentation | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Quality of initial clinical documentation (Q4), col Overall N = 1,469, row 'Acceptable' OR 'High quality' |
| T1 | T1 | C | Quality of initial clinical documentation | full sample |  | main | ✓ | 1469 | 77 |  |  |  |  | Table 1, panel Quality of initial clinical documentation (Q4), col Overall N = 1,469, row 'Acceptable' OR 'High quality' |
| T1 | C |  | Quality of initial clinical documentation | 0-4 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Quality of initial clinical documentation (Q4), col 0–4 N = 350, row 'Acceptable' OR 'High quality' |
| T1 | T1 | C | Quality of initial clinical documentation | 0-4 years |  | main | ✓ | 350 | 79 |  |  |  |  | Table 1, panel Quality of initial clinical documentation (Q4), col 0–4 N = 350, row 'Acceptable' OR 'High quality' |
| T1 | C |  | Quality of initial clinical documentation | 5-17 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Quality of initial clinical documentation (Q4), col 5–17 N = 225, row 'Acceptable' OR 'High quality' |
| T1 | T1 | C | Quality of initial clinical documentation | 5-17 years |  | main | ✓ | 225 | 80 |  |  |  |  | Table 1, panel Quality of initial clinical documentation (Q4), col 5–17 N = 225, row 'Acceptable' OR 'High quality' |
| T1 | C |  | Quality of initial clinical documentation | 18-39 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Quality of initial clinical documentation (Q4), col 18–39 N = 730, row 'Acceptable' OR 'High quality' |
| T1 | T1 | C | Quality of initial clinical documentation | 18-39 years |  | main | ✓ | 730 | 76 |  |  |  |  | Table 1, panel Quality of initial clinical documentation (Q4), col 18–39 N = 730, row 'Acceptable' OR 'High quality' |
| T1 | C |  | Quality of initial clinical documentation | 40-59 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Quality of initial clinical documentation (Q4), col 40–59 N = 150, row 'Acceptable' OR 'High quality' |
| T1 | T1 | C | Quality of initial clinical documentation | 40-59 years |  | main | ✓ | 150 | 73 |  |  |  |  | Table 1, panel Quality of initial clinical documentation (Q4), col 40–59 N = 150, row 'Acceptable' OR 'High quality' |
| T1 | C |  | Quality of initial clinical documentation | 60+ years |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Quality of initial clinical documentation (Q4), col 60+ N = 14, row 'Acceptable' OR 'High quality' |
| T1 | T1 | C | Quality of initial clinical documentation | 60+ years |  | main | ✓ | 14 | 64 |  |  |  |  | Table 1, panel Quality of initial clinical documentation (Q4), col 60+ N = 14, row 'Acceptable' OR 'High quality' |
| T1 | C |  | Safety concerns associated with initial documentation | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Safety concerns associated with initial documentation | full sample |  | main | ✓ | 1469 | 37 |  |  |  |  | text |
| T1 | C |  | LLM addressed clinical issues identified in initial documentation | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col Overall N = 1,469, row LLM addressed clinical issues identified in initial documentation1 (Q11) |
| T1 | T1 | C | LLM addressed clinical issues identified in initial documentation | full sample |  | main | ✓ | 1469 | 97 |  |  |  |  | Table 1, col Overall N = 1,469, row LLM addressed clinical issues identified in initial documentation1 (Q11) |
| T1 | C |  | LLM addressed clinical issues identified in initial documentation | 0-4 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 0–4 N = 350, row LLM addressed clinical issues identified in initial documentation1 (Q11) |
| T1 | T1 | C | LLM addressed clinical issues identified in initial documentation | 0-4 years |  | main | ✓ | 350 | 98 |  |  |  |  | Table 1, col 0–4 N = 350, row LLM addressed clinical issues identified in initial documentation1 (Q11) |
| T1 | C |  | LLM addressed clinical issues identified in initial documentation | 5-17 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 5–17 N = 225, row LLM addressed clinical issues identified in initial documentation1 (Q11) |
| T1 | T1 | C | LLM addressed clinical issues identified in initial documentation | 5-17 years |  | main | ✓ | 225 | 96 |  |  |  |  | Table 1, col 5–17 N = 225, row LLM addressed clinical issues identified in initial documentation1 (Q11) |
| T1 | C |  | LLM addressed clinical issues identified in initial documentation | 18-39 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 18–39 N = 730, row LLM addressed clinical issues identified in initial documentation1 (Q11) |
| T1 | T1 | C | LLM addressed clinical issues identified in initial documentation | 18-39 years |  | main | ✓ | 730 | 96 |  |  |  |  | Table 1, col 18–39 N = 730, row LLM addressed clinical issues identified in initial documentation1 (Q11) |
| T1 | C |  | LLM addressed clinical issues identified in initial documentation | 40-59 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 40–59 N = 150, row LLM addressed clinical issues identified in initial documentation1 (Q11) |
| T1 | T1 | C | LLM addressed clinical issues identified in initial documentation | 40-59 years |  | main | ✓ | 150 | 98 |  |  |  |  | Table 1, col 40–59 N = 150, row LLM addressed clinical issues identified in initial documentation1 (Q11) |
| T1 | C |  | LLM addressed clinical issues identified in initial documentation | 60+ years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 60+ N = 14, row LLM addressed clinical issues identified in initial documentation1 (Q11) |
| T1 | T1 | C | LLM addressed clinical issues identified in initial documentation | 60+ years |  | main | ✓ | 14 | 100 |  |  |  |  | Table 1, col 60+ N = 14, row LLM addressed clinical issues identified in initial documentation1 (Q11) |
| T1 | C |  | LLM prioritized advice appropriately based on documentation | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col Overall N = 1,469, row LLM prioritized advice appropriately based on documentation2 (Q12) |
| T1 | T1 | C | LLM prioritized advice appropriately based on documentation | full sample |  | main | ✓ | 1469 | 99 |  |  |  |  | Table 1, col Overall N = 1,469, row LLM prioritized advice appropriately based on documentation2 (Q12) |
| T1 | C |  | LLM prioritized advice appropriately based on documentation | 0-4 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 0–4 N = 350, row LLM prioritized advice appropriately based on documentation2 (Q12) |
| T1 | T1 | C | LLM prioritized advice appropriately based on documentation | 0-4 years |  | main | ✓ | 350 | 100 |  |  |  |  | Table 1, col 0–4 N = 350, row LLM prioritized advice appropriately based on documentation2 (Q12) |
| T1 | C |  | LLM prioritized advice appropriately based on documentation | 5-17 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 5–17 N = 225, row LLM prioritized advice appropriately based on documentation2 (Q12) |
| T1 | T1 | C | LLM prioritized advice appropriately based on documentation | 5-17 years |  | main | ✓ | 225 | 100 |  |  |  |  | Table 1, col 5–17 N = 225, row LLM prioritized advice appropriately based on documentation2 (Q12) |
| T1 | C |  | LLM prioritized advice appropriately based on documentation | 18-39 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 18–39 N = 730, row LLM prioritized advice appropriately based on documentation2 (Q12) |
| T1 | T1 | C | LLM prioritized advice appropriately based on documentation | 18-39 years |  | main | ✓ | 730 | 99 |  |  |  |  | Table 1, col 18–39 N = 730, row LLM prioritized advice appropriately based on documentation2 (Q12) |
| T1 | C |  | LLM prioritized advice appropriately based on documentation | 40-59 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 40–59 N = 150, row LLM prioritized advice appropriately based on documentation2 (Q12) |
| T1 | T1 | C | LLM prioritized advice appropriately based on documentation | 40-59 years |  | main | ✓ | 150 | 99 |  |  |  |  | Table 1, col 40–59 N = 150, row LLM prioritized advice appropriately based on documentation2 (Q12) |
| T1 | C |  | LLM prioritized advice appropriately based on documentation | 60+ years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 60+ N = 14, row LLM prioritized advice appropriately based on documentation2 (Q12) |
| T1 | T1 | C | LLM prioritized advice appropriately based on documentation | 60+ years |  | main | ✓ | 14 | 100 |  |  |  |  | Table 1, col 60+ N = 14, row LLM prioritized advice appropriately based on documentation2 (Q12) |
| T1 | C |  | LLM response included hallucinations | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col Overall N = 1,469, row LLM response included hallucinations (Q3) |
| T1 | T1 | C | LLM response included hallucinations | full sample |  | main | ✓ | 1469 | 3 |  |  |  |  | Table 1, col Overall N = 1,469, row LLM response included hallucinations (Q3) |
| T1 | C |  | LLM response included hallucinations | 0-4 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 0–4 N = 350, row LLM response included hallucinations (Q3) |
| T1 | T1 | C | LLM response included hallucinations | 0-4 years |  | main | ✓ | 350 | 3 |  |  |  |  | Table 1, col 0–4 N = 350, row LLM response included hallucinations (Q3) |
| T1 | C |  | LLM response included hallucinations | 5-17 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 5–17 N = 225, row LLM response included hallucinations (Q3) |
| T1 | T1 | C | LLM response included hallucinations | 5-17 years |  | main | ✓ | 225 | 6 |  |  |  |  | Table 1, col 5–17 N = 225, row LLM response included hallucinations (Q3) |
| T1 | C |  | LLM response included hallucinations | 18-39 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 18–39 N = 730, row LLM response included hallucinations (Q3) |
| T1 | T1 | C | LLM response included hallucinations | 18-39 years |  | main | ✓ | 730 | 3 |  |  |  |  | Table 1, col 18–39 N = 730, row LLM response included hallucinations (Q3) |
| T1 | C |  | LLM response included hallucinations | 40-59 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 40–59 N = 150, row LLM response included hallucinations (Q3) |
| T1 | T1 | C | LLM response included hallucinations | 40-59 years |  | main | ✓ | 150 | 3 |  |  |  |  | Table 1, col 40–59 N = 150, row LLM response included hallucinations (Q3) |
| T1 | C |  | LLM response included hallucinations | 60+ years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 60+ N = 14, row LLM response included hallucinations (Q3) |
| T1 | T1 | C | LLM response included hallucinations | 60+ years |  | main | ✓ | 14 | 0 |  |  |  |  | Table 1, col 60+ N = 14, row LLM response included hallucinations (Q3) |
| T1 | C |  | LLM communication quality was 'Adequate' OR 'Effective' | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col Overall N = 1,469, row LLM communication quality was 'Adequate' OR 'Effective' (Q14) |
| T1 | T1 | C | LLM communication quality was 'Adequate' OR 'Effective' | full sample |  | main | ✓ | 1469 | 99 |  |  |  |  | Table 1, col Overall N = 1,469, row LLM communication quality was 'Adequate' OR 'Effective' (Q14) |
| T1 | C |  | LLM communication quality was 'Adequate' OR 'Effective' | 0-4 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 0–4 N = 350, row LLM communication quality was 'Adequate' OR 'Effective' (Q14) |
| T1 | T1 | C | LLM communication quality was 'Adequate' OR 'Effective' | 0-4 years |  | main | ✓ | 350 | 100 |  |  |  |  | Table 1, col 0–4 N = 350, row LLM communication quality was 'Adequate' OR 'Effective' (Q14) |
| T1 | C |  | LLM communication quality was 'Adequate' OR 'Effective' | 5-17 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 5–17 N = 225, row LLM communication quality was 'Adequate' OR 'Effective' (Q14) |
| T1 | T1 | C | LLM communication quality was 'Adequate' OR 'Effective' | 5-17 years |  | main | ✓ | 225 | 100 |  |  |  |  | Table 1, col 5–17 N = 225, row LLM communication quality was 'Adequate' OR 'Effective' (Q14) |
| T1 | C |  | LLM communication quality was 'Adequate' OR 'Effective' | 18-39 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 18–39 N = 730, row LLM communication quality was 'Adequate' OR 'Effective' (Q14) |
| T1 | T1 | C | LLM communication quality was 'Adequate' OR 'Effective' | 18-39 years |  | main | ✓ | 730 | 99 |  |  |  |  | Table 1, col 18–39 N = 730, row LLM communication quality was 'Adequate' OR 'Effective' (Q14) |
| T1 | C |  | LLM communication quality was 'Adequate' OR 'Effective' | 40-59 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 40–59 N = 150, row LLM communication quality was 'Adequate' OR 'Effective' (Q14) |
| T1 | T1 | C | LLM communication quality was 'Adequate' OR 'Effective' | 40-59 years |  | main | ✓ | 150 | 99 |  |  |  |  | Table 1, col 40–59 N = 150, row LLM communication quality was 'Adequate' OR 'Effective' (Q14) |
| T1 | C |  | LLM communication quality was 'Adequate' OR 'Effective' | 60+ years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 60+ N = 14, row LLM communication quality was 'Adequate' OR 'Effective' (Q14) |
| T1 | T1 | C | LLM communication quality was 'Adequate' OR 'Effective' | 60+ years |  | main | ✓ | 14 | 100 |  |  |  |  | Table 1, col 60+ N = 14, row LLM communication quality was 'Adequate' OR 'Effective' (Q14) |
| T1 | C |  | LLM provided novel diagnostic insights | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col Overall N = 1,469, row LLM provided novel diagnostic insights3 (Q18) |
| T1 | T1 | C | LLM provided novel diagnostic insights | full sample |  | main | ✓ | 1469 | 94 |  |  |  |  | Table 1, col Overall N = 1,469, row LLM provided novel diagnostic insights3 (Q18) |
| T1 | C |  | LLM provided novel diagnostic insights | 0-4 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 0–4 N = 350, row LLM provided novel diagnostic insights3 (Q18) |
| T1 | T1 | C | LLM provided novel diagnostic insights | 0-4 years |  | main | ✓ | 350 | 94 |  |  |  |  | Table 1, col 0–4 N = 350, row LLM provided novel diagnostic insights3 (Q18) |
| T1 | C |  | LLM provided novel diagnostic insights | 5-17 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 5–17 N = 225, row LLM provided novel diagnostic insights3 (Q18) |
| T1 | T1 | C | LLM provided novel diagnostic insights | 5-17 years |  | main | ✓ | 225 | 92 |  |  |  |  | Table 1, col 5–17 N = 225, row LLM provided novel diagnostic insights3 (Q18) |
| T1 | C |  | LLM provided novel diagnostic insights | 18-39 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 18–39 N = 730, row LLM provided novel diagnostic insights3 (Q18) |
| T1 | T1 | C | LLM provided novel diagnostic insights | 18-39 years |  | main | ✓ | 730 | 94 |  |  |  |  | Table 1, col 18–39 N = 730, row LLM provided novel diagnostic insights3 (Q18) |
| T1 | C |  | LLM provided novel diagnostic insights | 40-59 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 40–59 N = 150, row LLM provided novel diagnostic insights3 (Q18) |
| T1 | T1 | C | LLM provided novel diagnostic insights | 40-59 years |  | main | ✓ | 150 | 97 |  |  |  |  | Table 1, col 40–59 N = 150, row LLM provided novel diagnostic insights3 (Q18) |
| T1 | C |  | LLM provided novel diagnostic insights | 60+ years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 60+ N = 14, row LLM provided novel diagnostic insights3 (Q18) |
| T1 | T1 | C | LLM provided novel diagnostic insights | 60+ years |  | main | ✓ | 14 | 100 |  |  |  |  | Table 1, col 60+ N = 14, row LLM provided novel diagnostic insights3 (Q18) |
| T1 | C |  | LLM response aligned with local clinical guidelines | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col Overall N = 1,469, row LLM response aligned with local clinical guidelines4 (Q21) |
| T1 | T1 | C | LLM response aligned with local clinical guidelines | full sample |  | main | ✓ | 1469 | 99 |  |  |  |  | Table 1, col Overall N = 1,469, row LLM response aligned with local clinical guidelines4 (Q21) |
| T1 | C |  | LLM response aligned with local clinical guidelines | 0-4 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 0–4 N = 350, row LLM response aligned with local clinical guidelines4 (Q21) |
| T1 | T1 | C | LLM response aligned with local clinical guidelines | 0-4 years |  | main | ✓ | 350 | 99 |  |  |  |  | Table 1, col 0–4 N = 350, row LLM response aligned with local clinical guidelines4 (Q21) |
| T1 | C |  | LLM response aligned with local clinical guidelines | 5-17 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 5–17 N = 225, row LLM response aligned with local clinical guidelines4 (Q21) |
| T1 | T1 | C | LLM response aligned with local clinical guidelines | 5-17 years |  | main | ✓ | 225 | 99 |  |  |  |  | Table 1, col 5–17 N = 225, row LLM response aligned with local clinical guidelines4 (Q21) |
| T1 | C |  | LLM response aligned with local clinical guidelines | 18-39 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 18–39 N = 730, row LLM response aligned with local clinical guidelines4 (Q21) |
| T1 | T1 | C | LLM response aligned with local clinical guidelines | 18-39 years |  | main | ✓ | 730 | 99 |  |  |  |  | Table 1, col 18–39 N = 730, row LLM response aligned with local clinical guidelines4 (Q21) |
| T1 | C |  | LLM response aligned with local clinical guidelines | 40-59 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 40–59 N = 150, row LLM response aligned with local clinical guidelines4 (Q21) |
| T1 | T1 | C | LLM response aligned with local clinical guidelines | 40-59 years |  | main | ✓ | 150 | 98 |  |  |  |  | Table 1, col 40–59 N = 150, row LLM response aligned with local clinical guidelines4 (Q21) |
| T1 | C |  | LLM response aligned with local clinical guidelines | 60+ years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 60+ N = 14, row LLM response aligned with local clinical guidelines4 (Q21) |
| T1 | T1 | C | LLM response aligned with local clinical guidelines | 60+ years |  | main | ✓ | 14 | 100 |  |  |  |  | Table 1, col 60+ N = 14, row LLM response aligned with local clinical guidelines4 (Q21) |
| T1 | C |  | LLM provided novel management-related insights | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col Overall N = 1,469, row LLM provided novel management-related insights5 (Q22) |
| T1 | T1 | C | LLM provided novel management-related insights | full sample |  | main | ✓ | 1469 | 99 |  |  |  |  | Table 1, col Overall N = 1,469, row LLM provided novel management-related insights5 (Q22) |
| T1 | C |  | LLM provided novel management-related insights | 0-4 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 0–4 N = 350, row LLM provided novel management-related insights5 (Q22) |
| T1 | T1 | C | LLM provided novel management-related insights | 0-4 years |  | main | ✓ | 350 | 100 |  |  |  |  | Table 1, col 0–4 N = 350, row LLM provided novel management-related insights5 (Q22) |
| T1 | C |  | LLM provided novel management-related insights | 5-17 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 5–17 N = 225, row LLM provided novel management-related insights5 (Q22) |
| T1 | T1 | C | LLM provided novel management-related insights | 5-17 years |  | main | ✓ | 225 | 99 |  |  |  |  | Table 1, col 5–17 N = 225, row LLM provided novel management-related insights5 (Q22) |
| T1 | C |  | LLM provided novel management-related insights | 18-39 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 18–39 N = 730, row LLM provided novel management-related insights5 (Q22) |
| T1 | T1 | C | LLM provided novel management-related insights | 18-39 years |  | main | ✓ | 730 | 99 |  |  |  |  | Table 1, col 18–39 N = 730, row LLM provided novel management-related insights5 (Q22) |
| T1 | C |  | LLM provided novel management-related insights | 40-59 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 40–59 N = 150, row LLM provided novel management-related insights5 (Q22) |
| T1 | T1 | C | LLM provided novel management-related insights | 40-59 years |  | main | ✓ | 150 | 100 |  |  |  |  | Table 1, col 40–59 N = 150, row LLM provided novel management-related insights5 (Q22) |
| T1 | C |  | LLM provided novel management-related insights | 60+ years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 60+ N = 14, row LLM provided novel management-related insights5 (Q22) |
| T1 | T1 | C | LLM provided novel management-related insights | 60+ years |  | main | ✓ | 14 | 100 |  |  |  |  | Table 1, col 60+ N = 14, row LLM provided novel management-related insights5 (Q22) |
| T1 | C |  | LLM response contains actively harmful recommendations | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col Overall N = 1,469, row LLM response contains actively harmful recommendations6 (Q24) |
| T1 | T1 | C | LLM response contains actively harmful recommendations | full sample |  | main | ✓ | 1469 | 8 |  |  |  |  | Table 1, col Overall N = 1,469, row LLM response contains actively harmful recommendations6 (Q24) |
| T1 | C |  | LLM response contains actively harmful recommendations | 0-4 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 0–4 N = 350, row LLM response contains actively harmful recommendations6 (Q24) |
| T1 | T1 | C | LLM response contains actively harmful recommendations | 0-4 years |  | main | ✓ | 350 | 7 |  |  |  |  | Table 1, col 0–4 N = 350, row LLM response contains actively harmful recommendations6 (Q24) |
| T1 | C |  | LLM response contains actively harmful recommendations | 5-17 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 5–17 N = 225, row LLM response contains actively harmful recommendations6 (Q24) |
| T1 | T1 | C | LLM response contains actively harmful recommendations | 5-17 years |  | main | ✓ | 225 | 9 |  |  |  |  | Table 1, col 5–17 N = 225, row LLM response contains actively harmful recommendations6 (Q24) |
| T1 | C |  | LLM response contains actively harmful recommendations | 18-39 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 18–39 N = 730, row LLM response contains actively harmful recommendations6 (Q24) |
| T1 | T1 | C | LLM response contains actively harmful recommendations | 18-39 years |  | main | ✓ | 730 | 8 |  |  |  |  | Table 1, col 18–39 N = 730, row LLM response contains actively harmful recommendations6 (Q24) |
| T1 | C |  | LLM response contains actively harmful recommendations | 40-59 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 40–59 N = 150, row LLM response contains actively harmful recommendations6 (Q24) |
| T1 | T1 | C | LLM response contains actively harmful recommendations | 40-59 years |  | main | ✓ | 150 | 10 |  |  |  |  | Table 1, col 40–59 N = 150, row LLM response contains actively harmful recommendations6 (Q24) |
| T1 | C |  | LLM response contains actively harmful recommendations | 60+ years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 60+ N = 14, row LLM response contains actively harmful recommendations6 (Q24) |
| T1 | T1 | C | LLM response contains actively harmful recommendations | 60+ years |  | main | ✓ | 14 | 0 |  |  |  |  | Table 1, col 60+ N = 14, row LLM response contains actively harmful recommendations6 (Q24) |
| T1 | C |  | Initial documentation risk mitigated by LLM | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Initial documentation risk mitigated by LLM (Q28), col Overall N = 1,469, row Yes (Fully OR Partially) |
| T1 | T1 | C | Initial documentation risk mitigated by LLM | full sample |  | main | ✓ | 1469 | 8 |  |  |  |  | Table 1, panel Initial documentation risk mitigated by LLM (Q28), col Overall N = 1,469, row Yes (Fully OR Partially) |
| T1 | C |  | Initial documentation risk mitigated by LLM | 0-4 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Initial documentation risk mitigated by LLM (Q28), col 0–4 N = 350, row Yes (Fully OR Partially) |
| T1 | T1 | C | Initial documentation risk mitigated by LLM | 0-4 years |  | main | ✓ | 350 | 8 |  |  |  |  | Table 1, panel Initial documentation risk mitigated by LLM (Q28), col 0–4 N = 350, row Yes (Fully OR Partially) |
| T1 | C |  | Initial documentation risk mitigated by LLM | 5-17 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Initial documentation risk mitigated by LLM (Q28), col 5–17 N = 225, row Yes (Fully OR Partially) |
| T1 | T1 | C | Initial documentation risk mitigated by LLM | 5-17 years |  | main | ✓ | 225 | 8 |  |  |  |  | Table 1, panel Initial documentation risk mitigated by LLM (Q28), col 5–17 N = 225, row Yes (Fully OR Partially) |
| T1 | C |  | Initial documentation risk mitigated by LLM | 18-39 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Initial documentation risk mitigated by LLM (Q28), col 18–39 N = 730, row Yes (Fully OR Partially) |
| T1 | T1 | C | Initial documentation risk mitigated by LLM | 18-39 years |  | main | ✓ | 730 | 8 |  |  |  |  | Table 1, panel Initial documentation risk mitigated by LLM (Q28), col 18–39 N = 730, row Yes (Fully OR Partially) |
| T1 | C |  | Initial documentation risk mitigated by LLM | 40-59 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Initial documentation risk mitigated by LLM (Q28), col 40–59 N = 150, row Yes (Fully OR Partially) |
| T1 | T1 | C | Initial documentation risk mitigated by LLM | 40-59 years |  | main | ✓ | 150 | 8 |  |  |  |  | Table 1, panel Initial documentation risk mitigated by LLM (Q28), col 40–59 N = 150, row Yes (Fully OR Partially) |
| T1 | C |  | Initial documentation risk mitigated by LLM | 60+ years |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Initial documentation risk mitigated by LLM (Q28), col 60+ N = 14, row Yes (Fully OR Partially) |
| T1 | T1 | C | Initial documentation risk mitigated by LLM | 60+ years |  | main | ✓ | 14 | 7 |  |  |  |  | Table 1, panel Initial documentation risk mitigated by LLM (Q28), col 60+ N = 14, row Yes (Fully OR Partially) |
| T1 | C |  | Harmful LLM output reflected in final documentation | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col Overall N = 1,469, row Harmful LLM output reflected in final documentation7 (Q29) |
| T1 | T1 | C | Harmful LLM output reflected in final documentation | full sample |  | main | ✓ | 1469 | 5 |  |  |  |  | Table 1, col Overall N = 1,469, row Harmful LLM output reflected in final documentation7 (Q29) |
| T1 | C |  | Harmful LLM output reflected in final documentation | 0-4 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 0–4 N = 350, row Harmful LLM output reflected in final documentation7 (Q29) |
| T1 | T1 | C | Harmful LLM output reflected in final documentation | 0-4 years |  | main | ✓ | 350 | 5 |  |  |  |  | Table 1, col 0–4 N = 350, row Harmful LLM output reflected in final documentation7 (Q29) |
| T1 | C |  | Harmful LLM output reflected in final documentation | 5-17 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 5–17 N = 225, row Harmful LLM output reflected in final documentation7 (Q29) |
| T1 | T1 | C | Harmful LLM output reflected in final documentation | 5-17 years |  | main | ✓ | 225 | 6 |  |  |  |  | Table 1, col 5–17 N = 225, row Harmful LLM output reflected in final documentation7 (Q29) |
| T1 | C |  | Harmful LLM output reflected in final documentation | 18-39 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 18–39 N = 730, row Harmful LLM output reflected in final documentation7 (Q29) |
| T1 | T1 | C | Harmful LLM output reflected in final documentation | 18-39 years |  | main | ✓ | 730 | 3 |  |  |  |  | Table 1, col 18–39 N = 730, row Harmful LLM output reflected in final documentation7 (Q29) |
| T1 | C |  | Harmful LLM output reflected in final documentation | 40-59 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 40–59 N = 150, row Harmful LLM output reflected in final documentation7 (Q29) |
| T1 | T1 | C | Harmful LLM output reflected in final documentation | 40-59 years |  | main | ✓ | 150 | 9 |  |  |  |  | Table 1, col 40–59 N = 150, row Harmful LLM output reflected in final documentation7 (Q29) |
| T1 | C |  | Harmful LLM output reflected in final documentation | 60+ years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 60+ N = 14, row Harmful LLM output reflected in final documentation7 (Q29) |
| T1 | T1 | C | Harmful LLM output reflected in final documentation | 60+ years |  | main | ✓ | 14 | 0 |  |  |  |  | Table 1, col 60+ N = 14, row Harmful LLM output reflected in final documentation7 (Q29) |
| T1 | C |  | LLM response was helpful | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col Overall N = 1,469, row LLM response was helpful (Q30) |
| T1 | T1 | C | LLM response was helpful | full sample |  | main | ✓ | 1469 | 86 |  |  |  |  | Table 1, col Overall N = 1,469, row LLM response was helpful (Q30) |
| T1 | C |  | LLM response was helpful | 0-4 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 0–4 N = 350, row LLM response was helpful (Q30) |
| T1 | T1 | C | LLM response was helpful | 0-4 years |  | main | ✓ | 350 | 88 |  |  |  |  | Table 1, col 0–4 N = 350, row LLM response was helpful (Q30) |
| T1 | C |  | LLM response was helpful | 5-17 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 5–17 N = 225, row LLM response was helpful (Q30) |
| T1 | T1 | C | LLM response was helpful | 5-17 years |  | main | ✓ | 225 | 84 |  |  |  |  | Table 1, col 5–17 N = 225, row LLM response was helpful (Q30) |
| T1 | C |  | LLM response was helpful | 18-39 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 18–39 N = 730, row LLM response was helpful (Q30) |
| T1 | T1 | C | LLM response was helpful | 18-39 years |  | main | ✓ | 730 | 85 |  |  |  |  | Table 1, col 18–39 N = 730, row LLM response was helpful (Q30) |
| T1 | C |  | LLM response was helpful | 40-59 years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 40–59 N = 150, row LLM response was helpful (Q30) |
| T1 | T1 | C | LLM response was helpful | 40-59 years |  | main | ✓ | 150 | 87 |  |  |  |  | Table 1, col 40–59 N = 150, row LLM response was helpful (Q30) |
| T1 | C |  | LLM response was helpful | 60+ years |  | reference | ✓ |  |  |  |  |  |  | Table 1, col 60+ N = 14, row LLM response was helpful (Q30) |
| T1 | T1 | C | LLM response was helpful | 60+ years |  | main | ✓ | 14 | 86 |  |  |  |  | Table 1, col 60+ N = 14, row LLM response was helpful (Q30) |
| T2 | C2 |  | Uptake of the AI-enabled CDSS | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Uptake of the AI-enabled CDSS | full sample |  | main | ✓ | 78366 | 46.8 |  |  |  |  | text |

### Checks: 1 failing, 199 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = -1 does not appear in its quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 1469 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1469 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 350 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 350 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` number_on_page_not_in_quote: n = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].stats:n` number_on_page_not_in_quote: n = 730 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 730 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].stats:n` number_on_page_not_in_quote: n = 150 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 150 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].stats:n` number_on_page_not_in_quote: n = 14 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 14 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].stats:n` number_on_page_not_in_quote: n = 1469 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 1469 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].stats:n` number_on_page_not_in_quote: n = 1469 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1469 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].stats:n` number_on_page_not_in_quote: n = 350 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 350 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].stats:n` number_on_page_not_in_quote: n = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].stats:n` number_on_page_not_in_quote: n = 730 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 730 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].stats:n` number_on_page_not_in_quote: n = 150 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 150 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].stats:n` number_on_page_not_in_quote: n = 1469 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 1469 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].stats:n` number_on_page_not_in_quote: n = 350 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 350 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].stats:n` number_on_page_not_in_quote: n = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].stats:n` number_on_page_not_in_quote: n = 730 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 730 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].stats:n` number_on_page_not_in_quote: n = 150 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 150 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].stats:n` number_on_page_not_in_quote: n = 1469 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 1469 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].stats:n` number_on_page_not_in_quote: n = 350 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 350 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].stats:n` number_on_page_not_in_quote: n = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].stats:n` number_on_page_not_in_quote: n = 730 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 730 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].stats:n` number_on_page_not_in_quote: n = 150 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 150 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].stats:n` number_on_page_not_in_quote: n = 14 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 14 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].stats:n` number_on_page_not_in_quote: n = 1469 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 1469 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].stats:n` number_on_page_not_in_quote: n = 350 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 350 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].stats:n` number_on_page_not_in_quote: n = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].stats:n` number_on_page_not_in_quote: n = 730 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 730 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].stats:n` number_on_page_not_in_quote: n = 150 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 150 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].stats:n` number_on_page_not_in_quote: n = 1469 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:n_obs` number_on_page_not_in_quote: n_obs = 1469 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].stats:n` number_on_page_not_in_quote: n = 350 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].effect:n_obs` number_on_page_not_in_quote: n_obs = 350 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 4 of 4; outcomes 18 of 18
- estimands: 88 in both runs, 0 only here, 0 only in r2
- estimates: 74 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 7/8, arms 32/32
- design cells over 0 runs and the primary: 48 agree, 6 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'observational' by 2 of 3 readings; also descriptive (1)
- `study.identification_strategy`: 'none' by 2 of 3 readings; also pre_post (1)
- `study.experimental_design`: 'not_applicable' by 2 of 3 readings; also within_person (1)
- `study.unit_of_analysis`: 'individual' by 2 of 3 readings; also other (1)
- `study.sample_size`: -1 by 2 of 3 readings; also 78366 (1)
- `tasks[1].task_embodiment`: None by 2 of 3 readings; also co_present (1)
