# Split extraction, a trial — The impact of large language models on collaborative learning processes and outcomes in higher education for English translation (6d27b84170f5)

Four passes run 2026-11-02 07:01 with gemini-3.1-pro-preview, prompt version 6c23d30a34+368cfbc623; 129,323 input and 63,791 output tokens, about $1.02. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Collaborative English translation | Collaborative translation of a 500-word business text into the target language within a 90-minute time limit. | Undergraduate and graduate students majoring in English | p. 13 ✓ “The task material for both conditions consisted of a 500-word business text, selected for its inclusion of technical terminology, specific business pragmatics, and persuasive strategies intended to stimulate in-depth discussion.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control Group (H-H) | Traditional human-human collaboration using standard tools like online dictionaries and terminology databases. | 62 three-person teams | 62 | p. 12 ✓ “The control group (62 teams), representing traditional human-human collaboration, was permitted to use only standard tools such as online dictionaries and terminology databases.” | p. 12 ✓ “The control group (62 teams), representing traditional human-human collaboration, was permitted to use only standard tools such as online dictionaries and terminology databases.” |
| T1 | T1 |  |  | Experimental Group (H-H-AI) | Human-human-AI collaboration using standard tools plus a shared LLM (ChatGPT-4) account acting as a third collaborator. | 62 three-person teams | 62 | p. 12 ✓ “In contrast, the experimental group (62 teams), representing the human-human-AI collaboration model, was provided with the same traditional tools in addition to a shared LLM (ChatGPT-4) account, which was framed as a ”third collaborator”.” | p. 12 ✓ “In contrast, the experimental group (62 teams), representing the human-human-AI collaboration model, was provided with the same traditional tools in addition to a shared LLM (ChatGPT-4) account, which was framed as a ”third collaborator”.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| outcome_1 | Final translation quality score | Score | up | performance | rating | productivity_quality | output | Anonymously and independently rated by two experienced teachers based on a four-dimensional rubric. | p. 15 ✗ “The quality of the submitted translations was anonymously and independently rated by two experienced business English translation teachers based on a rubric encompassing four dimensions: fidelity, fluency, terminology accuracy, and pragmatic style appropriateness.” |
| outcome_2 | Perceived Collaboration Efficiency | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported on a post-task questionnaire. | p. 16 ✓ “This questionnaire used well-established scales to measure the key constructs of perceived collaborative efficiency, task satisfaction, and overall cognitive load.” |
| outcome_3 | Task Satisfaction | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported on a post-task questionnaire. | p. 16 ✓ “This questionnaire used well-established scales to measure the key constructs of perceived collaborative efficiency, task satisfaction, and overall cognitive load.” |
| outcome_4 | Cognitive Load | 5-point Likert scale | down | subjective |  | secondary_outcome | worker | Self-reported on a post-task questionnaire. | p. 16 ✓ “This questionnaire used well-established scales to measure the key constructs of perceived collaborative efficiency, task satisfaction, and overall cognitive load.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| estimand_1 | T1 | T1 vs C | outcome_1 | full sample |  | ai_vs_no_ai | itt |  | In Collaborative English translation, Experimental Group (H-H-AI) versus Control Group (H-H) on Final translation quality score, for full sample. | p. 18 ✓ “To investigate the impact of the human-AI collaborative model on objective learning outcomes, an independent-samples t-test was conducted on the final translation quality scores.” |
| estimand_2 | T1 | T1 vs C | outcome_2 | full sample |  | ai_vs_no_ai | itt | Table 3, Table 2 | In Collaborative English translation, Experimental Group (H-H-AI) versus Control Group (H-H) on Perceived Collaboration Efficiency, for full sample. | p. 19 ✓ “As shown in Table 3, the experimental group scored significantly higher than the control group on the dimensions of ”Perceived Collaboration Efficiency” and ”Task Satisfaction” (p < 0.01).” |
| estimand_3 | T1 | T1 vs C | outcome_3 | full sample |  | ai_vs_no_ai | itt | Table 3, Table 2 | In Collaborative English translation, Experimental Group (H-H-AI) versus Control Group (H-H) on Task Satisfaction, for full sample. | p. 19 ✓ “As shown in Table 3, the experimental group scored significantly higher than the control group on the dimensions of ”Perceived Collaboration Efficiency” and ”Task Satisfaction” (p < 0.01).” |
| estimand_4 | T1 | T1 vs C | outcome_4 | full sample |  | ai_vs_no_ai | itt | Table 3, Table 2 | In Collaborative English translation, Experimental Group (H-H-AI) versus Control Group (H-H) on Cognitive Load, for full sample. | p. 19 ✓ “Meanwhile, no significant difference was found between the two groups on the dimension of ”Cognitive Load” (p > 0.05), indicating that the introduction of LLM did not impose additional cognitive burden on learners.” |
| estimand_5 | T1 | T1 vs C | outcome_2 | Male |  | ai_vs_no_ai | itt | Table 6, Table 4 | In Collaborative English translation, Experimental Group (H-H-AI) versus Control Group (H-H) on Perceived Collaboration Efficiency, for Male. | p. 28 ✓ “The mean scores for both male (M = 4.51±0.78) and female (M = 4.56±0.72) participants in the experimental group showed a similar, significant increase compared to their control group counterparts.” |
| estimand_6 | T1 | T1 vs C | outcome_2 | Female |  | ai_vs_no_ai | itt | Table 6, Table 4 | In Collaborative English translation, Experimental Group (H-H-AI) versus Control Group (H-H) on Perceived Collaboration Efficiency, for Female. | p. 28 ✓ “The mean scores for both male (M = 4.51±0.78) and female (M = 4.56±0.72) participants in the experimental group showed a similar, significant increase compared to their control group counterparts.” |
| estimand_7 | T1 | T1 vs C | outcome_2 | Third-year undergraduate students |  | ai_vs_no_ai | itt | Table 6, Table 4 | In Collaborative English translation, Experimental Group (H-H-AI) versus Control Group (H-H) on Perceived Collaboration Efficiency, for Third-year undergraduate students. | p. 28 ✓ “The efficiency gain was minimal for third-year undergraduates (3.80 vs. 3.50), but this gap progressively widened for fourth-year undergraduates (4.20 vs. 3.55), and was most pronounced for first-year (4.70 vs. 3.60) and second-year graduate student (4.95 vs. 3.65).” |
| estimand_8 | T1 | T1 vs C | outcome_2 | Fourth-year undergraduate students |  | ai_vs_no_ai | itt | Table 6, Table 4 | In Collaborative English translation, Experimental Group (H-H-AI) versus Control Group (H-H) on Perceived Collaboration Efficiency, for Fourth-year undergraduate students. | p. 28 ✓ “The efficiency gain was minimal for third-year undergraduates (3.80 vs. 3.50), but this gap progressively widened for fourth-year undergraduates (4.20 vs. 3.55), and was most pronounced for first-year (4.70 vs. 3.60) and second-year graduate student (4.95 vs. 3.65).” |
| estimand_9 | T1 | T1 vs C | outcome_2 | First-year graduate |  | ai_vs_no_ai | itt | Table 6, Table 4 | In Collaborative English translation, Experimental Group (H-H-AI) versus Control Group (H-H) on Perceived Collaboration Efficiency, for First-year graduate. | p. 28 ✓ “The efficiency gain was minimal for third-year undergraduates (3.80 vs. 3.50), but this gap progressively widened for fourth-year undergraduates (4.20 vs. 3.55), and was most pronounced for first-year (4.70 vs. 3.60) and second-year graduate student (4.95 vs. 3.65).” |
| estimand_10 | T1 | T1 vs C | outcome_2 | Second-year graduate |  | ai_vs_no_ai | itt | Table 6, Table 4 | In Collaborative English translation, Experimental Group (H-H-AI) versus Control Group (H-H) on Perceived Collaboration Efficiency, for Second-year graduate. | p. 28 ✓ “The efficiency gain was minimal for third-year undergraduates (3.80 vs. 3.50), but this gap progressively widened for fourth-year undergraduates (4.20 vs. 3.55), and was most pronounced for first-year (4.70 vs. 3.60) and second-year graduate student (4.95 vs. 3.65).” |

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
| Student C: I think ’upholds’ would be more formal. What about the long adverbial phrase starting with ’is committed to through...’ ? Should we move that to the front of the sentence, like starting with ’Through technological innovation...’ ? | Student C: I agree. The overall structure of Version 2 is great, but the phrase ’long-term commitments’ is a bit generic. Look at Version 3, it uses ’our enduring promise’. That expression has more weight and better fits the tone of a CSR report. |
| Student A: We can try that. And for the final clause about ’fulfilling commitments’, is ’Actively fulfill our long-term commitments’ the best option? It feels a bit stiff. | Student A: Good idea! So, our final plan is to adopt the sentence structure of Version 2 but replace ’long-term commitments’ with ’our enduring promise’ from Version 3. |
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

