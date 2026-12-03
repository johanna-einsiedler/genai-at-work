# Split extraction, a trial — An Analysis of Student Perceptions and Learning Impact of Large Language Models in Requirements Engineering Education (nd7ca7d7123a)

Four passes run 2026-12-03 05:33 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 106,031 input and 81,238 output tokens, about $1.19. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Requirements Engineering (RE) tasks | Students performed early-phase Requirements Engineering activities, including stakeholder identification, user story creation, requirements prioritization, and conflict detection, for a specified software project case study. | 238 undergraduate software engineering students | p. 5 ✓ “students independently performed stakeholder identification, requirements elicitation, user story and EPIC development, INVEST validation, and conflict detection and resolution” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Manual artifact creation | students independently performed stakeholder identification, requirements elicitation, user story and EPIC development, INVEST validation, and conflict detection and resolution without any tool support | undergraduate software engineering students | 208 | p. 5 ✓ “Hence, our analysis is based on the 208 RE artifacts (104 for the LIC Market-Driven system and 104 for the Patient Information System).” | p. 5 ✓ “In Phase 1, students independently performed stakeholder identification, requirements elicitation, user story and EPIC development, INVEST validation, and conflict detection and resolution without any tool support, using only lecture notes and reference materials.” |
| T1 | T1 |  |  | LLM-assisted refinement | students were allowed to use the LLM-based requirement assistant tool to review and improve the artifacts they had manually developed | undergraduate software engineering students | 208 | p. 5 ✓ “Hence, our analysis is based on the 208 RE artifacts (104 for the LIC Market-Driven system and 104 for the Patient Information System).” | p. 5 ✓ “Afterwards, in phase 2, the students were allowed to use the LLM-based requirement assistant tool to review and improve the artifacts they had manually developed in phase 1.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_SYN | Syntactic correctness of user stories | score (0-1) | up | performance | rating | productivity_quality | output | automated LLM-assisted pipeline comparing student artifacts against predefined quality metrics | p. 5 ✓ “To evaluate the user stories, we have used four quality metrics: Syntactic [21], Semantic [21], Pragmatic [21], and INVEST [2][4].” |
| O_SEM | Semantic adequacy of user stories | score (0-1) | up | performance | rating | productivity_quality | output | automated LLM-assisted pipeline comparing student artifacts against predefined quality metrics | p. 5 ✓ “The pipeline takes each student-created user story (manually or with an LLM-assisted RE tool), the problem statement, and the baseline user story for each problem. As a result, the pipeline provides the score for each metric” |
| O_PRA | Pragmatic suitability of user stories | score (0-1) | up | performance | rating | productivity_quality | output | automated LLM-assisted pipeline comparing student artifacts against predefined quality metrics | p. 5 ✓ “All scores, including syntactic, semantic, pragmatic, and INVEST-related to user stories, and the stakeholders’ scores, are on a scale of 0 to 1.” |
| O_INV | INVEST compliance of user stories | score (0-1) | up | performance | rating | productivity_quality | output | automated LLM-assisted pipeline comparing student artifacts against predefined quality metrics | p. 4 ✓ “The generated user stories are then verified using the INVEST framework, applied to the language models via persona- and one-shot-prompting.” |
| O_STK | Stakeholder coverage | score (0-1) | up | performance | rating | productivity_quality | output | comparing the number and relevance of student-identified stakeholders with the baseline stakeholders, computed via an LLM-assisted pipeline | p. 5 ✓ “The stakeholder identification score is determined by comparing the number and relevance of student-identified stakeholders with the baseline stakeholders” |
| O_Q1 | Survey Q1: Support for identifying potential stakeholders | score (1-5) | up | subjective |  | secondary_outcome | worker | five-point Likert scale post-study survey | p. 6 ✓ “How effectively did the RE tool help you identify potential stakeholders for the problem specification?” |
| O_Q2 | Survey Q2: Assistance in stakeholder classification | score (1-5) | up | subjective |  | secondary_outcome | worker | five-point Likert scale post-study survey | p. 6 ✓ “To what extent did the RE tool help classify stakeholders? (by their role in the application)” |
| O_Q3 | Survey Q3: Relevance of stakeholder suggestions | score (1-5) | up | subjective |  | secondary_outcome | worker | five-point Likert scale post-study survey | p. 6 ✓ “Did the tool’s suggestions for stakeholders seem relevant and accurate to the project?” |
| O_Q4 | Survey Q4: Speed up stakeholder identification compared to manual | score (1-5) | up | subjective |  | secondary_outcome | worker | five-point Likert scale post-study survey | p. 6 ✓ “Did using the RE tool speed up the stakeholder identification process compared to manual methods?” |
| O_Q5 | Survey Q5: Guidance for selecting elicitation techniques | score (1-5) | up | subjective |  | secondary_outcome | worker | five-point Likert scale post-study survey | p. 6 ✓ “How effectively did the RE tool help you identify elicitation techniques to be applied to gather requirements from each stakeholder?” |
| O_Q6 | Survey Q6: Appropriateness of elicitation suggestions | score (1-5) | up | subjective |  | secondary_outcome | worker | five-point Likert scale post-study survey | p. 6 ✓ “Did the tool’s suggestions for elicitation techniques seem relevant and accurate to the project?” |
| O_Q7 | Survey Q7: Speed up elicitation planning compared to manual | score (1-5) | up | subjective |  | secondary_outcome | worker | five-point Likert scale post-study survey | p. 6 ✓ “Did using the RE tool speed up the process of elicitation techniques compared to doing it manually?” |
| O_Q8 | Survey Q8: Usefulness of technique justifications | score (1-5) | up | subjective |  | secondary_outcome | worker | five-point Likert scale post-study survey | p. 6 ✓ “Did the justification of elicitation techniques for gathering requirements seem relevant to you?” |
| O_Q9 | Survey Q9: Effectiveness of translating needs into user stories | score (1-5) | up | subjective |  | secondary_outcome | worker | five-point Likert scale post-study survey | p. 6 ✓ “How well did the RE tool help you translate raw requirements or user needs into well-formed user stories?” |
| O_Q10 | Survey Q10: Adherence to standard story formats | score (1-5) | up | subjective |  | secondary_outcome | worker | five-point Likert scale post-study survey | p. 6 ✓ “Did the RE tool’s suggestions for user stories and EPICs follow the standard format” |
| O_Q11 | Survey Q11: Generation of acceptance criteria | score (1-5) | up | subjective |  | secondary_outcome | worker | five-point Likert scale post-study survey | p. 6 ✓ “Did the tool help you identify and generate acceptance criteria for your user stories?” |
| O_Q12 | Survey Q12: Need to edit or correct user stories | score (1-5) | down | subjective |  | secondary_outcome | worker | five-point Likert scale post-study survey | p. 6 ✓ “How often did you need to edit or correct the user stories generated by the RE tool?” |
| O_Q13 | Survey Q13: Organization of stories into EPICs | score (1-5) | up | subjective |  | secondary_outcome | worker | five-point Likert scale post-study survey | p. 6 ✓ “Did the tool help you organize related user stories into a larger EPIC?” |
| O_Q14 | Survey Q14: Confidence in completeness via INVEST | score (1-5) | up | subjective |  | secondary_outcome | worker | five-point Likert scale post-study survey | p. 6 ✓ “How confident were you in the completeness of your user stories after using the RE tool to validate them using the INVEST framework?” |
| O_Q15 | Survey Q15: Alignment of feedback with expert expectations | score (1-5) | up | subjective |  | secondary_outcome | worker | five-point Likert scale post-study survey | p. 6 ✓ “Did the tool’s feedback on user stories align with what you would expect from an expert reviewer?” |
| O_Q16 | Survey Q16: Effectiveness in conflict detection | score (1-5) | up | subjective |  | secondary_outcome | worker | five-point Likert scale post-study survey | p. 6 ✓ “Did the AI tool successfully detect conflicts or contradictions among the created user stories?” |
| O_Q17 | Survey Q17: Clarity of conflict explanations | score (1-5) | up | subjective |  | secondary_outcome | worker | five-point Likert scale post-study survey | p. 6 ✓ “When a conflict was detected, was the tool’s explanation of the problem straightforward?” |
| O_Q18 | Survey Q18: Usefulness of conflict resolution suggestions | score (1-5) | up | subjective |  | secondary_outcome | worker | five-point Likert scale post-study survey | p. 6 ✓ “Did the tool offer helpful suggestions for resolving the detected conflicts?” |
| O_EMO_SENT | Overall sentiment of feedback (Positive, Neutral, Negative) | count | neutral | subjective |  | secondary_outcome | worker | automated classification of student feedback comments by an LLM | p. 8 ✓ “A large majority of the feedback entries (68.75%) were classified as Positive, followed by 25% as Neutral, and 6.25% as Negative.” |
| O_EMO_DIM | Educational emotion dimensions (frequency and intensity) | count and score (1-3) | neutral | subjective |  | secondary_outcome | worker | automated classification of student comments into a predefined set of education-specific emotions using GPT-5.1 | p. 6 ✓ “A structured prompt was used for emotion classification that forces the model to strictly conform to an explicitly predefined, non-overlapping set of education-specific emotions” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_SYN | T1 | T1 vs C | O_SYN | full sample |  | pre_vs_post |  | Table 5, Table 6 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Syntactic correctness of user stories. | p. 6 ✓ “Syntactic, semantic, and pragmatic aspects show systematic improvements, suggesting better structural accuracy, conceptual understanding, and task relevance.” |
| E_SEM | T1 | T1 vs C | O_SEM | full sample |  | pre_vs_post |  | Table 5, Table 6 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Semantic adequacy of user stories. | p. 7 ✓ “Medium effect sizes emerge for syntactic (d = 0.49, r = 0.44), semantic (d = 0.51, r = 0.46), pragmatic (d = 0.56, r = 0.49)...” |
| E_PRA | T1 | T1 vs C | O_PRA | full sample |  | pre_vs_post |  | Table 5, Table 6 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Pragmatic suitability of user stories. | p. 7 ✓ “All the comparisons are highly significant (p < 10−10), suggesting that LLM-assisted artifacts reliably increase quality.” |
| E_INV | T1 | T1 vs C | O_INV | full sample |  | pre_vs_post |  | Table 5, Table 6 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on INVEST compliance of user stories. | p. 6 ✓ “Standards satisfaction is also improved, with INVEST scores increasing from 0.685 to 0.770.” |
| E_STK | T1 | T1 vs C | O_STK | full sample |  | pre_vs_post |  | Table 5, Table 6 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Stakeholder coverage. | p. 6 ✓ “The highest improvement is in stakeholder coverage, where both the mean (0.748 to 0.853) and the minimum (0.35 to 0.52) values show significant increases.” |
| E_Q1 | T1 | T1 vs C | O_Q1 | full sample |  | ai_vs_no_ai |  | Table 7 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q1: Support for identifying potential stakeholders. | p. 7 ✓ “Students reported consistently positive perceptions of LLM support across the RE tasks, with mean scores above 4.0 for 17 of the 18 questionnaire items.” |
| E_Q2 | T1 | T1 vs C | O_Q2 | full sample |  | ai_vs_no_ai |  | Table 7 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q2: Assistance in stakeholder classification. | p. 7 ✓ “Table 7 explains the 18 survey questions the students were asked.” |
| E_Q3 | T1 | T1 vs C | O_Q3 | full sample |  | ai_vs_no_ai |  | Table 7 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q3: Relevance of stakeholder suggestions. | p. 7 ✓ “The following points are observed (refer Table 7).” |
| E_Q4 | T1 | T1 vs C | O_Q4 | full sample |  | ai_vs_no_ai |  | Table 7 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q4: Speed up stakeholder identification compared to manual. | p. 7 ✓ “Overall positive perception: Students reported consistently positive perceptions of LLM support across the RE tasks” |
| E_Q5 | T1 | T1 vs C | O_Q5 | full sample |  | ai_vs_no_ai |  | Table 7 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q5: Guidance for selecting elicitation techniques. | p. 7 ✓ “Table 7 survey responses in terms of mean and standard deviation values with their interpretation” |
| E_Q6 | T1 | T1 vs C | O_Q6 | full sample |  | ai_vs_no_ai |  | Table 7 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q6: Appropriateness of elicitation suggestions. | p. 7 ✓ “The overall value of Cronbach’s alpha indicated good scale-level reliability” |
| E_Q7 | T1 | T1 vs C | O_Q7 | full sample |  | ai_vs_no_ai |  | Table 7 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q7: Speed up elicitation planning compared to manual. | p. 7 ✓ “High ratings for faster stakeholder identification and elicitation planning indicate that LLMs substantially reduce cognitive and time overhead in early RE activities.” |
| E_Q8 | T1 | T1 vs C | O_Q8 | full sample |  | ai_vs_no_ai |  | Table 7 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q8: Usefulness of technique justifications. | p. 7 ✓ “Values for item-to-scale total correlations ranged from 0.42 to 0.76” |
| E_Q9 | T1 | T1 vs C | O_Q9 | full sample |  | ai_vs_no_ai |  | Table 7 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q9: Effectiveness of translating needs into user stories. | p. 7 ✓ “Students found LLMs most helpful for transforming informal needs into well structured user stories” |
| E_Q10 | T1 | T1 vs C | O_Q10 | full sample |  | ai_vs_no_ai |  | Table 7 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q10: Adherence to standard story formats. | p. 7 ✓ “enforcing standard formats, and validating completeness using the INVEST framework, highlighting their value as learning scaffolds.” |
| E_Q11 | T1 | T1 vs C | O_Q11 | full sample |  | ai_vs_no_ai |  | Table 7 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q11: Generation of acceptance criteria. | p. 7 ✓ “The questionnaire consisted of 18 items, rated on a 5-point scale from 1 ‘Strongly Disagree’ to 5 ‘Strongly Agree’” |
| E_Q12 | T1 | T1 vs C | O_Q12 | full sample |  | ai_vs_no_ai |  | Table 7 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q12: Need to edit or correct user stories. | p. 7 ✓ “The lower mean and higher variance for editing LLM-generated user stories show that, although LLMs produce useful first drafts, students must still refine and correct outputs” |
| E_Q13 | T1 | T1 vs C | O_Q13 | full sample |  | ai_vs_no_ai |  | Table 7 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q13: Organization of stories into EPICs. | p. 7 ✓ “none of these items would improve alpha sufficiently for item deletion, which suggests retaining the items.” |
| E_Q14 | T1 | T1 vs C | O_Q14 | full sample |  | ai_vs_no_ai |  | Table 7 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q14: Confidence in completeness via INVEST. | p. 7 ✓ “Support for formal RE practices: Students found LLMs most helpful for transforming informal needs into well structured user stories” |
| E_Q15 | T1 | T1 vs C | O_Q15 | full sample |  | ai_vs_no_ai |  | Table 7 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q15: Alignment of feedback with expert expectations. | p. 7 ✓ “Efficiency and structuring gains: High ratings for faster stakeholder identification and elicitation planning” |
| E_Q16 | T1 | T1 vs C | O_Q16 | full sample |  | ai_vs_no_ai |  | Table 7 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q16: Effectiveness in conflict detection. | p. 7 ✓ “More moderate and varied ratings for conflict detection and explanation suggest that LLMs can assist with advanced analytical tasks, but clarity and reliability remain areas needing improvement.” |
| E_Q17 | T1 | T1 vs C | O_Q17 | full sample |  | ai_vs_no_ai |  | Table 7 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q17: Clarity of conflict explanations. | p. 7 ✓ “Limits in higher-order analysis: More moderate and varied ratings for conflict detection and explanation” |
| E_Q18 | T1 | T1 vs C | O_Q18 | full sample |  | ai_vs_no_ai |  | Table 7 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q18: Usefulness of conflict resolution suggestions. | p. 8 ✓ “Overall, the results indicate that LLMs are best positioned as co-analysts that automate routine RE tasks and reinforce best practices” |
| E_EMO_SENT | T1 | T1 vs C | O_EMO_SENT | full sample |  | ai_vs_no_ai |  | Table 8 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Overall sentiment of feedback. | p. 8 ✓ “Table 8 shows the total distribution of the sentiment that also supports this trend.” |
| E_EMO_DIM | T1 | T1 vs C | O_EMO_DIM | full sample |  | ai_vs_no_ai |  | Table 8, Table 9 | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Educational emotion dimensions. | p. 8 ✓ “Table 9 shows the result of the co-occurrence analysis of the emotion dimensions.” |

