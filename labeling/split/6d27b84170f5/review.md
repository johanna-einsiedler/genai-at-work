# Split extraction, a trial — The impact of large language models on collaborative learning processes and outcomes in higher education for English translation (6d27b84170f5)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 107,850 input and 51,976 output tokens, about $0.84. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Collaborative English translation | Collaborative translation of a 500-word business text by 3-person teams. | 124 three-person collaborative groups of university students | p. 13 ✓ “The task material for both conditions consisted of a 500-word business text, selected for its inclusion of technical terminology, specific business pragmatics, and persuasive strategies intended to stimulate in-depth discussion.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control Group | permitted to use only standard tools such as online dictionaries and terminology databases | 62 teams | 62 | p. 12 ✓ “The control group (62 teams), representing traditional human-human collaboration, was permitted to use only standard tools such as online dictionaries and terminology databases.” | p. 12 ✓ “The control group (62 teams), representing traditional human-human collaboration, was permitted to use only standard tools such as online dictionaries and terminology databases.” |
| T1 | T1 |  |  | Experimental Group | provided with the same traditional tools in addition to a shared LLM (ChatGPT-4) account | 62 teams | 62 | p. 12 ✓ “In contrast, the experimental group (62 teams), representing the human-human-AI collaboration model, was provided with the same traditional tools in addition to a shared LLM (ChatGPT-4) account, which was framed as a ”third collaborator”.” | p. 12 ✓ “In contrast, the experimental group (62 teams), representing the human-human-AI collaboration model, was provided with the same traditional tools in addition to a shared LLM (ChatGPT-4) account, which was framed as a ”third collaborator”.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Translation quality | Score on a rubric | up | performance | rating | productivity_quality | output | anonymously and independently rated by two experienced business English translation teachers based on a rubric | p. 15 ✗ “The quality of the submitted translations was anonymously and independently rated by two experienced business English translation teachers based on a rubric encompassing four dimensions: fidelity, fluency, terminology accuracy, and pragmatic style appropriateness.” |
| O2 | Perceived Collaboration Efficiency | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | post-task questionnaire | p. 16 ✓ “This questionnaire used well-established scales to measure the key constructs of perceived collaborative efficiency, task satisfaction, and overall cognitive load.” |
| O3 | Task Satisfaction | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | post-task questionnaire | p. 19 ✓ “Table 3 Comparison of Collaborative Experience Questionnaire Scores Between Groups Dimension Control Group (H-H) (M ± SD) Experimental Group (H-H-AI) (M ± SD) t-statistic p-value Perceived Collaboration Efficiency 3.52 ± 0.81 4.41 ± 0.75 6.89 p < 0.001 Task Satisfaction” |
| O4 | Cognitive Load | 5-point Likert scale | down | subjective |  | secondary_outcome | worker | post-task questionnaire | p. 19 ✓ “Meanwhile, no significant difference was found between the two groups on the dimension of ”’Cognitive Load” (p > 0.05), indicating that the introduction of LLM did not impose additional cognitive burden on learners.” |
| O5 | Momentary Cognitive Load | 7-point scale | down | subjective |  | secondary_outcome | worker | single-item scale administered every 15 minutes | p. 16 ✓ “To capture the dynamic changes in cognitive resource allocation, a single-item momentary cognitive load scale was also administered every 15 minutes during the task.” |
| O6 | Frequency of decisions based on peer consultation | Percentage of decisions | neutral | behaviour |  | other | worker | coded the ultimate basis for each key translation decision in the audio transcripts | p. 23 ✓ “To quantify this dynamic, we coded the ”’ultimate basis” for each key translation decision in the audio transcripts and categorized them into three categories: ”’peer consultation,” ”’external resources,” and ”’AI suggestions.”” |
| O7 | Frequency of decisions based on external resources | Percentage of decisions | neutral | behaviour |  | other | worker | coded the ultimate basis for each key translation decision in the audio transcripts | p. 23 ✓ “In the control group, the vast majority of decisions were based on ”’peer consultation” (58.7%) and ”’external resources” (41.3%).” |
| O8 | Frequency of decisions based on AI suggestions | Percentage of decisions | neutral | behaviour |  | adoption_usage | worker | coded the ultimate basis for each key translation decision in the audio transcripts | p. 23 ✓ “However, in the experimental group, ”’AI recommendations” became the primary source of authority, accounting for 50.4% of decision-making” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Fig. 3 | In Collaborative English translation, Experimental Group versus Control Group on Translation quality. | p. 18 ✓ “The results revealed no statistically significant difference between the experimental group (M = 85.2, SD = 5.4) and the control group (M = 84.5, SD = 5.9), with t(122) = 0.78 and p = .437.” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 3, Table 2 | In Collaborative English translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency. | p. 19 ✓ “As shown in Table 3, the experimental group scored significantly higher than the control group on the dimensions of ”’Perceived Collaboration Efficiency” and ”’Task Satisfaction” (p < 0.01).” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 3, Table 2 | In Collaborative English translation, Experimental Group versus Control Group on Task Satisfaction. | p. 16 ✓ “To explore learners’ subjective perceptions, all participants completed a post-task questionnaire on their collaborative experience.” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 3, Table 2 | In Collaborative English translation, Experimental Group versus Control Group on Cognitive Load. | p. 20 ✓ “This quantitative finding was also confirmed by qualitative interviews.” |
| E5 | T1 | T1 vs C | O5 | full sample | T1 (15 min) | ai_vs_no_ai |  | Fig. 6 | In Collaborative English translation, Experimental Group versus Control Group on Momentary Cognitive Load, at T1 (15 min). | p. 25 ✓ “To further explore the process differences between the two collaborative models, we conducted a dynamic analysis of learners’ perceived cognitive ACCEPTED” |
| E6 | T1 | T1 vs C | O5 | full sample | T2 (30 min) | ai_vs_no_ai |  | Fig. 6 | In Collaborative English translation, Experimental Group versus Control Group on Momentary Cognitive Load, at T2 (30 min). | p. 26 ✓ “While both groups exhibit a peak in cognitive load during the mid-task phase (30–45 minutes), the experimental group appears to display a distinct "U-shaped" adaptation curve.” |
| E7 | T1 | T1 vs C | O5 | full sample | T3 (45 min) | ai_vs_no_ai |  | Fig. 6 | In Collaborative English translation, Experimental Group versus Control Group on Momentary Cognitive Load, at T3 (45 min). | p. 26 ✓ “The temporal trajectory of mental effort, captured through these intervals, is illustrated in Fig. 6.” |
| E8 | T1 | T1 vs C | O5 | full sample | T4 (60 min) | ai_vs_no_ai |  | Fig. 6 | In Collaborative English translation, Experimental Group versus Control Group on Momentary Cognitive Load, at T4 (60 min). | p. 26 ✓ “However, once the "human-human-AI" collaborative protocol was tentatively established, their reported cognitive load rapidly decreased, suggesting a stabilization at a lower level (M ≈ 3.0-3.5).” |
| E9 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Fig. 4 | In Collaborative English translation, Experimental Group versus Control Group on Frequency of decisions based on peer consultation. | p. 23 ✓ “Second, the introduction of the LLM triggered a more fundamental shift in knowledge authority.” |
| E10 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Fig. 4 | In Collaborative English translation, Experimental Group versus Control Group on Frequency of decisions based on external resources. | p. 23 ✓ “while ”’peer consultation” dropped significantly to 28.4%, and the use of ”’external resources” also dropped to 21.2%.” |
| E11 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Fig. 4 | In Collaborative English translation, Experimental Group versus Control Group on Frequency of decisions based on AI suggestions. | p. 24 ✓ “Fig. 4 Distribution of Knowledge Authority Sources in Decision-Making.” |
| E12 | T1 | T1 vs C | O2 | Male |  | ai_vs_no_ai |  | Table 6, Table 4 | In Collaborative English translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Male. | p. 28 ✓ “The mean scores for both male (M = 4.51±0.78) and female (M = 4.56±0.72) participants in the experimental group showed a similar, significant increase compared to their control group counterparts.” |
| E13 | T1 | T1 vs C | O2 | Female |  | ai_vs_no_ai |  | Table 6, Table 4 | In Collaborative English translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Female. | p. 28 ✓ “This consistent trend across groups indicates that the positive impact of the LLM intervention on perceived collaboration efficiency was stable and not moderated by the biological sex of the participants.” |
| E14 | T1 | T1 vs C | O2 | Male vs Female |  | interaction |  | Table 6, Table 4 | In Collaborative English translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Male vs Female. | p. 27 ✗ “Regarding gender, the analysis revealed no significant interaction effect between the experimental condition and gender, F(1, 368) = 0.82, p = .366, 2hp= .002.” |
| E15 | T1 | T1 vs C | O2 | Third-year undergraduate students |  | ai_vs_no_ai |  | Table 6, Table 4 | In Collaborative English translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Third-year undergraduate students. | p. 28 ✓ “The efficiency gain was minimal for third-year undergraduates (3.80 vs. 3.50), but this gap progressively widened for fourth-year undergraduates (4.20 vs. 3.55)” |
| E16 | T1 | T1 vs C | O2 | Fourth-year undergraduate students |  | ai_vs_no_ai |  | Table 6, Table 4 | In Collaborative English translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Fourth-year undergraduate students. | p. 28 ✓ “but this gap progressively widened for fourth-year undergraduates (4.20 vs. 3.55), and was most pronounced for first-year (4.70 vs. 3.60) and second-year graduate student (4.95 vs. 3.65).” |
| E17 | T1 | T1 vs C | O2 | First-year graduate |  | ai_vs_no_ai |  | Table 6, Table 4 | In Collaborative English translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for First-year graduate. | p. 28 ✓ “While the control group’s perceived efficiency remained relatively stable and moderate across all four grade levels, the experimental group exhibited a clear progressive trajectory.” |
| E18 | T1 | T1 vs C | O2 | Second-year graduate |  | ai_vs_no_ai |  | Table 6, Table 4 | In Collaborative English translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Second-year graduate. | p. 28 ✓ “This finding suggests that more advanced students, particularly graduates, were better able to leverage the LLM as a sophisticated collaborative partner, thereby maximizing its perceived efficiency benefits through superior evaluative agency.” |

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
- p. 27 ✓ “However, once the "human-human-AI" collaborative protocol was tentatively established, their reported cognitive load rapidly decreased, suggesting a stabilization at a lower level (M ≈ 3.0-3.5).” — Stabilized cognitive load level for the experimental group.
- p. 27 ✗ “Regarding gender, the analysis revealed no significant interaction effect between the experimental condition and gender, F(1, 368) = 0.82, p = .366, 2hp= .002.” — ANOVA interaction effect for condition and gender.
- p. 28 ✓ “The mean scores for both male (M = 4.51±0.78) and female (M = 4.56±0.72) participants in the experimental group showed a similar, significant increase compared to their control group counterparts.” — Mean scores for males and females in the experimental group.
- p. 28 ✓ “In contrast, a significant interaction effect was found between the experimental group and grade level, F(3, 364) = 12.45, p < .001, 2hp= .093 suggesting that the LLM’s impact was moderated by academic seniority.” — ANOVA interaction effect for condition and grade level.
- p. 28 ✓ “The efficiency gain was minimal for third-year undergraduates (3.80 vs. 3.50), but this gap progressively widened for fourth-year undergraduates (4.20 vs. 3.55), and was most pronounced for first-year (4.70 vs. 3.60) and second-year graduate student (4.95 vs. 3.65).” — Efficiency gain across different grade levels.
- p. 30 ✓ “However, the observation that "AI recommendations" accounted for 50.4% of decision-making authority presents a significant controversial implication.” — AI recommendations as a source of decision-making authority.