Cells found on the page: 4/4 (table_cells).

| Control Group: Generative Negotiation | Experimental Group: Evaluative Negotiation |
|---|---|
| Source Text Example: ”Our company upholds the core concept of sustainable development and is committed to actively fulfilling our long-term commitments to the environment and society while creating value for shareholders through technological innovation and responsible supply chain management.” |  |
| Student A: This sentence is so long and complex. Should we break it down first? How do we translate the opening phrase about ’upholding a concept’ ? Should we use ’Adhere to the core concept of...’ ? | Student A: Okay, I’ve input the source text. The LLM gave us three versions. Let’s take a look. |
| Student B: I think ’is committed to’ also works, and it has a stronger tone. | Student B: I think Version 1 is too literal, especially the last clause; it doesn’t read smoothly. Version 2 looks good. It uses the ’Driven by...’ structure, which is very idiomatic. |
| Student C: I think ’upholds’ would be more formal. What about the long adverbial phrase starting with ’is committed to through...’ ? Should we move that to the front of the sentence, like starting with ’Through technological innovation...’ ? | Student C: I agree. The overall structure of Version 2 is great, but the phrase ’long-term commitments’ is a bit generic. |
| Student A: We can try that. And for the final clause about ’fulfilling commitments’, is ’Actively fulfill our long-term commitments’ the best option? It feels a bit stiff. | Look at Version 3, it uses ’our enduring promise’. That expression has more weight and better fits the tone of a CSR report. |
| Student B: Let’s draft a couple of versions to see how they look, then decide which is better. | Student A: Good idea! So, our final plan is to adopt the sentence structure of Version 2 but replace ’long-term commitments’ with ’our enduring promise’ from Version 3. |
|  | Student B: Perfect, let’s go with that. |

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