## b. The exhibits as printed

### Table 1 (p. 4) — Table 1: Students and Project Details

Cells found on the page: 6/6 (table_cells).

| Lab Session | Students Strength | Project Topic |
|---|---|---|
| 1, 3, 5 | 119 | LIC Market Driven System [32] |
| 2, 4, 6 | 119 | Patient Information System [30] |

### Table 2 (p. 6) — Table 2: Evaluation Criteria for User Stories [2][4][21]

Cells found on the page: 0/0 (empty).

| Category | Criterion | Description |
|---|---|---|
| Syntactic | Atomic | A user story expresses a requirement for exactly one feature. |
|  | Minimal | A user story contains nothing more than role, means and ends. |
|  | Well-formed | A user story includes at least a role and a means. |
| Semantic | Conflict-free | A user story should not be inconsistent with any other user story. |
|  | Conceptually sound | The means expresses a feature and the ends expresses a rationale. |
|  | Unambiguous | A user story avoids terms or abstractions that may lead to multiple interpretations. |
| Pragmatic | Complete | The set of user stories collectively covers all relevant functionality needed to realize the intended feature(s) described in the problem statement. |
|  | Explicit dependencies | All unavoidable, non-obvious dependencies between user stories are explicitly linked. |
|  | Full sentence | A user story is a grammatically complete sentence. |
|  | Independent | A user story is self-contained and does not depend on other user stories. |
|  | Scalable | User stories are not too coarse-grained. |
|  | Uniform | All user stories follow roughly the same template. |
|  | Unique | Every user story is unique; duplicates are avoided. |
| INVEST | Independent | The user story can be implemented without depending on other user stories. |
|  | Negotiable | The user story is flexible and not overly prescriptive. |
|  | Valuable | The user story delivers clear value to a stakeholder. |
|  | Estimable | The effort to implement the story can be reasonably estimated. |
|  | Small | The user story is small enough to be completed within a single iteration or sprint. |
|  | Testable | Acceptance criteria can be defined to verify the story. |

