# Split extraction, a trial — NextGen Interview Portal: An AI-Powered Virtual Recruitment System with Integrated Multi-Stage Assessment and Advanced Proctoring (nd9a9f695201)

Four passes run 2026-12-03 01:03 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 68,998 input and 71,293 output tokens, about $0.99. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Preliminary testing of the NextGen Interview Portal | Preliminary testing comparing the NextGen Interview Portal to traditional recruitment methods across various performance metrics. | 100 recruiters and 250 candidates | p. 5 ✓ “Preliminary testing of the NextGen Interview Portal demonstrates significant improvements over traditional recruitment methods as shown in Table 2.” |
| T2 | Resume screening comparison | Evaluation of the Resume Screening Module's ML-based ranking system against traditional keyword-matching ATS systems. | Test resumes | p. 5 ✓ “The Resume Screening Module successfully extracted structured information from 95% of test resumes in various formats (PDF, DOCX, TXT).” |
| T3 | Emotion detection comparison | Evaluation of the multimodal fusion approach for emotion detection accuracy against single-modality approaches. | Candidate interview signals | p. 6 ✓ “Speech emotion recognition added complementary information, with multimodal fusion improving overall emotion detection accuracy to 87% compared to single-modality approaches.” |
| T4 | Speech-to-text transcription evaluation | Evaluation of the speech-to-text conversion using noise-aware preprocessing in suboptimal recording conditions. | Candidate audio responses in suboptimal recording conditions | p. 4 ✓ “The transcription process handles background noise through noise-aware preprocessing to improve real-world reliability [11].” |
| T5 | Aptitude Test accuracy evaluation | Evaluation of the Aptitude Test Module's grading accuracy against manual evaluation. | 500 test cases | p. 5 ✓ “The Aptitude Test Module demonstrated 98.2% accuracy when compared with manual evaluation across 500 test cases.” |
| T6 | NLP-based answer analysis evaluation | Evaluation of the NLP-based answer analysis agreement with human evaluators on technical correctness and communication quality. | Interview answers | p. 6 ✓ “NLP-based answer analysis demonstrated 88% agreement with human evaluators on technical correctness and 85% on communication quality assessment.” |
| T7 | NLP-based skill matching evaluation | Evaluation of the NLP-based skill matching agreement with human recruiters. | 100 resumes | p. 5 ✓ “The NLP-based skill matching demonstrated 88% agreement with human recruiters in identifying qualified candidates, while significantly reducing screening time from 8 hours to 15 minutes for 100 resumes.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Traditional recruitment methods | Traditional recruitment methods without the NextGen portal. | 100 recruiters and 250 candidates |  |  | p. 5 ✓ “Table 2: PERFORMANCE COMPARISON: TRADITIONAL VS. NEXTGEN PORTAL Metric Traditional NextGen Avg Time-to-Hire 45 days 1 day” |
| T1 | T1 |  |  | NextGen Interview Portal | The NextGen Interview Portal, an AI-powered virtual recruitment system. | 100 recruiters and 250 candidates |  |  | p. 1 ✓ “The proposed NextGen Interview Portal seeks to address these challenges by offering a unified, web-based virtual recruitment system that integrates all stages of hiring within a single platform.” |
| C2 | T2 | yes | placebo_tool | Traditional keyword-matching ATS systems | Traditional applicant tracking systems using keyword matching. | Test resumes |  |  | p. 5 ✓ “The ML-based ranking system recovered 23% more qualified candidates compared to traditional keyword-matching ATS systems.” |
| T2 | T2 |  |  | ML-based ranking system | An ML-based resume ranking system using NLP and machine learning classifiers. | Test resumes |  |  | p. 3 ✓ “ML-based Ranking utilizes machine learning classifiers (SVM, Random Forest) trained on historical hiring data to rank candidates based on likelihood of success.” |
| C3 | T3 | yes | other_ai | Single-modality approaches | Emotion detection using single-modality approaches (e.g., facial or speech only). | Candidate interview signals |  |  | p. 6 ✓ “Speech emotion recognition added complementary information, with multimodal fusion improving overall emotion detection accuracy to 87% compared to single-modality approaches.” |
| T3 | T3 |  |  | Multimodal fusion | Multimodal fusion combining facial, speech, and gestural cues. | Candidate interview signals |  |  | p. 4 ✓ “The system implements comprehensive multimodal emotion analysis combining facial and speech signals [9].” |
| C4 | T4 | yes | other_ai | Standard preprocessing | Standard speech-to-text conversion without noise-aware preprocessing. | Candidate audio responses in suboptimal recording conditions |  |  | p. 6 ✓ “Noise-aware preprocessing improved transcription quality in suboptimal recording conditions by 12%.” |
| T4 | T4 |  |  | Noise-aware preprocessing | Noise-aware preprocessing applied to speech-to-text conversion. | Candidate audio responses in suboptimal recording conditions |  |  | p. 4 ✓ “The transcription process handles background noise through noise-aware preprocessing to improve real-world reliability [11].” |
| C5 | T5 | yes | expert_benchmark | Manual evaluation | Manual evaluation of aptitude test cases serving as the ground truth. | 500 test cases | 500 | p. 5 ✓ “The Aptitude Test Module demonstrated 98.2% accuracy when compared with manual evaluation across 500 test cases.” | p. 5 ✓ “The Aptitude Test Module demonstrated 98.2% accuracy when compared with manual evaluation across 500 test cases.” |
| T5 | T5 |  |  | Aptitude Test Module | Automated grading algorithm of the Aptitude Test Module. | 500 test cases | 500 | p. 5 ✓ “The Aptitude Test Module demonstrated 98.2% accuracy when compared with manual evaluation across 500 test cases.” | p. 4 ✓ “The Aptitude Test Module employs an automated grading algorithm that compares candidate answers with a predefined solution bank.” |
| C6 | T6 | yes | expert_benchmark | Human evaluators | Human evaluators assessing technical correctness and communication quality. | Interview answers |  |  | p. 6 ✓ “NLP-based answer analysis demonstrated 88% agreement with human evaluators on technical correctness and 85% on communication quality assessment.” |
| T6 | T6 |  |  | NLP-based answer analysis | NLP algorithms performing semantic and sentiment analysis on interview answers. | Interview answers |  |  | p. 4 ✓ “Once text is extracted, NLP algorithms perform multi-dimensional analysis. Semantic Analysis uses transformer-based models (e.g., Hugging Face Transformers) to evaluate answer relevance, technical accuracy, and completeness [4].” |
| C7 | T7 | yes | expert_benchmark | Human recruiters | Human recruiters manually identifying qualified candidates. | 100 resumes | 100 | p. 5 ✓ “The NLP-based skill matching demonstrated 88% agreement with human recruiters in identifying qualified candidates, while significantly reducing screening time from 8 hours to 15 minutes for 100 resumes.” | p. 5 ✓ “The NLP-based skill matching demonstrated 88% agreement with human recruiters in identifying qualified candidates, while significantly reducing screening time from 8 hours to 15 minutes for 100 resumes.” |
| T7 | T7 |  |  | NLP-based skill matching | NLP-based skill matching semantic models to compare skills with job requirements. | 100 resumes | 100 | p. 5 ✓ “The NLP-based skill matching demonstrated 88% agreement with human recruiters in identifying qualified candidates, while significantly reducing screening time from 8 hours to 15 minutes for 100 resumes.” | p. 3 ✓ “Skill Matching employs semantic models to compare these skills with job requirements, identifying relevant synonyms and related competencies.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Avg Time-to-Hire | days | down | performance | duration | productivity_time | worker | Average time required to complete the hiring process. | p. 5 ✓ “Table 2: PERFORMANCE COMPARISON: TRADITIONAL VS. NEXTGEN PORTAL Metric Traditional NextGen Avg Time-to-Hire 45 days 1 day” |
| O2 | Resume Screening time | hours or minutes per 100 resumes | down | performance | duration | productivity_time | worker | Time required to screen 100 resumes. | p. 5 ✓ “Table 2: PERFORMANCE COMPARISON: TRADITIONAL VS. NEXTGEN PORTAL Metric Traditional NextGen Resume Screening 8 hrs/100 15 min/100” |
| O3 | Screening Efficiency | percentage increase | up | performance | other | productivity_time | worker | System efficiency in screening candidates compared to baseline. | p. 5 ✓ “Table 2: PERFORMANCE COMPARISON: TRADITIONAL VS. NEXTGEN PORTAL Metric Traditional NextGen Screening Efficiency Baseline +40%” |
| O4 | Bias Reduction | percentage increase | up | performance |  | secondary_outcome | output | Reduction in hiring bias compared to baseline. | p. 5 ✓ “Table 2: PERFORMANCE COMPARISON: TRADITIONAL VS. NEXTGEN PORTAL Metric Traditional NextGen Avg Time-to-Hire 45 days 1 day Resume” |
| O5 | Candidate Satisfaction | percent | up | subjective |  | secondary_outcome | worker | Candidate satisfaction with the recruitment process. | p. 5 ✓ “Table 2: PERFORMANCE COMPARISON: TRADITIONAL VS. NEXTGEN PORTAL Metric Traditional NextGen Avg Time-to-Hire 45 days 1 day Resume Screening” |
| O6 | Assessment Integrity | percent | up | performance | pass_rate | productivity_quality | output | Integrity rate of the assessments conducted. | p. 5 ✓ “Table 2: PERFORMANCE COMPARISON: TRADITIONAL VS. NEXTGEN PORTAL Metric Traditional NextGen Avg Time-to-Hire 45 days 1 day Resume” |
| O7 | Technical Accuracy | percent | up | performance | pass_rate | productivity_quality | output | Accuracy of the technical assessment and overall system evaluation. | p. 5 ✓ “Table 2: PERFORMANCE COMPARISON: TRADITIONAL VS. NEXTGEN PORTAL Metric Traditional NextGen Avg Time-to-Hire 45 days 1 day Resume” |
| O8 | Qualified candidates recovered | percent increase | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | output | Number of qualified candidates recovered by the system compared to baseline. | p. 5 ✓ “The ML-based ranking system recovered 23% more qualified candidates compared to traditional keyword-matching ATS systems.” |
| O9 | Emotion detection accuracy | percent | up | performance | pass_rate | productivity_quality | output | Accuracy of emotion detection compared to single-modality benchmarks. | p. 6 ✓ “Speech emotion recognition added complementary information, with multimodal fusion improving overall emotion detection accuracy to 87% compared to single-modality approaches.” |
| O10 | Transcription quality improvement | percent | up | performance | other | productivity_quality | output | Improvement in transcription quality in suboptimal recording conditions. | p. 6 ✓ “Noise-aware preprocessing improved transcription quality in suboptimal recording conditions by 12%.” |
| O11 | Grading accuracy | percent | up | performance | pass_rate | productivity_quality | output | Accuracy of automated grading compared to manual evaluation. | p. 5 ✓ “The Aptitude Test Module demonstrated 98.2% accuracy when compared with manual evaluation across 500 test cases.” |
| O12 | Agreement on technical correctness | percent | up | performance | pass_rate | productivity_quality | output | Agreement rate with human evaluators on technical correctness. | p. 6 ✓ “NLP-based answer analysis demonstrated 88% agreement with human evaluators on technical correctness and 85% on communication quality assessment.” |
| O13 | Agreement on communication quality | percent | up | performance | pass_rate | productivity_quality | output | Agreement rate with human evaluators on communication quality. | p. 6 ✓ “NLP-based answer analysis demonstrated 88% agreement with human evaluators on technical correctness and 85% on communication quality assessment.” |
| O14 | Agreement in identifying qualified candidates | percent | up | performance | pass_rate | productivity_quality | output | Agreement rate with human recruiters. | p. 5 ✓ “The NLP-based skill matching demonstrated 88% agreement with human recruiters in identifying qualified candidates, while significantly reducing screening time from 8 hours to 15 minutes for 100 resumes.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Preliminary testing of the NextGen Interview Portal, NextGen Interview Portal versus Traditional recruitment methods on Avg Time-to-Hire. | p. 5 ✓ “Table 2: PERFORMANCE COMPARISON: TRADITIONAL VS. NEXTGEN PORTAL Metric Traditional NextGen Avg Time-to-Hire 45 days 1 day” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In Preliminary testing of the NextGen Interview Portal, NextGen Interview Portal versus Traditional recruitment methods on Resume Screening time. | p. 5 ✓ “Table 2: PERFORMANCE COMPARISON: TRADITIONAL VS. NEXTGEN PORTAL Metric Traditional NextGen Resume Screening 8 hrs/100 15 min/100” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In Preliminary testing of the NextGen Interview Portal, NextGen Interview Portal versus Traditional recruitment methods on Screening Efficiency. | p. 5 ✓ “Table 2: PERFORMANCE COMPARISON: TRADITIONAL VS. NEXTGEN PORTAL Metric Traditional NextGen Screening Efficiency Baseline +40%” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 2 | In Preliminary testing of the NextGen Interview Portal, NextGen Interview Portal versus Traditional recruitment methods on Bias Reduction. | p. 5 ✓ “Table 2: PERFORMANCE COMPARISON: TRADITIONAL VS. NEXTGEN PORTAL Metric Traditional NextGen Avg Time-to-Hire 45 days 1 day Resume” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2 | In Preliminary testing of the NextGen Interview Portal, NextGen Interview Portal versus Traditional recruitment methods on Candidate Satisfaction. | p. 5 ✓ “Table 2: PERFORMANCE COMPARISON: TRADITIONAL VS. NEXTGEN PORTAL Metric Traditional NextGen Avg Time-to-Hire 45 days 1 day Resume Screening” |
| E6 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 2 | In Preliminary testing of the NextGen Interview Portal, NextGen Interview Portal versus Traditional recruitment methods on Assessment Integrity. | p. 5 ✓ “Table 2: PERFORMANCE COMPARISON: TRADITIONAL VS. NEXTGEN PORTAL Metric Traditional NextGen Avg Time-to-Hire 45 days 1 day Resume” |
| E7 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 2 | In Preliminary testing of the NextGen Interview Portal, NextGen Interview Portal versus Traditional recruitment methods on Technical Accuracy. | p. 5 ✓ “Table 2: PERFORMANCE COMPARISON: TRADITIONAL VS. NEXTGEN PORTAL Metric Traditional NextGen Avg Time-to-Hire 45 days 1 day Resume” |
| E8 | T2 | T2 vs C2 | O8 | full sample |  | ai_vs_no_ai |  |  | In Resume screening comparison, ML-based ranking system versus Traditional keyword-matching ATS systems on Qualified candidates recovered. | p. 5 ✓ “The ML-based ranking system recovered 23% more qualified candidates compared to traditional keyword-matching ATS systems.” |
| E9 | T3 | T3 vs C3 | O9 | full sample |  | ai_vs_ai |  |  | In Emotion detection comparison, Multimodal fusion versus Single-modality approaches on Emotion detection accuracy. | p. 6 ✓ “Speech emotion recognition added complementary information, with multimodal fusion improving overall emotion detection accuracy to 87% compared to single-modality approaches.” |
| E10 | T4 | T4 vs C4 | O10 | full sample |  | ai_variant |  |  | In Speech-to-text transcription evaluation, Noise-aware preprocessing versus Standard preprocessing on Transcription quality improvement. | p. 6 ✓ “Noise-aware preprocessing improved transcription quality in suboptimal recording conditions by 12%.” |
| E11 | T5 | T5 vs C5 | O11 | full sample |  | vs_benchmark |  |  | In Aptitude Test accuracy evaluation, Aptitude Test Module versus Manual evaluation on Grading accuracy. | p. 5 ✓ “The Aptitude Test Module demonstrated 98.2% accuracy when compared with manual evaluation across 500 test cases.” |
| E12 | T6 | T6 vs C6 | O12 | full sample |  | vs_benchmark |  |  | In NLP-based answer analysis evaluation, NLP-based answer analysis versus Human evaluators on Agreement on technical correctness. | p. 6 ✓ “NLP-based answer analysis demonstrated 88% agreement with human evaluators on technical correctness and 85% on communication quality assessment.” |
| E13 | T6 | T6 vs C6 | O13 | full sample |  | vs_benchmark |  |  | In NLP-based answer analysis evaluation, NLP-based answer analysis versus Human evaluators on Agreement on communication quality. | p. 6 ✓ “NLP-based answer analysis demonstrated 88% agreement with human evaluators on technical correctness and 85% on communication quality assessment.” |
| E14 | T7 | T7 vs C7 | O14 | full sample |  | vs_benchmark |  |  | In NLP-based skill matching evaluation, NLP-based skill matching versus Human recruiters on Agreement in identifying qualified candidates. | p. 5 ✓ “The NLP-based skill matching demonstrated 88% agreement with human recruiters in identifying qualified candidates, while significantly reducing screening time from 8 hours to 15 minutes for 100 resumes.” |