## c. The estimates mapped to the estimands

### E1 — In Collaborative English translation, Experimental Group versus Control Group on Translation quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | text | Raw difference in means |  | 84.5 | 5.9 |  | 85.2 | 5.4 |  |  |  |  |  |  |  | 0.437 | p = .437 | t(122) = 0.78 |  | p. 18 ✓ “The results revealed no statistically significant difference between the experimental group (M = 85.2, SD = 5.4) and the control group (M = 84.5, SD = 5.9), with t(122) = 0.78 and p = .437.” |  |
| E1_d | supporting | text | Standardized difference |  |  |  |  |  |  |  | 0.12 | 0.12 | standardized_difference | SDs |  |  |  |  |  |  | p. 18 ✓ “The calculated Cohen’s d was 0.12, representing a negligible effect size (Cohen, 1988).” |  |

*Why E1_main is the main estimate:* The text states this primary outcome comparison directly.

### E2 — In Collaborative English translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Table 3, row Perceived Collaboration Efficiency | Raw difference in means |  | 3.52 | 0.81 |  | 4.41 | 0.75 |  |  |  |  |  |  |  |  | p < 0.001 | 6.89 |  | p. 19 ✓ “Perceived Collaboration Efficiency \| 3.52 ± 0.81 \| 4.41 ± 0.75 \| 6.89 \| p < 0.001” |  |

