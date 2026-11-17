# Split extraction, a trial — The impact of large language models on collaborative learning processes and outcomes in higher education for English translation (6d27b84170f5)

Four passes run 2026-11-17 04:57 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 127,257 input and 72,634 output tokens, about $1.13. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Collaborative English Translation | Groups of three students collaborated to translate a 500-word business text within a 90-minute time limit. The control group used standard tools (online dictionaries, terminology databases), while the experimental group used the same traditional tools plus a shared ChatGPT-4 account. | 372 English major students (undergraduates and graduates) | p. 12 ✓ “A total of 372 students were recruited and randomly assigned to 124 three-person collaborative groups.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control Group | Traditional tools (online dictionaries, terminology databases) | 62 collaborative teams of three students each | 186 | p. 12 ✓ “The control group (62 teams), representing traditional human-human collaboration...” | p. 12 ✓ “The control group (62 teams), representing traditional human-human collaboration, was permitted to use only standard tools such as online dictionaries and terminology databases.” |
| T1 | T1 |  |  | Experimental Group | ChatGPT-4 and traditional tools | 62 collaborative teams of three students each | 186 | p. 12 ✓ “In contrast, the experimental group (62 teams), representing the human-human-AI collaboration model...” | p. 12 ✓ “In contrast, the experimental group (62 teams), representing the human-human-AI collaboration model, was provided with the same traditional tools in addition to a shared LLM (ChatGPT-4) account...” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Translation Quality Score | Score | up | performance | rating | productivity_quality | output | Evaluated by independent experts based on fidelity, fluency, terminology accuracy, and pragmatic style appropriateness. | p. 18 ✓ “To investigate the impact of the human-AI collaborative model on objective learning outcomes, an independent-samples t-test was conducted on the final translation quality scores.” |
| O2 | Perceived Collaboration Efficiency | Score (1-5 Likert scale) | up | subjective |  | secondary_outcome | worker | Post-task questionnaire using well-established scales. | p. 16 ✓ “This questionnaire used well-established scales to measure the key constructs of perceived collaborative efficiency, task satisfaction, and overall cognitive load.” |
| O3 | Task Satisfaction | Score (1-5 Likert scale) | up | subjective |  | secondary_outcome | worker | Post-task questionnaire using well-established scales. | p. 16 ✓ “This questionnaire used well-established scales to measure the key constructs of perceived collaborative efficiency, task satisfaction, and overall cognitive load.” |
| O4 | Cognitive Load (Post-Task) | Score (1-5 Likert scale) | down | subjective |  | secondary_outcome | worker | Post-task questionnaire using well-established scales. | p. 16 ✓ “This questionnaire used well-established scales to measure the key constructs of perceived collaborative efficiency, task satisfaction, and overall cognitive load.” |
| O5 | Momentary Cognitive Load | Score (1-7 Likert scale) | down | subjective |  | secondary_outcome | worker | Single-item momentary scale administered every 15 minutes during the task. | p. 16 ✓ “To capture the dynamic changes in cognitive resource allocation, a single-item momentary cognitive load scale was also administered every 15 minutes during the task.” |
| O6 | Decisions based on peer consultation | Percentage | neutral | behaviour |  | other | worker | Coded 'ultimate basis' for each key translation decision in the audio transcripts. | p. 23 ✓ “To quantify this dynamic, we coded the ”ultimate basis” for each key translation decision in the audio transcripts and categorized them into three categories...” |
| O7 | Decisions based on external resources | Percentage | neutral | behaviour |  | other | worker | Coded 'ultimate basis' for each key translation decision in the audio transcripts. | p. 23 ✓ “To quantify this dynamic, we coded the ”ultimate basis” for each key translation decision in the audio transcripts and categorized them into three categories...” |
| O8 | Variance in Translation Quality Score | Variance | down | performance | dispersion | performance_dispersion | output | Dispersion of translation quality scores. | p. 18 ✓ “Notably, despite the lack of a significant difference in mean scores, we observed slightly less variance in the experimental group’s scores than the control group...” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Fig. 3 | In Collaborative English Translation, Experimental Group versus Control Group on Translation Quality Score, for full sample | p. 18 ✓ “The results revealed no statistically significant difference between the experimental group (M = 85.2, SD = 5.4) and the control group (M = 84.5, SD = 5.9)...” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 3, Table 2 | In Collaborative English Translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for full sample | p. 19 ✓ “As shown in Table 3, the experimental group scored significantly higher than the control group on the dimensions of ”Perceived Collaboration Efficiency” and ”Task Satisfaction” (p < 0.01).” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 3, Table 2 | In Collaborative English Translation, Experimental Group versus Control Group on Task Satisfaction, for full sample | p. 19 ✓ “As shown in Table 3, the experimental group scored significantly higher than the control group on the dimensions of ”Perceived Collaboration Efficiency” and ”Task Satisfaction” (p < 0.01).” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 3, Table 2 | In Collaborative English Translation, Experimental Group versus Control Group on Cognitive Load (Post-Task), for full sample | p. 19 ✓ “Meanwhile, no significant difference was found between the two groups on the dimension of ”Cognitive Load” (p > 0.05), indicating that the introduction of LLM did not impose additional cognitive burden on learners.” |
| E5 | T1 | T1 vs C | O5 | full sample | 15 min | ai_vs_no_ai |  | Fig. 6 | In Collaborative English Translation, Experimental Group versus Control Group on Momentary Cognitive Load, for full sample, at 15 min | p. 26 ✓ “The temporal trajectory of mental effort, captured through these intervals, is illustrated in Fig. 6.” |
| E6 | T1 | T1 vs C | O5 | full sample | 30 min | ai_vs_no_ai |  | Fig. 6 | In Collaborative English Translation, Experimental Group versus Control Group on Momentary Cognitive Load, for full sample, at 30 min | p. 26 ✓ “While both groups exhibit a peak in cognitive load during the mid-task phase (30–45 minutes)...” |
| E7 | T1 | T1 vs C | O5 | full sample | 45 min | ai_vs_no_ai |  | Fig. 6 | In Collaborative English Translation, Experimental Group versus Control Group on Momentary Cognitive Load, for full sample, at 45 min | p. 26 ✓ “While both groups exhibit a peak in cognitive load during the mid-task phase (30–45 minutes)...” |
| E8 | T1 | T1 vs C | O5 | full sample | 60 min | ai_vs_no_ai |  | Fig. 6 | In Collaborative English Translation, Experimental Group versus Control Group on Momentary Cognitive Load, for full sample, at 60 min | p. 26 ✓ “The temporal trajectory of mental effort, captured through these intervals, is illustrated in Fig. 6.” |
| E9 | T1 | T1 vs C | O2 | Male |  | ai_vs_no_ai |  | Table 6, Table 4 | In Collaborative English Translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Male | p. 28 ✓ “The mean scores for both male (M = 4.51±0.78) and female (M = 4.56±0.72) participants in the experimental group showed a similar, significant increase compared to their control group counterparts.” |
| E10 | T1 | T1 vs C | O2 | Female |  | ai_vs_no_ai |  | Table 6, Table 4 | In Collaborative English Translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Female | p. 28 ✓ “The mean scores for both male (M = 4.51±0.78) and female (M = 4.56±0.72) participants in the experimental group showed a similar, significant increase compared to their control group counterparts.” |
| E11 | T1 | T1 vs C | O2 | Male vs Female |  | interaction |  | Table 6, Table 4 | In Collaborative English Translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Male vs Female | p. 27 ✗ “Regarding gender, the analysis revealed no significant interaction effect between the experimental condition and gender, F(1, 368) = 0.82, p = .366...” |
| E12 | T1 | T1 vs C | O2 | Third-year undergraduate students |  | ai_vs_no_ai |  | Table 6, Table 4 | In Collaborative English Translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Third-year undergraduate students | p. 28 ✓ “The efficiency gain was minimal for third-year undergraduates (3.80 vs. 3.50), but this gap progressively widened...” |
| E13 | T1 | T1 vs C | O2 | Fourth-year undergraduate students |  | ai_vs_no_ai |  | Table 6, Table 4 | In Collaborative English Translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Fourth-year undergraduate students | p. 28 ✓ “...progressively widened for fourth-year undergraduates (4.20 vs. 3.55), and was most pronounced for first-year...” |
| E14 | T1 | T1 vs C | O2 | First-year graduate |  | ai_vs_no_ai |  | Table 6, Table 4 | In Collaborative English Translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for First-year graduate | p. 28 ✓ “...and was most pronounced for first-year (4.70 vs. 3.60) and second-year graduate student (4.95 vs. 3.65).” |
| E15 | T1 | T1 vs C | O2 | Second-year graduate |  | ai_vs_no_ai |  | Table 6, Table 4 | In Collaborative English Translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Second-year graduate | p. 28 ✓ “...and was most pronounced for first-year (4.70 vs. 3.60) and second-year graduate student (4.95 vs. 3.65).” |
| E16 | T1 | T1 vs C | O2 | Third-year undergraduate vs Fourth-year undergraduate vs First-year graduate vs Second-year graduate |  | interaction |  | Table 6, Table 4 | In Collaborative English Translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Third-year undergraduate vs Fourth-year undergraduate vs First-year graduate vs Second-year graduate | p. 28 ✓ “In contrast, a significant interaction effect was found between the experimental group and grade level, F(3, 364) = 12.45, p < .001...” |
| E17 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Fig. 4 | In Collaborative English Translation, Experimental Group versus Control Group on Decisions based on peer consultation, for full sample | p. 23 ✓ “In the control group, the vast majority of decisions were based on ”peer consultation” (58.7%) ... However, in the experimental group, ... ”peer consultation” dropped significantly to 28.4%...” |
| E18 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Fig. 4 | In Collaborative English Translation, Experimental Group versus Control Group on Decisions based on external resources, for full sample | p. 23 ✓ “In the control group, the vast majority of decisions were based on ”peer consultation” (58.7%) and ”external resources” (41.3%).” |
| E19 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Fig. 3 | In Collaborative English Translation, Experimental Group versus Control Group on Variance in Translation Quality Score, for full sample | p. 18 ✓ “Notably, despite the lack of a significant difference in mean scores, we observed slightly less variance in the experimental group’s scores than the control group...” |