## b. The exhibits as printed

### Table 1 (p. 3) — LITERATURE REVIEW: RELATED WORK ANALYSIS AND LIMITATIONS

Cells found on the page: 10/10 (table_cells).

| Sr. | Paper Title / Authors (Year) | Methodology | Key Findings | Limitation & Our Coverage |
|---|---|---|---|---|
| 1 | Resume Screening Automation: Enhancing Recruitment with NLP & ML – Kumar, A., Sharma, R., & Patel, S. (2024) [8] | Applied NLP for candidate detail extraction; used ML models (SVM, Random Forest) for resume ranking with real-world datasets | Automated screening improved accuracy and speed compared to keyword-based filtering systems linking resume scores with real-time performance metrics. | Limitation: Focuses only on resume matching; ignores live performance or multi-round evaluation. Our Coverage: Extends to AI-based aptitude, coding, and interview rounds |
| 2 | Seeing Beyond Words: Leveraging Computer Vision for Interviewee Analysis – Pathak, M., Singh, A., & Verma, K. (2025) [9] | Proposed multimodal analysis pipeline fusing facial expressions, head pose, gestures with spoken content using computer vision and NLP models | Nonverbal cues (eye contact, micro-expressions, posture) add measurable signal and increase reliability of automated interview scoring | Limitation: Prototypes analyse signals but lack full hiring workflow integration or anti-cheating safeguards. Our Coverage: Integrates multimodal analysis with secure anti-cheating monitoring (eye, gaze, screen activity) across the recruitment pipeline. |
| 3 | A Cheating Detection System in Online Examinations – Wu, L., Zhang, H., & Chen, Y. (2022) [10] | Used webcam-based face/landmark detection, gaze estimation, and activity logging to detect suspicious behavior; generated real-time flags for proctors | Gaze and facial landmark features effectively detect common cheating behaviors (looking away, reading from sources); real-time alerts reduce incidents | Limitation: Designed only for exam proctoring; not integrated with multi-stage recruitment flows or candidate feedback. Our Coverage: Applies proctoring across all assessment rounds, sends analytics to recruiters, provides feedback to rejected candidates. |
| 4 | A Review on Speech Emotion Recognition: Methods & Datasets – Koolagudi, S. G., Murthy, Y. S., & Bhaskar, S. (2024) [11] | Systematic survey of speech emotion recognition models, datasets, and robustness strategies; compared classical acoustic and deep-learning approaches | SER methods show promising accuracy on curated datasets, but performance drops in noisy, cross-domain, or spontaneous speech like interviews | Limitation: SER methods often fail in real interview conditions with background noise, accents, or varied microphones. Our Coverage: Combines speech emotion with facial and body cues using noise-aware preprocessing for reliable real-world performance. |
| 5 | AI-Assisted Assessment of Coding Practices / Automated Code Evaluation – Johnson, M., Davis, R., & Thompson, K. (2024) [12] | Explored AI tools for automated code evaluation and feedback using static analysis and ML/LLM assistance to score code quality, correctness, and stylistic issues | Automated systems accelerate coding evaluation and provide richer feedback (complexity, edge cases), significantly reducing manual evaluator workload | Limitation: Most tools only grade correctness and style; lack secure DSA monitoring or integration with later interview scoring. Our Coverage: Conducts timed DSA rounds with automated evaluation, anti-cheat monitoring, and feeds coding scores into overall AI interview ranking. |