*Why E2_main is the main estimate:* Main text table reporting primary subjective outcomes.

### E3 — In Collaborative English translation, Experimental Group versus Control Group on Task Satisfaction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Table 3, row Task Satisfaction | Raw difference in means |  | 3.61 | 0.93 |  | 4.55 | 0.68 |  |  |  |  |  |  |  |  | p < 0.001 | 7.52 |  | p. 19 ✓ “Task Satisfaction \| 3.61 ± 0.93 \| 4.55 ± 0.68 \| 7.52 \| p < 0.001” |  |

*Why E3_main is the main estimate:* Main text table reporting primary subjective outcomes.

### E4 — In Collaborative English translation, Experimental Group versus Control Group on Cognitive Load.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Table 3, row Cognitive Load | Raw difference in means |  | 2.84 | 1.05 |  | 2.77 | 1.12 |  |  |  |  |  |  |  | 0.65 | p = 0.65 | 0.45 |  | p. 19 ✓ “Cognitive Load \| 2.84 ± 1.05 \| 2.77 ± 1.12 \| 0.45 \| p = 0.65” |  |

*Why E4_main is the main estimate:* Main text table reporting primary subjective outcomes.

### E5 — In Collaborative English translation, Experimental Group versus Control Group on Momentary Cognitive Load, at T1 (15 min).