## b. The exhibits as printed

### Table 1 (p. 12) — Personal information of the participants

Cells found on the page: 24/24 (table_cells).

|  | N | % |
|---|---|---|
| Gender |  |  |
| Male | 47 | 12.6 |
| Female | 325 | 87.4 |
| Total | 372 | 100 |
| Grade |  |  |
| Third-year undergraduate students | 162 | 43.5 |
| Fourth-year undergraduate students | 180 | 48.5 |
| First-year graduate student | 15 | 4.0 |
| Second-year graduate student | 15 | 4.0 |
| Total | 372 | 100 |
| LLM Experience |  |  |
| No experience | 36 | 9.7 |
| Beginner | 186 | 50.0 |
| Experienced | 150 | 40.3 |
| Total | 372 | 100 |

### Table 2 (p. 14) — Configuration and Prompting Strategy for the LLM Intervention

Cells found on the page: 3/3 (table_cells).

| Category | Specification | Details |
|---|---|---|
| Model Version | GPT-4o (May 2024) | Accessed via API to ensure parameter consistency and zero data-logging for training. |
| System Instruction | Translation Consultant | Instruction: "Act as a pedagogical consultant. Prioritize critiquing student drafts over generating new text." |
| Interaction Constraints | Selective Output | Prohibited from providing full translations unless students provided a prior draft for comparative analysis. |
| Prompt Engineering | Few-shot & Chain-of-Thought | Guided the LLM to explain why a specific terminology was chosen based on "fidelity and fluency." |
| Hyperparameters | Temp: 0.7; Top_p: 1.0 | Balanced linguistic diversity with factual consistency in technical terminology. |
| Context Management | Session-wide Memory | 128k token window maintained to track the evolution of group consensus across the 60-minute task. |

### Table 3 (p. 19) — Comparison of Collaborative Experience Questionnaire Scores Between Groups

Cells found on the page: 12/12 (table_cells).

| Dimension | Control Group (H-H) (M ± SD) | Experimental Group (H-H-AI) (M ± SD) | t-statistic (df=370) | p-value |
|---|---|---|---|---|
| Perceived Collaboration Efficiency | 3.52 ± 0.81 | 4.41 ± 0.75 | 6.89 | p < 0.001 |
| Task Satisfaction | 3.61 ± 0.93 | 4.55 ± 0.68 | 7.52 | p < 0.001 |
| Cognitive Load | 2.84 ± 1.05 | 2.77 ± 1.12 | 0.45 | p = 0.65 |

*Notes:* Note. M = Mean; SD = Standard Deviation. Scores are based on a 5-point Likert scale.

### Table 4 (p. 21) — Discourse Comparison of Generative vs. Evaluative Negotiation Modes

Cells found on the page: 3/3 (table_cells).