### Table 3 (p. 6) — Table 3: Survey questions

Cells found on the page: 18/18 (table_cells).

| Q # | Questions |
|---|---|
| 1 | How effectively did the RE tool help you identify potential stakeholders for the problem specification? (e.g., Did it suggest stakeholders you might not have considered on your own?) |
| 2 | T o what extent did the RE tool help classify stakeholders? (by their role in the application) |
| 3 | Did the tool’s suggestions for stakeholders seem relevant and accurate to the project? |
| 4 | Did using the RE tool speed up the stakeholder identification process compared to manual methods? |
| 5 | How effectively did the RE tool help you identify elicitation techniques to be applied to gather requirements from each stakeholder? |
| 6 | Did the tool’s suggestions for elicitation techniques seem relevant and accurate to the project? |
| 7 | Did using the RE tool speed up the process of elicitation techniques compared to doing it manually? |
| 8 | Did the justification of elicitation techniques for gathering requirements seem relevant to you? |
| 9 | How well did the RE tool help you translate raw requirements or user needs into well-formed user stories? |
| 10 | Did the RE tool’s suggestions for user stories and EPICs follow the standard format ("As a [user role], I want to [goal], so that [reason]")? |
| 11 | Did the tool help you identify and generate acceptance criteria for your user stories? |
| 12 | Ho w often did you need to edit or correct the user stories generated by the RE tool? |
| 13 | Did the tool help you organize related user stories into a larger EPIC? |
| 14 | How confident were you in the completeness of your user stories after using the RE tool to validate them using the INVEST framework? |
| 15 | Did the tool’s feedback on user stories align with what you would expect from an expert reviewer? |
| 16 | Did the AI tool successfully detect conflicts or contradictions among the created user stories? |
| 17 | When a conflict was detected, was the tool’s explanation of the problem straightforward? |
| 18 | Did the tool offer helpful suggestions for resolving the detected conflicts? |

### Table 4 (p. 7) — Table 4: List of educational emotion dimensions

Cells found on the page: 0/0 (empty).

| Emotion | Object of Focus | Pedagogical Function | Learning Interpretation |
|---|---|---|---|
| Curiosity | Task / Knowledge | Engagement | Desire to explore, ask questions, and seek new knowledge; initiates learning processes. |
| Insight | Task / Knowledge | Cognitive Change | “Aha” moment indicating conceptual restructuring and deeper understanding. |
| Confusion | Task / Knowledge | Regulation Trigger | Recognition of knowledge gaps or cognitive disequilibrium that may initiate inquiry or reflection. |
| Satisfaction | Outcome | Achievement Feedback | Positive evaluation of learning progress and perceived usefulness of the system. |
| Frustration | Outcome | Regulation Risk | Perceived obstruction or difficulty during learning activities that may hinder progress. |
| Anxiety | Outcome | Performance Control | Concern about errors or negative outcomes during task execution. |
| Trust | Tool | Reliance Formation | Belief in the correctness, reliability, and competence of the AI system. |
| Engagement | Task | Activation | High motivational arousal and sustained involvement in learning activities. |
| Adoption Readiness | Tool | Adoption Intention | Willingness and positive expectancy toward continued or future use of the system. |
| Social Sensitivity | Tool / Context | Ethical Regulation | Awareness of peer, ethical, and social implications during learning with AI. |
| Self-Regulation | Task / Outcome | Metacognitive Control | Reflective awareness of mistakes leading to monitoring and corrective actions. |
| Rejection | Tool | Resistance | Negative disposition or resistance toward the system or its outputs. |

### Table 5 (p. 7) — Table 5: Summarized values of the manual and LLMs scores

Cells found on the page: 20/20 (table_cells).

| Metric | Mean±SD (Manual) | Mean±SD (LLMs) | Min-Max (Manual) | Min-Max (LLMs) |
|---|---|---|---|---|
| Syntactic | 0.747±0.141 | 0.822±0.113 | 0.28-1.00 | 0.30-1.00 |
| Semantic | 0.724±0.137 | 0.802±0.110 | 0.27-1.00 | 0.28-1.00 |
| Pragmatic | 0.672±0.128 | 0.764±0.106 | 0.25-1.00 | 0.25-1.00 |
| INVEST | 0.685±0.132 | 0.770±0.107 | 0.26-1.00 | 0.27-1.00 |
| Stakeholder | 0.748±0.123 | 0.853±0.088 | 0.35-1.00 | 0.52-1.00 |

### Table 6 (p. 7) — Table 6: Results of paired t-tests between manual and LLMs artifacts

Cells found on the page: 15/15 (table_cells).

| Metric | P-value | Cohen’ d | Effect r | Sig (Yes/No) |
|---|---|---|---|---|
| Syntactic | 2.87E-11 | 0.49 | 0.44 | Yes |
| Semantic | 4.31E-12 | 0.51 | 0.46 | Yes |
| Pragmatic | 3.82E-14 | 0.56 | 0.49 | Yes |
| INVEST | 2.26E-13 | 0.54 | 0.48 | Yes |
| Stakeholder | 7.46E-26 | 0.84 | 0.64 | Yes |

### Table 7 (p. 7) — Table 7: Survey responses in terms of mean and standard deviation values with their interpretation

Cells found on the page: 54/54 (table_cells).

| Q# | Mean | SD | Interpretation |
|---|---|---|---|
| 1 | 4.13 | 0.75 | Effective support for identifying diverse stakeholders. |
| 2 | 4.21 | 0.79 | Strong assistance in stakeholder classification. |
| 3 | 4.07 | 0.77 | Stakeholder suggestions perceived as relevant. |
| 4 | 4.32 | 0.8 | Significant improvement in identification speed. |
| 5 | 4.09 | 0.73 | Useful guidance for selecting elicitation techniques. |
| 6 | 4.04 | 0.78 | Elicitation suggestions generally appropriate. |
| 7 | 4.28 | 0.77 | Clear time savings in elicitation planning. |
| 8 | 4.11 | 0.81 | Justifications for the techniques were helpful. |
| 9 | 4.11 | 0.76 | Effective transformation of needs into user stories. |
| 10 | 4.21 | 0.87 | Strong adherence to standard story formats. |
| 11 | 4.12 | 0.79 | Helpful generation of acceptance criteria. |
| 12 | 3.58 | 1.16 | Frequent need for manual refinement. |
| 13 | 4.07 | 0.87 | Effective organization of stories into epics. |
| 14 | 4.12 | 0.78 | Increased confidence via INVEST validation. |
| 15 | 4.06 | 0.81 | Feedback aligned with expert expectations. |
| 16 | 4.02 | 0.84 | Moderate effectiveness in conflict detection. |
| 17 | 3.99 | 0.81 | Conflict explanations mostly clear. |
| 18 | 4.05 | 0.78 | Useful suggestions for conflict resolution. |