### Table 2 (p. 5) — PERFORMANCE COMPARISON: TRADITIONAL VS. NEXTGEN PORTAL

Cells found on the page: 12/12 (table_cells).

| Metric | Traditional | NextGen |
|---|---|---|
| Avg Time-to-Hire | 45 days | 1 day |
| Resume Screening | 8 hrs/100 | 15 min/100 |
| Screening Efficiency | Baseline | +40% |
| Bias Reduction | Baseline | +25% |
| Candidate Satisfaction | 65% | 85% |
| Assessment Integrity | 70% | 95% |
| Technical Accuracy | 75% | 92% |

### Table 3 (p. 6) — NEXTGEN PORTAL VS. EXISTING SYSTEMS

Cells found on the page: 0/0 (empty).

| Feature | Kumar | Pathak | Wu | Johnson | NextGen |
|---|---|---|---|---|---|
| Resume Screening | ✓ | – | – | – | ✓ |
| Aptitude Testing | – | – | – | – | ✓ |
| Coding Assessment | – | – | – | ✓ | ✓ |
| Sandboxed Execution | – | – | – | Partial | ✓ |
| AI Interview | – | ✓ | – | – | ✓ |
| Facial Recognition | – | ✓ | – | – | ✓ |
| Speech Emotion | – | Partial | – | – | ✓ |
| Multimodal Fusion | – | Partial | – | – | ✓ |
| Proctoring | – | – | ✓ | – | ✓ |
| Gaze Tracking | – | – | ✓ | – | ✓ |
| Multi-person Detect | – | – | Partial | – | ✓ |
| End-to-End | – | – | – | – | ✓ |
| Candidate Feedback | – | – | – | – | ✓ |