| Control Group: Generative Negotiation | Experimental Group: Evaluative Negotiation |
|---|---|
| Source Text Example: ”Our company upholds the core concept of sustainable development and is committed to actively fulfilling our long-term commitments to the environment and society while creating value for shareholders through technological innovation and responsible supply chain management.” |  |
| Student A: This sentence is so long and complex. Should we break it down first? How do we translate the opening phrase about ’upholding a concept’ ? Should we use ’Adhere to the core concept of...’ ? | Student A: Okay, I’ve input the source text. The LLM gave us three versions. Let’s take a look. |
| Student B: I think ’is committed to’ also works, and it has a stronger tone. | Student B: I think Version 1 is too literal, especially the last clause; it doesn’t read smoothly. Version 2 looks good. It uses the ’Driven by...’ structure, which is very idiomatic. |
| Student C: I think ’upholds’ would be more formal. What about the long adverbial phrase starting with ’is committed to through...’ ? Should we move that to the front of the sentence, like starting with ’ Through technological innovation...’ ? | Student C: I agree. The overall structure of Version 2 is great, but the phrase ’long-term commitments’ is a bit generic. Look at Version 3, it uses ’our enduring promise’. That expression has more weight and better fits the tone of a CSR report. |
| Student A: We can try that. And for the final clause about ’ fulfilling commitments’, is ’Actively fulfill our long-term commitments’ the best option? It feels a bit stiff. | Student A: Good idea! So, our final plan is to adopt the sentence structure of Version 2 but replace ’long-term commitments’ with ’our enduring promise’ from Version 3. |
| Student B: Let’s draft a couple of versions to see how they look, then decide which is better. | Student B: Perfect, let’s go with that. |

### Table 5 (p. 26) — Correlation between Momentary Cognitive Load Ratings and the Post-task Multi-item Scale for Construct Validation.

Cells found on the page: 19/19 (table_cells).

| Momentary Rating Interval | Mean (SD) | Correlation with Post-task Scale (r) | Significance (p) |
|---|---|---|---|
| T1 (15 min) | 4.82 (1.12) | 0.68 | < .001 |
| T2 (30 min) | 5.34 (0.95) | 0.72 | < .001 |
| T3 (45 min) | 4.12 (1.08) | 0.75 | < .001 |
| T4 (60 min) | 3.25 (1.15) | 0.79 | < .001 |
| Overall Average | 4.38 (0.88) | 0.74 | < .001 |

### Table 6 (p. 28) — Statistics and ANOVA Results for Moderating Effects on Perceived Collaboration Efficiency

Cells found on the page: 36/36 (table_cells).

| Subgroup | Control Group (H-H) (M ± SD) | Experimental Group (H-H-AI) (M ± SD) | Source of Variation | F | df | p | 2ph |
|---|---|---|---|---|---|---|---|
| Gender |  |  | Group × Gender | 0.82 | (1, 368) | 0.366 | 0.002 |
| Male | 3.55 ± 0.85 | 4.51 ± 0.78 | Group (Main) | 45.12 | (1, 368) | <.001 | 0.109 |
| Female | 3.58 ± 0.90 | 4.56 ± 0.72 | Gender (Main) | 0.45 | (1, 368) | 0.503 | 0.001 |
| Grade Level |  |  | Group × Grade | 12.45 | (3, 364) | <.001 | 0.093 |
| Third-year undergraduate students | 3.50 ± 0.83 | 3.80 ± 0.79 | Group (Main) | 52.34 | (1, 364) | <.001 | 0.126 |
| Fourth-year undergraduate students | 3.55 ± 0.81 | 4.20 ± 0.75 | Grade (Main) | 8.12 | (3, 364) | <.001 | 0.063 |
| First-year graduate | 3.60 ± 0.92 | 4.70 ± 0.85 |  |  |  |  |  |
| Second-year graduate | 3.65 ± 0.95 | 4.95 ± 0.65 |  |  |  |  |  |

*Notes:* Note. M = Mean; SD = Standard Deviation. F = variance ratio; df = degrees of freedom; 2ph= partial eta-squared.

### Table 7 (p. 43) — Post-Task Questionnaire Items for Key Constructs

Cells found on the page: 16/16 (table_cells).

| Construct | Sub-Construct | Item ID | Item Description (as presented to participants) |
|---|---|---|---|
| Perceived Collaboration Efficiency | - | PCE1 | Our team worked together very efficiently on this task. |
|  |  | PCE2 | Our process of collaboration was smooth and well-coordinated. |
|  |  | PCE3 | We were able to complete the task with minimal wasted effort. |
|  |  | PCE4 | Our team had a clear understanding of its goals for this task. |
|  |  | PCE5 | The communication within our team was effective. |
| Task Satisfaction | - | TS1 | I am very satisfied with the final translation our team produced. |
|  |  | TS2 | I enjoyed the process of working with my teammates. |
|  |  | TS3 | Overall,I found this collaborative experience to be rewarding. |
|  |  | TS4 | I felt a sense of pride in our team's final work. |
|  |  | TS5 | I would be happy to work with this team again on a similar task. |
| Cognitive Load (Post-Task) | Intrinsic Load (Task Difficulty) | CL-I1 | The source text we had to translate was very complex. |
|  |  | CL-I2 | The concepts and terminology in the text were difficult to understand. |
|  |  | CL-I3 | I had to invest a high amount of mentaleffort just to analyze the source text. |
|  | Extraneous Load (Process Difficulty) | CL-E1 | The process of coordinating with my teammates was mentally demanding. |
|  |  | CL-E2 | It took a lot of mental effort to discuss and decide on the final translation. |
|  |  | CL-E3 | (For Experimental Group Only): Learning and using the AI collaborator was mentally exhausting. |

### Table 1 (p. 56) — Personal information of the participants

Cells found on the page: 24/24 (table_cells).

|  | N | % |
|---|---|---|
| Gender |  |  |
| Male | 47 | 12.6 |
| Female | 325 | 87.4 |
| Total | 372 | 100 |
| Grade |  |  |
| Third-year undergraduate students | 162 | 43.5 |
| Fourth-year undergraduate students | 180 | 48.5 |
| First-year graduate student | 15 | 4.0 |
| Second-year graduate student | 15 | 4.0 |
| Total | 372 | 100 |
| LLM Experience |  |  |
| No experience | 36 | 9.7 |
| Beginner | 186 | 50.0 |
| Experienced | 150 | 40.3 |
| Total | 372 | 100 |

### Table 2 (p. 57) — Comparison of Collaborative Experience Questionnaire Scores Between Groups

Cells found on the page: 12/12 (table_cells).

| Dimension | Control Group (H-H) (M ± SD) | Experimental Group (H-H-AI) (M ± SD) | t-statistic | p-value |
|---|---|---|---|---|
| Perceived Collaboration Efficiency | 3.52 ± 0.81 | 4.41 ± 0.75 | 6.89 | p < 0.001 |
| Task Satisfaction | 3.61 ± 0.93 | 4.55 ± 0.68 | 7.52 | p < 0.001 |
| Cognitive Load | 2.84 ± 1.05 | 2.77 ± 1.12 | 0.45 | p = 0.65 |