### Table 8 (p. 8) — Table 8: Frequency distribution of emotion dimensions and overall sentiments

Cells found on the page: 14/14 (table_cells).

**Panel Overall sentiments**

**Overall sentiments**
| Overall sentiments | Count |
|---|---|
| Positive | 22 |
| Neutral | 8 |
| Negative | 2 |

**Panel Emotion Dimension**

**Emotion Dimension**
| Emotion Dimension | Count | Emotion Dimension | Count |
|---|---|---|---|
| Satisfaction | 28 | Confusion | 2 |
| Frustration | 14 | Trust | 2 |
| Insight | 3 | Self_Regulation | 1 |
| Adoption_Readiness | 2 | Anxiety | 1 |
| Engagement | 2 | Curiosity | 1 |
| Social_Sensitivity | 1 |  |  |

### Table 9 (p. 8) — Table 9: Emotion Intensity Statistics and Dominant Co-occurring Pairs

Cells found on the page: 60/60 (table_cells).

| Dimension | Mean | Median | Count | Min | Max | T op Pair | Pair Count |
|---|---|---|---|---|---|---|---|
| A doption_Readiness | 2.5 | 2.5 | 2 | 2 | 3 | Satisfaction + Frustration | 5 |
| Anxiety | 3.0 | 3.0 | 1 | 3 | 3 | Satisfaction + Trust | 2 |
| Confusion | 1.5 | 1.5 | 2 | 1 | 2 | Satisfaction + Insight | 1 |
| Curiosity | 2.0 | 2.0 | 1 | 2 | 2 | Frustration + Confusion | 1 |
| Engagement | 1.5 | 1.5 | 2 | 1 | 2 | Satisfaction + Engagement | 1 |
| Frustration | 2.0 | 2.0 | 14 | 1 | 3 | Frustration + Anxiety | 1 |
| Insight | 2.0 | 2.0 | 3 | 2 | 2 |  |  |
| Satisfaction | 2.36 | 2.0 | 28 | 1 | 3 |  |  |
| Self_Regulation | 2.0 | 2.0 | 1 | 2 | 2 |  |  |
| So cial_Sensitivity | 1.0 | 1.0 | 1 | 1 | 1 |  |  |
| T rust | 2.5 | 2.5 | 2 | 2 | 3 |  |  |

### Figure 1 (p. 3) — Figure 1: Overview of the Study: the two-phase RE artifacts generation process

Flowchart representing the two-phase manual and LLM-assisted RE artifacts generation process.

### Figure 2 (p. 4) — Figure 2: Overview of LLM-based Requirement Assistant Tool

Diagram illustrating the workflow of the LLM-based Requirement Assistant Tool and its steps.

### Numbers stated in the text

- p. 2 ✓ “We conducted a classroom experiment with 238 undergraduate software engineering students to evaluate the use of LLMs as co-analysts in RE education.” — sample size of the experiment
- p. 3 ✓ “A total of 346 students were enrolled in the Software Engineering (SE) course at Dhirubhai Ambani University, Gandhinagar, India.” — number of students enrolled in the course
- p. 3 ✓ “A total of 238 students provided consent, in compliance with the IRB (Institutional Review Board) regulations.” — number of students who provided consent
- p. 3 ✓ “The study was conducted over six laboratory sessions, with 35-40 students per session.” — number of laboratory sessions and students per session
- p. 4 ✓ “Information System [30] have completed 2.5 years of foundational computer science courses, including programming, database design, data structures, and algorithms” — years of foundational computer science courses completed by students
- p. 5 ✓ “Among the 238 participants, 119 were assigned the LIC Market Driven System project [ 32] and 119 the Patient Information System project [30], both standard case studies in RE research.” — number of participants assigned to each project
- p. 5 ✓ “We have found that among the submitted artifacts (manually and tool-assisted), 208 students developed complete artifacts, and both manually developed RE artifacts and tool-assisted ones are present for each student.” — number of students with complete artifacts
- p. 5 ✓ “Hence, our analysis is based on the 208 RE artifacts (104 for the LIC Market-Driven system and 104 for the Patient Information System).” — number of RE artifacts analyzed per project
- p. 5 ✓ “To evaluate the set of user stories developed and the stakeholders identified by the students (a total of 416 stories across two project specifications), we have created an LLM-assisted automated pipeline using GPT-5.23 to compute the metrics4.” — total number of user stories analyzed
- p. 5 ✓ “To ensure the pipeline is correct, we manually evaluated 20 user stories chosen randomly from the submitted set and adjusted them accordingly.” — number of user stories manually evaluated
- p. 6 ✓ “Standards satisfaction is also improved, with INVEST scores increasing from 0.685 to 0.770.” — increase in INVEST scores
- p. 6 ✓ “The highest improvement is in stakeholder coverage, where both the mean (0.748 to 0.853) and the minimum (0.35 to 0.52) values show significant increases.” — increase in stakeholder coverage mean and minimum values
- p. 7 ✓ “All the comparisons are highly significant (𝑝 < 10−10), suggesting that LLM-assisted artifacts reliably increase quality.” — p-value indicating statistical significance across comparisons
- p. 7 ✓ “Medium effect sizes emerge for syntactic (d = 0.49, r = 0.44), semantic (d = 0.51, r = 0.46), pragmatic (d = 0.56, r = 0.49), and INVEST compliance (d = 0.54, r = 0.48) show steady and practically relevant improvements in structural accuracy, conceptual adequacy, practical relevance, and standards adherence.” — effect sizes for syntactic, semantic, pragmatic, and INVEST metrics
- p. 7 ✓ “The largest effect is a stakeholder coverage effect (d = 0.84, r = 0.64), which underscores the advantage that LLM co-analysis offers for breadth-focused tasks aimed at identifying all relevant stakeholders.” — effect size for stakeholder coverage
- p. 7 ✓ “The overall value of Cronbach’s alpha indicated good scale-level reliability (𝛼 = 0.87; 95% CI [0.84, 0.90]).” — Cronbach's alpha and confidence interval for survey reliability
- p. 7 ✓ “Pair-wise, the identification of stakeholders scale of 4 items showed an alpha of 0.82, and the elicitation techniques scale of 4 items showed an alpha of 0.78.” — Cronbach's alpha values for specific survey scales
- p. 7 ✓ “Values for item-to-scale total correlations ranged from 0.42 to 0.76, and none of these items would improve alpha sufficiently for item deletion, which suggests retaining the items.” — range of item-to-scale total correlations
- p. 7 ✓ “Students reported consistently positive perceptions of LLM support across the RE tasks, with mean scores above 4.0 for 17 of the 18 questionnaire items.” — number of questionnaire items with a mean score above 4.0
- p. 8 ✓ “Satisfaction is the most dominant dimension, occurring 28 times, while Frustration occurs 14 times.” — frequency of satisfaction and frustration dimensions
- p. 8 ✓ “A large majority of the feedback entries (68.75%) were classified as Positive, followed by 25% as Neutral, and 6.25% as Negative.” — percentage distribution of overall sentiments in feedback
- p. 8 ✓ “Satisfaction has a mean intensity of 2.36 (on a 1-3 scale) with a median of 2.0 and a concentration of intensity values in the 2-3 range, suggesting that positive affect was not merely superficial but rather moderately to strongly felt.” — mean intensity of satisfaction
- p. 8 ✓ “Frustration has a similar median intensity of 2.0 but a larger inter-quartile range of 1-3, suggesting that frustration intensity varied more across students.” — median intensity and range of frustration
- p. 10 ✓ “A total of 208 samples were analysed automatically using LLMs to evaluate user stories and stakeholders, thereby mitigating human bias.” — number of samples automatically analyzed using LLMs

## c. The estimates mapped to the estimands

### E_SYN — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Syntactic correctness of user stories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_SYN_d | main | Table 6, col Cohen’ d, row Syntactic | Cohen's d |  | 0.747 |  |  |  |  |  | 0.49 | 0.49 | standardized_difference | SDs |  |  | 2.87e-11 | 2.87E-11 |  |  | p. 7 ✓ “2.87E-11” | p. 7 ✓ “Medium effect sizes emerge for syntactic (d = 0.49, r = 0.44)...” |
| est_SYN_r | supporting | Table 6, col Effect r, row Syntactic | Effect r |  | 0.747 |  |  |  |  |  | 0.44 | 0.44 | other | r |  |  |  |  |  |  | p. 7 ✓ “0.44” |  |
| est_SYN_means | supporting | Table 5, row Syntactic | Raw means |  | 0.747 | 0.141 |  | 0.822 | 0.113 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “0.747±0.141” |  |