*No estimate mapped.*

### E6 — In Collaborative English translation, Experimental Group versus Control Group on Momentary Cognitive Load, at T2 (30 min).

*No estimate mapped.*

### E7 — In Collaborative English translation, Experimental Group versus Control Group on Momentary Cognitive Load, at T3 (45 min).

*No estimate mapped.*

### E8 — In Collaborative English translation, Experimental Group versus Control Group on Momentary Cognitive Load, at T4 (60 min).

*No estimate mapped.*

### E9 — In Collaborative English translation, Experimental Group versus Control Group on Frequency of decisions based on peer consultation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | text | Comparison of percentages per arm |  | 58.7 |  |  | 28.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 23 ✓ “In the control group, the vast majority of decisions were based on ”peer consultation” (58.7%) and ”external resources” (41.3%). ... However, in the experimental group, ”AI recommendations” became the primary source of authority, accounting for 50.4% of decision-making, while ”peer consultation” dropped significantly to 28.4%, and the use of ”external resources” also dropped to 21.2%.” |  |

*Why E9_main is the main estimate:* The text reports the key numbers for decision authority outcomes.

### E10 — In Collaborative English translation, Experimental Group versus Control Group on Frequency of decisions based on external resources.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | text | Comparison of percentages per arm |  | 41.3 |  |  | 21.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 23 ✓ “In the control group, the vast majority of decisions were based on ”peer consultation” (58.7%) and ”external resources” (41.3%). ... However, in the experimental group, ”AI recommendations” became the primary source of authority, accounting for 50.4% of decision-making, while ”peer consultation” dropped significantly to 28.4%, and the use of ”external resources” also dropped to 21.2%.” |  |

*Why E10_main is the main estimate:* The text reports the key numbers for decision authority outcomes.

### E11 — In Collaborative English translation, Experimental Group versus Control Group on Frequency of decisions based on AI suggestions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | text | Comparison of percentages per arm |  |  |  |  | 50.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 23 ✓ “In the control group, the vast majority of decisions were based on ”peer consultation” (58.7%) and ”external resources” (41.3%). ... However, in the experimental group, ”AI recommendations” became the primary source of authority, accounting for 50.4% of decision-making, while ”peer consultation” dropped significantly to 28.4%, and the use of ”external resources” also dropped to 21.2%.” |  |

*Why E11_main is the main estimate:* The text reports the key numbers for decision authority outcomes.