### Table 3 (p. 58) — Discourse Comparison of Generative vs. Evaluative Negotiation Modes

Cells found on the page: 3/3 (table_cells).

| Control Group: Generative Negotiation | Experimental Group: Evaluative Negotiation |
|---|---|
| Source Text Example: ”Our company upholds the core concept of sustainable development and is committed to actively fulfilling our long-term commitments to the environment and society while creating value for shareholders through technological innovation and responsible supply chain management.” |  |
| Student A: This sentence is so long and complex. Should we break it down first? How do we translate the opening phrase about ’upholding a concept’ ? Should we use ’Adhere to the core concept of...’ ? | Student A: Okay, I’ve input the source text. The LLM gave us three versions. Let’s take a look. |
| Student B: I think ’is committed to’ also works, and it has a stronger tone. | Student B: I think Version 1 is too literal, especially the last clause; it doesn’t read smoothly. Version 2 looks good. It uses the ’Driven by...’ structure, which is very idiomatic. |
| Student C: I think ’upholds’ would be more formal. What about the long adverbial phrase starting with ’is committed to through...’ ? Should we move that to the front of the sentence, like starting with ’ Through technological innovation...’ ? | Student C: I agree. The overall structure of Version 2 is great, but the phrase ’long-term commitments’ is a bit generic. Look at Version 3, it uses ’our enduring promise’. That expression has more weight and better fits the tone of a CSR report. |
| Student A: We can try that. And for the final clause about ’ fulfilling commitments’, is ’Actively fulfill our long-term commitments’ the best option? It feels a bit stiff. | Student A: Good idea! So, our final plan is to adopt the sentence structure of Version 2 but replace ’long-term commitments’ with ’our enduring promise’ from Version 3. |
| Student B: Let’s draft a couple of versions to see how they look, then decide which is better. | Student B: Perfect, let’s go with that. |

### Table 4 (p. 60) — Descriptive Statistics and ANOVA Results for Moderating Effects on Perceived Collaboration Efficiency

Cells found on the page: 12/12 (table_cells).

| Subgroup | Control Group (H-H) (M ± SD) | Experimental Group (H-H-AI) (M ± SD) |
|---|---|---|
| Gender |  |  |
| Male | 3.55 ± 0.85 | 4.51 ± 0.78 |
| Female | 3.58 ± 0.90 | 4.56 ± 0.72 |
| Grade |  |  |
| Third-year undergraduate students | 3.50 ± 0.83 | 3.80 ± 0.79 |
| Fourth-year undergraduate students | 3.55 ± 0.81 | 4.20 ± 0.75 |
| First-year graduate | 3.60 ± 0.92 | 4.70 ± 0.85 |
| Second-year graduate | 3.65 ± 0.95 | 4.95 ± 0.65 |

*Notes:* Note. M = Mean; SD = Standard Deviation.

### Table 5 (p. 61) — Post-Task Questionnaire Items for Key Constructs

Cells found on the page: 16/16 (table_cells).

| Construct | Sub-Construct | Item ID | Item Description (as presented to participants) |
|---|---|---|---|
| Perceived Collaboration Efficiency | - | PCE1 | Our team worked together very efficiently on this task. |
|  |  | PCE2 | Our process of collaboration was smooth and well-coordinated. |
|  |  | PCE3 | We were able to complete the task with minimal wasted effort. |
|  |  | PCE4 | Our team had a clear understanding of its goals for this task. |
|  |  | PCE5 | The communication within our team was effective. |
| Task Satisfaction | - | TS1 | I am very satisfied with the final translation our team produced. |
|  |  | TS2 | I enjoyed the process of working with my teammates. |
|  |  | TS3 | Overall,I found this collaborative experience to be rewarding. |
|  |  | TS4 | I felt a sense of pride in our team's final work. |
|  |  | TS5 | I would be happy to work with this team again on a similar task. |
| Cognitive Load (Post-Task) | Intrinsic Load (Task Difficulty) | CL-I1 | The source text we had to translate was very complex. |
|  |  | CL-I2 | The concepts and terminology in the text were difficult to understand. |
|  |  | CL-I3 | I had to invest a high amount of mentaleffort just to analyze the source text. |
|  | Extraneous Load (Process Difficulty) | CL-E1 | The process of coordinating with my teammates was mentally demanding. |
|  |  | CL-E2 | It took a lot of mental effort to discuss and decide on the final translation. |
|  |  | CL-E3 | (For Experimental Group Only): Learning and using the AI collaborator was mentally exhausting. |

### Fig. 1 (p. 14) — Flowchart of the Research Design and Data Collection Procedure.

Flowchart of the Research Design and Data Collection Procedure.

### Fig. 2 (p. 17) — Flowchart of the Mixed-Methods Data Analysis Procedure.

Flowchart of the Mixed-Methods Data Analysis Procedure.

### Fig. 3 (p. 19) — Box Plot of Translation Quality Scores by Group.

Box Plot of Translation Quality Scores by Group.

### Fig. 4 (p. 24) — Distribution of Knowledge Authority Sources in Decision-Making.

Distribution of Knowledge Authority Sources in Decision-Making.

### Fig. 5 (p. 25) — Frequency of perceived LLM roles across task phases.

Frequency of perceived LLM roles across task phases.

### Fig. 6 (p. 27) — Dynamic Changes in Perceived Cognitive Load by Group and Proficiency.

Dynamic Changes in Perceived Cognitive Load by Group and Proficiency.

### Numbers stated in the text