*Why est_SYN_d is the main estimate:* Standardized effect size featured prominently in the text to quantify the improvement.

### E_SEM — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Semantic adequacy of user stories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_SEM_d | main | Table 6, col Cohen’ d, row Semantic | Cohen's d |  | 0.724 |  |  |  |  |  | 0.51 | 0.51 | standardized_difference | SDs |  |  | 4.31e-12 | 4.31E-12 |  |  | p. 7 ✓ “0.51” | p. 7 ✓ “...semantic (d = 0.51, r = 0.46)...” |
| est_SEM_r | supporting | Table 6, col Effect r, row Semantic | Effect r |  | 0.724 |  |  |  |  |  | 0.46 | 0.46 | other | r |  |  |  |  |  |  | p. 7 ✓ “0.46” |  |
| est_SEM_means | supporting | Table 5, row Semantic | Raw means |  | 0.724 | 0.137 |  | 0.802 | 0.11 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “0.724±0.137” |  |

*Why est_SEM_d is the main estimate:* Standardized effect size featured prominently in the text to quantify the improvement.

### E_PRA — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Pragmatic suitability of user stories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_PRA_d | main | Table 6, col Cohen’ d, row Pragmatic | Cohen's d |  | 0.672 |  |  |  |  |  | 0.56 | 0.56 | standardized_difference | SDs |  |  | 3.82e-14 | 3.82E-14 |  |  | p. 7 ✓ “0.56” | p. 7 ✓ “...pragmatic (d = 0.56, r = 0.49)...” |
| est_PRA_r | supporting | Table 6, col Effect r, row Pragmatic | Effect r |  | 0.672 |  |  |  |  |  | 0.49 | 0.49 | other | r |  |  |  |  |  |  | p. 7 ✓ “0.49” |  |
| est_PRA_means | supporting | Table 5, row Pragmatic | Raw means |  | 0.672 | 0.128 |  | 0.764 | 0.106 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “0.672±0.128” |  |

*Why est_PRA_d is the main estimate:* Standardized effect size featured prominently in the text to quantify the improvement.

### E_INV — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on INVEST compliance of user stories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_INV_d | main | Table 6, col Cohen’ d, row INVEST | Cohen's d |  | 0.685 |  |  |  |  |  | 0.54 | 0.54 | standardized_difference | SDs |  |  | 2.26e-13 | 2.26E-13 |  |  | p. 7 ✓ “0.54” | p. 7 ✓ “...and INVEST compliance (d = 0.54, r = 0.48)...” |
| est_INV_r | supporting | Table 6, col Effect r, row INVEST | Effect r |  | 0.685 |  |  |  |  |  | 0.48 | 0.48 | other | r |  |  |  |  |  |  | p. 7 ✓ “0.48” |  |
| est_INV_means | supporting | Table 5, row INVEST | Raw means |  | 0.685 | 0.132 |  | 0.77 | 0.107 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “0.685±0.132” | p. 6 ✓ “Standards satisfaction is also improved, with INVEST scores increasing from 0.685 to 0.770.” |

*Why est_INV_d is the main estimate:* Standardized effect size featured prominently in the text to quantify the improvement.

### E_STK — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Stakeholder coverage.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_STK_d | main | Table 6, col Cohen’ d, row Stakeholder | Cohen's d |  | 0.748 |  |  |  |  |  | 0.84 | 0.84 | standardized_difference | SDs |  |  | 7.46e-26 | 7.46E-26 |  |  | p. 7 ✓ “0.84” | p. 7 ✓ “The largest effect is a stakeholder coverage effect (d = 0.84, r = 0.64)...” |
| est_STK_r | supporting | Table 6, col Effect r, row Stakeholder | Effect r |  | 0.748 |  |  |  |  |  | 0.64 | 0.64 | other | r |  |  |  |  |  |  | p. 7 ✓ “0.64” |  |
| est_STK_means | supporting | Table 5, row Stakeholder | Raw means |  | 0.748 | 0.123 |  | 0.853 | 0.088 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “0.748±0.123” | p. 6 ✓ “The highest improvement is in stakeholder coverage, where both the mean (0.748 to 0.853) and the minimum (0.35 to 0.52) values show significant increases.” |

*Why est_STK_d is the main estimate:* Standardized effect size featured prominently in the text to quantify the improvement.

### E_Q1 — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q1: Support for identifying potential stakeholders.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Q1 | main | Table 7, col Mean, row 1 | Post-study survey response |  |  |  |  | 4.13 | 0.75 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.13” |  |

*Why est_Q1 is the main estimate:* Only estimate reported for this estimand.

### E_Q2 — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q2: Assistance in stakeholder classification.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Q2 | main | Table 7, col Mean, row 2 | Post-study survey response |  |  |  |  | 4.21 | 0.79 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.21” |  |

*Why est_Q2 is the main estimate:* Only estimate reported for this estimand.

### E_Q3 — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q3: Relevance of stakeholder suggestions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Q3 | main | Table 7, col Mean, row 3 | Post-study survey response |  |  |  |  | 4.07 | 0.77 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.07” |  |

*Why est_Q3 is the main estimate:* Only estimate reported for this estimand.

### E_Q4 — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q4: Speed up stakeholder identification compared to manual.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Q4 | main | Table 7, col Mean, row 4 | Post-study survey response |  |  |  |  | 4.32 | 0.8 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.32” |  |

*Why est_Q4 is the main estimate:* Only estimate reported for this estimand.

### E_Q5 — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q5: Guidance for selecting elicitation techniques.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Q5 | main | Table 7, col Mean, row 5 | Post-study survey response |  |  |  |  | 4.09 | 0.73 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.09” |  |

*Why est_Q5 is the main estimate:* Only estimate reported for this estimand.

### E_Q6 — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q6: Appropriateness of elicitation suggestions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Q6 | main | Table 7, col Mean, row 6 | Post-study survey response |  |  |  |  | 4.04 | 0.78 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.04” |  |

*Why est_Q6 is the main estimate:* Only estimate reported for this estimand.

### E_Q7 — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q7: Speed up elicitation planning compared to manual.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Q7 | main | Table 7, col Mean, row 7 | Post-study survey response |  |  |  |  | 4.28 | 0.77 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.28” |  |

*Why est_Q7 is the main estimate:* Only estimate reported for this estimand.

### E_Q8 — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q8: Usefulness of technique justifications.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Q8 | main | Table 7, col Mean, row 8 | Post-study survey response |  |  |  |  | 4.11 | 0.81 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.11” |  |

*Why est_Q8 is the main estimate:* Only estimate reported for this estimand.

### E_Q9 — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q9: Effectiveness of translating needs into user stories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Q9 | main | Table 7, col Mean, row 9 | Post-study survey response |  |  |  |  | 4.11 | 0.76 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.11” |  |

*Why est_Q9 is the main estimate:* Only estimate reported for this estimand.

### E_Q10 — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q10: Adherence to standard story formats.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Q10 | main | Table 7, col Mean, row 10 | Post-study survey response |  |  |  |  | 4.21 | 0.87 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.21” |  |

*Why est_Q10 is the main estimate:* Only estimate reported for this estimand.

### E_Q11 — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q11: Generation of acceptance criteria.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Q11 | main | Table 7, col Mean, row 11 | Post-study survey response |  |  |  |  | 4.12 | 0.79 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.12” |  |

*Why est_Q11 is the main estimate:* Only estimate reported for this estimand.

### E_Q12 — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q12: Need to edit or correct user stories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Q12 | main | Table 7, col Mean, row 12 | Post-study survey response |  |  |  |  | 3.58 | 1.16 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “3.58” |  |

*Why est_Q12 is the main estimate:* Only estimate reported for this estimand.

### E_Q13 — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q13: Organization of stories into EPICs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Q13 | main | Table 7, col Mean, row 13 | Post-study survey response |  |  |  |  | 4.07 | 0.87 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.07” |  |

*Why est_Q13 is the main estimate:* Only estimate reported for this estimand.

### E_Q14 — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q14: Confidence in completeness via INVEST.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Q14 | main | Table 7, col Mean, row 14 | Post-study survey response |  |  |  |  | 4.12 | 0.78 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.12” |  |