### Numbers stated in the text

- p. 12 ✓ “A total of 372 students were recruited and randomly assigned to 124 three-person collaborative groups.” — Total participants and group assignment
- p. 12 ✓ “As detailed in Table 1, the sample was predominantly female (87.4%), which is representative of the gender distribution within foreign language programs in this regional context.” — Percentage of female participants in the sample
- p. 12 ✓ “The cohort included 162 third-year undergraduates (43.5%), 180 fourth-year undergraduates (48.5%), and 30 graduate students (8.0%).” — Distribution of participants by grade level
- p. 12 ✓ “Regarding their digital literacy, 90.3% of the participants reported having prior experience with LLMs, with 50.0% identifying as beginners and 40.3% as experienced users.” — Participants' prior experience with LLMs
- p. 12 ✓ “A total of 124 collaborative teams, each consisting of three students, were randomly assigned to one of two conditions.” — Total number of collaborative teams and condition assignment
- p. 12 ✓ “The control group (62 teams), representing traditional human-human collaboration, was permitted to use only standard tools such as online dictionaries and terminology databases.” — Number of teams in the control group
- p. 12 ✓ “In contrast, the experimental group (62 teams), representing the human-human-AI collaboration model, was provided with the same traditional tools in addition to a shared LLM (ChatGPT-4) account, which was framed as a ”third collaborator”.” — Number of teams in the experimental group
- p. 14 ✓ “Firstly, in this configuration, the LLM’s "temperature" was set to 0.7.” — LLM temperature setting
- p. 16 ✓ “The overall resulting ICC value was 0.86 (95% CI [0.82, 0.89]).” — Overall inter-rater reliability (ICC)
- p. 16 ✓ “Furthermore, dimension-level ICC values were calculated for each scoring criterion to ensure measurement transparency: fidelity (ICC = 0.88), fluency (ICC = 0.84), terminology accuracy (ICC = 0.89), and pragmatic style appropriateness (ICC = 0.83).” — Dimension-level ICC values for translation quality scoring
- p. 18 ✓ “The results revealed no statistically significant difference between the experimental group (M = 85.2, SD = 5.4) and the control group (M = 84.5, SD = 5.9), with t(122) = 0.78 and p = .437.” — Translation quality scores between experimental and control groups
- p. 18 ✓ “The calculated Cohen’s d was 0.12, representing a negligible effect size (Cohen, 1988).” — Effect size of translation quality difference
- p. 19 ✓ “As shown in Table 3, the experimental group scored significantly higher than the control group on the dimensions of ”Perceived Collaboration Efficiency” and ”Task Satisfaction” (p < 0.01).” — Perceived efficiency and satisfaction effect
- p. 19 ✓ “Meanwhile, no significant difference was found between the two groups on the dimension of ”Cognitive Load” (p > 0.05), indicating that the introduction of LLM did not impose additional cognitive burden on learners.” — Cognitive load effect
- p. 23 ✓ “In the control group, the vast majority of decisions were based on ”peer consultation” (58.7%) and ”external resources” (41.3%).” — Sources of decision-making authority in the control group
- p. 23 ✓ “However, in the experimental group, ”AI recommendations” became the primary source of authority, accounting for 50.4% of decision-making, while ”peer consultation” dropped significantly to 28.4%, and the use of ”external resources” also dropped to 21.2%.” — Sources of decision-making authority in the experimental group
- p. 26 ✓ “As shown in Table 5, the strong positive correlation ($r = 0.74, p < .001$) provides robust evidence for the construct validity of our tracking method.” — Correlation between momentary and post-task cognitive load scales
- p. 26 ✓ “Furthermore, a pilot study ($N = 30$) confirmed high temporal stability (test-retest $r = 0.81$), suggesting that the 15-minute intervals effectively captured cognitive fluctuations without inducing significant survey fatigue or response bias.” — Pilot study sample size and test-retest reliability
- p. 26 ✓ “In the early stages (0-15 minutes), their load was highest (M ≈ 5.5), which may potentially reflect the "interaction tax" of simultaneously negotiating with peers and mastering prompt engineering for the LLM.” — Initial cognitive load in the experimental group
- p. 28 ✓ “The mean scores for both male (M = 4.51±0.78) and female (M = 4.56±0.72) participants in the experimental group showed a similar, significant increase compared to their control group counterparts.” — Mean perceived collaboration efficiency scores by gender in the experimental group
- p. 28 ✓ “In contrast, a significant interaction effect was found between the experimental group and grade level, F(3, 364) = 12.45, p < .001, 2hp= .093 suggesting that the LLM’s impact was moderated by academic seniority.” — Interaction effect between experimental condition and grade level on perceived efficiency
- p. 28 ✓ “The efficiency gain was minimal for third-year undergraduates (3.80 vs. 3.50), but this gap progressively widened for fourth-year undergraduates (4.20 vs. 3.55), and was most pronounced for first-year (4.70 vs. 3.60) and second-year graduate student (4.95 vs. 3.65).” — Efficiency gains across different grade levels
- p. 30 ✓ “However, the observation that "AI recommendations" accounted for 50.4% of decision-making authority presents a significant controversial implication.” — Percentage of decision-making authority attributed to AI recommendations

## c. The estimates mapped to the estimands