- p. 12 ✓ “A total of 372 students were recruited and randomly assigned to 124 three-person collaborative groups.” — Total sample size and group allocation.
- p. 12 ✓ “As detailed in Table 1, the sample was predominantly female (87.4%), which is representative of the gender distribution within foreign language programs in this regional context.” — Gender distribution of the sample.
- p. 12 ✓ “The cohort included 162 third-year undergraduates (43.5%), 180 fourth-year undergraduates (48.5%), and 30 graduate students (8.0%).” — Grade level distribution of the sample.
- p. 12 ✓ “Regarding their digital literacy, 90.3% of the participants reported having prior experience with LLMs, with 50.0% identifying as beginners and 40.3% as experienced users.” — LLM experience of the participants.
- p. 12 ✓ “A total of 124 collaborative teams, each consisting of three students, were randomly assigned to one of two conditions.” — Number of teams and random assignment.
- p. 12 ✓ “The control group (62 teams), representing traditional human-human collaboration, was permitted to use only standard tools such as online dictionaries and terminology databases.” — Number of teams in the control group.
- p. 12 ✓ “In contrast, the experimental group (62 teams), representing the human-human-AI collaboration model, was provided with the same traditional tools in addition to a shared LLM (ChatGPT-4) account, which was framed as a ”third collaborator”.” — Number of teams in the experimental group.
- p. 13 ✓ “The task material for both conditions consisted of a 500-word business text, selected for its inclusion of technical terminology, specific business pragmatics, and persuasive strategies intended to stimulate in-depth discussion.” — Length of the task material.
- p. 13 ✓ “The experiment was conducted in a laboratory environment equipped with audio and screen recording software, and a 90-minute time limit was imposed for the main task.” — Time limit for the main task.
- p. 14 ✓ “Firstly, in this configuration, the LLM’s "temperature" was set to 0.7.” — Temperature parameter of the LLM.
- p. 16 ✓ “To capture the dynamic changes in cognitive resource allocation, a single-item momentary cognitive load scale was also administered every 15 minutes during the task.” — Frequency of tracking cognitive load.
- p. 16 ✓ “The overall resulting ICC value was 0.86 (95% CI [0.82, 0.89]).” — Overall inter-rater reliability ICC value.
- p. 16 ✓ “Furthermore, dimension-level ICC values were calculated for each scoring criterion to ensure measurement transparency: fidelity (ICC = 0.88), fluency (ICC = 0.84), terminology accuracy (ICC = 0.89), and pragmatic style appropriateness (ICC = 0.83).” — Dimension-level ICC values.
- p. 16 ✓ “In instances where the initial scores for a specific dimension differed by more than 10%, a third senior translation expert was consulted to conduct a blind review.” — Threshold for score difference requiring a third rater.
- p. 18 ✓ “The results revealed no statistically significant difference between the experimental group (M = 85.2, SD = 5.4) and the control group (M = 84.5, SD = 5.9), with t(122) = 0.78 and p = .437.” — Translation quality scores comparison.
- p. 18 ✓ “The calculated Cohen’s d was 0.12, representing a negligible effect size (Cohen, 1988).” — Effect size of translation quality differences.
- p. 23 ✓ “In the control group, the vast majority of decisions were based on ”peer consultation” (58.7%) and ”external resources” (41.3%).” — Decision basis percentages in the control group.
- p. 23 ✓ “However, in the experimental group, ”AI recommendations” became the primary source of authority, accounting for 50.4% of decision-making, while ”peer consultation” dropped significantly to 28.4%, and the use of ”external resources” also dropped to 21.2%.” — Decision basis percentages in the experimental group.
- p. 26 ✓ “As shown in Table 5, the strong positive correlation ($r = 0.74, p < .001$) provides robust evidence for the construct validity of our tracking method.” — Correlation for construct validity of cognitive load tracking.
- p. 26 ✓ “Furthermore, a pilot study ($N = 30$) confirmed high temporal stability (test-retest $r = 0.81$), suggesting that the 15-minute intervals effectively captured cognitive fluctuations without inducing significant survey fatigue or response bias.” — Pilot study sample size and test-retest correlation.
- p. 26 ✓ “In the early stages (0-15 minutes), their load was highest (M ≈ 5.5), which may potentially reflect the "interaction tax" of simultaneously negotiating with peers and mastering prompt engineering for the LLM.” — Cognitive load in the early stages for the experimental group.
- p. 27 ✓ “human-human-AI" collaborative protocol was tentatively established, their reported cognitive load rapidly decreased, suggesting a stabilization at a lower level (M ≈ 3.0-3.5” — Stabilized cognitive load level for the experimental group.
- p. 27 ✗ “Regarding gender, the analysis revealed no significant interaction effect between the experimental condition and gender, F(1, 368) = 0.82, p = .366, 2hp= .002.” — ANOVA interaction effect for condition and gender.
- p. 28 ✓ “The mean scores for both male (M = 4.51±0.78) and female (M = 4.56±0.72) participants in the experimental group showed a similar, significant increase compared to their control group counterparts.” — Mean scores for males and females in the experimental group.
- p. 28 ✓ “In contrast, a significant interaction effect was found between the experimental group and grade level, F(3, 364) = 12.45, p < .001, 2hp= .093 suggesting that the LLM’s impact was moderated by academic seniority.” — ANOVA interaction effect for condition and grade level.
- p. 28 ✓ “The efficiency gain was minimal for third-year undergraduates (3.80 vs. 3.50), but this gap progressively widened for fourth-year undergraduates (4.20 vs. 3.55), and was most pronounced for first-year (4.70 vs. 3.60) and second-year graduate student (4.95 vs. 3.65).” — Efficiency gain across different grade levels.
- p. 30 ✓ “However, the observation that "AI recommendations" accounted for 50.4% of decision-making authority presents a significant controversial implication.” — AI recommendations as a source of decision-making authority.

## c. The estimates mapped to the estimands

### E1 — In Collaborative English Translation, Experimental Group versus Control Group on Translation Quality Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | text | Comparison of translation quality scores using independent t-test |  | 84.5 | 5.9 |  | 85.2 | 5.4 |  | 0.12 | 0.12 | standardized_difference |  |  |  | 0.437 |  | t(122) = 0.78 |  | p. 18 ✓ “The results revealed no statistically significant difference between the experimental group (M = 85.2, SD = 5.4) and the control group (M = 84.5, SD = 5.9), with t(122) = 0.78 and p = .437. The calculated Cohen’s d was 0.12” |  |

*Why est_E1 is the main estimate:* Primary estimate of objective performance reported in the main text.

### E2 — In Collaborative English Translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_1 | main | Table 3, col Experimental Group (H-H-AI) (M ± SD), row Perceived Collaboration Efficiency | Independent samples t-test on perceived collaboration efficiency |  | 3.52 | 0.81 |  | 4.41 | 0.75 |  |  |  |  |  |  |  |  | p < 0.001 | 6.89 |  | p. 19 ✓ “Perceived Collaboration Efficiency \| 3.52 ± 0.81 \| 4.41 ± 0.75 \| 6.89 \| p < 0.001” |  |
| est_E2_2 | supporting | Table 6, col 2ph, row Group (Main) | Two-way ANOVA controlling for gender |  |  |  |  |  |  |  | 0.109 | 0.109 | other |  |  |  |  | <.001 | 45.12 |  | p. 28 ✓ “Group (Main) \| 45.12 \| (1, 368) \| <.001 \| 0.109” |  |
| est_E2_3 | supporting | Table 6, col 2ph, row Group (Main) | Two-way ANOVA controlling for grade level |  |  |  |  |  |  |  | 0.126 | 0.126 | other |  |  |  |  | <.001 | 52.34 |  | p. 28 ✓ “Group (Main) \| 52.34 \| (1, 364) \| <.001 \| 0.126” |  |

