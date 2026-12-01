# Split extraction, a trial — Effectiveness of DeepSeek-Integrated Case-Based Collaborative Learning in Oncology Clerkship: A Mixed-Methods, Nonrandomized Quasi-Experimental Study (Preprint) (7108d476cb49)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 82,228 input and 63,516 output tokens, about $0.93. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Oncology clerkship program | Students participated in an 18-hour oncology clerkship program utilizing case-based collaborative learning. Their coursework consisted of producing case discussion reports, MDT treatment plans, and health education works. They additionally completed post-clerkship questionnaires assessing teamwork attitudes (T-TAQ) and teaching satisfaction. The experimental group also completed a DeepSeek perception scale. Note: Post-clerkship summative assessments (a theoretical examination and an OSCE) were taken afterwards without AI and are thus excluded as outcomes. | 412 fourth-year clinical medicine undergraduates | p. 9 ✓ “A total of 412 fourth-year clinical medicine undergraduates who completed the oncology clerkship between June 2024 and June 2025 were enrolled.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group (traditional CBCL) | Traditional Case-Based Collaborative Learning (CBCL) without DeepSeek. | Batches 1 through 10 | 207 | p. 9 ✓ “Batches 1 through 10 (n=207, 50.2%) constituted the control group and received traditional CBCL teaching” | p. 10 ✓ “Control group instructors received the same foundational teaching training as experimental group instructors but did not undergo DeepSeek-specific training” |
| T1 | T1 |  |  | Experimental group (DIC model) | DeepSeek-integrated Case-Based Collaborative Learning (DIC) model utilizing a locally deployed DeepSeek-R1 671B model for exploration, decision-making, and knowledge translation. | Batches 11 through 20 | 205 | p. 10 ✓ “et al (n=205, 49.8%) formed the experimental group and received the DIC teaching model” | p. 11 ✓ “The experimental group received CBCL teaching augmented by a locally deployed DeepSeek-R1 671B model accessible through the hospital's physician workstation system.” |
| C2 | T1 | yes | none | No comparison (single-arm descriptive statistics) | None; serves as a dummy reference for single-arm descriptive measurements taken on the experimental group only. | Experimental group only | 205 | p. 9 ✗ “batches 11 through 20 (n=205, 49.8%) formed the experimental group” | p. 13 ✓ “Administered to the experimental group only, comprising 20 items across four modules: perceived ease of use, perceived usefulness, learning effectiveness” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Case discussion report score | 100-point scale | up | performance | rating | productivity_quality | output | Blinded assessments by two independent senior faculty members using a standardized 100-point scoring rubric. | p. 13 ✓ “Case discussion report: Assessed on case analysis depth, sufficiency of evidence-based reasoning, and logical framework completeness.” |
| O2 | MDT treatment plan score | 100-point scale | up | performance | rating | productivity_quality | output | Blinded assessments by two independent senior faculty members using a standardized 100-point scoring rubric. | p. 13 ✓ “MDT treatment plan: Evaluated across four dimensions: evidence quality, logical rigor, treatment protocol adherence, and teamwork demonstration.” |
| O3 | Health education works score | 100-point scale | up | performance | rating | productivity_quality | output | Blinded assessments by two independent senior faculty members using a standardized 100-point scoring rubric. | p. 13 ✓ “Health education works: Evaluated on scientific accuracy, accessibility, creativity, and presentation quality.” |
| O4 | T-TAQ Team structure score | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported through a questionnaire assessing teamwork attitudes. | p. 13 ✓ “A culturally adapted Chinese version comprising 30 items across five dimensions (team structure, leadership, situation monitoring, mutual support, and communication)” |
| O5 | T-TAQ Leadership score | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported through a questionnaire assessing teamwork attitudes. | p. 16 ✓ “Notably, the largest improvements were observed in mutual support (posttest: 4.26 [SD 0.44] vs 3.85 [SD 0.47]) and leadership (4.27 [SD 0.44] vs 3.89 [SD 0.42])” |
| O6 | T-TAQ Situation monitoring score | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported through a questionnaire assessing teamwork attitudes. | p. 16 ✓ “Table 3. Comparison of T-TAQ Dimension Scores Between Groups: Pretest and Posttest (Mean [SD])” |
| O7 | T-TAQ Mutual support score | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported through a questionnaire assessing teamwork attitudes. | p. 16 ✓ “suggesting that the DIC model was particularly effective in fostering collaborative support behaviors and distributed leadership within learning teams.” |
| O8 | T-TAQ Communication score | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported through a questionnaire assessing teamwork attitudes. | p. 16 ✓ “ANCOVA results, controlling for pretest baseline scores, revealed that the experimental group demonstrated significantly higher posttest scores across all 5 T-TAQ dimensions” |
| O9 | T-TAQ Total aggregated score | 25-point aggregated score | up | subjective |  | secondary_outcome | worker | Self-reported through a questionnaire assessing teamwork attitudes, aggregating five dimensions. | p. 16 ✓ “The total posttest score difference was 1.79 points (95% CI 1.60-1.97).” |
| O10 | Teaching content satisfaction | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported through a post-clerkship teaching satisfaction questionnaire. | p. 13 ✓ “Teaching satisfaction questionnaire: A post-clerkship assessment covering four dimensions: teaching content, instructional design, faculty support, and overall effectiveness.” |
| O11 | Instructional design satisfaction | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported through a post-clerkship teaching satisfaction questionnaire. | p. 16 ✓ “The most pronounced differences were observed in instructional design (4.62 [SD 0.49] vs 3.48 [SD 0.35]; t=https” |
| O12 | Faculty support satisfaction | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported through a post-clerkship teaching satisfaction questionnaire. | p. 16 ✓ “The experimental group reported significantly higher scores across all 4 dimensions of the teaching satisfaction questionnaire” |
| O13 | Overall effectiveness satisfaction | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported through a post-clerkship teaching satisfaction questionnaire. | p. 17 ✓ “and overall effectiveness (4.61 [SD 0.49] vs 3.62 [SD 0.63]; t=-17.789; P<.001), indicating that students perceived the DIC model as a substantial improvement” |
| O14 | Teaching satisfaction Total aggregated score | 20-point aggregated score | up | subjective |  | secondary_outcome | worker | Self-reported through a post-clerkship teaching satisfaction questionnaire, aggregating four dimensions. | p. 16 ✓ “The total score difference was 3.37 points (95% CI 3.17-3.57).” |
| O15 | Perceived ease of use of DeepSeek | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported through a 20-item perception questionnaire. | p. 17 ✓ “Perceived ease of use received the highest rating (4.46 [SD 0.50]), while perceived usefulness (4.10 [SD 0.70]) and learning effectiveness (4.20 [SD 0.68]) also demonstrated strong positive perceptions.” |
| O16 | Perceived usefulness of DeepSeek | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported through a 20-item perception questionnaire. | p. 13 ✓ “DeepSeek usage and perception scale: Administered to the experimental group only, comprising 20 items across four modules” |
| O17 | Learning effectiveness perception of DeepSeek | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported through a 20-item perception questionnaire. | p. 17 ✓ “Table 5. DeepSeek-Assisted Learning Perception Questionnaire Scores in the Experimental Group (Mean [SD])” |
| O18 | Overall satisfaction with DeepSeek | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported through a 20-item perception questionnaire. | p. 17 ✓ “All subscale and total Cronbach's alpha coefficients were >=0.77, indicating acceptable to good internal consistency reliability.” |
| O19 | DeepSeek Usage Perception Total aggregated score | 20-point aggregated score | up | subjective |  | secondary_outcome | worker | Self-reported through a 20-item perception questionnaire. | p. 17 ✓ “and learning effectiveness (4.20 [SD 0.68]) also demonstrated strong positive perceptions. The aggregated 20-point perception score was 16.93 (SD 1.34).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on Case discussion report score. | p. 15 ✓ “Case discussion report scores were higher in the DIC group (89.1 [SD 6.0] vs 77.1 [SD 8.5]; mean difference 11.95, 95% CI 10.52-13.37; t=-16.469; P<.001; Cohen's d=1.63)” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on MDT treatment plan score. | p. 15 ✓ “as were MDT treatment plan scores (89.0 [SD 3.0] vs 75.8 [SD 5.3]; mean difference 13.24, 95% CI 12.40-14.08; t=-31.047; P<.001; Cohen's d=3.07)” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on Health education works score. | p. 15 ✓ “and health education works scores (88.8 [SD 3.3] vs 77.4 [SD 6.8]; mean difference 11.43, 95% CI 10.39-12.47; t=-21.568; P<.001; Cohen's d=2.13).” |
| E4 | T1 | T1 vs C | O4 | full sample | post-clerkship (posttest) | ai_vs_no_ai |  | Table 3 | In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on T-TAQ Team structure score, at post-clerkship (posttest). | p. 16 ✓ “Team structure 3.82 (0.58) 3.87 (0.46) 3.81 (0.59) 4.23 (0.43) <0.001” |
| E5 | T1 | T1 vs C | O5 | full sample | post-clerkship (posttest) | ai_vs_no_ai |  | Table 3 | In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on T-TAQ Leadership score, at post-clerkship (posttest). | p. 16 ✓ “Leadership 3.91 (0.65) 3.89 (0.42) 3.83 (0.61) 4.27 (0.44) <0.001” |
| E6 | T1 | T1 vs C | O6 | full sample | post-clerkship (posttest) | ai_vs_no_ai |  | Table 3 | In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on T-TAQ Situation monitoring score, at post-clerkship (posttest). | p. 16 ✓ “Situation monitoring 3.82 (0.70) 4.04 (0.21) 3.84 (0.71) 4.30 (0.46) <0.001” |
| E7 | T1 | T1 vs C | O7 | full sample | post-clerkship (posttest) | ai_vs_no_ai |  | Table 3 | In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on T-TAQ Mutual support score, at post-clerkship (posttest). | p. 16 ✓ “Mutual support 3.69 (0.75) 3.85 (0.47) 3.62 (0.79) 4.26 (0.44) <0.001” |
| E8 | T1 | T1 vs C | O8 | full sample | post-clerkship (posttest) | ai_vs_no_ai |  | Table 3 | In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on T-TAQ Communication score, at post-clerkship (posttest). | p. 16 ✓ “Communication 3.81 (0.53) 3.88 (0.44) 3.80 (0.50) 4.27 (0.44) <0.001” |
| E9 | T1 | T1 vs C | O9 | full sample | post-clerkship (posttest) | ai_vs_no_ai |  | Table 3 | In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on T-TAQ Total aggregated score, at post-clerkship (posttest). | p. 16 ✓ “Total aggregated score 19.04 (1.37) 19.54 (0.94) 18.90 (1.39) 21.33 (0.96) <0.001” |
| E10 | T1 | T1 vs C | O10 | full sample | post-clerkship (posttest) | ai_vs_no_ai |  | Table 4 | In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on Teaching content satisfaction, at post-clerkship (posttest). | p. 17 ✓ “Teaching content 3.67 (0.57) 4.36 (0.48) -13.259 <.001” |
| E11 | T1 | T1 vs C | O11 | full sample | post-clerkship (posttest) | ai_vs_no_ai |  | Table 4 | In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on Instructional design satisfaction, at post-clerkship (posttest). | p. 17 ✓ “Instructional design 3.48 (0.35) 4.62 (0.49) -21.545 <.001” |
| E12 | T1 | T1 vs C | O12 | full sample | post-clerkship (posttest) | ai_vs_no_ai |  | Table 4 | In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on Faculty support satisfaction, at post-clerkship (posttest). | p. 17 ✓ “Faculty support 3.82 (0.61) 4.36 (0.48) -10.030 <.001” |
| E13 | T1 | T1 vs C | O13 | full sample | post-clerkship (posttest) | ai_vs_no_ai |  | Table 4 | In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on Overall effectiveness satisfaction, at post-clerkship (posttest). | p. 17 ✓ “Overall effectiveness 3.62 (0.63) 4.61 (0.49) -17.789 <.001” |
| E14 | T1 | T1 vs C | O14 | full sample | post-clerkship (posttest) | ai_vs_no_ai |  | Table 4 | In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on Teaching satisfaction Total aggregated score, at post-clerkship (posttest). | p. 17 ✓ “Total aggregated score 14.58 (1.09) 17.96 (0.98) -32.943 <.001” |
| E15 | T1 | T1 vs C2 | O15 | full sample | post-clerkship (posttest) | other |  | Table 5 | In Oncology clerkship program, Experimental group (DIC model) versus No comparison (single-arm descriptive statistics) on Perceived ease of use of DeepSeek, at post-clerkship (posttest). | p. 17 ✓ “Perceived ease of use 5 0.78 4.46 (0.50)” |
| E16 | T1 | T1 vs C2 | O16 | full sample | post-clerkship (posttest) | other |  | Table 5 | In Oncology clerkship program, Experimental group (DIC model) versus No comparison (single-arm descriptive statistics) on Perceived usefulness of DeepSeek, at post-clerkship (posttest). | p. 18 ✓ “Perceived usefulness 5 0.83 4.10 (0.70)” |
| E17 | T1 | T1 vs C2 | O17 | full sample | post-clerkship (posttest) | other |  | Table 5 | In Oncology clerkship program, Experimental group (DIC model) versus No comparison (single-arm descriptive statistics) on Learning effectiveness perception of DeepSeek, at post-clerkship (posttest). | p. 18 ✓ “Learning effectiveness 5 0.83 4.20 (0.68)” |
| E18 | T1 | T1 vs C2 | O18 | full sample | post-clerkship (posttest) | other |  | Table 5 | In Oncology clerkship program, Experimental group (DIC model) versus No comparison (single-arm descriptive statistics) on Overall satisfaction with DeepSeek, at post-clerkship (posttest). | p. 18 ✓ “Overall satisfaction 5 0.85 4.17 (0.69)” |
| E19 | T1 | T1 vs C2 | O19 | full sample | post-clerkship (posttest) | other |  | Table 5 | In Oncology clerkship program, Experimental group (DIC model) versus No comparison (single-arm descriptive statistics) on DeepSeek Usage Perception Total aggregated score, at post-clerkship (posttest). | p. 18 ✓ “Total aggregated score 20 0.77 16.93 (1.34)” |

## b. The exhibits as printed

### Table 1 (p. 14) — Available Baseline Characteristics Derived From the Deidentified Teaching Registry

Cells found on the page: 23/23 (table_cells).

| Characteristic | Control group (n=207) | DIC group (n=205) | P value |
|---|---|---|---|
| Clerkship batch range | Batches 1-10 | Batches 11-20 | -- |
| Students per batch, median (range) | 21 (19-22) | 21 (19-21) | -- |
| T-TAQ team structure pretest | 3.82 (0.58) | 3.81 (0.59) | 0.920 |
| T-TAQ leadership pretest | 3.91 (0.65) | 3.83 (0.61) | 0.182 |
| T-TAQ situation monitoring pretest | 3.82 (0.70) | 3.84 (0.71) | 0.737 |
| T-TAQ mutual support pretest | 3.69 (0.75) | 3.62 (0.79) | 0.357 |
| T-TAQ communication pretest | 3.81 (0.53) | 3.80 (0.50) | 0.834 |
| T-TAQ total pretest (25-point aggregated score) | 19.04 (1.37) | 18.90 (1.39) | 0.283 |

*Notes:* The aggregated T-TAQ and satisfaction totals represent the summed domain scores used in the institutional teaching evaluation system.

### Table 2 (p. 15) — Comparison of Summative and Process Assessment Scores Between Groups (Mean [SD])

Cells found on the page: 23/23 (table_cells).

| Assessment | Control group (n=207) | DIC group (n=205) | t value | P value | Cohen's d |
|---|---|---|---|---|---|
| Theoretical examination | 87.6 (6.1) | 86.9 (5.7) | 1.268 | 0.206 | -- |
| OSCE clinical skills | 92.9 (3.0) | 93.3 (3.2) | -1.426 | 0.155 | -- |
| Case discussion report | 77.1 (8.5) | 89.1 (6.0) | -16.469 | < 0.001 | 1.63 |
| MDT treatment plan | 75.8 (5.3) | 89.0 (3.0) | -31.047 | < 0.001 | 3.07 |
| Health education works | 77.4 (6.8) | 88.8 (3.3) | -21.568 | < 0.001 | 2.13 |

### Table 3 (p. 16) — Comparison of T-TAQ Dimension Scores Between Groups: Pretest and Posttest (Mean [SD])

Cells found on the page: 30/30 (table_cells).

| Dimension | Control pretest | Control posttest | DIC pretest | DIC posttest | P value |
|---|---|---|---|---|---|
| Team structure | 3.82 (0.58) | 3.87 (0.46) | 3.81 (0.59) | 4.23 (0.43) | <0.001 |
| Leadership | 3.91 (0.65) | 3.89 (0.42) | 3.83 (0.61) | 4.27 (0.44) | <0.001 |
| Situation monitoring | 3.82 (0.70) | 4.04 (0.21) | 3.84 (0.71) | 4.30 (0.46) | <0.001 |
| Mutual support | 3.69 (0.75) | 3.85 (0.47) | 3.62 (0.79) | 4.26 (0.44) | <0.001 |
| Communication | 3.81 (0.53) | 3.88 (0.44) | 3.80 (0.50) | 4.27 (0.44) | <0.001 |
| Total aggregated score | 19.04 (1.37) | 19.54 (0.94) | 18.90 (1.39) | 21.33 (0.96) | <0.001 |

*Notes:* P values derived from ANCOVA controlling for pretest scores.

### Table 4 (p. 17) — Comparison of Teaching Satisfaction Questionnaire Scores Between Groups (Mean [SD])

Cells found on the page: 20/20 (table_cells).

| Dimension | Control group (n=207) | DIC group (n=205) | t value | P value |
|---|---|---|---|---|
| Teaching content | 3.67 (0.57) | 4.36 (0.48) | -13.259 | <.001 |
| Instructional design | 3.48 (0.35) | 4.62 (0.49) | -21.545 | <.001 |
| Faculty support | 3.82 (0.61) | 4.36 (0.48) | -10.030 | <.001 |
| Overall effectiveness | 3.62 (0.63) | 4.61 (0.49) | -17.789 | <.001 |
| Total aggregated score | 14.58 (1.09) | 17.96 (0.98) | -32.943 | <.001 |

### Table 5 (p. 17) — DeepSeek-Assisted Learning Perception Questionnaire Scores in the Experimental Group (Mean [SD])

Cells found on the page: 15/15 (table_cells).

| Dimension | Items | Cronbach's alpha | Mean score |
|---|---|---|---|
| Perceived ease of use | 5 | 0.78 | 4.46 (0.50) |
| Perceived usefulness | 5 | 0.83 | 4.10 (0.70) |
| Learning effectiveness | 5 | 0.83 | 4.20 (0.68) |
| Overall satisfaction | 5 | 0.85 | 4.17 (0.69) |
| Total aggregated score | 20 | 0.77 | 16.93 (1.34) |

### Table 6 (p. 18) — Qualitative Analysis: Themes, Subthemes, and Illustrative Quotations

Cells found on the page: 8/8 (table_cells).

| Theme | Subtheme (n) | Illustrative quotation |
|---|---|---|
| Cognitive scaffolding | Knowledge support (11) | "AI built an analytical framework for me, lowered the knowledge threshold, and enabled me to quickly enter a learning-ready state." |
| Cognitive scaffolding | Pathway guidance (9) | "DeepSeek can rapidly organize disease characteristics, clarify core diagnostic-therapeutic contradictions, and provide clear clinical reasoning pathways." |
| Critical awakening | Evidence-based analysis (7) | "AI not only provides treatment recommendations but also supplies evidence-based rationale, saving considerable time on literature searches." |
| Critical awakening | Information verification (9) | "I cross-reference AI-generated treatment plans against authoritative sources from different databases to ensure information accuracy." |
| Empowerment effects | Team participation (11) | "DeepSeek made me more willing to exchange ideas with classmates during simulated discussions; my sense of participation was noticeably enhanced." |
| Empowerment effects | Decision confidence (13) | "After repeatedly discussing and refining plans with classmates based on AI-provided evidence, I feel much more confident in our final decisions." |
| Metacognitive reflection | Cognitive vigilance (8) | "AI may overlook individual patient differences when handling complex cases and cannot replace humanistic care." |
| Metacognitive reflection | Ethical reasoning (7) | "If we become overly dependent on AI and it provides biased clinical recommendations, who should bear the responsibility?" |

### Numbers stated in the text

- p. 8 ✓ “DeepSeek-R1 is a domestically developed open-source LLM with 671 billion parameters that demonstrates strong reasoning capabilities across medical knowledge domains [22,23].” — DeepSeek model parameter size
- p. 9 ✓ “The oncology clerkship program is a required component of the fourth-year clinical medicine undergraduate curriculum and comprises 18 contact hours of structured teaching activities.” — Structure of the oncology clerkship program
- p. 9 ✓ “A total of 412 fourth-year clinical medicine undergraduates who completed the oncology clerkship between June 2024 and June 2025 were enrolled.” — Total enrolled sample size
- p. 9 ✓ “Students were assigned to 20 sequential clerkship batches according to the institutional academic schedule.” — Number of clerkship batches
- p. 12 ✓ “Students worked in groups of 4-5, using DeepSeek to retrieve information, synthesize evidence, and construct preliminary knowledge frameworks in preparation for classroom discussions.” — Group size during pre-class exploration
- p. 13 ✓ “Two independent senior faculty members (associate chief physician or above) who were not involved in teaching conducted blinded assessments of student outputs using standardized 100-point scoring rubrics.” — Assessors and scoring rubric scale
- p. 13 ✓ “All scales employed 5-point Likert scoring (1=strongly disagree to 5=strongly agree).” — Scoring scale for questionnaires
- p. 13 ✓ “Questionnaires were distributed and collected on-site with a 100% effective response rate.” — Response rate for questionnaires
- p. 13 ✓ “A culturally adapted Chinese version comprising 30 items across five dimensions (team structure, leadership, situation monitoring, mutual support, and communication) was administered at both pre-clerkship (pretest) and post-clerkship (posttest) timepoints to assess changes in teamwork attitudes and competencies.” — Items and dimensions in T-TAQ
- p. 13 ✓ “Semi-structured in-depth interviews were conducted with 15 randomly selected students from the experimental group, each lasting 15-20 minutes.” — Sample size and duration for qualitative interviews
- p. 14 ✓ “A total of 412 students were included in the analysis, with 207 in the control group and 205 in the experimental group.” — Sample sizes included in the analysis
- p. 14 ✓ “Median batch size was 21 students in both groups (Table 1).” — Median number of students per batch
- p. 15 ✓ “As shown in Table 2, no statistically significant differences were observed between groups in theoretical examination scores (control: 87.6 [SD 6.1] vs experimental: 86.9 [SD 5.7]; mean difference -0.73, 95% CI -1.87 to 0.40; t=1.268; P=.206) or OSCE clinical skills scores (92.9 [SD 3.0] vs 93.3 [SD 3.2]; mean difference 0.44, 95% CI -0.17 to 1.04; t=-1.426; P=.155), indicating similar foundational knowledge acquisition and basic clinical competency across the 2 teaching approaches.” — Theoretical and OSCE scores comparison
- p. 15 ✓ “Case discussion report scores were higher in the DIC group (89.1 [SD 6.0] vs 77.1 [SD 8.5]; mean difference 11.95, 95% CI 10.52-13.37; t=-16.469; P<.001; Cohen's d=1.63), as were MDT treatment plan scores (89.0 [SD 3.0] vs 75.8 [SD 5.3]; mean difference 13.24, 95% CI 12.40-14.08; t=-31.047; P<.001; Cohen's d=3.07) and health education works scores (88.8 [SD 3.3] vs 77.4 [SD 6.8]; mean difference 11.43, 95% CI 10.39-12.47; t=-21.568; P<.001; Cohen's d=2.13).” — Process evaluation scores comparison
- p. 16 ✓ “ANCOVA results, controlling for pretest baseline scores, revealed that the experimental group demonstrated significantly higher posttest scores across all 5 T-TAQ dimensions and the aggregated 25-point total score compared with the control group (all P<.001; Table 3).” — Overall improvements in T-TAQ dimensions
- p. 16 ✓ “The total posttest score difference was 1.79 points (95% CI 1.60-1.97).” — Difference in posttest total scores
- p. 16 ✓ “Notably, the largest improvements were observed in mutual support (posttest: 4.26 [SD 0.44] vs 3.85 [SD 0.47]) and leadership (4.27 [SD 0.44] vs 3.89 [SD 0.42]), suggesting that the DIC model was particularly effective in fostering collaborative support behaviors and distributed leadership within learning teams.” — Improvements in specific T-TAQ dimensions
- p. 16 ✓ “The experimental group reported significantly higher scores across all 4 dimensions of the teaching satisfaction questionnaire and in the aggregated 20-point total score compared with the control group (all P<.001; Table 4).” — Teaching satisfaction questionnaire dimensions
- p. 16 ✓ “The total score difference was 3.37 points (95% CI 3.17-3.57).” — Difference in teaching satisfaction total scores
- p. 17 ✓ “The adjusted between-group coefficients remained significant for case discussion reports (beta 12.93, 95% CI 10.04-15.81; P<.001), MDT treatment plans (beta 13.73, 95% CI 12.03-15.43; P<.001), health education works (beta 10.48, 95% CI 8.37-12.59; P<.001), T-TAQ posttest total scores after further adjustment for pretest values (beta 1.77, 95% CI 1.40-2.15; P<.001), and teaching satisfaction total scores (beta 3.36, 95% CI 2.95-3.76; P<.001).” — Adjusted coefficients for process and outcome scores
- p. 17 ✓ “As presented in Table 5, experimental-group students reported favorable perceptions across all dimensions of the DeepSeek usage and perception scale, with mean scores exceeding 4.0 out of 5.0 in all domains.” — Overall perception scores for DeepSeek usage
- p. 17 ✓ “Perceived ease of use received the highest rating (4.46 [SD 0.50]), while perceived usefulness (4.10 [SD 0.70]) and learning effectiveness (4.20 [SD 0.68]) also demonstrated strong positive perceptions.” — Specific perception dimension ratings
- p. 17 ✓ “All subscale and total Cronbach's alpha coefficients were >=0.77, indicating acceptable to good internal consistency reliability.” — Reliability of the perception scale
- p. 18 ✓ “Thematic analysis of semi-structured interviews yielded 187 meaning units, which were organized into 4 core themes and 8 subthemes (Table 6).” — Qualitative analysis yields
- p. 21 ✓ “Concurrently, DeepSeek perception scores exceeded 4.0 out of 5.0 across all domains, indicating strong student acceptance and perceived educational value.” — DeepSeek perception score levels
- p. 23 ✓ “Seventh, the qualitative component involved a relatively small sample (n=15), and while data saturation was achieved, the transferability of these findings to other educational settings and student populations warrants further investigation.” — Qualitative component sample size limitation

## c. The estimates mapped to the estimands

### E1 — In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on Case discussion report score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table 2, row Case discussion report | Unadjusted difference in means | 207 | 77.1 | 8.5 | 205 | 89.1 | 6.0 |  | 11.95 | 11.95 | mean_difference | outcome_units |  | [10.52, 13.37] | 0.001 | < 0.001 | -16.469 |  | p. 15 ✓ “Case discussion report \| 77.1 (8.5) \| 89.1 (6.0) \| -16.469 \| < 0.001 \| 1.63” | p. 15 ✓ “Case discussion report scores were higher in the DIC group (89.1 [SD 6.0] vs 77.1 [SD 8.5]; mean difference 11.95, 95% CI 10.52-13.37; t=-16.469; P<.001; Cohen's d=1.63)” |
| E1_std | supporting | Table 2, col Cohen's d, row Case discussion report | Standardized unadjusted difference | 207 | 77.1 | 8.5 | 205 | 89.1 | 6.0 |  | 1.63 | 1.63 | standardized_difference | SDs |  |  |  |  |  |  | p. 15 ✓ “Case discussion report \| 77.1 (8.5) \| 89.1 (6.0) \| -16.469 \| < 0.001 \| 1.63” | p. 15 ✓ “Cohen's d=1.63” |
| E1_rob | robustness | text | Regression adjusting for batch order |  | 77.1 |  |  |  |  |  | 12.93 | 12.93 | regression_coefficient | outcome_units |  | [10.04, 15.81] | 0.001 | <.001 |  |  | p. 17 ✓ “The adjusted between-group coefficients remained significant for case discussion reports (beta 12.93, 95% CI 10.04-15.81; P<.001)” |  |

*Why E1_main is the main estimate:* Main unadjusted difference reported in the results table and text.

### E2 — In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on MDT treatment plan score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Table 2, row MDT treatment plan | Unadjusted difference in means | 207 | 75.8 | 5.3 | 205 | 89.0 | 3.0 |  | 13.24 | 13.24 | mean_difference | outcome_units |  | [12.4, 14.08] | 0.001 | < 0.001 | -31.047 |  | p. 15 ✓ “MDT treatment plan \| 75.8 (5.3) \| 89.0 (3.0) \| -31.047 \| < 0.001 \| 3.07” | p. 15 ✓ “...as were MDT treatment plan scores (89.0 [SD 3.0] vs 75.8 [SD 5.3]; mean difference 13.24, 95% CI 12.40-14.08; t=-31.047; P<.001; Cohen's d=3.07)” |
| E2_std | supporting | Table 2, col Cohen's d, row MDT treatment plan | Standardized unadjusted difference | 207 | 75.8 | 5.3 | 205 | 89.0 | 3.0 |  | 3.07 | 3.07 | standardized_difference | SDs |  |  |  |  |  |  | p. 15 ✓ “MDT treatment plan \| 75.8 (5.3) \| 89.0 (3.0) \| -31.047 \| < 0.001 \| 3.07” | p. 15 ✓ “Cohen's d=3.07” |
| E2_rob | robustness | text | Regression adjusting for batch order |  | 75.8 |  |  |  |  |  | 13.73 | 13.73 | regression_coefficient | outcome_units |  | [12.03, 15.43] | 0.001 | <.001 |  |  | p. 17 ✓ “MDT treatment plans (beta 13.73, 95% CI 12.03-15.43; P<.001)” |  |

*Why E2_main is the main estimate:* Main unadjusted difference reported in the results table and text.

### E3 — In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on Health education works score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Table 2, row Health education works | Unadjusted difference in means | 207 | 77.4 | 6.8 | 205 | 88.8 | 3.3 |  | 11.43 | 11.43 | mean_difference | outcome_units |  | [10.39, 12.47] | 0.001 | < 0.001 | -21.568 |  | p. 15 ✓ “Health education works \| 77.4 (6.8) \| 88.8 (3.3) \| -21.568 \| < 0.001 \| 2.13” | p. 15 ✓ “...and health education works scores (88.8 [SD 3.3] vs 77.4 [SD 6.8]; mean difference 11.43, 95% CI 10.39-12.47; t=-21.568; P<.001; Cohen's d=2.13).” |
| E3_std | supporting | Table 2, col Cohen's d, row Health education works | Standardized unadjusted difference | 207 | 77.4 | 6.8 | 205 | 88.8 | 3.3 |  | 2.13 | 2.13 | standardized_difference | SDs |  |  |  |  |  |  | p. 15 ✓ “Health education works \| 77.4 (6.8) \| 88.8 (3.3) \| -21.568 \| < 0.001 \| 2.13” | p. 15 ✓ “Cohen's d=2.13” |
| E3_rob | robustness | text | Regression adjusting for batch order |  | 77.4 |  |  |  |  |  | 10.48 | 10.48 | regression_coefficient | outcome_units |  | [8.37, 12.59] | 0.001 | <.001 |  |  | p. 17 ✓ “health education works (beta 10.48, 95% CI 8.37-12.59; P<.001)” |  |

*Why E3_main is the main estimate:* Main unadjusted difference reported in the results table and text.

### E4 — In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on T-TAQ Team structure score, at post-clerkship (posttest).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Table 3, row Team structure | Unadjusted posttest means; p-value from ANCOVA controlling for pretest scores |  | 3.87 | 0.46 |  | 4.23 | 0.43 |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 16 ✓ “Team structure \| 3.82 (0.58) \| 3.87 (0.46) \| 3.81 (0.59) \| 4.23 (0.43) \| <0.001” |  |

*Why E4_main is the main estimate:* Main unadjusted difference in means reported in the results table.

### E5 — In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on T-TAQ Leadership score, at post-clerkship (posttest).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table 3, row Leadership | Unadjusted posttest means; p-value from ANCOVA controlling for pretest scores |  | 3.89 | 0.42 |  | 4.27 | 0.44 |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 16 ✓ “Leadership \| 3.91 (0.65) \| 3.89 (0.42) \| 3.83 (0.61) \| 4.27 (0.44) \| <0.001” | p. 16 ✓ “leadership (4.27 [SD 0.44] vs 3.89 [SD 0.42])” |

*Why E5_main is the main estimate:* Main unadjusted difference in means reported in the results table.

### E6 — In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on T-TAQ Situation monitoring score, at post-clerkship (posttest).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Table 3, row Situation monitoring | Unadjusted posttest means; p-value from ANCOVA controlling for pretest scores |  | 4.04 | 0.21 |  | 4.3 | 0.46 |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 16 ✓ “Situation monitoring \| 3.82 (0.70) \| 4.04 (0.21) \| 3.84 (0.71) \| 4.30 (0.46) \| <0.001” |  |

*Why E6_main is the main estimate:* Main unadjusted difference in means reported in the results table.

### E7 — In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on T-TAQ Mutual support score, at post-clerkship (posttest).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Table 3, row Mutual support | Unadjusted posttest means; p-value from ANCOVA controlling for pretest scores |  | 3.85 | 0.47 |  | 4.26 | 0.44 |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 16 ✓ “Mutual support \| 3.69 (0.75) \| 3.85 (0.47) \| 3.62 (0.79) \| 4.26 (0.44) \| <0.001” | p. 16 ✓ “mutual support (posttest: 4.26 [SD 0.44] vs 3.85 [SD 0.47])” |

*Why E7_main is the main estimate:* Main unadjusted difference in means reported in the results table.

### E8 — In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on T-TAQ Communication score, at post-clerkship (posttest).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Table 3, row Communication | Unadjusted posttest means; p-value from ANCOVA controlling for pretest scores |  | 3.88 | 0.44 |  | 4.27 | 0.44 |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 16 ✓ “Communication \| 3.81 (0.53) \| 3.88 (0.44) \| 3.80 (0.50) \| 4.27 (0.44) \| <0.001” |  |

*Why E8_main is the main estimate:* Main unadjusted difference in means reported in the results table.

### E9 — In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on T-TAQ Total aggregated score, at post-clerkship (posttest).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Table 3, row Total aggregated score | Unadjusted difference in means |  | 19.54 | 0.94 |  | 21.33 | 0.96 |  | 1.79 | 1.79 | mean_difference | outcome_units |  | [1.6, 1.97] | 0.001 | <0.001 |  |  | p. 16 ✓ “Total aggregated score \| 19.04 (1.37) \| 19.54 (0.94) \| 18.90 (1.39) \| 21.33 (0.96) \| <0.001” | p. 16 ✓ “The total posttest score difference was 1.79 points (95% CI 1.60-1.97).” |
| E9_rob | robustness | text | Regression adjusting for batch order and pretest scores |  | 19.54 |  |  |  |  |  | 1.77 | 1.77 | regression_coefficient | outcome_units |  | [1.4, 2.15] | 0.001 | <.001 |  |  | p. 17 ✓ “T-TAQ posttest total scores after further adjustment for pretest values (beta 1.77, 95% CI 1.40-2.15; P<.001)” |  |

*Why E9_main is the main estimate:* Main unadjusted difference in means reported in the results table and text.

### E10 — In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on Teaching content satisfaction, at post-clerkship (posttest).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Table 4, row Teaching content | Unadjusted difference in means | 207 | 3.67 | 0.57 | 205 | 4.36 | 0.48 |  |  |  |  |  |  |  | 0.001 | <.001 | -13.259 |  | p. 17 ✓ “Teaching content \| 3.67 (0.57) \| 4.36 (0.48) \| -13.259 \| <.001” |  |

*Why E10_main is the main estimate:* Main unadjusted difference in means reported in the results table.

### E11 — In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on Instructional design satisfaction, at post-clerkship (posttest).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table 4, row Instructional design | Unadjusted difference in means | 207 | 3.48 | 0.35 | 205 | 4.62 | 0.49 |  |  |  |  |  |  |  | 0.001 | <.001 | -21.545 |  | p. 17 ✓ “Instructional design \| 3.48 (0.35) \| 4.62 (0.49) \| -21.545 \| <.001” | p. 16 ✓ “instructional design (4.62 [SD 0.49] vs 3.48 [SD 0.35]; t=https” |

*Why E11_main is the main estimate:* Main unadjusted difference in means reported in the results table.

### E12 — In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on Faculty support satisfaction, at post-clerkship (posttest).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Table 4, row Faculty support | Unadjusted difference in means | 207 | 3.82 | 0.61 | 205 | 4.36 | 0.48 |  |  |  |  |  |  |  | 0.001 | <.001 | -10.030 |  | p. 17 ✓ “Faculty support \| 3.82 (0.61) \| 4.36 (0.48) \| -10.030 \| <.001” |  |

*Why E12_main is the main estimate:* Main unadjusted difference in means reported in the results table.

### E13 — In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on Overall effectiveness satisfaction, at post-clerkship (posttest).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | Table 4, row Overall effectiveness | Unadjusted difference in means | 207 | 3.62 | 0.63 | 205 | 4.61 | 0.49 |  |  |  |  |  |  |  | 0.001 | <.001 | -17.789 |  | p. 17 ✓ “Overall effectiveness \| 3.62 (0.63) \| 4.61 (0.49) \| -17.789 \| <.001” | p. 17 ✓ “overall effectiveness (4.61 [SD 0.49] vs 3.62 [SD 0.63]; t=-17.789; P<.001)” |

*Why E13_main is the main estimate:* Main unadjusted difference in means reported in the results table.

### E14 — In Oncology clerkship program, Experimental group (DIC model) versus Control group (traditional CBCL) on Teaching satisfaction Total aggregated score, at post-clerkship (posttest).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | Table 4, row Total aggregated score | Unadjusted difference in means | 207 | 14.58 | 1.09 | 205 | 17.96 | 0.98 |  | 3.37 | 3.37 | mean_difference | outcome_units |  | [3.17, 3.57] | 0.001 | <.001 | -32.943 |  | p. 17 ✓ “Total aggregated score \| 14.58 (1.09) \| 17.96 (0.98) \| -32.943 \| <.001” | p. 16 ✓ “The total score difference was 3.37 points (95% CI 3.17-3.57).” |
| E14_rob | robustness | text | Regression adjusting for batch order |  | 14.58 |  |  |  |  |  | 3.36 | 3.36 | regression_coefficient | outcome_units |  | [2.95, 3.76] | 0.001 | <.001 |  |  | p. 17 ✓ “teaching satisfaction total scores (beta 3.36, 95% CI 2.95-3.76; P<.001)” |  |

*Why E14_main is the main estimate:* Main unadjusted difference reported in the results table and text.

### E15 — In Oncology clerkship program, Experimental group (DIC model) versus No comparison (single-arm descriptive statistics) on Perceived ease of use of DeepSeek, at post-clerkship (posttest).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | Table 5, row Perceived ease of use | Single-arm descriptive statistics |  |  |  |  | 4.46 | 0.5 |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Perceived ease of use \| 5 \| 0.78 \| 4.46 (0.50)” | p. 17 ✓ “Perceived ease of use received the highest rating (4.46 [SD 0.50])” |

*Why E15_main is the main estimate:* Main single-arm descriptive reported in the results table.

### E16 — In Oncology clerkship program, Experimental group (DIC model) versus No comparison (single-arm descriptive statistics) on Perceived usefulness of DeepSeek, at post-clerkship (posttest).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Table 5, row Perceived usefulness | Single-arm descriptive statistics |  |  |  |  | 4.1 | 0.7 |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Perceived usefulness \| 5 \| 0.83 \| 4.10 (0.70)” | p. 17 ✓ “perceived usefulness (4.10 [SD 0.70])” |

*Why E16_main is the main estimate:* Main single-arm descriptive reported in the results table.

### E17 — In Oncology clerkship program, Experimental group (DIC model) versus No comparison (single-arm descriptive statistics) on Learning effectiveness perception of DeepSeek, at post-clerkship (posttest).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | Table 5, row Learning effectiveness | Single-arm descriptive statistics |  |  |  |  | 4.2 | 0.68 |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Learning effectiveness \| 5 \| 0.83 \| 4.20 (0.68)” | p. 17 ✓ “learning effectiveness (4.20 [SD 0.68])” |

*Why E17_main is the main estimate:* Main single-arm descriptive reported in the results table.

### E18 — In Oncology clerkship program, Experimental group (DIC model) versus No comparison (single-arm descriptive statistics) on Overall satisfaction with DeepSeek, at post-clerkship (posttest).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | Table 5, row Overall satisfaction | Single-arm descriptive statistics |  |  |  |  | 4.17 | 0.69 |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Overall satisfaction \| 5 \| 0.85 \| 4.17 (0.69)” |  |

*Why E18_main is the main estimate:* Main single-arm descriptive reported in the results table.

### E19 — In Oncology clerkship program, Experimental group (DIC model) versus No comparison (single-arm descriptive statistics) on DeepSeek Usage Perception Total aggregated score, at post-clerkship (posttest).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | Table 5, row Total aggregated score | Single-arm descriptive statistics |  |  |  |  | 16.93 | 1.34 |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Total aggregated score \| 20 \| 0.77 \| 16.93 (1.34)” |  |

*Why E19_main is the main estimate:* Main single-arm descriptive reported in the results table.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, row Theoretical examination: Comparison of theoretical examination scores between Experimental and Control groups
- Table 2, row OSCE clinical skills: Comparison of OSCE clinical skills scores between Experimental and Control groups

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 9 ✓) |
| research_design | "quasi_experiment" (p. 9 ✓) |
| identification_strategy | "regression_adjustment" (p. 14 ✓) |
| experimental_design | "across_person" (p. 9 ✗) |
| unit_of_analysis | "individual" (p. 9 ✓) |
| data_source | ["experimental_data"] (p. 6 ✓) |
| period_start_year | 2024 (p. 6 ✓) |
| period_start_month | 6 |
| period_end_year | 2025 (p. 6 ✓) |
| period_end_month | 6 |
| sample_size | 412 (p. 9 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 9 ✓) |
| focus_topic | "other" [proposed: educational outcomes] (p. 6 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 6 ✓) |
| study_notes | "The summative examinations (theoretical and OSCE) taken after clerkship were completed without AI access, thereby serving as pure learning/knowledge retention measures." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Oncology clerkship program" |
| task_label | null |
| soc_major_group | "29" (p. 9 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "co_present" (p. 11 ✓) |
| task_notes | "This is treated as a bundle task as students produced case discussion reports, MDT treatment plans, and health education works that were scored individually, plus they responded to teamwork questionnaires." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group (traditional CBCL)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 10 ✓) |
| sample_population | "Batches 1 through 10" (p. 9 ✓) |
| sample_population_type | "students" (p. 9 ✓) |
| sample_expertise | "intermediate" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["China"] (p. 9 ✓) |
| n_arm | 207 (p. 9 ✓) |
| arm_description | "Traditional Case-Based Collaborative Learning (CBCL) without DeepSeek." (p. 10 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Experimental group (DIC model)" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "batches 11 through 20" (p. 9 ✗) |
| sample_population_type | "students" (p. 9 ✓) |
| sample_expertise | "intermediate" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["China"] (p. 9 ✓) |
| n_arm | 205 (p. 10 ✓) |
| arm_description | "DeepSeek-integrated Case-Based Collaborative Learning (DIC) model utilizing a locally deployed DeepSeek-R1 671B model for exploration, decision-making, and knowledge translation." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek-R1 671B" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "required" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "No comparison (single-arm descriptive statistics)" |
| is_baseline | true |
| control_type | "none" (p. 13 ✓) |
| sample_population | "experimental group" (p. 13 ✓) |
| sample_population_type | "students" (p. 9 ✓) |
| sample_expertise | "intermediate" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["China"] (p. 9 ✓) |
| n_arm | 205 (p. 9 ✗) |
| arm_description | "None; serves as a dummy reference for single-arm descriptive measurements taken on the experimental group only." (p. 13 ✓) |
| arm_notes | "Serves as the reference arm for single-arm measurements on DeepSeek usage perception among the treated students." |
| ai_model | "DeepSeek-R1 671B" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "required" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 46 result row(s) (19 reference-arm rows, 38 marked main). Quotes found: 124/127.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Case discussion report score | full sample |  | reference | ✓ | 207 | 77.1 | 8.5 |  |  |  | Table 2, row Case discussion report |
| T1 | T1 | C | Case discussion report score | full sample |  | main | ✓ | 205 | 89.1 | 6.0 | 11.95 |  | < 0.001 | Table 2, row Case discussion report |
| T1 | T1 | C | Case discussion report score | full sample |  | supporting |  | 205 | 89.1 | 6.0 | 1.63 |  |  | Table 2, col Cohen's d, row Case discussion report |
| T1 | T1 | C | Case discussion report score | full sample |  | robustness |  |  |  |  | 12.93 |  | <.001 | text |
| T1 | C |  | MDT treatment plan score | full sample |  | reference | ✓ | 207 | 75.8 | 5.3 |  |  |  | Table 2, row MDT treatment plan |
| T1 | T1 | C | MDT treatment plan score | full sample |  | main | ✓ | 205 | 89.0 | 3.0 | 13.24 |  | < 0.001 | Table 2, row MDT treatment plan |
| T1 | T1 | C | MDT treatment plan score | full sample |  | supporting |  | 205 | 89.0 | 3.0 | 3.07 |  |  | Table 2, col Cohen's d, row MDT treatment plan |
| T1 | T1 | C | MDT treatment plan score | full sample |  | robustness |  |  |  |  | 13.73 |  | <.001 | text |
| T1 | C |  | Health education works score | full sample |  | reference | ✓ | 207 | 77.4 | 6.8 |  |  |  | Table 2, row Health education works |
| T1 | T1 | C | Health education works score | full sample |  | main | ✓ | 205 | 88.8 | 3.3 | 11.43 |  | < 0.001 | Table 2, row Health education works |
| T1 | T1 | C | Health education works score | full sample |  | supporting |  | 205 | 88.8 | 3.3 | 2.13 |  |  | Table 2, col Cohen's d, row Health education works |
| T1 | T1 | C | Health education works score | full sample |  | robustness |  |  |  |  | 10.48 |  | <.001 | text |
| T1 | C |  | T-TAQ Team structure score | full sample | post-clerkship (posttest) | reference | ✓ |  | 3.87 | 0.46 |  |  |  | Table 3, row Team structure |
| T1 | T1 | C | T-TAQ Team structure score | full sample | post-clerkship (posttest) | main | ✓ |  | 4.23 | 0.43 |  |  | <0.001 | Table 3, row Team structure |
| T1 | C |  | T-TAQ Leadership score | full sample | post-clerkship (posttest) | reference | ✓ |  | 3.89 | 0.42 |  |  |  | Table 3, row Leadership |
| T1 | T1 | C | T-TAQ Leadership score | full sample | post-clerkship (posttest) | main | ✓ |  | 4.27 | 0.44 |  |  | <0.001 | Table 3, row Leadership |
| T1 | C |  | T-TAQ Situation monitoring score | full sample | post-clerkship (posttest) | reference | ✓ |  | 4.04 | 0.21 |  |  |  | Table 3, row Situation monitoring |
| T1 | T1 | C | T-TAQ Situation monitoring score | full sample | post-clerkship (posttest) | main | ✓ |  | 4.3 | 0.46 |  |  | <0.001 | Table 3, row Situation monitoring |
| T1 | C |  | T-TAQ Mutual support score | full sample | post-clerkship (posttest) | reference | ✓ |  | 3.85 | 0.47 |  |  |  | Table 3, row Mutual support |
| T1 | T1 | C | T-TAQ Mutual support score | full sample | post-clerkship (posttest) | main | ✓ |  | 4.26 | 0.44 |  |  | <0.001 | Table 3, row Mutual support |
| T1 | C |  | T-TAQ Communication score | full sample | post-clerkship (posttest) | reference | ✓ |  | 3.88 | 0.44 |  |  |  | Table 3, row Communication |
| T1 | T1 | C | T-TAQ Communication score | full sample | post-clerkship (posttest) | main | ✓ |  | 4.27 | 0.44 |  |  | <0.001 | Table 3, row Communication |
| T1 | C |  | T-TAQ Total aggregated score | full sample | post-clerkship (posttest) | reference | ✓ |  | 19.54 | 0.94 |  |  |  | Table 3, row Total aggregated score |
| T1 | T1 | C | T-TAQ Total aggregated score | full sample | post-clerkship (posttest) | main | ✓ |  | 21.33 | 0.96 | 1.79 |  | <0.001 | Table 3, row Total aggregated score |
| T1 | T1 | C | T-TAQ Total aggregated score | full sample | post-clerkship (posttest) | robustness |  |  |  |  | 1.77 |  | <.001 | text |
| T1 | C |  | Teaching content satisfaction | full sample | post-clerkship (posttest) | reference | ✓ | 207 | 3.67 | 0.57 |  |  |  | Table 4, row Teaching content |
| T1 | T1 | C | Teaching content satisfaction | full sample | post-clerkship (posttest) | main | ✓ | 205 | 4.36 | 0.48 |  |  | <.001 | Table 4, row Teaching content |
| T1 | C |  | Instructional design satisfaction | full sample | post-clerkship (posttest) | reference | ✓ | 207 | 3.48 | 0.35 |  |  |  | Table 4, row Instructional design |
| T1 | T1 | C | Instructional design satisfaction | full sample | post-clerkship (posttest) | main | ✓ | 205 | 4.62 | 0.49 |  |  | <.001 | Table 4, row Instructional design |
| T1 | C |  | Faculty support satisfaction | full sample | post-clerkship (posttest) | reference | ✓ | 207 | 3.82 | 0.61 |  |  |  | Table 4, row Faculty support |
| T1 | T1 | C | Faculty support satisfaction | full sample | post-clerkship (posttest) | main | ✓ | 205 | 4.36 | 0.48 |  |  | <.001 | Table 4, row Faculty support |
| T1 | C |  | Overall effectiveness satisfaction | full sample | post-clerkship (posttest) | reference | ✓ | 207 | 3.62 | 0.63 |  |  |  | Table 4, row Overall effectiveness |
| T1 | T1 | C | Overall effectiveness satisfaction | full sample | post-clerkship (posttest) | main | ✓ | 205 | 4.61 | 0.49 |  |  | <.001 | Table 4, row Overall effectiveness |
| T1 | C |  | Teaching satisfaction Total aggregated score | full sample | post-clerkship (posttest) | reference | ✓ | 207 | 14.58 | 1.09 |  |  |  | Table 4, row Total aggregated score |
| T1 | T1 | C | Teaching satisfaction Total aggregated score | full sample | post-clerkship (posttest) | main | ✓ | 205 | 17.96 | 0.98 | 3.37 |  | <.001 | Table 4, row Total aggregated score |
| T1 | T1 | C | Teaching satisfaction Total aggregated score | full sample | post-clerkship (posttest) | robustness |  |  |  |  | 3.36 |  | <.001 | text |
| T1 | C2 |  | Perceived ease of use of DeepSeek | full sample | post-clerkship (posttest) | reference | ✓ |  |  |  |  |  |  | Table 5, row Perceived ease of use |
| T1 | T1 | C2 | Perceived ease of use of DeepSeek | full sample | post-clerkship (posttest) | main | ✓ |  | 4.46 | 0.5 |  |  |  | Table 5, row Perceived ease of use |
| T1 | C2 |  | Perceived usefulness of DeepSeek | full sample | post-clerkship (posttest) | reference | ✓ |  |  |  |  |  |  | Table 5, row Perceived usefulness |
| T1 | T1 | C2 | Perceived usefulness of DeepSeek | full sample | post-clerkship (posttest) | main | ✓ |  | 4.1 | 0.7 |  |  |  | Table 5, row Perceived usefulness |
| T1 | C2 |  | Learning effectiveness perception of DeepSeek | full sample | post-clerkship (posttest) | reference | ✓ |  |  |  |  |  |  | Table 5, row Learning effectiveness |
| T1 | T1 | C2 | Learning effectiveness perception of DeepSeek | full sample | post-clerkship (posttest) | main | ✓ |  | 4.2 | 0.68 |  |  |  | Table 5, row Learning effectiveness |
| T1 | C2 |  | Overall satisfaction with DeepSeek | full sample | post-clerkship (posttest) | reference | ✓ |  |  |  |  |  |  | Table 5, row Overall satisfaction |
| T1 | T1 | C2 | Overall satisfaction with DeepSeek | full sample | post-clerkship (posttest) | main | ✓ |  | 4.17 | 0.69 |  |  |  | Table 5, row Overall satisfaction |
| T1 | C2 |  | DeepSeek Usage Perception Total aggregated score | full sample | post-clerkship (posttest) | reference | ✓ |  |  |  |  |  |  | Table 5, row Total aggregated score |
| T1 | T1 | C2 | DeepSeek Usage Perception Total aggregated score | full sample | post-clerkship (posttest) | main | ✓ |  | 16.93 | 1.34 |  |  |  | Table 5, row Total aggregated score |

### Checks: 4 failing, 74 warnings

- **fail** `study.experimental_design` quote_not_found: quote not found in the PDF text (p. 9): "Batches 1 through 10 (n=207, 50.2%) constituted the control group... batches 11 through 20 (n=205, 49.8%) formed the exp"
- **fail** `tasks[0].arms[1].sample_population` quote_not_found: quote not found in the PDF text (p. 9): "batches 11 through 20 (n=205, 49.8%) formed the experimental group"
- **fail** `tasks[0].arms[2].n_arm` quote_not_found: quote not found in the PDF text (p. 9): "batches 11 through 20 (n=205, 49.8%) formed the experimental group"
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 617 exceeds sample_size 412
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 207 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 205 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 205 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 207 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` number_on_page_not_in_quote: n = 205 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 205 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].stats:n` number_on_page_not_in_quote: n = 207 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].stats:n` number_on_page_not_in_quote: n = 205 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].stats:n` number_on_page_not_in_quote: n = 205 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].stats:n` number_on_page_not_in_quote: n = 207 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].stats:n` number_on_page_not_in_quote: n = 205 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].stats:n` number_on_page_not_in_quote: n = 207 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].stats:n` number_on_page_not_in_quote: n = 205 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].stats:n` number_on_page_not_in_quote: n = 207 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].stats:n` number_on_page_not_in_quote: n = 205 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].stats:n` number_on_page_not_in_quote: n = 207 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].stats:n` number_on_page_not_in_quote: n = 205 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].stats:n` number_on_page_not_in_quote: n = 207 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].stats:n` number_on_page_not_in_quote: n = 205 is on the cited page but not in the quote
- **warn** `tasks[0].arms` baseline_ai_role: a no-AI reference arm has an AI role
- **warn** `tasks[0].results[5].sd` implausible_g: Hedges' g from the arms' means, SDs and n is 3.06: an SD this small beside the means is usually a standard error
- **warn** `tasks[0].results[6].effect_value` implausible_smd: a standardised difference of 3.07: check the scale and the denominator
- **warn** `tasks[0].results[6].sd` implausible_g: Hedges' g from the arms' means, SDs and n is 3.06: an SD this small beside the means is usually a standard error
- **warn** `tasks[0].results[34].sd` implausible_g: Hedges' g from the arms' means, SDs and n is 3.25: an SD this small beside the means is usually a standard error
- **warn** `estimates[E1_main]` number_not_in_source_row: ci_low = 10.52 is not in the cited row “Case discussion report” nor its SE row
- **warn** `estimates[E1_main]` number_not_in_source_row: ci_high = 13.37 is not in the cited row “Case discussion report” nor its SE row
- **warn** `estimates[E2_main]` number_not_in_source_row: ci_low = 12.4 is not in the cited row “MDT treatment plan” nor its SE row
- **warn** `estimates[E2_main]` number_not_in_source_row: ci_high = 14.08 is not in the cited row “MDT treatment plan” nor its SE row
- **warn** `estimates[E3_main]` number_not_in_source_row: ci_low = 10.39 is not in the cited row “Health education works” nor its SE row
- **warn** `estimates[E3_main]` number_not_in_source_row: ci_high = 12.47 is not in the cited row “Health education works” nor its SE row
- **warn** `estimates[E9_main]` number_not_in_source_row: ci_low = 1.6 is not in the cited row “Total aggregated score” nor its SE row
- **warn** `estimates[E9_main]` number_not_in_source_row: ci_high = 1.97 is not in the cited row “Total aggregated score” nor its SE row
- **warn** `estimates[E14_main]` number_not_in_source_row: ci_low = 3.17 is not in the cited row “Total aggregated score” nor its SE row
- **warn** `estimates[E14_main]` number_not_in_source_row: ci_high = 3.57 is not in the cited row “Total aggregated score” nor its SE row
- **info** `exhibits[Table 2].panels[0].rows[0]` exhibit_row_unreferenced: row “Theoretical examination” of Table 2 carries coefficients but no estimate cites it
- **info** `exhibits[Table 2].panels[0].rows[1]` exhibit_row_unreferenced: row “OSCE clinical skills” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “Control group (n=207)” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “DIC group (n=205)” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “Control pretest” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[2]` exhibit_column_unreferenced: column “Control posttest” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[3]` exhibit_column_unreferenced: column “DIC pretest” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[4]` exhibit_column_unreferenced: column “DIC posttest” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “Control group (n=207)” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[2]` exhibit_column_unreferenced: column “DIC group (n=205)” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[1]` exhibit_column_unreferenced: column “Items” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[2]` exhibit_column_unreferenced: column “Cronbach's alpha” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[3]` exhibit_column_unreferenced: column “Mean score” of Table 5 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O19
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O17
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O18
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O16
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 19 of 19
- estimands: 19 in both runs, 0 only here, 0 only in r2
- estimates: 27 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 24/24
- design cells over 0 runs and the primary: 41 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'not_stated' by 2 of 3 readings; also yes (1)