### Figure 1 (p. 2) — Figure 1. Data-to-Model Pipeline

A block diagram detailing data to model processes; no numerical effects or arms reported.

### Figure 2 (p. 3) — Figure 2. System Architecture

An architectural diagram of the system showing module connections; no numerical effects or arms reported.

### Numbers stated in the text

- p. 5 ✓ “The Resume Screening Module successfully extracted structured information from 95% of test resumes in various formats (PDF, DOCX, TXT).” — Resume screening information extraction accuracy.
- p. 5 ✓ “The NLP-based skill matching demonstrated 88% agreement with human recruiters in identifying qualified candidates, while significantly reducing screening time from 8 hours to 15 minutes for 100 resumes.” — Skill matching accuracy and screening time reduction.
- p. 5 ✓ “The ML-based ranking system recovered 23% more qualified candidates compared to traditional keyword-matching ATS systems.” — Improvement in candidate recovery using ML-based ranking.
- p. 5 ✓ “The Aptitude Test Module demonstrated 98.2% accuracy when compared with manual evaluation across 500 test cases.” — Aptitude test module grading accuracy.
- p. 5 ✓ “Integration with the proctoring module detected 94% of simulated violations during controlled testing.” — Proctoring module violation detection rate.
- p. 5 ✓ “The Coding Test Module’s sandboxed execution environment successfully processed 10,000+ code submissions across multiple languages with zero security incidents.” — Coding test submission processing volume and security outcome.
- p. 5 ✓ “Test case validation achieved 97% accuracy in identifying correct solutions, with edge case handling improving iteratively.” — Test case validation accuracy.
- p. 6 ✓ “The AI Interview Module’s speech -to-text conversion using Whisper achieved 94.3% accuracy across diverse accents and backgrounds.” — Speech-to-text conversion accuracy.
- p. 6 ✓ “Noise-aware preprocessing improved transcription quality in suboptimal recording conditions by 12%.” — Improvement in transcription quality via noise-aware preprocessing.
- p. 6 ✓ “NLP-based answer analysis demonstrated 88% agreement with human evaluators on technical correctness and 85% on communication quality assessment.” — NLP-based answer analysis agreement with human evaluators.
- p. 6 ✓ “Speech emotion recognition added complementary information, with multimodal fusion improving overall emotion detection accuracy to 87% compared to single-modality approaches.” — Multimodal fusion emotion detection accuracy.
- p. 6 ✓ “Emotion tracking across interview duration successfully identified patterns of increasing confidence in 73% of successful candidates and persistent nervousness in 68% of rejected candidates.” — Emotion tracking pattern identification rates.
- p. 6 ✓ “The Proctoring Module successfully identified 96% of simulated cheating attempts in controlled testing.” — Proctoring module simulated cheating detection rate.
- p. 6 ✓ “Behavioral anomalies (unusual typing patterns, rapid navigation) were identified with 87% accuracy.” — Behavioral anomaly detection accuracy.
- p. 6 ✓ “False positive rates remained below 5%, ensuring minimal disruption to genuine candidates.” — False positive rate in proctoring detection.
- p. 6 ✓ “Preliminary user studies with 100 recruiters and 250 candidates yielded positive feedback: 88% of recruiters reported improved decision -making confidence; 92% of recruiters valued the resume screening automation; 82% of candidates appreciated the transparent, standardized evaluation process; 91% of recruiters valued the comprehensive analytics dashboards; 79% of candidates felt the AI interview was fair and unbiased; 86% of recruiters found the multimodal assessment insights valuable; 74% of rejected candidates appreciated receiving automated feedback.” — User feedback study outcomes and sample sizes.
- p. 7 ✓ “Preliminary results demonstrate substantial improvements in key metrics: 40% enhancement in screening efficiency, 25% reduction in bias, 97.8% decrease in time-to-hire, 95% assessment integrity, and dramatic reduction in resume screening time from 8 hours to 15 minutes per 100 candidates.” — Summary of system performance improvement metrics.