*Why est_E2_1 is the main estimate:* Primary subjective outcome reported in the main results table.

### E3 — In Collaborative English Translation, Experimental Group versus Control Group on Task Satisfaction, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | Table 3, col Experimental Group (H-H-AI) (M ± SD), row Task Satisfaction | Independent samples t-test on task satisfaction |  | 3.61 | 0.93 |  | 4.55 | 0.68 |  |  |  |  |  |  |  |  | p < 0.001 | 7.52 |  | p. 19 ✓ “Task Satisfaction \| 3.61 ± 0.93 \| 4.55 ± 0.68 \| 7.52 \| p < 0.001” |  |

*Why est_E3 is the main estimate:* Primary subjective outcome reported in the main results table.

### E4 — In Collaborative English Translation, Experimental Group versus Control Group on Cognitive Load (Post-Task), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | Table 3, col Experimental Group (H-H-AI) (M ± SD), row Cognitive Load | Independent samples t-test on cognitive load |  | 2.84 | 1.05 |  | 2.77 | 1.12 |  |  |  |  |  |  |  | 0.65 | p = 0.65 | 0.45 |  | p. 19 ✓ “Cognitive Load \| 2.84 ± 1.05 \| 2.77 ± 1.12 \| 0.45 \| p = 0.65” |  |

*Why est_E4 is the main estimate:* Primary subjective outcome reported in the main results table.

### E5 — In Collaborative English Translation, Experimental Group versus Control Group on Momentary Cognitive Load, for full sample, at 15 min

*No estimate mapped.*

### E6 — In Collaborative English Translation, Experimental Group versus Control Group on Momentary Cognitive Load, for full sample, at 30 min

*No estimate mapped.*

### E7 — In Collaborative English Translation, Experimental Group versus Control Group on Momentary Cognitive Load, for full sample, at 45 min

*No estimate mapped.*

### E8 — In Collaborative English Translation, Experimental Group versus Control Group on Momentary Cognitive Load, for full sample, at 60 min

*No estimate mapped.*

### E9 — In Collaborative English Translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9 | main | Table 6, panel Gender, col Experimental Group (H-H-AI) (M ± SD), row Male | Comparison within Male subgroup |  | 3.55 | 0.85 |  | 4.51 | 0.78 |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “Male \| 3.55 ± 0.85 \| 4.51 ± 0.78 \| Group (Main) \| 45.12 \| (1, 368) \| <.001 \| 0.109” | p. 28 ✓ “The mean scores for both male (M = 4.51±0.78) and female (M = 4.56±0.72) participants in the experimental group showed a similar, significant increase” |

*Why est_E9 is the main estimate:* Subgroup analysis check

### E10 — In Collaborative English Translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Female

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | Table 6, panel Gender, col Experimental Group (H-H-AI) (M ± SD), row Female | Comparison within Female subgroup |  | 3.58 | 0.9 |  | 4.56 | 0.72 |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “Female \| 3.58 ± 0.90 \| 4.56 ± 0.72 \| Gender (Main) \| 0.45 \| (1, 368) \| 0.503 \| 0.001” | p. 28 ✓ “The mean scores for both male (M = 4.51±0.78) and female (M = 4.56±0.72) participants in the experimental group showed a similar, significant increase” |

*Why est_E10 is the main estimate:* Subgroup analysis check

### E11 — In Collaborative English Translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Male vs Female

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11 | main | Table 6, panel Gender, col 2ph, row Group × Gender | Two-way ANOVA interaction effect |  |  |  |  |  |  |  | 0.002 | 0.002 | other |  |  |  | 0.366 |  | 0.82 |  | p. 28 ✓ “Gender \| \| \| Group × Gender \| 0.82 \| (1, 368) \| 0.366 \| 0.002” | p. 27 ✗ “Regarding gender, the analysis revealed no significant interaction effect between the experimental condition and gender, F(1, 368) = 0.82, p = .366, 2hp= .002.” |

*Why est_E11 is the main estimate:* Interaction effect for subgroup differences.

### E12 — In Collaborative English Translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Third-year undergraduate students

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12 | main | Table 6, panel Grade Level, col Experimental Group (H-H-AI) (M ± SD), row Third-year undergraduate students | Comparison within Third-year undergraduates |  | 3.5 | 0.83 |  | 3.8 | 0.79 |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “Third-year undergraduate students \| 3.50 ± 0.83 \| 3.80 ± 0.79 \| Group (Main) \| 52.34 \| (1, 364) \| <.001 \| 0.126” | p. 28 ✓ “The efficiency gain was minimal for third-year undergraduates (3.80 vs. 3.50)” |

*Why est_E12 is the main estimate:* Subgroup analysis check

### E13 — In Collaborative English Translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Fourth-year undergraduate students

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13 | main | Table 6, panel Grade Level, col Experimental Group (H-H-AI) (M ± SD), row Fourth-year undergraduate students | Comparison within Fourth-year undergraduates |  | 3.55 | 0.81 |  | 4.2 | 0.75 |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “Fourth-year undergraduate students \| 3.55 ± 0.81 \| 4.20 ± 0.75 \| Grade (Main) \| 8.12 \| (3, 364) \| <.001 \| 0.063” | p. 28 ✓ “this gap progressively widened for fourth-year undergraduates (4.20 vs. 3.55)” |

*Why est_E13 is the main estimate:* Subgroup analysis check

### E14 — In Collaborative English Translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for First-year graduate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | Table 6, panel Grade Level, col Experimental Group (H-H-AI) (M ± SD), row First-year graduate | Comparison within First-year graduates |  | 3.6 | 0.92 |  | 4.7 | 0.85 |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “First-year graduate \| 3.60 ± 0.92 \| 4.70 ± 0.85 \| \| \| \| \|” | p. 28 ✓ “and was most pronounced for first-year (4.70 vs. 3.60)” |

*Why est_E14 is the main estimate:* Subgroup analysis check

### E15 — In Collaborative English Translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Second-year graduate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15 | main | Table 6, panel Grade Level, col Experimental Group (H-H-AI) (M ± SD), row Second-year graduate | Comparison within Second-year graduates |  | 3.65 | 0.95 |  | 4.95 | 0.65 |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “Second-year graduate \| 3.65 ± 0.95 \| 4.95 ± 0.65 \| \| \| \| \|” | p. 28 ✓ “and second-year graduate student (4.95 vs. 3.65)” |

*Why est_E15 is the main estimate:* Subgroup analysis check