### estimand_1 — In Collaborative English translation, Experimental Group (H-H-AI) versus Control Group (H-H) on Final translation quality score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_a | main | text | t-test on final translation quality scores |  | 84.5 | 5.9 |  | 85.2 | 5.4 |  |  |  | mean_difference | Score |  |  | 0.437 | .437 | t(122) = 0.78 |  | p. 18 ✓ “The results revealed no statistically significant difference between the experimental group (M = 85.2, SD = 5.4) and the control group (M = 84.5, SD = 5.9), with t(122) = 0.78 and p = .437.” |  |
| est_1_b | supporting | text | Cohen's d effect size |  |  |  |  |  |  |  | 0.12 | 0.12 | standardized_difference | SDs |  |  |  |  |  |  | p. 18 ✓ “The calculated Cohen’s d was 0.12, representing a negligible effect size (Cohen, 1988).” |  |

*Why est_1_a is the main estimate:* It is the primary reporting of the final translation quality score in the text.

### estimand_2 — In Collaborative English translation, Experimental Group (H-H-AI) versus Control Group (H-H) on Perceived Collaboration Efficiency, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_a | main | Table 3, row Perceived Collaboration Efficiency | t-test on Perceived Collaboration Efficiency scores |  | 3.52 | 0.81 |  | 4.41 | 0.75 |  |  |  | mean_difference | points |  |  |  | p < 0.001 | 6.89 |  | p. 19 ✓ “\| Perceived Collaboration Efficiency \| 3.52 ± 0.81 \| 4.41 ± 0.75 \| 6.89 \| p < 0.001 \|” | p. 19 ✓ “As shown in Table 3, the experimental group scored significantly higher than the control group on the dimensions of ”Perceived Collaboration Efficiency” and ”Task Satisfaction” (p < 0.01).” |
| est_2_b | robustness | Table 2, row Perceived Collaboration Efficiency | t-test on Perceived Collaboration Efficiency scores |  | 3.52 | 0.81 |  | 4.41 | 0.75 |  |  |  | mean_difference | points |  |  |  | p < 0.001 | 6.89 |  | p. 57 ✓ “\| Perceived Collaboration Efficiency \| 3.52 ± 0.81 \| 4.41 ± 0.75 \| 6.89 \| p < 0.001 \|” |  |
| est_2_c | robustness | Table 6, row Male | ANOVA main effect of Group (Gender model) |  |  |  |  |  |  |  | 0.109 | 0.109 | other | partial eta-squared |  |  |  | <.001 | 45.12 |  | p. 28 ✓ “\| Male \| 3.55 ± 0.85 \| 4.51 ± 0.78 \| Group (Main) \| 45.12 \| (1, 368) \| <.001 \| 0.109 \|” |  |
| est_2_d | robustness | Table 6, row Third-year undergraduate students | ANOVA main effect of Group (Grade model) |  |  |  |  |  |  |  | 0.126 | 0.126 | other | partial eta-squared |  |  |  | <.001 | 52.34 |  | p. 28 ✓ “\| Third-year undergraduate students \| 3.50 ± 0.83 \| 3.80 ± 0.79 \| Group (Main) \| 52.34 \| (1, 364) \| <.001 \| 0.126 \|” |  |

*Why est_2_a is the main estimate:* It is presented in the main results table comparing the groups' perceived collaboration efficiency.

### estimand_3 — In Collaborative English translation, Experimental Group (H-H-AI) versus Control Group (H-H) on Task Satisfaction, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_a | main | Table 3, row Task Satisfaction | t-test on Task Satisfaction scores |  | 3.61 | 0.93 |  | 4.55 | 0.68 |  |  |  | mean_difference | points |  |  |  | p < 0.001 | 7.52 |  | p. 19 ✓ “\| Task Satisfaction \| 3.61 ± 0.93 \| 4.55 ± 0.68 \| 7.52 \| p < 0.001 \|” | p. 19 ✓ “As shown in Table 3, the experimental group scored significantly higher than the control group on the dimensions of ”Perceived Collaboration Efficiency” and ”Task Satisfaction” (p < 0.01).” |
| est_3_b | robustness | Table 2, row Task Satisfaction | t-test on Task Satisfaction scores |  | 3.61 | 0.93 |  | 4.55 | 0.68 |  |  |  | mean_difference | points |  |  |  | p < 0.001 | 7.52 |  | p. 57 ✓ “\| Task Satisfaction \| 3.61 ± 0.93 \| 4.55 ± 0.68 \| 7.52 \| p < 0.001 \|” |  |

*Why est_3_a is the main estimate:* Primary presentation of Task Satisfaction scores in the main results table.

### estimand_4 — In Collaborative English translation, Experimental Group (H-H-AI) versus Control Group (H-H) on Cognitive Load, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_a | main | Table 3, row Cognitive Load | t-test on Cognitive Load scores |  | 2.84 | 1.05 |  | 2.77 | 1.12 |  |  |  | mean_difference | points |  |  | 0.65 | p = 0.65 | 0.45 |  | p. 19 ✓ “\| Cognitive Load \| 2.84 ± 1.05 \| 2.77 ± 1.12 \| 0.45 \| p = 0.65 \|” | p. 19 ✓ “Meanwhile, no significant difference was found between the two groups on the dimension of ”Cognitive Load” (p > 0.05), indicating that the introduction of LLM did not impose additional cognitive burden on learners.” |
| est_4_b | robustness | Table 2, row Cognitive Load | t-test on Cognitive Load scores |  | 2.84 | 1.05 |  | 2.77 | 1.12 |  |  |  | mean_difference | points |  |  | 0.65 | p = 0.65 | 0.45 |  | p. 57 ✓ “\| Cognitive Load \| 2.84 ± 1.05 \| 2.77 ± 1.12 \| 0.45 \| p = 0.65 \|” |  |