## c. The estimates mapped to the estimands

### E1 — In Preliminary testing of the NextGen Interview Portal, NextGen Interview Portal versus Traditional recruitment methods on Avg Time-to-Hire.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | Table 2, col NextGen, row Avg Time-to-Hire | Raw comparison of metrics |  | 45 |  |  | 1 |  |  | 97.8% | -97.8 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “Avg Time-to-Hire \| 45 days \| 1 day” | p. 7 ✓ “Preliminary results demonstrate substantial improvements in key metrics: 40% enhancement in screening efficiency, 25% reduction in bias, 97.8% decrease in time-to-hire...” |

*Why est_E1 is the main estimate:* Main performance comparison reported in the results table.

### E2 — In Preliminary testing of the NextGen Interview Portal, NextGen Interview Portal versus Traditional recruitment methods on Resume Screening time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2 | main | Table 2, col NextGen, row Resume Screening | Raw comparison of metrics |  | 8 |  |  | 15 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Resume Screening \| 8 hrs/100 \| 15 min/100” | p. 7 ✓ “...and dramatic reduction in resume screening time from 8 hours to 15 minutes per 100 candidates.” |

*Why est_E2 is the main estimate:* Main performance comparison reported in the results table.

### E3 — In Preliminary testing of the NextGen Interview Portal, NextGen Interview Portal versus Traditional recruitment methods on Screening Efficiency.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | Table 2, col NextGen, row Screening Efficiency | Raw comparison of metrics |  |  |  |  |  |  |  | +40% | 40 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “Screening Efficiency \| Baseline \| +40%” | p. 7 ✓ “40% enhancement in screening efficiency” |

*Why est_E3 is the main estimate:* Main performance comparison reported in the results table.

### E4 — In Preliminary testing of the NextGen Interview Portal, NextGen Interview Portal versus Traditional recruitment methods on Bias Reduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | Table 2, col NextGen, row Bias Reduction | Raw comparison of metrics |  |  |  |  |  |  |  | +25% | 25 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “Bias Reduction \| Baseline \| +25%” | p. 7 ✓ “25% reduction in bias” |