### E16 — In Collaborative English Translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Third-year undergraduate vs Fourth-year undergraduate vs First-year graduate vs Second-year graduate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16 | main | Table 6, panel Grade Level, col 2ph, row Group × Grade | Two-way ANOVA interaction effect |  |  |  |  |  |  |  | 0.093 | 0.093 | other |  |  |  |  | <.001 | 12.45 |  | p. 28 ✓ “Grade Level \| \| \| Group × Grade \| 12.45 \| (3, 364) \| <.001 \| 0.093” | p. 28 ✓ “a significant interaction effect was found between the experimental group and grade level, F(3, 364) = 12.45, p < .001, 2hp= .093” |

*Why est_E16 is the main estimate:* Interaction effect for subgroup differences.

### E17 — In Collaborative English Translation, Experimental Group versus Control Group on Decisions based on peer consultation, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17 | main | text | Percentage of decisions based on peer consultation |  | 58.7 |  |  | 28.4 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 23 ✓ “In the control group, the vast majority of decisions were based on ”peer consultation” (58.7%) and ”external resources” (41.3%). However, in the experimental group, ”AI recommendations” became the primary source of authority, accounting for 50.4% of decision-making, while ”peer consultation” dropped significantly to 28.4%, and the use of ”external resources” also dropped to 21.2%.” |  |

*Why est_E17 is the main estimate:* Descriptive behavioral outcome reported in the text.

### E18 — In Collaborative English Translation, Experimental Group versus Control Group on Decisions based on external resources, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18 | main | text | Percentage of decisions based on external resources |  | 41.3 |  |  | 21.2 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 23 ✓ “In the control group, the vast majority of decisions were based on ”peer consultation” (58.7%) and ”external resources” (41.3%). However, in the experimental group, ”AI recommendations” became the primary source of authority, accounting for 50.4% of decision-making, while ”peer consultation” dropped significantly to 28.4%, and the use of ”external resources” also dropped to 21.2%.” |  |

*Why est_E18 is the main estimate:* Descriptive behavioral outcome reported in the text.

### E19 — In Collaborative English Translation, Experimental Group versus Control Group on Variance in Translation Quality Score, for full sample

*No estimate mapped.*

### Estimands without a number