### E12 — In Collaborative English translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_rob | main | Table 6, panel Gender, row Male | Raw difference in means within subgroup |  | 3.55 | 0.85 |  | 4.51 | 0.78 |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “Male \| 3.55 ± 0.85 \| 4.51 ± 0.78 \| Group (Main) \| 45.12 \| (1, 368) \| <.001 \| 0.109” |  |

*Why E12_rob is the main estimate:* Subgroup analysis reported in a secondary table.

### E13 — In Collaborative English translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Female.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_rob | main | Table 6, panel Gender, row Female | Raw difference in means within subgroup |  | 3.58 | 0.9 |  | 4.56 | 0.72 |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “Female \| 3.58 ± 0.90 \| 4.56 ± 0.72 \| Gender (Main) \| 0.45 \| (1, 368) \| 0.503 \| 0.001” |  |

*Why E13_rob is the main estimate:* Subgroup analysis reported in a secondary table.

### E14 — In Collaborative English translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Male vs Female.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_rob | main | Table 6, panel Gender, col 2ph, row Gender | ANOVA interaction term |  |  |  |  |  |  |  | 0.002 | 0.002 | other | partial eta-squared |  |  | 0.366 | 0.366 | 0.82 |  | p. 28 ✓ “Gender \|  \|  \| Group × Gender \| 0.82 \| (1, 368) \| 0.366 \| 0.002” |  |

*Why E14_rob is the main estimate:* Interaction test for subgroup heterogeneity.

### E15 — In Collaborative English translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Third-year undergraduate students.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_rob | main | Table 6, panel Grade Level, row Third-year undergraduate students | Raw difference in means within subgroup |  | 3.5 | 0.83 |  | 3.8 | 0.79 |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “Third-year undergraduate students \| 3.50 ± 0.83 \| 3.80 ± 0.79 \| Group (Main) \| 52.34 \| (1, 364) \| <.001 \| 0.126” |  |

*Why E15_rob is the main estimate:* Subgroup analysis reported in a secondary table.

### E16 — In Collaborative English translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Fourth-year undergraduate students.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_rob | main | Table 6, panel Grade Level, row Fourth-year undergraduate students | Raw difference in means within subgroup |  | 3.55 | 0.81 |  | 4.2 | 0.75 |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “Fourth-year undergraduate students \| 3.55 ± 0.81 \| 4.20 ± 0.75 \| Grade (Main) \| 8.12 \| (3, 364) \| <.001 \| 0.063” |  |

*Why E16_rob is the main estimate:* Subgroup analysis reported in a secondary table.

### E17 — In Collaborative English translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for First-year graduate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_rob | main | Table 6, panel Grade Level, row First-year graduate | Raw difference in means within subgroup |  | 3.6 | 0.92 |  | 4.7 | 0.85 |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “First-year graduate \| 3.60 ± 0.92 \| 4.70 ± 0.85 \|  \|  \|  \|  \|  \|” |  |

*Why E17_rob is the main estimate:* Subgroup analysis reported in a secondary table.

### E18 — In Collaborative English translation, Experimental Group versus Control Group on Perceived Collaboration Efficiency, for Second-year graduate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_rob | main | Table 6, panel Grade Level, row Second-year graduate | Raw difference in means within subgroup |  | 3.65 | 0.95 |  | 4.95 | 0.65 |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “Second-year graduate \| 3.65 ± 0.95 \| 4.95 ± 0.65 \|  \|  \|  \|  \|  \|” |  |

*Why E18_rob is the main estimate:* Subgroup analysis reported in a secondary table.

### Estimands without a number

- E5: Fig. 6 prints no numbers for the specific treatment vs control comparison at T1.
- E6: Fig. 6 prints no numbers for the specific treatment vs control comparison at T2.
- E7: Fig. 6 prints no numbers for the specific treatment vs control comparison at T3.
- E8: Fig. 6 prints no numbers for the specific treatment vs control comparison at T4.

### Effect estimates in the exhibits that belong to no estimand