*Why est_E4 is the main estimate:* Main performance comparison reported in the results table.

### E5 — In Preliminary testing of the NextGen Interview Portal, NextGen Interview Portal versus Traditional recruitment methods on Candidate Satisfaction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | Table 2, col NextGen, row Candidate Satisfaction | Raw comparison of metrics |  | 65 |  |  | 85 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Candidate Satisfaction \| 65% \| 85%” |  |

*Why est_E5 is the main estimate:* Main performance comparison reported in the results table.

### E6 — In Preliminary testing of the NextGen Interview Portal, NextGen Interview Portal versus Traditional recruitment methods on Assessment Integrity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6 | main | Table 2, col NextGen, row Assessment Integrity | Raw comparison of metrics |  | 70 |  |  | 95 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Assessment Integrity \| 70% \| 95%” | p. 7 ✓ “95% assessment integrity” |

*Why est_E6 is the main estimate:* Main performance comparison reported in the results table.

### E7 — In Preliminary testing of the NextGen Interview Portal, NextGen Interview Portal versus Traditional recruitment methods on Technical Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7 | main | Table 2, col NextGen, row Technical Accuracy | Raw comparison of metrics |  | 75 |  |  | 92 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Technical Accuracy \| 75% \| 92%” |  |

*Why est_E7 is the main estimate:* Main performance comparison reported in the results table.

### E8 — In Resume screening comparison, ML-based ranking system versus Traditional keyword-matching ATS systems on Qualified candidates recovered.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8 | main | text | Raw text comparison |  |  |  |  |  |  |  | 23% | 23 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “The ML-based ranking system recovered 23% more qualified candidates compared to traditional keyword-matching ATS systems.” |  |

*Why est_E8 is the main estimate:* Main result reported in the text for the resume screening comparison.

### E9 — In Emotion detection comparison, Multimodal fusion versus Single-modality approaches on Emotion detection accuracy.

*No estimate mapped.*

### E10 — In Speech-to-text transcription evaluation, Noise-aware preprocessing versus Standard preprocessing on Transcription quality improvement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | text | Raw text comparison |  |  |  |  |  |  |  | 12% | 12 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “Noise-aware preprocessing improved transcription quality in suboptimal recording conditions by 12%.” |  |

*Why est_E10 is the main estimate:* Main text result for speech-to-text evaluation.

### E11 — In Aptitude Test accuracy evaluation, Aptitude Test Module versus Manual evaluation on Grading accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11 | main | text | Raw text comparison |  |  |  |  |  |  | 500 | 98.2% | 98.2 | other | percent |  |  |  |  |  |  | p. 5 ✓ “The Aptitude Test Module demonstrated 98.2% accuracy when compared with manual evaluation across 500 test cases.” |  |

*Why est_E11 is the main estimate:* Main text result for aptitude test evaluation.

### E12 — In NLP-based answer analysis evaluation, NLP-based answer analysis versus Human evaluators on Agreement on technical correctness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12 | main | text | Raw text comparison |  |  |  |  |  |  |  | 88% | 88 | other | percent |  |  |  |  |  |  | p. 6 ✓ “NLP-based answer analysis demonstrated 88% agreement with human evaluators on technical correctness and 85% on communication quality assessment.” |  |

*Why est_E12 is the main estimate:* Main text result for NLP-based answer analysis.

### E13 — In NLP-based answer analysis evaluation, NLP-based answer analysis versus Human evaluators on Agreement on communication quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13 | main | text | Raw text comparison |  |  |  |  |  |  |  | 85% | 85 | other | percent |  |  |  |  |  |  | p. 6 ✓ “NLP-based answer analysis demonstrated 88% agreement with human evaluators on technical correctness and 85% on communication quality assessment.” |  |

*Why est_E13 is the main estimate:* Main text result for NLP-based answer analysis.

### E14 — In NLP-based skill matching evaluation, NLP-based skill matching versus Human recruiters on Agreement in identifying qualified candidates.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | text | Raw text comparison |  |  |  |  |  |  |  | 88% | 88 | other | percent |  |  |  |  |  |  | p. 5 ✓ “The NLP-based skill matching demonstrated 88% agreement with human recruiters in identifying qualified candidates...” |  |

*Why est_E14 is the main estimate:* Main text result for NLP-based skill matching.

### Estimands without a number