*Why est_4_a is the main estimate:* Primary presentation of Cognitive Load scores.

### estimand_5 — In Collaborative English translation, Experimental Group (H-H-AI) versus Control Group (H-H) on Perceived Collaboration Efficiency, for Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_a | main | Table 6, row Male | Mean comparison for Male subgroup |  | 3.55 | 0.85 |  | 4.51 | 0.78 |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 28 ✓ “\| Male \| 3.55 ± 0.85 \| 4.51 ± 0.78 \| Group (Main) \| 45.12 \| (1, 368) \| <.001 \| 0.109 \|” | p. 28 ✓ “The mean scores for both male (M = 4.51±0.78) and female (M = 4.56±0.72) participants in the experimental group showed a similar, significant increase compared to their control group counterparts.” |
| est_5_b | robustness | Table 4, row Male | Mean comparison for Male subgroup |  | 3.55 | 0.85 |  | 4.51 | 0.78 |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 60 ✓ “\| Male \| 3.55 ± 0.85 \| 4.51 ± 0.78 \|” |  |

*Why est_5_a is the main estimate:* Main presentation of scores for the Male subgroup.

### estimand_6 — In Collaborative English translation, Experimental Group (H-H-AI) versus Control Group (H-H) on Perceived Collaboration Efficiency, for Female.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_a | main | Table 6, row Female | Mean comparison for Female subgroup |  | 3.58 | 0.9 |  | 4.56 | 0.72 |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 28 ✓ “\| Female \| 3.58 ± 0.90 \| 4.56 ± 0.72 \| Gender (Main) \| 0.45 \| (1, 368) \| 0.503 \| 0.001 \|” | p. 28 ✓ “The mean scores for both male (M = 4.51±0.78) and female (M = 4.56±0.72) participants in the experimental group showed a similar, significant increase compared to their control group counterparts.” |
| est_6_b | robustness | Table 4, row Female | Mean comparison for Female subgroup |  | 3.58 | 0.9 |  | 4.56 | 0.72 |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 60 ✓ “\| Female \| 3.58 ± 0.90 \| 4.56 ± 0.72 \|” |  |

*Why est_6_a is the main estimate:* Main presentation of scores for the Female subgroup.

### estimand_7 — In Collaborative English translation, Experimental Group (H-H-AI) versus Control Group (H-H) on Perceived Collaboration Efficiency, for Third-year undergraduate students.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_a | main | Table 6, row Third-year undergraduate students | Mean comparison for Third-year undergraduate students |  | 3.5 | 0.83 |  | 3.8 | 0.79 |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 28 ✓ “\| Third-year undergraduate students \| 3.50 ± 0.83 \| 3.80 ± 0.79 \| Group (Main) \| 52.34 \| (1, 364) \| <.001 \| 0.126 \|” | p. 28 ✓ “The efficiency gain was minimal for third-year undergraduates (3.80 vs. 3.50), but this gap progressively widened for fourth-year undergraduates (4.20 vs. 3.55), and was most pronounced for first-year (4.70 vs. 3.60) and second-year graduate student (4.95 vs. 3.65).” |
| est_7_b | robustness | Table 4, row Third-year undergraduate students | Mean comparison for Third-year undergraduate students |  | 3.5 | 0.83 |  | 3.8 | 0.79 |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 60 ✓ “\| Third-year undergraduate students \| 3.50 ± 0.83 \| 3.80 ± 0.79 \|” |  |

*Why est_7_a is the main estimate:* Main presentation of scores for the Third-year subgroup.

### estimand_8 — In Collaborative English translation, Experimental Group (H-H-AI) versus Control Group (H-H) on Perceived Collaboration Efficiency, for Fourth-year undergraduate students.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_a | main | Table 6, row Fourth-year undergraduate students | Mean comparison for Fourth-year undergraduate students |  | 3.55 | 0.81 |  | 4.2 | 0.75 |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 28 ✓ “\| Fourth-year undergraduate students \| 3.55 ± 0.81 \| 4.20 ± 0.75 \| Grade (Main) \| 8.12 \| (3, 364) \| <.001 \| 0.063 \|” | p. 28 ✓ “The efficiency gain was minimal for third-year undergraduates (3.80 vs. 3.50), but this gap progressively widened for fourth-year undergraduates (4.20 vs. 3.55), and was most pronounced for first-year (4.70 vs. 3.60) and second-year graduate student (4.95 vs. 3.65).” |
| est_8_b | robustness | Table 4, row Fourth-year undergraduate students | Mean comparison for Fourth-year undergraduate students |  | 3.55 | 0.81 |  | 4.2 | 0.75 |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 60 ✓ “\| Fourth-year undergraduate students \| 3.55 ± 0.81 \| 4.20 ± 0.75 \|” |  |

*Why est_8_a is the main estimate:* Main presentation of scores for the Fourth-year subgroup.