*Why est_Q14 is the main estimate:* Only estimate reported for this estimand.

### E_Q15 — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q15: Alignment of feedback with expert expectations.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Q15 | main | Table 7, col Mean, row 15 | Post-study survey response |  |  |  |  | 4.06 | 0.81 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.06” |  |

*Why est_Q15 is the main estimate:* Only estimate reported for this estimand.

### E_Q16 — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q16: Effectiveness in conflict detection.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Q16 | main | Table 7, col Mean, row 16 | Post-study survey response |  |  |  |  | 4.02 | 0.84 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.02” |  |

*Why est_Q16 is the main estimate:* Only estimate reported for this estimand.

### E_Q17 — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q17: Clarity of conflict explanations.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Q17 | main | Table 7, col Mean, row 17 | Post-study survey response |  |  |  |  | 3.99 | 0.81 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “3.99” |  |

*Why est_Q17 is the main estimate:* Only estimate reported for this estimand.

### E_Q18 — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q18: Usefulness of conflict resolution suggestions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Q18 | main | Table 7, col Mean, row 18 | Post-study survey response |  |  |  |  | 4.05 | 0.78 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.05” |  |

*Why est_Q18 is the main estimate:* Only estimate reported for this estimand.

### E_EMO_SENT — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Overall sentiment of feedback.

*No estimate mapped.*

### E_EMO_DIM — In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Educational emotion dimensions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_EMO_DIM_adop | supporting | Table 9, col Mean, row A doption_Readiness | Adoption Readiness intensity |  |  |  | 2 | 2.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “2.5” |  |
| est_EMO_DIM_anx | supporting | Table 9, col Mean, row Anxiety | Anxiety intensity |  |  |  | 1 | 3.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “3.0” |  |
| est_EMO_DIM_conf | supporting | Table 9, col Mean, row Confusion | Confusion intensity |  |  |  | 2 | 1.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “1.5” |  |
| est_EMO_DIM_cur | supporting | Table 9, col Mean, row Curiosity | Curiosity intensity |  |  |  | 1 | 2.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “2.0” |  |
| est_EMO_DIM_eng | supporting | Table 9, col Mean, row Engagement | Engagement intensity |  |  |  | 2 | 1.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “1.5” |  |
| est_EMO_DIM_frust | supporting | Table 9, col Mean, row Frustration | Frustration intensity |  |  |  | 14 | 2.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “2.0” |  |
| est_EMO_DIM_ins | supporting | Table 9, col Mean, row Insight | Insight intensity |  |  |  | 3 | 2.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “2.0” |  |
| est_EMO_DIM_sat | main | Table 9, col Mean, row Satisfaction | Satisfaction intensity |  |  |  | 28 | 2.36 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “2.36” | p. 8 ✓ “Satisfaction has a mean intensity of 2.36 (on a 1-3 scale) with a median of 2.0...” |
| est_EMO_DIM_self | supporting | Table 9, col Mean, row Self_Regulation | Self-Regulation intensity |  |  |  | 1 | 2.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “2.0” |  |
| est_EMO_DIM_soc | supporting | Table 9, col Mean, row So cial_Sensitivity | Social Sensitivity intensity |  |  |  | 1 | 1.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “1.0” |  |
| est_EMO_DIM_trust | supporting | Table 9, col Mean, row T rust | Trust intensity |  |  |  | 2 | 2.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “2.5” |  |

*Why est_EMO_DIM_sat is the main estimate:* Satisfaction is singled out in the text as the most dominant dimension, representing the main emotion measure.

### Estimands without a number