- Table 6, row 'Group (Main)' under Gender: Main effect of AI treatment on Perceived Collaboration Efficiency, in ANOVA with Gender
- Table 6, row 'Gender (Main)': Main effect of Gender on Perceived Collaboration Efficiency
- Table 6, row 'Group × Grade': Interaction effect between AI treatment and Grade Level on Perceived Collaboration Efficiency
- Table 6, row 'Group (Main)' under Grade Level: Main effect of AI treatment on Perceived Collaboration Efficiency, in ANOVA with Grade Level
- Table 6, row 'Grade (Main)': Main effect of Grade Level on Perceived Collaboration Efficiency

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 12 ✓) |
| research_design | "lab_rct" (p. 13 ✓) |
| identification_strategy | "random_assignment" (p. 12 ✓) |
| experimental_design | "across_person" (p. 12 ✓) |
| unit_of_analysis | "team" (p. 12 ✓) |
| data_source | ["experimental_data"] (p. 13 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 372 (p. 11 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: collaborative learning processes and outcomes] (p. 11 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 11 ✓) |
| study_notes | "The study focuses on evaluating the impact of providing ChatGPT to 3-person student teams engaged in a collaborative translation task." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Collaborative English translation" |
| task_label | "translation" (p. 13 ✓) |
| soc_major_group | "27" (p. 13 ✓) |
| task_structure | "open_ended" (p. 15 ✗) |
| task_embodiment | "remote" (p. 13 ✓) |
| task_notes | "The task involved teams of 3 students collaboratively translating a business text." |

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
| n_arm | 62 (p. 12 ✓) |
| arm_description | "permitted to use only standard tools such as online dictionaries and terminology databases" (p. 12 ✓) |
| arm_notes | "62 groups of 3 students each, resulting in 186 subjects." |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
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
| n_arm | 62 (p. 12 ✓) |
| arm_description | "provided with the same traditional tools in addition to a shared LLM (ChatGPT-4) account" (p. 12 ✓) |
| arm_notes | "62 groups of 3 students each, resulting in 186 subjects." |
| ai_model | "GPT-4o (May 2024)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 24 ✓) |
| ai_use_required | "not_stated" (p. 12 ✓) |
| is_agentic | false (p. 24 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 29 result row(s) (14 reference-arm rows, 28 marked main). Quotes found: 81/82.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Translation quality | full sample |  | reference | ✓ |  | 84.5 | 5.9 |  |  |  | text |
| T1 | T1 | C | Translation quality | full sample |  | main | ✓ |  | 85.2 | 5.4 |  |  | 0.437 | text |
| T1 | T1 | C | Translation quality | full sample |  | supporting |  |  |  |  | 0.12 |  |  | text |
| T1 | C |  | Perceived Collaboration Efficiency | full sample |  | reference | ✓ |  | 3.52 | 0.81 |  |  |  | Table 3, row Perceived Collaboration Efficiency |
| T1 | T1 | C | Perceived Collaboration Efficiency | full sample |  | main | ✓ |  | 4.41 | 0.75 |  |  | p < 0.001 | Table 3, row Perceived Collaboration Efficiency |
| T1 | C |  | Task Satisfaction | full sample |  | reference | ✓ |  | 3.61 | 0.93 |  |  |  | Table 3, row Task Satisfaction |
| T1 | T1 | C | Task Satisfaction | full sample |  | main | ✓ |  | 4.55 | 0.68 |  |  | p < 0.001 | Table 3, row Task Satisfaction |
| T1 | C |  | Cognitive Load | full sample |  | reference | ✓ |  | 2.84 | 1.05 |  |  |  | Table 3, row Cognitive Load |
| T1 | T1 | C | Cognitive Load | full sample |  | main | ✓ |  | 2.77 | 1.12 |  |  | 0.65 | Table 3, row Cognitive Load |
| T1 | C |  | Frequency of decisions based on peer consultation | full sample |  | reference | ✓ |  | 58.7 |  |  |  |  | text |
| T1 | T1 | C | Frequency of decisions based on peer consultation | full sample |  | main | ✓ |  | 28.4 |  |  |  |  | text |
| T1 | C |  | Frequency of decisions based on external resources | full sample |  | reference | ✓ |  | 41.3 |  |  |  |  | text |
| T1 | T1 | C | Frequency of decisions based on external resources | full sample |  | main | ✓ |  | 21.2 |  |  |  |  | text |
| T1 | C |  | Frequency of decisions based on AI suggestions | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Frequency of decisions based on AI suggestions | full sample |  | main | ✓ |  | 50.4 |  |  |  |  | text |
| T1 | C |  | Perceived Collaboration Efficiency | Male |  | reference | ✓ |  | 3.55 | 0.85 |  |  |  | Table 6, panel Gender, row Male |
| T1 | T1 | C | Perceived Collaboration Efficiency | Male |  | main | ✓ |  | 4.51 | 0.78 |  |  |  | Table 6, panel Gender, row Male |
| T1 | C |  | Perceived Collaboration Efficiency | Female |  | reference | ✓ |  | 3.58 | 0.9 |  |  |  | Table 6, panel Gender, row Female |
| T1 | T1 | C | Perceived Collaboration Efficiency | Female |  | main | ✓ |  | 4.56 | 0.72 |  |  |  | Table 6, panel Gender, row Female |
| T1 | C |  | Perceived Collaboration Efficiency | Male vs Female |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Gender, col 2ph, row Gender |
| T1 | T1 | C | Perceived Collaboration Efficiency | Male vs Female |  | main | ✓ |  |  |  | 0.002 |  | 0.366 | Table 6, panel Gender, col 2ph, row Gender |
| T1 | C |  | Perceived Collaboration Efficiency | Third-year undergraduate students |  | reference | ✓ |  | 3.5 | 0.83 |  |  |  | Table 6, panel Grade Level, row Third-year undergraduate students |
| T1 | T1 | C | Perceived Collaboration Efficiency | Third-year undergraduate students |  | main | ✓ |  | 3.8 | 0.79 |  |  |  | Table 6, panel Grade Level, row Third-year undergraduate students |
| T1 | C |  | Perceived Collaboration Efficiency | Fourth-year undergraduate students |  | reference | ✓ |  | 3.55 | 0.81 |  |  |  | Table 6, panel Grade Level, row Fourth-year undergraduate students |
| T1 | T1 | C | Perceived Collaboration Efficiency | Fourth-year undergraduate students |  | main | ✓ |  | 4.2 | 0.75 |  |  |  | Table 6, panel Grade Level, row Fourth-year undergraduate students |
| T1 | C |  | Perceived Collaboration Efficiency | First-year graduate |  | reference | ✓ |  | 3.6 | 0.92 |  |  |  | Table 6, panel Grade Level, row First-year graduate |
| T1 | T1 | C | Perceived Collaboration Efficiency | First-year graduate |  | main | ✓ |  | 4.7 | 0.85 |  |  |  | Table 6, panel Grade Level, row First-year graduate |
| T1 | C |  | Perceived Collaboration Efficiency | Second-year graduate |  | reference | ✓ |  | 3.65 | 0.95 |  |  |  | Table 6, panel Grade Level, row Second-year graduate |
| T1 | T1 | C | Perceived Collaboration Efficiency | Second-year graduate |  | main | ✓ |  | 4.95 | 0.65 |  |  |  | Table 6, panel Grade Level, row Second-year graduate |

### Checks: 1 failing, 14 warnings

- **fail** `tasks[0].task_structure` quote_not_found: quote not found in the PDF text (p. 15): "The quality of the submitted translations was anonymously and independently rated by two experienced business English tr"
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “Control Group (H-H) (M ± SD)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[2]` exhibit_column_unreferenced: column “Experimental Group (H-H-AI) (M ± SD)” of Table 3 is never cited although the panel is in use
- **info** `exhibits[Table 6].panels[0].rows[3]` exhibit_row_unreferenced: row “Grade Level” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].header[1]` exhibit_column_unreferenced: column “Control Group (H-H) (M ± SD)” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[2]` exhibit_column_unreferenced: column “Experimental Group (H-H-AI) (M ± SD)” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[3]` exhibit_column_unreferenced: column “Source of Variation” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[4]` exhibit_column_unreferenced: column “F” of Table 6 is never cited although the panel is in use
- **info** `estimates[E12_rob]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E13_rob]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E14_rob]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E15_rob]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E16_rob]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E17_rob]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E18_rob]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 8 of 8
- estimands: 18 in both runs, 0 only here, 0 only in r2
- estimates: 15 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 32 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].task_embodiment`: 'remote' by 2 of 3 readings; also co_present (1)