### estimand_9 — In Collaborative English translation, Experimental Group (H-H-AI) versus Control Group (H-H) on Perceived Collaboration Efficiency, for First-year graduate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9_a | main | Table 6, row First-year graduate | Mean comparison for First-year graduate |  | 3.6 | 0.92 |  | 4.7 | 0.85 |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 28 ✓ “\| First-year graduate \| 3.60 ± 0.92 \| 4.70 ± 0.85 \|  \|  \|  \|  \|  \|” | p. 28 ✓ “The efficiency gain was minimal for third-year undergraduates (3.80 vs. 3.50), but this gap progressively widened for fourth-year undergraduates (4.20 vs. 3.55), and was most pronounced for first-year (4.70 vs. 3.60) and second-year graduate student (4.95 vs. 3.65).” |
| est_9_b | robustness | Table 4, row First-year graduate | Mean comparison for First-year graduate |  | 3.6 | 0.92 |  | 4.7 | 0.85 |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 60 ✓ “\| First-year graduate \| 3.60 ± 0.92 \| 4.70 ± 0.85 \|” |  |

*Why est_9_a is the main estimate:* Main presentation of scores for the First-year graduate subgroup.

### estimand_10 — In Collaborative English translation, Experimental Group (H-H-AI) versus Control Group (H-H) on Perceived Collaboration Efficiency, for Second-year graduate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10_a | main | Table 6, row Second-year graduate | Mean comparison for Second-year graduate |  | 3.65 | 0.95 |  | 4.95 | 0.65 |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 28 ✓ “\| Second-year graduate \| 3.65 ± 0.95 \| 4.95 ± 0.65 \|  \|  \|  \|  \|  \|” | p. 28 ✓ “The efficiency gain was minimal for third-year undergraduates (3.80 vs. 3.50), but this gap progressively widened for fourth-year undergraduates (4.20 vs. 3.55), and was most pronounced for first-year (4.70 vs. 3.60) and second-year graduate student (4.95 vs. 3.65).” |
| est_10_b | robustness | Table 4, row Second-year graduate | Mean comparison for Second-year graduate |  | 3.65 | 0.95 |  | 4.95 | 0.65 |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 60 ✓ “\| Second-year graduate \| 3.65 ± 0.95 \| 4.95 ± 0.65 \|” |  |

*Why est_10_a is the main estimate:* Main presentation of scores for the Second-year graduate subgroup.

### Effect estimates in the exhibits that belong to no estimand