- E9: The text describes an improvement over single-modality approaches but only reports the multimodal accuracy (87%), without the baseline or the difference.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "descriptive" (p. 5 ✓) |
| identification_strategy | "none" (p. 5 ✓) |
| experimental_design | "not_applicable" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 6 ✓) |
| data_source | ["experimental_data"] (p. 6 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 350 (p. 6 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 6 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 6 ✓) |
| study_notes | "The paper provides limited methodological details regarding the experimental setup for the preliminary user studies and system tests, making it somewhat ambiguous whether actual real-world tasks were performed in an experimental setting or if these are system benchmarks." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Preliminary testing of the NextGen Interview Portal" |
| task_label | "evaluating_classifying" (p. 5 ✓) |
| soc_major_group | "13" (p. 6 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "A holistic evaluation of the full platform by recruiters and candidates." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Traditional recruitment methods" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 5 ✓) |
| sample_population | "100 recruiters and 250 candidates" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Traditional recruitment methods without the NextGen portal." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "NextGen Interview Portal" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "100 recruiters and 250 candidates" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | null (p. 1 ✓) |
| arm_description | "The NextGen Interview Portal, an AI-powered virtual recruitment system." (p. 1 ✓) |
| arm_notes | null |
| ai_model | "NextGen Interview Portal" (p. 5 ✓) |
| ai_role | "ai_acts_human_oversees" (p. 1 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | true (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Resume Screening Module's ML-based ranking system" |
| task_label | "evaluating_classifying" (p. 5 ✓) |
| soc_major_group | "13" (p. 5 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "AI tool performance evaluation compared to baseline legacy software." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Traditional keyword-matching ATS systems" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 5 ✓) |
| sample_population | "Test resumes" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Traditional applicant tracking systems using keyword matching." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ML-based ranking system" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "Test resumes" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "An ML-based resume ranking system using NLP and machine learning classifiers." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "ML-based ranking system" (p. 5 ✓) |
| ai_role | "ai_only" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Multimodal fusion approach for emotion detection" |
| task_label | "evaluating_classifying" (p. 6 ✓) |
| soc_major_group | "not_applicable" (p. 6 ✓) |
| task_structure | "closed" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Evaluating fusion models versus individual modality models." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Single-modality approaches" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "Candidate interview signals" (p. 6 ✓) |
| sample_population_type | "ai_alone" (p. 6 ✓) |
| sample_expertise | "not_applicable" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Emotion detection using single-modality approaches (e.g., facial or speech only)." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Single-modality approaches" (p. 6 ✓) |
| ai_role | "ai_only" (p. 6 ✓) |
| ai_use_required | "required" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Multimodal fusion" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Candidate interview signals" (p. 6 ✓) |
| sample_population_type | "ai_alone" (p. 6 ✓) |
| sample_expertise | "not_applicable" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Multimodal fusion combining facial, speech, and gestural cues." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Multimodal fusion" (p. 6 ✓) |
| ai_role | "ai_only" (p. 6 ✓) |
| ai_use_required | "required" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Speech-to-text conversion using noise-aware preprocessing" |
| task_label | "other" [proposed: transcription] (p. 6 ✓) |
| soc_major_group | "not_applicable" (p. 6 ✓) |
| task_structure | "closed" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Transcription quality evaluated algorithmically." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Standard preprocessing" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "Candidate audio responses" (p. 6 ✓) |
| sample_population_type | "ai_alone" (p. 6 ✓) |
| sample_expertise | "not_applicable" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Standard speech-to-text conversion without noise-aware preprocessing." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Whisper without noise-aware preprocessing" (p. 6 ✓) |
| ai_role | "ai_only" (p. 6 ✓) |
| ai_use_required | "required" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Noise-aware preprocessing" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Candidate audio responses" (p. 6 ✓) |
| sample_population_type | "ai_alone" (p. 6 ✓) |
| sample_expertise | "not_applicable" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Noise-aware preprocessing applied to speech-to-text conversion." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Whisper with noise-aware preprocessing" (p. 6 ✓) |
| ai_role | "ai_only" (p. 6 ✓) |
| ai_use_required | "required" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Aptitude Test Module's grading accuracy" |
| task_label | "evaluating_classifying" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Evaluating algorithmic scoring vs manual scoring." |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Manual evaluation" |
| is_baseline | true |
| control_type | "expert_benchmark" (p. 5 ✓) |
| sample_population | "manual evaluation" (p. 5 ✓) |
| sample_population_type | "general_population" (p. 5 ✓) |
| sample_expertise | "not_stated" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 500 (p. 5 ✓) |
| arm_description | "Manual evaluation of aptitude test cases serving as the ground truth." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Aptitude Test Module" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "500 test cases" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 500 (p. 5 ✓) |
| arm_description | "Automated grading algorithm of the Aptitude Test Module." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Aptitude Test Module" (p. 5 ✓) |
| ai_role | "ai_only" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "NLP-based answer analysis evaluation" |
| task_label | "evaluating_classifying" (p. 6 ✓) |
| soc_major_group | "13" (p. 6 ✓) |
| task_structure | "closed" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Evaluating the NLP model against human evaluators." |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Human evaluators" |
| is_baseline | true |
| control_type | "expert_benchmark" (p. 6 ✓) |
| sample_population | "human evaluators" (p. 6 ✓) |
| sample_population_type | "general_population" (p. 6 ✓) |
| sample_expertise | "not_stated" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Human evaluators assessing technical correctness and communication quality." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "NLP-based answer analysis" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Interview answers" (p. 6 ✓) |
| sample_population_type | "ai_alone" (p. 6 ✓) |
| sample_expertise | "not_applicable" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "NLP algorithms performing semantic and sentiment analysis on interview answers." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "NLP algorithms" (p. 6 ✓) |
| ai_role | "ai_only" (p. 6 ✓) |
| ai_use_required | "required" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
| task_name | "NLP-based skill matching evaluation" |
| task_label | "evaluating_classifying" (p. 5 ✓) |
| soc_major_group | "13" (p. 5 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Evaluating the skill matching model against recruiters." |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Human recruiters" |
| is_baseline | true |
| control_type | "expert_benchmark" (p. 5 ✓) |
| sample_population | "human recruiters" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 100 (p. 5 ✓) |
| arm_description | "Human recruiters manually identifying qualified candidates." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "NLP-based skill matching" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "100 resumes" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 100 (p. 5 ✓) |
| arm_description | "NLP-based skill matching semantic models to compare skills with job requirements." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "NLP-based skill matching" (p. 5 ✓) |
| ai_role | "ai_only" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

7 task(s), 14 arm(s), 26 result row(s) (13 reference-arm rows, 26 marked main). Quotes found: 261/261.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Avg Time-to-Hire | full sample |  | reference | ✓ |  | 45 |  |  |  |  | Table 2, col NextGen, row Avg Time-to-Hire |
| T1 | T1 | C | Avg Time-to-Hire | full sample |  | main | ✓ |  | 1 |  | 97.8% |  |  | Table 2, col NextGen, row Avg Time-to-Hire |
| T1 | C |  | Resume Screening time | full sample |  | reference | ✓ |  | 8 |  |  |  |  | Table 2, col NextGen, row Resume Screening |
| T1 | T1 | C | Resume Screening time | full sample |  | main | ✓ |  | 15 |  |  |  |  | Table 2, col NextGen, row Resume Screening |
| T1 | C |  | Screening Efficiency | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col NextGen, row Screening Efficiency |
| T1 | T1 | C | Screening Efficiency | full sample |  | main | ✓ |  |  |  | +40% |  |  | Table 2, col NextGen, row Screening Efficiency |
| T1 | C |  | Bias Reduction | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col NextGen, row Bias Reduction |
| T1 | T1 | C | Bias Reduction | full sample |  | main | ✓ |  |  |  | +25% |  |  | Table 2, col NextGen, row Bias Reduction |
| T1 | C |  | Candidate Satisfaction | full sample |  | reference | ✓ |  | 65 |  |  |  |  | Table 2, col NextGen, row Candidate Satisfaction |
| T1 | T1 | C | Candidate Satisfaction | full sample |  | main | ✓ |  | 85 |  |  |  |  | Table 2, col NextGen, row Candidate Satisfaction |
| T1 | C |  | Assessment Integrity | full sample |  | reference | ✓ |  | 70 |  |  |  |  | Table 2, col NextGen, row Assessment Integrity |
| T1 | T1 | C | Assessment Integrity | full sample |  | main | ✓ |  | 95 |  |  |  |  | Table 2, col NextGen, row Assessment Integrity |
| T1 | C |  | Technical Accuracy | full sample |  | reference | ✓ |  | 75 |  |  |  |  | Table 2, col NextGen, row Technical Accuracy |
| T1 | T1 | C | Technical Accuracy | full sample |  | main | ✓ |  | 92 |  |  |  |  | Table 2, col NextGen, row Technical Accuracy |
| T2 | C2 |  | Qualified candidates recovered | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Qualified candidates recovered | full sample |  | main | ✓ |  |  |  | 23% |  |  | text |
| T4 | C4 |  | Transcription quality improvement | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T4 | C4 | Transcription quality improvement | full sample |  | main | ✓ |  |  |  | 12% |  |  | text |
| T5 | C5 |  | Grading accuracy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T5 | T5 | C5 | Grading accuracy | full sample |  | main | ✓ |  |  |  | 98.2% |  |  | text |
| T6 | C6 |  | Agreement on technical correctness | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T6 | T6 | C6 | Agreement on technical correctness | full sample |  | main | ✓ |  |  |  | 88% |  |  | text |
| T6 | C6 |  | Agreement on communication quality | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T6 | T6 | C6 | Agreement on communication quality | full sample |  | main | ✓ |  |  |  | 85% |  |  | text |
| T7 | C7 |  | Agreement in identifying qualified candidates | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T7 | T7 | C7 | Agreement in identifying qualified candidates | full sample |  | main | ✓ |  |  |  | 88% |  |  | text |

### Checks: 2 failing, 2 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 350 does not appear in its quote
- **fail** `estimates[est_E1]` source_cell_mismatch: effect -97.8 is not printed in the cited cell “1 day” (Table 2, row “Avg Time-to-Hire”, column “NextGen”)
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “Traditional” of Table 2 is never cited although the panel is in use
- **warn** `estimates[est_E1]` implausible_ratio: the effect amounts to a factor of 0.022 against the reference arm: check the units, the reference mean and whether a person did the work in both arms

## Stability across runs (primary vs r2)

- tasks: 7 of 7 aligned (7 in r2); arms 14 of 14; outcomes 14 of 14
- estimands: 14 in both runs, 0 only here, 0 only in r2
- estimates: 13 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 9/14, tasks 26/28, arms 102/112
- design cells over 0 runs and the primary: 129 agree, 20 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.scale`: 'micro' by 2 of 3 readings; also meso (1)
- `study.research_design`: 3 readings, no majority: descriptive (1), quasi_experiment (1), other (1)
- `study.experimental_design`: None by 2 of 3 readings; also not_applicable (1)
- `study.unit_of_analysis`: 'individual' by 2 of 3 readings; also other (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('other',) (1)
- `study.focus_dimension`: ('demand', 'supply') by 2 of 3 readings; also ('supply',) (1)
- `tasks[0].arms[0].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also other (1)
- `tasks[0].arms[0].sample_expertise`: 'expert' by 2 of 3 readings; also mixed (1)
- `tasks[0].arms[1].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also other (1)
- `tasks[0].arms[1].sample_expertise`: 'expert' by 2 of 3 readings; also mixed (1)
- `tasks[0].arms[1].ai_role`: 'ai_acts_human_oversees' by 2 of 3 readings; also ai_advice (1)
- `tasks[0].arms[1].is_agentic`: True by 2 of 3 readings; also False (1)
- `tasks[3].task_label`: 'other' by 2 of 3 readings; also translation (1)
- `tasks[4].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 25 (1)
- `tasks[4].arms[0].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also general_population (1)
- `tasks[4].arms[0].sample_expertise`: 'expert' by 2 of 3 readings; also not_stated (1)
- `tasks[5].soc_major_group`: '13' by 2 of 3 readings; also not_applicable (1)
- `tasks[5].task_structure`: 'closed' by 2 of 3 readings; also open_ended (1)
- `tasks[5].arms[0].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also general_population (1)
- `tasks[5].arms[0].sample_expertise`: 'expert' by 2 of 3 readings; also not_stated (1)
- `tasks[6].task_structure`: 'closed' by 2 of 3 readings; also open_ended (1)