- E_EMO_SENT: The outcome is a categorical distribution (counts of positive, neutral, negative sentiments) in Table 8, and no mean intensity or singular effect size is estimated.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "quasi_experiment" (p. 5 ✓) |
| identification_strategy | "pre_post" (p. 5 ✓) |
| experimental_design | "within_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | 2025 (p. 3 ✓) |
| period_start_month | null |
| period_end_year | 2026 (p. 3 ✓) |
| period_end_month | null |
| sample_size | 208 (p. 5 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: learning] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Requirements Engineering (RE) tasks" |
| task_label | "analytical_problem_solving" (p. 5 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Manual artifact creation" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 5 ✓) |
| sample_population | "undergraduate software engineering students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["India"] (p. 3 ✓) |
| n_arm | 208 (p. 5 ✓) |
| arm_description | "students independently performed stakeholder identification, requirements elicitation, user story and EPIC development, INVEST validation, and conflict detection and resolution without any tool support" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "LLM-assisted refinement" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "undergraduate software engineering students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["India"] (p. 3 ✓) |
| n_arm | 208 (p. 5 ✓) |
| arm_description | "students were allowed to use the LLM-based requirement assistant tool to review and improve the artifacts they had manually developed" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_review" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 68 result row(s) (24 reference-arm rows, 48 marked main). Quotes found: 152/152.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Syntactic correctness of user stories | full sample |  | reference | ✓ |  | 0.747 |  |  |  |  | Table 6, col Cohen’ d, row Syntactic |
| T1 | T1 | C | Syntactic correctness of user stories | full sample |  | main | ✓ |  |  |  | 0.49 |  | 2.87e-11 | Table 6, col Cohen’ d, row Syntactic |
| T1 | T1 | C | Syntactic correctness of user stories | full sample |  | supporting |  |  |  |  | 0.44 |  |  | Table 6, col Effect r, row Syntactic |
| T1 | T1 | C | Syntactic correctness of user stories | full sample |  | supporting |  |  | 0.822 | 0.113 |  |  |  | Table 5, row Syntactic |
| T1 | C |  | Semantic adequacy of user stories | full sample |  | reference | ✓ |  | 0.724 |  |  |  |  | Table 6, col Cohen’ d, row Semantic |
| T1 | T1 | C | Semantic adequacy of user stories | full sample |  | main | ✓ |  |  |  | 0.51 |  | 4.31e-12 | Table 6, col Cohen’ d, row Semantic |
| T1 | T1 | C | Semantic adequacy of user stories | full sample |  | supporting |  |  |  |  | 0.46 |  |  | Table 6, col Effect r, row Semantic |
| T1 | T1 | C | Semantic adequacy of user stories | full sample |  | supporting |  |  | 0.802 | 0.11 |  |  |  | Table 5, row Semantic |
| T1 | C |  | Pragmatic suitability of user stories | full sample |  | reference | ✓ |  | 0.672 |  |  |  |  | Table 6, col Cohen’ d, row Pragmatic |
| T1 | T1 | C | Pragmatic suitability of user stories | full sample |  | main | ✓ |  |  |  | 0.56 |  | 3.82e-14 | Table 6, col Cohen’ d, row Pragmatic |
| T1 | T1 | C | Pragmatic suitability of user stories | full sample |  | supporting |  |  |  |  | 0.49 |  |  | Table 6, col Effect r, row Pragmatic |
| T1 | T1 | C | Pragmatic suitability of user stories | full sample |  | supporting |  |  | 0.764 | 0.106 |  |  |  | Table 5, row Pragmatic |
| T1 | C |  | INVEST compliance of user stories | full sample |  | reference | ✓ |  | 0.685 |  |  |  |  | Table 6, col Cohen’ d, row INVEST |
| T1 | T1 | C | INVEST compliance of user stories | full sample |  | main | ✓ |  |  |  | 0.54 |  | 2.26e-13 | Table 6, col Cohen’ d, row INVEST |
| T1 | T1 | C | INVEST compliance of user stories | full sample |  | supporting |  |  |  |  | 0.48 |  |  | Table 6, col Effect r, row INVEST |
| T1 | T1 | C | INVEST compliance of user stories | full sample |  | supporting |  |  | 0.77 | 0.107 |  |  |  | Table 5, row INVEST |
| T1 | C |  | Stakeholder coverage | full sample |  | reference | ✓ |  | 0.748 |  |  |  |  | Table 6, col Cohen’ d, row Stakeholder |
| T1 | T1 | C | Stakeholder coverage | full sample |  | main | ✓ |  |  |  | 0.84 |  | 7.46e-26 | Table 6, col Cohen’ d, row Stakeholder |
| T1 | T1 | C | Stakeholder coverage | full sample |  | supporting |  |  |  |  | 0.64 |  |  | Table 6, col Effect r, row Stakeholder |
| T1 | T1 | C | Stakeholder coverage | full sample |  | supporting |  |  | 0.853 | 0.088 |  |  |  | Table 5, row Stakeholder |
| T1 | C |  | Survey Q1: Support for identifying potential stakeholders | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Mean, row 1 |
| T1 | T1 | C | Survey Q1: Support for identifying potential stakeholders | full sample |  | main | ✓ |  | 4.13 | 0.75 |  |  |  | Table 7, col Mean, row 1 |
| T1 | C |  | Survey Q2: Assistance in stakeholder classification | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Mean, row 2 |
| T1 | T1 | C | Survey Q2: Assistance in stakeholder classification | full sample |  | main | ✓ |  | 4.21 | 0.79 |  |  |  | Table 7, col Mean, row 2 |
| T1 | C |  | Survey Q3: Relevance of stakeholder suggestions | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Mean, row 3 |
| T1 | T1 | C | Survey Q3: Relevance of stakeholder suggestions | full sample |  | main | ✓ |  | 4.07 | 0.77 |  |  |  | Table 7, col Mean, row 3 |
| T1 | C |  | Survey Q4: Speed up stakeholder identification compared to manual | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Mean, row 4 |
| T1 | T1 | C | Survey Q4: Speed up stakeholder identification compared to manual | full sample |  | main | ✓ |  | 4.32 | 0.8 |  |  |  | Table 7, col Mean, row 4 |
| T1 | C |  | Survey Q5: Guidance for selecting elicitation techniques | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Mean, row 5 |
| T1 | T1 | C | Survey Q5: Guidance for selecting elicitation techniques | full sample |  | main | ✓ |  | 4.09 | 0.73 |  |  |  | Table 7, col Mean, row 5 |
| T1 | C |  | Survey Q6: Appropriateness of elicitation suggestions | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Mean, row 6 |
| T1 | T1 | C | Survey Q6: Appropriateness of elicitation suggestions | full sample |  | main | ✓ |  | 4.04 | 0.78 |  |  |  | Table 7, col Mean, row 6 |
| T1 | C |  | Survey Q7: Speed up elicitation planning compared to manual | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Mean, row 7 |
| T1 | T1 | C | Survey Q7: Speed up elicitation planning compared to manual | full sample |  | main | ✓ |  | 4.28 | 0.77 |  |  |  | Table 7, col Mean, row 7 |
| T1 | C |  | Survey Q8: Usefulness of technique justifications | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Mean, row 8 |
| T1 | T1 | C | Survey Q8: Usefulness of technique justifications | full sample |  | main | ✓ |  | 4.11 | 0.81 |  |  |  | Table 7, col Mean, row 8 |
| T1 | C |  | Survey Q9: Effectiveness of translating needs into user stories | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Mean, row 9 |
| T1 | T1 | C | Survey Q9: Effectiveness of translating needs into user stories | full sample |  | main | ✓ |  | 4.11 | 0.76 |  |  |  | Table 7, col Mean, row 9 |
| T1 | C |  | Survey Q10: Adherence to standard story formats | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Mean, row 10 |
| T1 | T1 | C | Survey Q10: Adherence to standard story formats | full sample |  | main | ✓ |  | 4.21 | 0.87 |  |  |  | Table 7, col Mean, row 10 |
| T1 | C |  | Survey Q11: Generation of acceptance criteria | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Mean, row 11 |
| T1 | T1 | C | Survey Q11: Generation of acceptance criteria | full sample |  | main | ✓ |  | 4.12 | 0.79 |  |  |  | Table 7, col Mean, row 11 |
| T1 | C |  | Survey Q12: Need to edit or correct user stories | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Mean, row 12 |
| T1 | T1 | C | Survey Q12: Need to edit or correct user stories | full sample |  | main | ✓ |  | 3.58 | 1.16 |  |  |  | Table 7, col Mean, row 12 |
| T1 | C |  | Survey Q13: Organization of stories into EPICs | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Mean, row 13 |
| T1 | T1 | C | Survey Q13: Organization of stories into EPICs | full sample |  | main | ✓ |  | 4.07 | 0.87 |  |  |  | Table 7, col Mean, row 13 |
| T1 | C |  | Survey Q14: Confidence in completeness via INVEST | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Mean, row 14 |
| T1 | T1 | C | Survey Q14: Confidence in completeness via INVEST | full sample |  | main | ✓ |  | 4.12 | 0.78 |  |  |  | Table 7, col Mean, row 14 |
| T1 | C |  | Survey Q15: Alignment of feedback with expert expectations | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Mean, row 15 |
| T1 | T1 | C | Survey Q15: Alignment of feedback with expert expectations | full sample |  | main | ✓ |  | 4.06 | 0.81 |  |  |  | Table 7, col Mean, row 15 |
| T1 | C |  | Survey Q16: Effectiveness in conflict detection | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Mean, row 16 |
| T1 | T1 | C | Survey Q16: Effectiveness in conflict detection | full sample |  | main | ✓ |  | 4.02 | 0.84 |  |  |  | Table 7, col Mean, row 16 |
| T1 | C |  | Survey Q17: Clarity of conflict explanations | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Mean, row 17 |
| T1 | T1 | C | Survey Q17: Clarity of conflict explanations | full sample |  | main | ✓ |  | 3.99 | 0.81 |  |  |  | Table 7, col Mean, row 17 |
| T1 | C |  | Survey Q18: Usefulness of conflict resolution suggestions | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Mean, row 18 |
| T1 | T1 | C | Survey Q18: Usefulness of conflict resolution suggestions | full sample |  | main | ✓ |  | 4.05 | 0.78 |  |  |  | Table 7, col Mean, row 18 |
| T1 | T1 | C | Educational emotion dimensions (frequency and intensity) | full sample |  | supporting |  | 2 | 2.5 |  |  |  |  | Table 9, col Mean, row A doption_Readiness |
| T1 | T1 | C | Educational emotion dimensions (frequency and intensity) | full sample |  | supporting |  | 1 | 3.0 |  |  |  |  | Table 9, col Mean, row Anxiety |
| T1 | T1 | C | Educational emotion dimensions (frequency and intensity) | full sample |  | supporting |  | 2 | 1.5 |  |  |  |  | Table 9, col Mean, row Confusion |
| T1 | T1 | C | Educational emotion dimensions (frequency and intensity) | full sample |  | supporting |  | 1 | 2.0 |  |  |  |  | Table 9, col Mean, row Curiosity |
| T1 | T1 | C | Educational emotion dimensions (frequency and intensity) | full sample |  | supporting |  | 2 | 1.5 |  |  |  |  | Table 9, col Mean, row Engagement |
| T1 | T1 | C | Educational emotion dimensions (frequency and intensity) | full sample |  | supporting |  | 14 | 2.0 |  |  |  |  | Table 9, col Mean, row Frustration |
| T1 | T1 | C | Educational emotion dimensions (frequency and intensity) | full sample |  | supporting |  | 3 | 2.0 |  |  |  |  | Table 9, col Mean, row Insight |
| T1 | C |  | Educational emotion dimensions (frequency and intensity) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 9, col Mean, row Satisfaction |
| T1 | T1 | C | Educational emotion dimensions (frequency and intensity) | full sample |  | main | ✓ | 28 | 2.36 |  |  |  |  | Table 9, col Mean, row Satisfaction |
| T1 | T1 | C | Educational emotion dimensions (frequency and intensity) | full sample |  | supporting |  | 1 | 2.0 |  |  |  |  | Table 9, col Mean, row Self_Regulation |
| T1 | T1 | C | Educational emotion dimensions (frequency and intensity) | full sample |  | supporting |  | 1 | 1.0 |  |  |  |  | Table 9, col Mean, row So cial_Sensitivity |
| T1 | T1 | C | Educational emotion dimensions (frequency and intensity) | full sample |  | supporting |  | 2 | 2.5 |  |  |  |  | Table 9, col Mean, row T rust |

### Checks: 32 failing, 40 warnings

- **fail** `study.period_end_year` number_not_in_quote: period_end_year = 2026 does not appear in its quote
- **fail** `tasks[0].results[1].effect:p_value` number_not_in_quote: p_value = 2.87e-11 does not appear in its quote
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 0.822 does not appear in its quote
- **fail** `tasks[0].results[3].stats:sd` number_not_in_quote: sd = 0.113 does not appear in its quote
- **fail** `tasks[0].results[5].effect:p_value` number_not_in_quote: p_value = 4.31e-12 does not appear in its quote
- **fail** `tasks[0].results[7].stats:mean` number_not_in_quote: mean = 0.802 does not appear in its quote
- **fail** `tasks[0].results[7].stats:sd` number_not_in_quote: sd = 0.11 does not appear in its quote
- **fail** `tasks[0].results[9].effect:p_value` number_not_in_quote: p_value = 3.82e-14 does not appear in its quote
- **fail** `tasks[0].results[11].stats:mean` number_not_in_quote: mean = 0.764 does not appear in its quote
- **fail** `tasks[0].results[11].stats:sd` number_not_in_quote: sd = 0.106 does not appear in its quote
- **fail** `tasks[0].results[13].effect:p_value` number_not_in_quote: p_value = 2.26e-13 does not appear in its quote
- **fail** `tasks[0].results[15].stats:sd` number_not_in_quote: sd = 0.107 does not appear in its quote
- **fail** `tasks[0].results[17].effect:p_value` number_not_in_quote: p_value = 7.46e-26 does not appear in its quote
- **fail** `tasks[0].results[19].stats:sd` number_not_in_quote: sd = 0.088 does not appear in its quote
- **fail** `tasks[0].results[21].stats:sd` number_not_in_quote: sd = 0.75 does not appear in its quote
- **fail** `tasks[0].results[23].stats:sd` number_not_in_quote: sd = 0.79 does not appear in its quote
- **fail** `tasks[0].results[25].stats:sd` number_not_in_quote: sd = 0.77 does not appear in its quote
- **fail** `tasks[0].results[27].stats:sd` number_not_in_quote: sd = 0.8 does not appear in its quote
- **fail** `tasks[0].results[29].stats:sd` number_not_in_quote: sd = 0.73 does not appear in its quote
- **fail** `tasks[0].results[31].stats:sd` number_not_in_quote: sd = 0.78 does not appear in its quote
- **fail** `tasks[0].results[33].stats:sd` number_not_in_quote: sd = 0.77 does not appear in its quote
- **fail** `tasks[0].results[35].stats:sd` number_not_in_quote: sd = 0.81 does not appear in its quote
- **fail** `tasks[0].results[37].stats:sd` number_not_in_quote: sd = 0.76 does not appear in its quote
- **fail** `tasks[0].results[39].stats:sd` number_not_in_quote: sd = 0.87 does not appear in its quote
- **fail** `tasks[0].results[41].stats:sd` number_not_in_quote: sd = 0.79 does not appear in its quote
- **fail** `tasks[0].results[43].stats:sd` number_not_in_quote: sd = 1.16 does not appear in its quote
- **fail** `tasks[0].results[45].stats:sd` number_not_in_quote: sd = 0.87 does not appear in its quote
- **fail** `tasks[0].results[47].stats:sd` number_not_in_quote: sd = 0.78 does not appear in its quote
- **fail** `tasks[0].results[49].stats:sd` number_not_in_quote: sd = 0.81 does not appear in its quote
- **fail** `tasks[0].results[51].stats:sd` number_not_in_quote: sd = 0.84 does not appear in its quote
- **fail** `tasks[0].results[53].stats:sd` number_not_in_quote: sd = 0.81 does not appear in its quote
- **fail** `tasks[0].results[55].stats:sd` number_not_in_quote: sd = 0.78 does not appear in its quote
- **warn** `tasks[0].results[56].stats:n` number_on_page_not_in_quote: n = 2 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].stats:n` number_on_page_not_in_quote: n = 1 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].stats:n` number_on_page_not_in_quote: n = 2 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].stats:n` number_on_page_not_in_quote: n = 1 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].stats:n` number_on_page_not_in_quote: n = 2 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].stats:n` number_on_page_not_in_quote: n = 14 is on the cited page but not in the quote
- **warn** `tasks[0].results[62].stats:n` number_on_page_not_in_quote: n = 3 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].stats:n` number_on_page_not_in_quote: n = 28 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].stats:n` number_on_page_not_in_quote: n = 1 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].stats:n` number_on_page_not_in_quote: n = 2 is on the cited page but not in the quote
- **warn** `estimates[est_SYN_d]` number_not_in_source_row: p_value = 2.87e-11 is not in the cited row “Syntactic” nor its SE row
- **warn** `estimates[est_SYN_d]` number_not_in_source_row: mean_ref = 0.747 is not in the cited row “Syntactic” nor its SE row
- **warn** `estimates[est_SYN_r]` number_not_in_source_row: mean_ref = 0.747 is not in the cited row “Syntactic” nor its SE row
- **warn** `estimates[est_SEM_d]` number_not_in_source_row: p_value = 4.31e-12 is not in the cited row “Semantic” nor its SE row
- **warn** `estimates[est_SEM_d]` number_not_in_source_row: mean_ref = 0.724 is not in the cited row “Semantic” nor its SE row
- **warn** `estimates[est_SEM_r]` number_not_in_source_row: mean_ref = 0.724 is not in the cited row “Semantic” nor its SE row
- **warn** `estimates[est_PRA_d]` number_not_in_source_row: p_value = 3.82e-14 is not in the cited row “Pragmatic” nor its SE row
- **warn** `estimates[est_PRA_d]` number_not_in_source_row: mean_ref = 0.672 is not in the cited row “Pragmatic” nor its SE row
- **warn** `estimates[est_PRA_r]` number_not_in_source_row: mean_ref = 0.672 is not in the cited row “Pragmatic” nor its SE row
- **warn** `estimates[est_INV_d]` number_not_in_source_row: p_value = 2.26e-13 is not in the cited row “INVEST” nor its SE row
- **warn** `estimates[est_INV_d]` number_not_in_source_row: mean_ref = 0.685 is not in the cited row “INVEST” nor its SE row
- **warn** `estimates[est_INV_r]` number_not_in_source_row: mean_ref = 0.685 is not in the cited row “INVEST” nor its SE row
- **warn** `estimates[est_STK_d]` number_not_in_source_row: p_value = 7.46e-26 is not in the cited row “Stakeholder” nor its SE row
- **warn** `estimates[est_STK_d]` number_not_in_source_row: mean_ref = 0.748 is not in the cited row “Stakeholder” nor its SE row
- **warn** `estimates[est_STK_r]` number_not_in_source_row: mean_ref = 0.748 is not in the cited row “Stakeholder” nor its SE row
- **warn** `exhibits[Table 5].panels[0].header[1]` exhibit_column_unreferenced: column “Mean±SD (Manual)” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[2]` exhibit_column_unreferenced: column “Mean±SD (LLMs)” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[3]` exhibit_column_unreferenced: column “Min-Max (Manual)” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[4]` exhibit_column_unreferenced: column “Min-Max (LLMs)” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[4]` exhibit_column_unreferenced: column “Sig (Yes/No)” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 7].panels[0].header[2]` exhibit_column_unreferenced: column “SD” of Table 7 is never cited although the panel is in use
- **warn** `exhibits[Table 7].panels[0].header[3]` exhibit_column_unreferenced: column “Interpretation” of Table 7 is never cited although the panel is in use
- **warn** `exhibits[Table 9].panels[0].header[2]` exhibit_column_unreferenced: column “Median” of Table 9 is never cited although the panel is in use
- **warn** `exhibits[Table 9].panels[0].header[3]` exhibit_column_unreferenced: column “Count” of Table 9 is never cited although the panel is in use
- **warn** `exhibits[Table 9].panels[0].header[4]` exhibit_column_unreferenced: column “Min” of Table 9 is never cited although the panel is in use
- **warn** `exhibits[Table 9].panels[0].header[5]` exhibit_column_unreferenced: column “Max” of Table 9 is never cited although the panel is in use
- **warn** `exhibits[Table 9].panels[0].header[7]` exhibit_column_unreferenced: column “Pair Count” of Table 9 is never cited although the panel is in use
- **warn** `estimates[est_EMO_DIM_eng]` duplicate_estimate: same numbers as est_EMO_DIM_conf under estimand E_EMO_DIM
- **warn** `estimates[est_EMO_DIM_self]` duplicate_estimate: same numbers as est_EMO_DIM_cur under estimand E_EMO_DIM
- **warn** `estimates[est_EMO_DIM_trust]` duplicate_estimate: same numbers as est_EMO_DIM_adop under estimand E_EMO_DIM

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 25 of 25
- estimands: 25 in both runs, 0 only here, 0 only in r2
- estimates: 44 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 34 agree, 0 settled by a majority (uncertainty marker), 0 unsettled (for a coder)