- Table 6, Row 'Gender': Interaction between Group and Gender (difference in treatment effect across gender)
- Table 6, Row 'Female': Main effect of Gender
- Table 6, Row 'Grade Level': Interaction between Group and Grade Level (difference in treatment effect across grades)
- Table 6, Row 'Fourth-year undergraduate students': Main effect of Grade Level

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 12 ✓) |
| research_design | "lab_rct" (p. 12 ✓) |
| experimental_design | "across_person" (p. 12 ✓) |
| unit_of_analysis | "team" (p. 12 ✓) |
| data_source | ["experimental_data"] (p. 12 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 372 (p. 12 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | ["productivity", "substitute_complement"] (p. 5 ✓) |
| focus_dimension | ["supply"] (p. 5 ✓) |
| study_notes | "Subjective measures were calculated at the individual level (N=372) and translation quality at the team level (N=124)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Collaborative English translation" |
| task_label | "translation" (p. 13 ✓) |
| soc_major_group | "27" (p. 3 ✓) |
| task_structure | "open_ended" (p. 14 ✓) |
| task_embodiment | "remote" (p. 13 ✓) |
| task_notes | "The core activity is translation, evaluated on a rubric." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control Group (H-H)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 12 ✓) |
| sample_population | "senior undergraduate students (consisting of third-year and fourth-year students) and graduate students majoring in English" (p. 11 ✓) |
| sample_population_type | "students" (p. 11 ✓) |
| sample_expertise | "intermediate" (p. 12 ✗) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | 62 (p. 12 ✓) |
| arm_description | "Traditional human-human collaboration using standard tools like online dictionaries and terminology databases." (p. 12 ✓) |
| arm_notes | "62 teams of 3 students each." |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Experimental Group (H-H-AI)" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "senior undergraduate students (consisting of third-year and fourth-year students) and graduate students majoring in English" (p. 11 ✓) |
| sample_population_type | "students" (p. 11 ✓) |
| sample_expertise | "intermediate" (p. 12 ✗) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | 62 (p. 12 ✓) |
| arm_description | "Human-human-AI collaboration using standard tools plus a shared LLM (ChatGPT-4) account acting as a third collaborator." (p. 12 ✓) |
| arm_notes | "62 teams of 3 students each." |
| ai_model | "GPT-4o (May 2024)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 32 result row(s) (10 reference-arm rows, 20 marked main). Quotes found: 89/91.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Final translation quality score | full sample |  | reference | ✓ |  | 84.5 | 5.9 |  |  |  | text |
| T1 | T1 | C | Final translation quality score | full sample |  | main | ✓ |  | 85.2 | 5.4 |  |  | 0.437 | text |
| T1 | T1 | C | Final translation quality score | full sample |  | supporting |  |  |  |  | 0.12 |  |  | text |
| T1 | C |  | Perceived Collaboration Efficiency | full sample |  | reference | ✓ |  | 3.52 | 0.81 |  |  |  | Table 3, row Perceived Collaboration Efficiency |
| T1 | T1 | C | Perceived Collaboration Efficiency | full sample |  | main | ✓ |  | 4.41 | 0.75 |  |  | p < 0.001 | Table 3, row Perceived Collaboration Efficiency |
| T1 | T1 | C | Perceived Collaboration Efficiency | full sample |  | robustness |  |  | 4.41 | 0.75 |  |  | p < 0.001 | Table 2, row Perceived Collaboration Efficiency |
| T1 | T1 | C | Perceived Collaboration Efficiency | full sample |  | robustness |  |  |  |  | 0.109 |  | <.001 | Table 6, row Male |
| T1 | T1 | C | Perceived Collaboration Efficiency | full sample |  | robustness |  |  |  |  | 0.126 |  | <.001 | Table 6, row Third-year undergraduate students |
| T1 | C |  | Task Satisfaction | full sample |  | reference | ✓ |  | 3.61 | 0.93 |  |  |  | Table 3, row Task Satisfaction |
| T1 | T1 | C | Task Satisfaction | full sample |  | main | ✓ |  | 4.55 | 0.68 |  |  | p < 0.001 | Table 3, row Task Satisfaction |
| T1 | T1 | C | Task Satisfaction | full sample |  | robustness |  |  | 4.55 | 0.68 |  |  | p < 0.001 | Table 2, row Task Satisfaction |
| T1 | C |  | Cognitive Load | full sample |  | reference | ✓ |  | 2.84 | 1.05 |  |  |  | Table 3, row Cognitive Load |
| T1 | T1 | C | Cognitive Load | full sample |  | main | ✓ |  | 2.77 | 1.12 |  |  | 0.65 | Table 3, row Cognitive Load |
| T1 | T1 | C | Cognitive Load | full sample |  | robustness |  |  | 2.77 | 1.12 |  |  | 0.65 | Table 2, row Cognitive Load |
| T1 | C |  | Perceived Collaboration Efficiency | Male |  | reference | ✓ |  | 3.55 | 0.85 |  |  |  | Table 6, row Male |
| T1 | T1 | C | Perceived Collaboration Efficiency | Male |  | main | ✓ |  | 4.51 | 0.78 |  |  |  | Table 6, row Male |
| T1 | T1 | C | Perceived Collaboration Efficiency | Male |  | robustness |  |  | 4.51 | 0.78 |  |  |  | Table 4, row Male |
| T1 | C |  | Perceived Collaboration Efficiency | Female |  | reference | ✓ |  | 3.58 | 0.9 |  |  |  | Table 6, row Female |
| T1 | T1 | C | Perceived Collaboration Efficiency | Female |  | main | ✓ |  | 4.56 | 0.72 |  |  |  | Table 6, row Female |
| T1 | T1 | C | Perceived Collaboration Efficiency | Female |  | robustness |  |  | 4.56 | 0.72 |  |  |  | Table 4, row Female |
| T1 | C |  | Perceived Collaboration Efficiency | Third-year undergraduate students |  | reference | ✓ |  | 3.5 | 0.83 |  |  |  | Table 6, row Third-year undergraduate students |
| T1 | T1 | C | Perceived Collaboration Efficiency | Third-year undergraduate students |  | main | ✓ |  | 3.8 | 0.79 |  |  |  | Table 6, row Third-year undergraduate students |
| T1 | T1 | C | Perceived Collaboration Efficiency | Third-year undergraduate students |  | robustness |  |  | 3.8 | 0.79 |  |  |  | Table 4, row Third-year undergraduate students |
| T1 | C |  | Perceived Collaboration Efficiency | Fourth-year undergraduate students |  | reference | ✓ |  | 3.55 | 0.81 |  |  |  | Table 6, row Fourth-year undergraduate students |
| T1 | T1 | C | Perceived Collaboration Efficiency | Fourth-year undergraduate students |  | main | ✓ |  | 4.2 | 0.75 |  |  |  | Table 6, row Fourth-year undergraduate students |
| T1 | T1 | C | Perceived Collaboration Efficiency | Fourth-year undergraduate students |  | robustness |  |  | 4.2 | 0.75 |  |  |  | Table 4, row Fourth-year undergraduate students |
| T1 | C |  | Perceived Collaboration Efficiency | First-year graduate |  | reference | ✓ |  | 3.6 | 0.92 |  |  |  | Table 6, row First-year graduate |
| T1 | T1 | C | Perceived Collaboration Efficiency | First-year graduate |  | main | ✓ |  | 4.7 | 0.85 |  |  |  | Table 6, row First-year graduate |
| T1 | T1 | C | Perceived Collaboration Efficiency | First-year graduate |  | robustness |  |  | 4.7 | 0.85 |  |  |  | Table 4, row First-year graduate |
| T1 | C |  | Perceived Collaboration Efficiency | Second-year graduate |  | reference | ✓ |  | 3.65 | 0.95 |  |  |  | Table 6, row Second-year graduate |
| T1 | T1 | C | Perceived Collaboration Efficiency | Second-year graduate |  | main | ✓ |  | 4.95 | 0.65 |  |  |  | Table 6, row Second-year graduate |
| T1 | T1 | C | Perceived Collaboration Efficiency | Second-year graduate |  | robustness |  |  | 4.95 | 0.65 |  |  |  | Table 4, row Second-year graduate |

### Checks: 2 failing, 38 warnings

- **fail** `tasks[0].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 12): "successfully completed at least one semester of specialized coursework in ”Written Translation” or ”Business English Tra"
- **fail** `tasks[0].arms[1].sample_expertise` quote_not_found: quote not found in the PDF text (p. 12): "successfully completed at least one semester of specialized coursework in ”Written Translation” or ”Business English Tra"
- **warn** `tasks[0].results[6].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[7].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `estimates[est_2_b]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': None, 'row': 'Perceived Collaboration Efficiency', 'page': 57}
- **warn** `estimates[est_2_b]` source_page_off: source page off: {'exhibit': 'Table 2', 'panel': None, 'column': None, 'row': 'Perceived Collaboration Efficiency', 'page': 57}
- **warn** `estimates[est_3_b]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': None, 'row': 'Task Satisfaction', 'page': 57}
- **warn** `estimates[est_3_b]` source_page_off: source page off: {'exhibit': 'Table 2', 'panel': None, 'column': None, 'row': 'Task Satisfaction', 'page': 57}
- **warn** `estimates[est_4_b]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': None, 'row': 'Cognitive Load', 'page': 57}
- **warn** `estimates[est_4_b]` source_page_off: source page off: {'exhibit': 'Table 2', 'panel': None, 'column': None, 'row': 'Cognitive Load', 'page': 57}
- **warn** `estimates[est_5_b]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': None, 'row': 'Male', 'page': 60}
- **warn** `estimates[est_5_b]` source_page_off: source page off: {'exhibit': 'Table 4', 'panel': None, 'column': None, 'row': 'Male', 'page': 60}
- **warn** `estimates[est_6_b]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': None, 'row': 'Female', 'page': 60}
- **warn** `estimates[est_6_b]` source_page_off: source page off: {'exhibit': 'Table 4', 'panel': None, 'column': None, 'row': 'Female', 'page': 60}
- **warn** `estimates[est_7_b]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': None, 'row': 'Third-year undergraduate students', 'page': 60}
- **warn** `estimates[est_7_b]` source_page_off: source page off: {'exhibit': 'Table 4', 'panel': None, 'column': None, 'row': 'Third-year undergraduate students', 'page': 60}
- **warn** `estimates[est_8_b]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': None, 'row': 'Fourth-year undergraduate students', 'page': 60}
- **warn** `estimates[est_8_b]` source_page_off: source page off: {'exhibit': 'Table 4', 'panel': None, 'column': None, 'row': 'Fourth-year undergraduate students', 'page': 60}
- **warn** `estimates[est_9_b]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': None, 'row': 'First-year graduate', 'page': 60}
- **warn** `estimates[est_9_b]` source_page_off: source page off: {'exhibit': 'Table 4', 'panel': None, 'column': None, 'row': 'First-year graduate', 'page': 60}
- **warn** `estimates[est_10_b]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': None, 'row': 'Second-year graduate', 'page': 60}
- **warn** `estimates[est_10_b]` source_page_off: source page off: {'exhibit': 'Table 4', 'panel': None, 'column': None, 'row': 'Second-year graduate', 'page': 60}
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “Control Group (H-H) (M ± SD)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[2]` exhibit_column_unreferenced: column “Experimental Group (H-H-AI) (M ± SD)” of Table 3 is never cited although the panel is in use
- **info** `exhibits[Table 6].panels[0].rows[0]` exhibit_row_unreferenced: row “Gender” of Table 6 carries coefficients but no estimate cites it
- **info** `exhibits[Table 6].panels[0].rows[3]` exhibit_row_unreferenced: row “Grade Level” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].header[1]` exhibit_column_unreferenced: column “Control Group (H-H) (M ± SD)” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[2]` exhibit_column_unreferenced: column “Experimental Group (H-H-AI) (M ± SD)” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[3]` exhibit_column_unreferenced: column “Source of Variation” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[4]` exhibit_column_unreferenced: column “F” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[7]` exhibit_column_unreferenced: column “2ph” of Table 6 is never cited although the panel is in use
- **warn** `estimates[est_2_b]` duplicate_estimate: same numbers as est_2_a under estimand estimand_2
- **warn** `estimates[est_3_b]` duplicate_estimate: same numbers as est_3_a under estimand estimand_3
- **warn** `estimates[est_4_b]` duplicate_estimate: same numbers as est_4_a under estimand estimand_4
- **warn** `estimates[est_5_b]` duplicate_estimate: same numbers as est_5_a under estimand estimand_5
- **warn** `estimates[est_6_b]` duplicate_estimate: same numbers as est_6_a under estimand estimand_6
- **warn** `estimates[est_7_b]` duplicate_estimate: same numbers as est_7_a under estimand estimand_7
- **warn** `estimates[est_8_b]` duplicate_estimate: same numbers as est_8_a under estimand estimand_8
- **warn** `estimates[est_9_b]` duplicate_estimate: same numbers as est_9_a under estimand estimand_9
- **warn** `estimates[est_10_b]` duplicate_estimate: same numbers as est_10_a under estimand estimand_10

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 4 of 4
- estimands: 10 in both runs, 0 only here, 4 only in r2
- estimates: 9 stable, 1 with a differing field, 12 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/12, tasks 3/4, arms 16/16

Disagreements:

- `study.focus_topic`: the runs give ('productivity', 'substitute_complement') and ('other',)
- `tasks[0].task_embodiment`: the runs give 'remote' and 'co_present'
- `tasks[0].results[1]`: estimate est_1_a: run r2 gives effect_value=0.12