- E5: Figure 6 is a line graph tracking momentary cognitive load across time points, but does not print the numerical values for the group comparisons.
- E6: Figure 6 is a line graph without printed values for the group comparisons at 30 min.
- E7: Figure 6 is a line graph without printed values for the group comparisons at 45 min.
- E8: Figure 6 is a line graph without printed values for the group comparisons at 60 min.
- E19: Figure 3 is a box plot, and while the text notes 'slightly less variance', no numerical variance values or statistical tests for variance are reported.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 12 ✓) |
| research_design | "lab_rct" (p. 13 ✓) |
| identification_strategy | "random_assignment" (p. 12 ✓) |
| experimental_design | "across_person" (p. 12 ✓) |
| unit_of_analysis | "team" (p. 12 ✓) |
| data_source | ["experimental_data"] (p. 12 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 372 (p. 12 ✓) |
| preregistered | "not_stated" (p. 42 ✓) |
| incentivized | "not_stated" (p. 12 ✓) |
| focus_topic | "other" [proposed: learning_collaboration] (p. 5 ✓) |
| focus_topic_secondary | ["productivity"] (p. 5 ✓) |
| focus_dimension | ["supply"] (p. 5 ✓) |
| study_notes | "The study examines groups of three students in a laboratory setting translating a text, comparing a control group with traditional tools against an experimental group with ChatGPT-4." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Collaborative English Translation" |
| task_label | "translation" (p. 13 ✓) |
| soc_major_group | "27" (p. 13 ✓) |
| task_structure | "open_ended" (p. 14 ✓) |
| task_embodiment | "remote" (p. 13 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control Group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 12 ✓) |
| sample_population | "senior undergraduate students (consisting of third-year and fourth-year students) and graduate students majoring in English" (p. 11 ✓) |
| sample_population_type | "students" (p. 11 ✓) |
| sample_expertise | "intermediate" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | 186 (p. 12 ✓) |
| arm_description | "Traditional tools (online dictionaries, terminology databases)" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Experimental Group" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "senior undergraduate students (consisting of third-year and fourth-year students) and graduate students majoring in English" (p. 11 ✓) |
| sample_population_type | "students" (p. 11 ✓) |
| sample_expertise | "intermediate" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | 186 (p. 12 ✓) |
| arm_description | "ChatGPT-4 and traditional tools" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o (May 2024)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 30 result row(s) (14 reference-arm rows, 28 marked main). Quotes found: 87/87.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Translation Quality Score | full sample |  | reference | ✓ |  | 84.5 | 5.9 |  |  |  | text |
| T1 | T1 | C | Translation Quality Score | full sample |  | main | ✓ |  | 85.2 | 5.4 | 0.12 |  | 0.437 | text |
| T1 | C |  | Perceived Collaboration Efficiency | full sample |  | reference | ✓ |  | 3.52 | 0.81 |  |  |  | Table 3, col Experimental Group (H-H-AI) (M ± SD), row Perceived Collaboration Efficiency |
| T1 | T1 | C | Perceived Collaboration Efficiency | full sample |  | main | ✓ |  | 4.41 | 0.75 |  |  | p < 0.001 | Table 3, col Experimental Group (H-H-AI) (M ± SD), row Perceived Collaboration Efficiency |
| T1 | T1 | C | Perceived Collaboration Efficiency | full sample |  | supporting |  |  |  |  | 0.109 |  | <.001 | Table 6, col 2ph, row Group (Main) |
| T1 | T1 | C | Perceived Collaboration Efficiency | full sample |  | supporting |  |  |  |  | 0.126 |  | <.001 | Table 6, col 2ph, row Group (Main) |
| T1 | C |  | Task Satisfaction | full sample |  | reference | ✓ |  | 3.61 | 0.93 |  |  |  | Table 3, col Experimental Group (H-H-AI) (M ± SD), row Task Satisfaction |
| T1 | T1 | C | Task Satisfaction | full sample |  | main | ✓ |  | 4.55 | 0.68 |  |  | p < 0.001 | Table 3, col Experimental Group (H-H-AI) (M ± SD), row Task Satisfaction |
| T1 | C |  | Cognitive Load (Post-Task) | full sample |  | reference | ✓ |  | 2.84 | 1.05 |  |  |  | Table 3, col Experimental Group (H-H-AI) (M ± SD), row Cognitive Load |
| T1 | T1 | C | Cognitive Load (Post-Task) | full sample |  | main | ✓ |  | 2.77 | 1.12 |  |  | 0.65 | Table 3, col Experimental Group (H-H-AI) (M ± SD), row Cognitive Load |
| T1 | C |  | Perceived Collaboration Efficiency | Male |  | reference | ✓ |  | 3.55 | 0.85 |  |  |  | Table 6, panel Gender, col Experimental Group (H-H-AI) (M ± SD), row Male |
| T1 | T1 | C | Perceived Collaboration Efficiency | Male |  | main | ✓ |  | 4.51 | 0.78 |  |  |  | Table 6, panel Gender, col Experimental Group (H-H-AI) (M ± SD), row Male |
| T1 | C |  | Perceived Collaboration Efficiency | Female |  | reference | ✓ |  | 3.58 | 0.9 |  |  |  | Table 6, panel Gender, col Experimental Group (H-H-AI) (M ± SD), row Female |
| T1 | T1 | C | Perceived Collaboration Efficiency | Female |  | main | ✓ |  | 4.56 | 0.72 |  |  |  | Table 6, panel Gender, col Experimental Group (H-H-AI) (M ± SD), row Female |
| T1 | C |  | Perceived Collaboration Efficiency | Male vs Female |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Gender, col 2ph, row Group × Gender |
| T1 | T1 | C | Perceived Collaboration Efficiency | Male vs Female |  | main | ✓ |  |  |  | 0.002 |  | 0.366 | Table 6, panel Gender, col 2ph, row Group × Gender |
| T1 | C |  | Perceived Collaboration Efficiency | Third-year undergraduate students |  | reference | ✓ |  | 3.5 | 0.83 |  |  |  | Table 6, panel Grade Level, col Experimental Group (H-H-AI) (M ± SD), row Third-year undergraduate students |
| T1 | T1 | C | Perceived Collaboration Efficiency | Third-year undergraduate students |  | main | ✓ |  | 3.8 | 0.79 |  |  |  | Table 6, panel Grade Level, col Experimental Group (H-H-AI) (M ± SD), row Third-year undergraduate students |
| T1 | C |  | Perceived Collaboration Efficiency | Fourth-year undergraduate students |  | reference | ✓ |  | 3.55 | 0.81 |  |  |  | Table 6, panel Grade Level, col Experimental Group (H-H-AI) (M ± SD), row Fourth-year undergraduate students |
| T1 | T1 | C | Perceived Collaboration Efficiency | Fourth-year undergraduate students |  | main | ✓ |  | 4.2 | 0.75 |  |  |  | Table 6, panel Grade Level, col Experimental Group (H-H-AI) (M ± SD), row Fourth-year undergraduate students |
| T1 | C |  | Perceived Collaboration Efficiency | First-year graduate |  | reference | ✓ |  | 3.6 | 0.92 |  |  |  | Table 6, panel Grade Level, col Experimental Group (H-H-AI) (M ± SD), row First-year graduate |
| T1 | T1 | C | Perceived Collaboration Efficiency | First-year graduate |  | main | ✓ |  | 4.7 | 0.85 |  |  |  | Table 6, panel Grade Level, col Experimental Group (H-H-AI) (M ± SD), row First-year graduate |
| T1 | C |  | Perceived Collaboration Efficiency | Second-year graduate |  | reference | ✓ |  | 3.65 | 0.95 |  |  |  | Table 6, panel Grade Level, col Experimental Group (H-H-AI) (M ± SD), row Second-year graduate |
| T1 | T1 | C | Perceived Collaboration Efficiency | Second-year graduate |  | main | ✓ |  | 4.95 | 0.65 |  |  |  | Table 6, panel Grade Level, col Experimental Group (H-H-AI) (M ± SD), row Second-year graduate |
| T1 | C |  | Perceived Collaboration Efficiency | Third-year undergraduate vs Fourth-year undergraduate vs First-year graduate vs Second-year graduate |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Grade Level, col 2ph, row Group × Grade |
| T1 | T1 | C | Perceived Collaboration Efficiency | Third-year undergraduate vs Fourth-year undergraduate vs First-year graduate vs Second-year graduate |  | main | ✓ |  |  |  | 0.093 |  | <.001 | Table 6, panel Grade Level, col 2ph, row Group × Grade |
| T1 | C |  | Decisions based on peer consultation | full sample |  | reference | ✓ |  | 58.7 |  |  |  |  | text |
| T1 | T1 | C | Decisions based on peer consultation | full sample |  | main | ✓ |  | 28.4 |  |  |  |  | text |
| T1 | C |  | Decisions based on external resources | full sample |  | reference | ✓ |  | 41.3 |  |  |  |  | text |
| T1 | T1 | C | Decisions based on external resources | full sample |  | main | ✓ |  | 21.2 |  |  |  |  | text |

### Checks: 2 failing, 8 warnings

- **fail** `tasks[0].arms[0].n_arm` number_not_in_quote: n_arm = 186 does not appear in its quote
- **fail** `tasks[0].arms[1].n_arm` number_not_in_quote: n_arm = 186 does not appear in its quote
- **warn** `estimates[est_E2_2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 6', 'panel': None, 'column': '2ph', 'row': 'Group (Main)', 'page': 28}
- **warn** `estimates[est_E2_3]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 6', 'panel': None, 'column': '2ph', 'row': 'Group (Main)', 'page': 28}
- **warn** `estimates[est_E16]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 6', 'panel': 'Grade Level', 'column': '2ph', 'row': 'Group × Grade', 'page': 28}
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “Control Group (H-H) (M ± SD)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].rows[3]` exhibit_row_unreferenced: row “Grade Level” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].header[1]` exhibit_column_unreferenced: column “Control Group (H-H) (M ± SD)” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[3]` exhibit_column_unreferenced: column “Source of Variation” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[4]` exhibit_column_unreferenced: column “F” of Table 6 is never cited although the panel is in use

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 8 of 8
- estimands: 19 in both runs, 0 only here, 0 only in r2
- estimates: 5 stable, 11 with a differing field, 0 without a counterpart in r2, 9 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 31 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[1]`: estimate est_E1: run r2 gives n_obs=124
- `tasks[0].results[4]`: estimate est_E2_2: run r2 gives role=robustness
- `tasks[0].results[5]`: estimate est_E2_3: run r2 gives role=robustness
- `tasks[0].results[11]`: estimate est_E9: run r2 gives role=supporting
- `tasks[0].results[13]`: estimate est_E10: run r2 gives role=supporting
- `tasks[0].results[15]`: estimate est_E11: run r2 gives role=supporting
- `tasks[0].results[17]`: estimate est_E12: run r2 gives role=supporting
- `tasks[0].results[19]`: estimate est_E13: run r2 gives role=supporting
- `tasks[0].results[21]`: estimate est_E14: run r2 gives role=supporting
- `tasks[0].results[23]`: estimate est_E15: run r2 gives role=supporting
- `tasks[0].results[25]`: estimate est_E16: run r2 gives role=supporting
- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also () (1)
- `tasks[0].task_embodiment`: 'remote' by 2 of 3 readings; also co_present (1)
