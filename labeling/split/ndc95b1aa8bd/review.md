# Split extraction, a trial — Opening the Analogical Portal to Explainability: Can Analogies Help Laypeople in AI-assisted Decision Making? (ndc95b1aa8bd)

Four passes run 2026-12-03 05:35 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 195,514 input and 108,561 output tokens, about $1.69. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Skin cancer detection task | Participants decided whether 14 images of pigmented skin lesions were malignant or benign. In the first stage, they made a decision without AI. In the second stage, they received AI advice with or without different types of explanations and could alter their decision. A post-task questionnaire assessed the learning effect (F1 of learned concepts), which is not listed as an outcome here. | 280 crowd workers from Prolific | p. 19 ✓ “In this task, given an image of a pigmented skin lesion, users are asked to decide whether the shown image depicts a ‘ malignant’ or ‘benign’ skin lesion.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | Control | AI advice without any additional explanation. | Crowd workers from Prolific | 55 | p. 26 ✓ “Participants were distributed in a balanced fashion over the four experimental conditions as follows: 55 (Control), 55 (Concept), 55 (Concept-Imp), 53 (Analogy), 62 (Analogy-OD).” | p. 21 ✓ “Control: no additional explanation.” |
| T1 | T1 |  |  | Concept | AI advice with concept-based explanation from post-hoc Concept Bottleneck Models. | Crowd workers from Prolific | 55 | p. 26 ✓ “Participants were distributed in a balanced fashion over the four experimental conditions as follows: 55 (Control), 55 (Concept), 55 (Concept-Imp), 53 (Analogy), 62 (Analogy-OD).” | p. 21 ✓ “Concept: concept-based explanation from post-hoc Concept Bottleneck Models (Yuksekgonul et al., 2023), similar to ExAID” |
| T2 | T1 |  |  | Concept-Imp | AI advice with details about how important each concept is. | Crowd workers from Prolific | 55 | p. 26 ✓ “Participants were distributed in a balanced fashion over the four experimental conditions as follows: 55 (Control), 55 (Concept), 55 (Concept-Imp), 53 (Analogy), 62 (Analogy-OD).” | p. 21 ✓ “Concept-Imp: we provide more details about how important each concept is, which is the target domain in our proposed analogy-based explanations” |
| T3 | T1 |  |  | Analogy | AI advice with an analogy-based explanation for each concept. | Crowd workers from Prolific | 53 | p. 26 ✓ “Participants were distributed in a balanced fashion over the four experimental conditions as follows: 55 (Control), 55 (Concept), 55 (Concept-Imp), 53 (Analogy), 62 (Analogy-OD).” | p. 21 ✓ “Analogy: analogy-based explanation for each concept (see Table 6).” |
| T4 | T1 |  |  | Analogy-OD | AI advice with analogies provided on demand when the user clicks 'Clarify'. | Crowd workers from Prolific | 62 | p. 26 ✓ “Participants were distributed in a balanced fashion over the four experimental conditions as follows: 55 (Control), 55 (Concept), 55 (Concept-Imp), 53 (Analogy), 62 (Analogy-OD).” | p. 21 ✓ “Analogy-OD: We show the same explanations as the Concept-Imp condition. When users require further clarification and indicate this by clicking the Clarify button, we provide an analogy on demand.” |
| C2 | T1 | yes | no_ai_prior | Initial decision | Participants worked on the task without any extra information. | Crowd workers from Prolific | 280 | p. 24 ✓ “The resulting sample of 280 participants had an average age of 37” | p. 25 ✓ “In the first stage, participants worked on the task without any extra information (one example shown in Figure 8).” |
| T5 | T1 |  |  | Final decision | Participants received AI advice and could alter their decision (pooled across all conditions). | Crowd workers from Prolific | 280 | p. 24 ✓ “The resulting sample of 280 participants had an average age of 37” | p. 25 ✓ “In the second stage, AI advice and explanations were provided, and participants had a chance to alter their decision” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Accuracy | Rate | up | performance | pass_rate | productivity_quality | worker | Participant's accuracy on the 14 skin cancer detection tasks after receiving AI advice. | p. 26 ✓ “we calculated the accuracy and confidence based on all valid participants.” |
| O2 | Agreement Fraction | Fraction | neutral | behaviour |  | adoption_usage | worker | The fraction of decisions where the participant's final decision agreed with the AI's advice. | p. 26 ✓ “The agreement fraction was found to be 0.79 (SD = 0.16) while the switch fraction was 0.57 (SD = 0.30).” |
| O3 | Switch Fraction | Fraction | neutral | behaviour |  | adoption_usage | worker | The fraction of decisions where the participant changed their decision after seeing the AI's advice. | p. 22 ✓ “To analyze the impact of analogy-based explanations on user reliance, we adopted the Switch Fraction metrics as reliance measures” |
| O4 | Accuracy-wid | Rate | up | performance | pass_rate | productivity_quality | worker | Accuracy on tasks where the participant initially disagreed with the AI advice. | p. 22 ✓ “To provide an overview of participants’ performance under initial disagreement, we considered Accuracy-wid (i.e., accuracy with initial disagreement).” |
| O5 | Relative positive AI reliance (RAIR) | Rate | up | behaviour |  | adoption_usage | worker | A metric of appropriate adoption of AI advice. | p. 22 ✓ “we followed Max et al. (Schemmer et al., 2022) to adopt Relative positive AI reliance (RAIR) and Relative positive self-reliance (RSR) metrics.” |
| O6 | Relative positive self-reliance (RSR) | Rate | up | behaviour |  | adoption_usage | worker | A metric of appropriate insistence on one's own decision. | p. 22 ✓ “The two measures assessed users’ appropriate reliance from two dimensions (i.e., appropriate adoption of AI advice and insistence on their own decision)” |
| O7 | Cognitive Load - Avg | Score | down | subjective |  | secondary_outcome | worker | Average score on the NASA-TLX questionnaire (-7 to 7 scale). | p. 22 ✓ “To analyze the impact of analogy-based explanations on cognitive load (H3), we adopted NASA-TLX questionnaire” |
| O8 | Cognitive Load - Mental Demand | Score | down | subjective |  | secondary_outcome | worker | Mental demand subscale on the NASA-TLX questionnaire (-7 to 7 scale). | p. 29 ✓ “For both average cognitive load and mental demand, Control < Concept, Analogy, Concept-Imp, Analogy-OD.” |
| O9 | Cognitive Load - Physical Demand | Score | down | subjective |  | secondary_outcome | worker | Physical demand subscale on the NASA-TLX questionnaire (-7 to 7 scale). | p. 23 ✓ “Physical Demand Likert -7: very low, 7: very high” |
| O10 | Cognitive Load - Temporal Demand | Score | down | subjective |  | secondary_outcome | worker | Temporal demand subscale on the NASA-TLX questionnaire (-7 to 7 scale). | p. 23 ✓ “Temporal Demand Likert -7: very low, 7: very high” |
| O11 | Cognitive Load - Performance | Score | down | subjective |  | secondary_outcome | worker | Performance subscale on the NASA-TLX questionnaire (-7 to 7 scale). | p. 23 ✓ “Performance Likert -7: Perfect, 7: Failure” |
| O12 | Cognitive Load - Effort | Score | down | subjective |  | secondary_outcome | worker | Effort subscale on the NASA-TLX questionnaire (-7 to 7 scale). | p. 23 ✓ “Effort Likert -7: very low, 7: very high” |
| O13 | Cognitive Load - Frustration | Score | down | subjective |  | secondary_outcome | worker | Frustration subscale on the NASA-TLX questionnaire (-7 to 7 scale). | p. 23 ✓ “Frustration Likert -7: very low, 7: very high” |
| O14 | Time of decision making | Seconds | down | performance | duration | productivity_time | worker | The average time spent on each decision task. | p. 22 ✓ “For the analysis of decision making efficiency (H4), we measured the average time spent on each decision task, which is measured in seconds.” |
| O15 | Trust - TiA-R/C | Score | up | subjective |  | secondary_outcome | worker | Reliability/Competence subscale of the Trust in Automation questionnaire. | p. 23 ✓ “We included six subscales from the TiA questionnaire: Reliability/Competence (TiA-R/C)” |
| O16 | Trust - TiA-U/P | Score | up | subjective |  | secondary_outcome | worker | Understanding/Predictability subscale of the Trust in Automation questionnaire. | p. 23 ✓ “Understanding/Predictability (TiA-U/P), Propensity to Trust (TiA-PtT)” |
| O17 | Trust - TiA-IoD | Score | up | subjective |  | secondary_outcome | worker | Intention of Developers subscale of the Trust in Automation questionnaire. | p. 23 ✓ “Familiarity (TiA-Familiarity), Intention of Developers (TiA-IoD)” |
| O18 | Trust - TiA-Trust | Score | up | subjective |  | secondary_outcome | worker | Trust in Automation subscale of the Trust in Automation questionnaire. | p. 23 ✓ “and Trust in Automation (TiA-Trust).” |
| O19 | Confidence | Score | up | subjective |  | secondary_outcome | worker | Participant's confidence in their decision on a 5-point Likert scale. | p. 23 ✓ “we collected responses from participants regarding their perceived user experience... and confidence (“How confident are you with your decision? ”) on 5-point Likert-scales” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Concept versus Control on Accuracy. | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E2 | T1 | T2 vs C | O1 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Concept-Imp versus Control on Accuracy. | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E3 | T1 | T3 vs C | O1 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Analogy versus Control on Accuracy. | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E4 | T1 | T4 vs C | O1 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Analogy-OD versus Control on Accuracy. | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E5 | T1 | T1 vs C | O2 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Concept versus Control on Agreement Fraction. | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E6 | T1 | T2 vs C | O2 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Concept-Imp versus Control on Agreement Fraction. | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E7 | T1 | T3 vs C | O2 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Analogy versus Control on Agreement Fraction. | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E8 | T1 | T4 vs C | O2 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Analogy-OD versus Control on Agreement Fraction. | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E9 | T1 | T1 vs C | O3 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Concept versus Control on Switch Fraction. | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E10 | T1 | T2 vs C | O3 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Concept-Imp versus Control on Switch Fraction. | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E11 | T1 | T3 vs C | O3 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Analogy versus Control on Switch Fraction. | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E12 | T1 | T4 vs C | O3 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Analogy-OD versus Control on Switch Fraction. | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E13 | T1 | T1 vs C | O4 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Concept versus Control on Accuracy-wid. | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E14 | T1 | T2 vs C | O4 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Concept-Imp versus Control on Accuracy-wid. | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E15 | T1 | T3 vs C | O4 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Analogy versus Control on Accuracy-wid. | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E16 | T1 | T4 vs C | O4 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Analogy-OD versus Control on Accuracy-wid. | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E17 | T1 | T1 vs C | O5 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Concept versus Control on Relative positive AI reliance (RAIR). | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E18 | T1 | T2 vs C | O5 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Concept-Imp versus Control on Relative positive AI reliance (RAIR). | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E19 | T1 | T3 vs C | O5 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Analogy versus Control on Relative positive AI reliance (RAIR). | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E20 | T1 | T4 vs C | O5 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Analogy-OD versus Control on Relative positive AI reliance (RAIR). | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E21 | T1 | T1 vs C | O6 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Concept versus Control on Relative positive self-reliance (RSR). | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E22 | T1 | T2 vs C | O6 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Concept-Imp versus Control on Relative positive self-reliance (RSR). | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E23 | T1 | T3 vs C | O6 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Analogy versus Control on Relative positive self-reliance (RSR). | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E24 | T1 | T4 vs C | O6 | full sample |  | ai_variant |  | Table 9 | In Skin cancer detection task, Analogy-OD versus Control on Relative positive self-reliance (RSR). | p. 28 ✓ “Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions.” |
| E25 | T1 | T1 vs C | O7 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Concept versus Control on Cognitive Load - Avg. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E26 | T1 | T2 vs C | O7 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Concept-Imp versus Control on Cognitive Load - Avg. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E27 | T1 | T3 vs C | O7 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Analogy versus Control on Cognitive Load - Avg. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E28 | T1 | T4 vs C | O7 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Analogy-OD versus Control on Cognitive Load - Avg. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E29 | T1 | T1 vs C | O8 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Concept versus Control on Cognitive Load - Mental Demand. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E30 | T1 | T2 vs C | O8 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Concept-Imp versus Control on Cognitive Load - Mental Demand. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E31 | T1 | T3 vs C | O8 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Analogy versus Control on Cognitive Load - Mental Demand. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E32 | T1 | T4 vs C | O8 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Analogy-OD versus Control on Cognitive Load - Mental Demand. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E33 | T1 | T1 vs C | O9 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Concept versus Control on Cognitive Load - Physical Demand. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E34 | T1 | T2 vs C | O9 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Concept-Imp versus Control on Cognitive Load - Physical Demand. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E35 | T1 | T3 vs C | O9 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Analogy versus Control on Cognitive Load - Physical Demand. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E36 | T1 | T4 vs C | O9 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Analogy-OD versus Control on Cognitive Load - Physical Demand. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E37 | T1 | T1 vs C | O10 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Concept versus Control on Cognitive Load - Temporal Demand. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E38 | T1 | T2 vs C | O10 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Concept-Imp versus Control on Cognitive Load - Temporal Demand. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E39 | T1 | T3 vs C | O10 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Analogy versus Control on Cognitive Load - Temporal Demand. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E40 | T1 | T4 vs C | O10 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Analogy-OD versus Control on Cognitive Load - Temporal Demand. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E41 | T1 | T1 vs C | O11 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Concept versus Control on Cognitive Load - Performance. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E42 | T1 | T2 vs C | O11 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Concept-Imp versus Control on Cognitive Load - Performance. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E43 | T1 | T3 vs C | O11 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Analogy versus Control on Cognitive Load - Performance. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E44 | T1 | T4 vs C | O11 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Analogy-OD versus Control on Cognitive Load - Performance. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E45 | T1 | T1 vs C | O12 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Concept versus Control on Cognitive Load - Effort. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E46 | T1 | T2 vs C | O12 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Concept-Imp versus Control on Cognitive Load - Effort. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E47 | T1 | T3 vs C | O12 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Analogy versus Control on Cognitive Load - Effort. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E48 | T1 | T4 vs C | O12 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Analogy-OD versus Control on Cognitive Load - Effort. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E49 | T1 | T1 vs C | O13 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Concept versus Control on Cognitive Load - Frustration. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E50 | T1 | T2 vs C | O13 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Concept-Imp versus Control on Cognitive Load - Frustration. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E51 | T1 | T3 vs C | O13 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Analogy versus Control on Cognitive Load - Frustration. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E52 | T1 | T4 vs C | O13 | full sample |  | ai_variant |  | Table 10 | In Skin cancer detection task, Analogy-OD versus Control on Cognitive Load - Frustration. | p. 29 ✓ “ANOV A test results for user cognitive load across five conditions.” |
| E53 | T1 | T1 vs C | O14 | full sample |  | ai_variant |  | Table 11 | In Skin cancer detection task, Concept versus Control on Time of decision making. | p. 29 ✓ “we compared the average time per correct/wrong decision. The post-hoc Mann-Whitney test results are still consistent with the overall decision making efficiency” |
| E54 | T1 | T2 vs C | O14 | full sample |  | ai_variant |  | Table 11 | In Skin cancer detection task, Concept-Imp versus Control on Time of decision making. | p. 29 ✓ “we compared the average time per correct/wrong decision. The post-hoc Mann-Whitney test results are still consistent with the overall decision making efficiency” |
| E55 | T1 | T3 vs C | O14 | full sample |  | ai_variant |  | Table 11 | In Skin cancer detection task, Analogy versus Control on Time of decision making. | p. 29 ✓ “we compared the average time per correct/wrong decision. The post-hoc Mann-Whitney test results are still consistent with the overall decision making efficiency” |
| E56 | T1 | T4 vs C | O14 | full sample |  | ai_variant |  | Table 11 | In Skin cancer detection task, Analogy-OD versus Control on Time of decision making. | p. 29 ✓ “we compared the average time per correct/wrong decision. The post-hoc Mann-Whitney test results are still consistent with the overall decision making efficiency” |
| E57 | T1 | T1 vs C | O15 | full sample |  | ai_variant |  | Table 12 | In Skin cancer detection task, Concept versus Control on Trust - TiA-R/C. | p. 30 ✓ “ANCOV A test results corresponding to user trust across experimental conditions.” |
| E58 | T1 | T2 vs C | O15 | full sample |  | ai_variant |  | Table 12 | In Skin cancer detection task, Concept-Imp versus Control on Trust - TiA-R/C. | p. 30 ✓ “ANCOV A test results corresponding to user trust across experimental conditions.” |
| E59 | T1 | T3 vs C | O15 | full sample |  | ai_variant |  | Table 12 | In Skin cancer detection task, Analogy versus Control on Trust - TiA-R/C. | p. 30 ✓ “ANCOV A test results corresponding to user trust across experimental conditions.” |
| E60 | T1 | T4 vs C | O15 | full sample |  | ai_variant |  | Table 12 | In Skin cancer detection task, Analogy-OD versus Control on Trust - TiA-R/C. | p. 30 ✓ “ANCOV A test results corresponding to user trust across experimental conditions.” |
| E61 | T1 | T1 vs C | O16 | full sample |  | ai_variant |  | Table 12 | In Skin cancer detection task, Concept versus Control on Trust - TiA-U/P. | p. 30 ✓ “ANCOV A test results corresponding to user trust across experimental conditions.” |
| E62 | T1 | T2 vs C | O16 | full sample |  | ai_variant |  | Table 12 | In Skin cancer detection task, Concept-Imp versus Control on Trust - TiA-U/P. | p. 30 ✓ “ANCOV A test results corresponding to user trust across experimental conditions.” |
| E63 | T1 | T3 vs C | O16 | full sample |  | ai_variant |  | Table 12 | In Skin cancer detection task, Analogy versus Control on Trust - TiA-U/P. | p. 30 ✓ “ANCOV A test results corresponding to user trust across experimental conditions.” |
| E64 | T1 | T4 vs C | O16 | full sample |  | ai_variant |  | Table 12 | In Skin cancer detection task, Analogy-OD versus Control on Trust - TiA-U/P. | p. 30 ✓ “ANCOV A test results corresponding to user trust across experimental conditions.” |
| E65 | T1 | T1 vs C | O17 | full sample |  | ai_variant |  | Table 12 | In Skin cancer detection task, Concept versus Control on Trust - TiA-IoD. | p. 30 ✓ “ANCOV A test results corresponding to user trust across experimental conditions.” |
| E66 | T1 | T2 vs C | O17 | full sample |  | ai_variant |  | Table 12 | In Skin cancer detection task, Concept-Imp versus Control on Trust - TiA-IoD. | p. 30 ✓ “ANCOV A test results corresponding to user trust across experimental conditions.” |
| E67 | T1 | T3 vs C | O17 | full sample |  | ai_variant |  | Table 12 | In Skin cancer detection task, Analogy versus Control on Trust - TiA-IoD. | p. 30 ✓ “ANCOV A test results corresponding to user trust across experimental conditions.” |
| E68 | T1 | T4 vs C | O17 | full sample |  | ai_variant |  | Table 12 | In Skin cancer detection task, Analogy-OD versus Control on Trust - TiA-IoD. | p. 30 ✓ “ANCOV A test results corresponding to user trust across experimental conditions.” |
| E69 | T1 | T1 vs C | O18 | full sample |  | ai_variant |  | Table 12 | In Skin cancer detection task, Concept versus Control on Trust - TiA-Trust. | p. 30 ✓ “ANCOV A test results corresponding to user trust across experimental conditions.” |
| E70 | T1 | T2 vs C | O18 | full sample |  | ai_variant |  | Table 12 | In Skin cancer detection task, Concept-Imp versus Control on Trust - TiA-Trust. | p. 30 ✓ “ANCOV A test results corresponding to user trust across experimental conditions.” |
| E71 | T1 | T3 vs C | O18 | full sample |  | ai_variant |  | Table 12 | In Skin cancer detection task, Analogy versus Control on Trust - TiA-Trust. | p. 30 ✓ “ANCOV A test results corresponding to user trust across experimental conditions.” |
| E72 | T1 | T4 vs C | O18 | full sample |  | ai_variant |  | Table 12 | In Skin cancer detection task, Analogy-OD versus Control on Trust - TiA-Trust. | p. 30 ✓ “ANCOV A test results corresponding to user trust across experimental conditions.” |
| E73 | T1 | T5 vs C2 | O1 | full sample |  | pre_vs_post |  | Table 8 | In Skin cancer detection task, Final decision versus Initial decision on Accuracy. | p. 27 ✓ “Generally, the accuracy of participants increased after being exposed to correct AI advice and decreased after being exposed to wrong AI advice.” |
| E74 | T1 | T5 vs C2 | O19 | full sample |  | pre_vs_post |  | Table 8 | In Skin cancer detection task, Final decision versus Initial decision on Confidence. | p. 28 ✓ “Overall, participants showed higher confidence after being exposed to AI advice.” |

## b. The exhibits as printed

### Table 1 (p. 10) — Templates used in analogy generation with placeholders presented to the users (bold text in square brackets).

Cells found on the page: 0/0 (empty).

| Relevance | Template | Example |
|---|---|---|
| Positive Evidence | Definite Sign Of | Mayonnaise is definitely a sign of high calorie food. This is like a [trunk] is a definitely sign of [an animal being an elephant]. |
|  | Typically Associated with | Chocolate is typically associated with high calorie food, while rarely associated with low calorie food. This is like [printers] can typically be associated with [offices], but it’s also possible to associate[printers] with [homes]. |
| Inconclusive Evidence | Insufficient | Bread is not sufficient to indicate high calorie, as both high calorie food and low calorie food may contain it. This is similar to how we can find [chair] in both [a living room] and [a bedroom], you can’t determine which room it is by seeing a [chair]. |
|  | Irrelevant | A plate is irrelevant to indicate high calorie food. This is similar to to how [an arbitrary stone] is irrelevant for [recognising a continent]. |
| Negative Evidence | Seldom Found At | Carrots are seldom found in high calorie food. This is like [cats] can seldom be found in [water]. |
|  | Contradict With | A vegetable salad contradicts with high calorie food. This is similar to how one cannot find [water] in [electrical appliances]. |

### Table 2 (p. 13) — Structured dimensions used in qualitative assessment of analogy-based explanations.

Cells found on the page: 6/6 (table_cells).

| Category | Dimension | Questionnaire | Scale |
|---|---|---|---|
| Analogical Properties | Structural Correspondence | How well can you align the properties of the explanation concepts to the properties of the concepts in the target sentence? | 5-point Likert |
|  | Relational Similarity | How similar do you perceive the relationship between concepts in the explanation and the relationship between concepts in the target sentence? | 5-point Likert |
|  | Transferability | How well can the explanation be used in other contexts? | 5-point Likert |
|  | Helpfulness | How helpful is this explanation for you to understand the target sentence? | 5-point Likert |
| Utility | Familiarity | How familiar are you with the concepts in the explanation? | 5-point Likert |
|  | Simplicity | Do you think the explanation is simple enough for others to understand? | 5-point Likert |
|  | Misunderstanding | Do you think this explanation lead to more than single interpretation? | {Yes, No} |
|  | Syntactic Correctness | Whether the analogy sentence is syntactically correct? | {Yes, No} |
|  | Factual Correctness | Whether it describes a fact about real world? Can we switch it to make it factual? (switch concept A and concept B in template) | {Yes w/o switch, Yes & switch, No} |

### Table 3 (p. 14) — Evaluation of the following analogy by 5 experts illustrating disagreement – “ Lemon is seldom found in high calorie food. This is similar to how having hair is irrelevant for recognising a human. ”

Cells found on the page: 30/30 (table_cells).

| Dimension | E1 | E2 | E3 | E4 | E5 |
|---|---|---|---|---|---|
| Structural Correspondence | 4 | 3 | 5 | 1 | 2 |
| Relational Similarity | 1 | 1 | 5 | 1 | 3 |
| Familiarity | 4 | 5 | 5 | 5 | 2 |
| Helpfulness | 1 | 5 | 5 | 1 | 2 |
| Transferability | 4 | 5 | 5 | 1 | 2 |
| Simplicity | 3 | 5 | 5 | 2 | 3 |

### Table 4 (p. 15) — Examples of analogies generated for the different scale items of each dimension of the qualitative analysis.

Cells found on the page: 18/18 (table_cells).

| Dimension | Label | Example |
|---|---|---|
| Structural Correspondence | 1 | Chocolate and cream contradict with low calorie food. This is similar to how one cannot find tsumanis in uk. |
|  | 3 | Nuts is insufficient to indicate high calorie. This is similar to how we can find hairdryer in both hotel and hairdresser, you can’t determine where it is if you see hairdryer. |
|  | 5 | A medical monitor is a definite sign of hospital room. This is like an echocardiogram is definitely a sign of pulse oximeter. |
| Relational Similarity | 1 | Nuts are seldom found in high calorie food. This is similar to how one cannot find fire hydrants in boats. |
|  | 3 | Fireplace is not sufficient to indicate bedroom. This is similar to how we can find wig in both pantomime and courtroom, you can’t determine where it is if you see wig. |
|  | 5 | A medical monitor is a definite sign of hospital room. This is like doctor is definitely a sign of surgery. |
| Transferability | 1 | A fireplace is a definite sign of bedroom. This is like art is definitely a sign of human expression. |
|  | 3 | Beet and apple contradict with high calorie food. This is similar to how one cannot find toys in a clothes store. |
|  | 5 | Chocolate and ice cream is a definite sign of being high-calorie. This is like keyboard is definitely a sign of having a computer. |
| Helpfulness | 1 | Toothbrush and towel are insufficient to recognize a bathroom. This is similar to how we can find reading in both education and hobby. |
|  | 3 | Chocolate and cream are definitely a sign of high calorie food. This is like udders are definitely a sign of cow. |
|  | 5 | A fireplace can seldom be found in a bedroom. This is like dogs can seldom be found in a fishtank. |
| Familiarity | 1 | Chocolate and cream contradict with low calorie food. This is similar to how one cannot find bargains in harrods. |
|  | 3 | Chocolate and cream are seldom found in low calorie food. This is like roar can seldom be found in big animal. |
|  | 5 | Nuts is not sufficient to indicate high calorie food. This is similar to how we can find books in both libraries and schools, you can’t determine where it is if you see books. |
| Simplicity | 1 | Carrot is not sufficient to indicate high calorie. This is like diets can typically be associated with field of hay, but it’s also possible to associate diets with gemstones in a gold mine. |
|  | 3 | Table and chair is insufficient to indicate a conference room. This is like atmosphere can typically be associated with nitrogen, but it’s also possible to associate atmosphere with oxygen. |
|  | 5 | Chocolate and ice-cream are a definite sign of high-calorie. This is like duvet is definitely a sign of bed. |

### Table 5 (p. 20) — Descriptive statistics of the HAM10000 dataset and AI performance across the seven categories in the dataset.

Cells found on the page: 21/21 (table_cells).

| Category | Label | #Tasks | Error Rate | Selected Task |
|---|---|---|---|---|
| Benign keratosis-like lesions | benign | 220 | 9.1% | 1 correct, 1 wrong |
| Dermatofibroma | benign | 23 | 4.3% | 2 correct |
| Melanoma | malignant | 223 | 35.4% | 1 correct, 1 wrong |
| Vascular lesions | benign | 28 | 10.7% | 2 correct |
| Basal cell carcinoma | malignant | 103 | 28.2% | 1 correct, 1 wrong |
| Melanocytic nevi | benign | 1,341 | 2.9% | 1 correct, 1 wrong |
| Actinic keratoses | benign | 65 | 10.8% | 2 correct |

### Table 6 (p. 21) — Example of explanations in different conditions. In conditionAnalogy-OD, when the “clarify” button is clicked, the analogy is shown on another line for the sake of clarity.

Cells found on the page: 8/8 (table_cells).

| Condition | Explanation Type |
|---|---|
| Concept | absence of Streaks - type 1: strong evidence |
| Concept-Imp | Streaks - type 1 is definitely a sign of malignant. Thus, absence of Streaks - type 1 helps make prediction of benign. |
| Analogy | Streaks - type 1 is definitely a sign of malignant. Thus, absence of Streaks - type 1 helps make prediction of benign. This is like how a beak is a definite sign of a bird. |
| Analogy-OD | Streaks - type 1 is definitely a sign of malignant. Thus, absence of Streaks - type 1 helps make prediction of benign.Clarify |
| Concept | observation of Dots & Globules - type 1: moderate evidence |
| Concept-Imp | Dots & Globules - type 1 can typically be associated with benign. |
| Analogy | Dots & Globules - type 1 can typically be associated with benign. This is like fish can typically be associated with oceans, but it’s also possible to associate fish with rivers. |
| Analogy-OD | Dots & Globules - type 1 can typically be associated with benign.Clarify |

### Table 7 (p. 23) — The different variables considered in our experimental study. “DV” refers to the dependent variable. RAIR, RSR, and Accuracy-wid are indicators of appropriate reliance.

Cells found on the page: 29/29 (table_cells).

| Variable Type | Variable Name | Value Type | Value Scale |
|---|---|---|---|
| Learning Effect (DV) | F1 of malignant concepts | Continuous | [0.0, 1.0] |
|  | F1 of benign concepts | Continuous | [0.0, 1.0] |
| Performance (DV) | Accuracy | Continuous, Interval | [0.0, 1.0] |
|  | Accuracy-wid | Continuous | [0.0, 1.0] |
| Reliance (DV) | Agreement Fraction | Continuous, Interval | [0.0, 1.0] |
|  | Switch Fraction | Continuous | [0.0, 1.0] |
|  | RAIR | Continuous | [0.0, 1.0] |
|  | RSR | Continuous | [0.0, 1.0] |
| Trust (DV) | TiA-Reliability/Competence | Likert | 5-point, 1: poor, 5: very good |
|  | TiA-Understanding/Predictability | Likert | 5-point, 1: poor, 5: very good |
|  | TiA-Intention of Developers | Likert | 5-point, 1: poor, 5: very good |
|  | TiA-Trust in Automation | Likert | 5-point, 1:strong distrust, 5: strong trust |
| Cognitive Load (DV) | Mental Demand | Likert | -7: very low, 7: very high |
|  | Physical Demand | Likert | -7: very low, 7: very high |
|  | Temporal Demand | Likert | -7: very low, 7: very high |
|  | Performance | Likert | -7: Perfect, 7: Failure |
|  | Effort | Likert | -7: very low, 7: very high |
|  | Frustration | Likert | -7: very low, 7: very high |
| Efficiency (DV) | Time of decision making | Continuous | [0.0,+∞] (s) |
| Covariates | ATI | Likert | 6-point, 1: low, 6: high |
|  | TiA-Propensity to Trust | Likert | 5-point, 1: tend to distrust, 5: tend to trust |
|  | TiA-familiarity | Likert | 5-point, 1: unfamiliar, 5: familar |
|  | Medical diagnosis expertise | Likert | 5-point, 1: no expertise, 5: extensive expertise |
|  | Skin cancer expertise | Likert | 5-point, 1: no expertise, 5: extensive expertise |
| Other | Helpfulness of Explanation | Likert | 5-point, 1: unhelpful, 5: helpful |
|  | Helpfulness of Analogy | Likert | 5-point, 1: unhelpful, 5: helpful |
|  | Experience | Category | {Yes, No} |
|  | Confidence | Likert | 5-point, -2: unconfident, 2: confident |

### Table 8 (p. 27) — Accuracy, experience, and confidence for the 14 tasks used in our study. “Acc” and “Con” refer to accuracy and confidence. The subscript i and f refer to the initial and final decisions, respectively. “Experience ratio” refers to the ratio of participants who reported seeing similar skin lesions in their life.

Cells found on the page: 60/60 (table_cells).

| Task ID | Acci | Accf | Coni | Conf | Experience ratio | Ground Truth | AI correctness |
|---|---|---|---|---|---|---|---|
| ISIC-0033051 | 0.864 | 0.954 | 0.52 | 1.07 | 0.05 | malignant | ✓ |
| ISIC-0032013 | 0.857 | 0.950 | 0.21 | 0.91 | 0.14 | benign | ✓ |
| ISIC-0027107 | 0.657 | 0.889 | 0.00 | 0.60 | 0.07 | benign | ✓ |
| ISIC-0028763 | 0.632 | 0.864 | -0.01 | 0.57 | 0.09 | benign | ✓ |
| ISIC-0034271 | 0.557 | 0.832 | 0.01 | 0.57 | 0.09 | benign | ✓ |
| ISIC-0027665 | 0.554 | 0.818 | -0.06 | 0.34 | 0.10 | benign | ✓ |
| ISIC-0034155 | 0.443 | 0.793 | -0.04 | 0.48 | 0.04 | malignant | ✓ |
| ISIC-0033790 | 0.539 | 0.771 | 0.00 | 0.29 | 0.05 | benign | ✓ |
| ISIC-0028076 | 0.457 | 0.750 | -0.06 | 0.24 | 0.05 | benign | ✓ |
| ISIC-0032557 | 0.043 | 0.368 | 0.93 | 0.30 | 0.05 | benign | ✓ |
| ISIC-0029323 | 0.525 | 0.304 | -0.05 | 0.29 | 0.05 | malignant | × |
| ISIC-0032269 | 0.386 | 0.282 | 0.00 | 0.38 | 0.06 | malignant | × |
| ISIC-0024924 | 0.379 | 0.186 | 0.26 | 0.61 | 0.14 | benign | × |
| ISIC-0029260 | 0.311 | 0.100 | -0.03 | 0.71 | 0.04 | benign | × |

### Table 9 (p. 28) — Kruskal-Wallis H-test results for performance-based and reliance-based dependent variables across five conditions. † and †† indicate the effect of variable is significant at the level of 0.05 and 0.0125, respectively.

Cells found on the page: 42/42 (table_cells).

| Dependent Variables | Accuracy | Agreement Fraction | Switch Fraction | Accuracy-wid | RAIR | RSR |
|---|---|---|---|---|---|---|
| H | 2.18 | 11.03 | 8.42 | 15.81 | 12.77 | 6.16 |
| p | .703 | .026† | .078 | .003†† | .012†† | .187 |
| M(Control) | 0.63 | 0.83 | 0.55 | 0.50 | 0.53 | 0.32 |
| M(Concept) | 0.64 | 0.76 | 0.51 | 0.49 | 0.49 | 0.48 |
| M(Concept-Imp) | 0.65 | 0.83 | 0.67 | 0.65 | 0.70 | 0.35 |
| M(Analogy) | 0.62 | 0.77 | 0.55 | 0.51 | 0.54 | 0.39 |
| M(Analogy-OD) | 0.63 | 0.78 | 0.58 | 0.55 | 0.58 | 0.43 |

### Table 10 (p. 29) — ANOV A test results for user cognitive load across five conditions. “Avg” refers to the average cognitive load among six dimensions. † and †† indicate the effect of variable is significant at the level of 0.05 and 0.0125, respectively.

Cells found on the page: 49/49 (table_cells).

| Cognitive Load | Avg | Mental | Physical | Temporal | Performance | Effort | Frustration |
|---|---|---|---|---|---|---|---|
| F | 5.81 | 7.01 | 0.65 | 0.67 | 1.08 | 3.03 | 1.98 |
| p | .000†† | .000†† | .625 | .616 | .368 | .018† | .098 |
| M(Control) | -2.25 | -0.02 | -5.25 | -4.35 | -1.04 | 0.87 | -3.69 |
| M(Concept) | -1.42 | 2.05 | -4.45 | -4.33 | -1.11 | 1.85 | -2.53 |
| M(Concept-Imp) | -0.88 | 2.62 | -4.89 | -3.85 | -0.13 | 2.82 | -1.85 |
| M(Analogy) | -1.07 | 2.13 | -4.53 | -3.85 | -0.32 | 2.04 | -1.91 |
| M(Analogy-OD) | -0.98 | 2.95 | -4.68 | -4.32 | 0.11 | 2.35 | -2.31 |

### Table 11 (p. 29) — Time per decision (in seconds). The “Decision-level” is calculated by average on all decisions in each condition. The “Human-level” is calculated by the average of all humans in each condition.

Cells found on the page: 20/20 (table_cells).

| Correctness | Decision-level M ± SD (Correct) | Decision-level M ± SD (Wrong) | Human-level M ± SD (Correct) | Human-level M ± SD (Wrong) |
|---|---|---|---|---|
| Control | 34.19 ± 39.85 | 30 .92 ± 31.06 | 34.17 ± 23.71 | 30 .16 ± 21.31 |
| Concept | 37.90 ± 29.74 | 41 .35 ± 32.17 | 37.83 ± 14.82 | 41 .67 ± 19.00 |
| Concept-Imp | 39.86 ± 32.34 | 43 .25 ± 39.69 | 40.78 ± 16.18 | 41 .84 ± 20.46 |
| Analogy | 40.71 ± 35.37 | 41 .51 ± 31.49 | 40.84 ± 19.79 | 42 .78 ± 19.92 |
| Analogy-OD | 47.21 ± 59.91 | 46 .66 ± 51.51 | 46.99 ± 27.13 | 46 .63 ± 32.16 |

### Table 12 (p. 30) — ANCOV A test results corresponding to user trust across experimental conditions. † and †† indicate the effect of variable is significant at the level of 0.05 and 0.0125, respectively.

Cells found on the page: 60/60 (table_cells).

| Variables | TiA-R/C F | TiA-R/C p | TiA-R/C η2 | TiA-U/P F | TiA-U/P p | TiA-U/P η2 | TiA-IoD F | TiA-IoD p | TiA-IoD η2 | TiA-Trust F | TiA-Trust p | TiA-Trust η2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Experimental Condition | 1.02 | .397 | 0.01 | 0.45 | .769 | 0.01 | 4.47 | .002†† | 0.05 | 3.06 | .017† | 0.02 |
| Medical Expertise | 0.47 | .493 | 0.00 | 3.05 | .082 | 0.01 | 0.03 | .868 | 0.00 | 0.22 | .639 | 0.00 |
| Skin Cancer Expertise | 2.97 | .086 | 0.01 | 0.09 | .766 | 0.00 | 1.64 | .201 | 0.01 | 0.01 | .927 | 0.00 |
| ATI | 0.58 | .448 | 0.00 | 2.10 | .149 | 0.01 | 3.68 | .056 | 0.01 | 2.03 | .155 | 0.00 |
| TiA-Propensity to Trust | 182.14 | .000†† | 0.39 | 31.72 | .000†† | 0.10 | 35.53 | .000†† | 0.11 | 223.51 | .000†† | 0.44 |
| TiA-Familiarity | 1.58 | .210 | 0.00 | 0.22 | .641 | 0.00 | 0.52 | .471 | 0.00 | 3.35 | .068 | 0.01 |

### Table 13 (p. 31) — Resulting main themes from the thematic analysis of participants’ responses to the open questions pertaining to the decision criteria.

Cells found on the page: 9/9 (table_cells).

| Topic | Frequency | Participant Feedback |
|---|---|---|
| Picture | 91 | (1) I looked at the pictures and tried to match them with the descriptions for either malignant or benign. -Analogy-OD(2) based on the image content and my understanding of malignant features. -Control(3) by judging the photos. -Analogy |
| Examples | 77 | (1) Based on the examples shared and severity of the colours and depth of the shape. - Analogy(2) I looked at the image and referred back to the malignant and benign images and tried to think which it resembled. - Analogy |
| Explanations | 77 | Started off by remembering the concepts and applying them to the initial image. Then refining that based on the AI. Generally trusted the AI’s decisions more than my own. I weighed up the Positive and Negative evidence. - Analogy |
| Intuition | 68 | (1) I went entirely on instinct. If the image made me feel uncomfortable I labelled it malignant. Funnily enough most of the time my instincts were in agreement with the AI. -Control(2) how i thought it maybe should look if it was something bad. -Analogy |
| AI advice | 62 | (1) Applied the knowledge that I previously had and the information taught in this task; used AI to help if I was a bit confused and it was labeling the image. - Analogy-OD(2) Based on my intuition and recommendations from the AI system. -Analogy |

### Table 14 (p. 32) — Main reasons for perceived helpfulness of explanations.

Cells found on the page: 3/3 (table_cells).

| Opinion | Reason |
|---|---|
| explanations are “helpful” or “somewhat helpful” | (1) explanations enrich the context of decision making or help make decision - 32.4%; (2) explanations help improve the understanding of the AI system - 18.7% (3) explanations help confirm or validate their decision - 7.2% |
| explanations are “unhelpful” or “somewhat unhelpful” | (1) participants lack knowledge or expertise to interpret explanations - 41.9%; (2) participants failed to understand the explanations -16.3%; (3) explanations are difficult to apply -11.6% |
| Analogies are unhelpful | (1) participants failed to connect the source domain with the target domain - 22.9%; (2) participants think the analogies do not make sense - 18.6%; (3) participants think the concepts are not relevant - 14.3%; (4) participants fail to understand the analogies - 12.9%; (5) participants think the analogies are not necessary - 10%. |

### Table 15 (p. 33) — Summary of key findings in two studies.

Cells found on the page: 0/0 (empty).

| Study | Findings |
|---|---|
| Study I | The proposed qualitative dimensions were found to positively correlate with the perceived helpfulness of analogy-based explanations. |
|  | The expert evaluation results show that experts do not always agree on some qualitative dimensions (e.g., Structural Correspondence). |
| Study II | The analogy-based explanations fail to bring improved user understanding, which is assessed by the learning effect of the concepts. |
|  | Participants showed similar levels of performance across all conditions, participants showed better appropriate reliance in condition Concept. |
|  | Participants who received explanations indicated higher cognitive load. |
|  | Participants who received explanations spent significantly more time making decisions. |

### Figure 1 (p. 3) — Example of analogy-based explanation in prostate cancer detection. The medical image and the concept-level explanation are sourced from (Verhoef et al., 2019).



### Figure 2 (p. 9) — Example of tasks used to generate analogies.



### Figure 3 (p. 11) — Analogy generation main interface and workflow. (1) Participants select a template to describe the relevance level; (2) refer to examples and everyday domains as hints; and (3) fill in concepts in placeholders to generate analogy.



### Figure 4 (p. 16) — Stacked histogram illustrating the difference across the qualitative dimensions based on Factual Correctness. All dimensions were measured on a 5-point Likert scale.

Axes values indicating proportion/value.

| label | value |
|---|---|
| Value | 0.0 |
| Value | 0.2 |
| Value | 0.4 |
| Value | 0.6 |
| Value | 0.8 |
| Value | 1.0 |

Numbers found on the page: 6/6.

### Figure 5 (p. 17) — Box plot illustrating the distribution of the different dimensions considered in our study. All dimensions were measured on a 5-point Likert scale. For all dimensions, 1 indicates a poor quality while 5 indicates a good quality. M and SD represent mean and standard deviation respectively.

Means, standard deviations, and axis values for dimensions.

| label | value |
|---|---|
| Value | 1.0 |
| Value | 1.5 |
| Value | 2.0 |
| Value | 2.5 |
| Value | 3.0 |
| Value | 3.5 |
| Value | 4.0 |
| Value | 4.5 |
| Value | 5.0 |
| Structural Correspondence M | 2.66 |
| Structural Correspondence SD | 1.31 |
| Relational Similarity M | 3.01 |
| Relational Similarity SD | 1.44 |
| Familiarity M | 4.19 |
| Familiarity SD | 0.95 |
| Helpfulness M | 3.23 |
| Helpfulness SD | 1.42 |
| Transferability M | 3.52 |
| Transferability SD | 1.14 |
| Simplicity M | 4.11 |
| Simplicity SD | 0.99 |

Numbers found on the page: 21/21.

### Figure 6 (p. 19) — The overview of medical concepts shown to participants in Study II.



### Figure 7 (p. 24) — Illustration for the decision making setup.



### Figure 8 (p. 25) — Screenshot of the task interface in the first stage of decision making.



### Figure 9 (p. 26) — Screenshot of the task interface in the second stage of decision making for the Concept-Imp condition.



### Figure 10 (p. 27) — Distribution of perceived helpfulness of explanations and analogies.



### Numbers stated in the text

- p. 12 ✓ “In total, 600 analogy-based explanations were generated.” — Total number of generated analogies.
- p. 12 ✓ “In the main study, we recruited 50 crowd workers for the calorie task, and 50 crowd workers for the places task.” — Sample size for main study tasks.
- p. 12 ✓ “We compensated each worker with £1.35 ( i.e., 9 min × hourly salary £9).” — Worker compensation.
- p. 12 ✓ “For the purpose of this evaluation, we considered a subset of the analogies generated from 23 participants in the calorie task and 26 participants in the place task (we randomly sampled around half of the participants in our study).” — Subsample size for expert evaluation.
- p. 12 ✓ “In total, we consider 294 analogy-based explanations for evaluation.” — Total analogies evaluated by experts.
- p. 12 ✓ “Thus, each expert evaluated 82 different analogy-based explanations.” — Number of analogies evaluated per expert.
- p. 12 ✓ “On average, each expert spent 2.5 hours on this qualitative evaluation.” — Average time spent by experts on evaluation.
- p. 14 ✓ “As 7 analogy-based explanations are recognized as invalid (crowd workers generate the explanation with concepts via the same domain as target sentence), we calculated the Krippendorff’s α scores based on the valid 22 analogy-based explanations.” — Invalid and valid analogies for agreement score.
- p. 14 ✓ “The results are respectively 0.15 for Structural Correspondence, 0.17 for Relational Similarity, 0.22 for Factual Correctness, 0.64 for Syntactic Correctness, 0.35 for Misunderstanding, 0.03 for Familiarity, 0.14 for Helpfulness, 0.11 for Transferability, and 0.14 for Simplicity.” — Krippendorff's alpha scores for dimensions.
- p. 16 ✓ “Among the 294 generated analogy-based explanations, 255 (nearly 87%) were recognized as valid by all five experts.” — Number and percentage of valid analogies.
- p. 16 ✓ “Finally, we gathered 358 valid evaluation results for 410 samples (82 × 5, with 29 samples overlap for each).” — Number of valid evaluation results.
- p. 16 ✓ “For the identified relationship between concepts in generated analogy, crowd workers prefer to use “FoundAt” (175 times), “SignOf” (158 times), and “PartOf” (24 times).” — Frequency of used relationships.
- p. 16 ✓ “Among 358 valid evaluation results, 310 cases were found to be syntactically correct, 198 cases were factually correct without switching placeholder A and B, 49 cases are factually correct with switching (in total, 79.7% of explanations could be generated as factually correct).” — Counts of correct analogies by criteria.
- p. 16 ✓ “Meanwhile, only 53 cases were found to potentially lead to multiple interpretations.” — Cases with multiple interpretations.
- p. 17 ✓ “We found a significant positive correlation between all dimensions and Helpfulness: Structural Correspondence, r(247) = 0 .191, p = 0 .003; Relational Similarity, r(247) = 0 .374, p = 0 .000; Familiarity, r(247) = 0 .312, p = 0 .000; Transferability, r(247) = 0 .445, p = 0 .000; Simplicity, r(247) = 0 .467, p = 0 .000.” — Correlation between helpfulness and other dimensions.
- p. 17 ✓ “Among 410 annotations, 174 cases are generated from calorie level classification (CLC) task, while 236 cases are generated from scene classification (SC) task.” — Annotations by task.
- p. 17 ✓ “According to the results, 109 and 138 cases are identified as both valid and factually correct for CLC and SC tasks, respectively.” — Valid and factually correct cases by task.
- p. 17 ✓ “We found a significant difference ( α = 0 .05) on the assessed Relational Similarity (H(1) = 7 .54, p = 0.006) with a Kruskal-Wallis H-test.” — Difference in Relational Similarity between tasks.
- p. 20 ✓ “On average, the remaining 17 participants achieved an accuracy of 59.2% on 14 tasks, which is worse than the AI performance (71.4 %).” — Participant accuracy in pilot study.
- p. 20 ✓ “In our study, the accuracy of the AI system is 71.4% (10 / 14).” — AI system accuracy.
- p. 22 ✓ “In our study, we set ϵ1 = 0 .5, ϵ2 = 0 .1.” — Thresholds for concept evidence strength.
- p. 22 ✓ “In the second stage, we manually curated and selected the analogies reserved, which resulted in 37 valid analogies: “Definite Sign Of” (11), “Typically Associated With” (9), “Seldom Found At” (9), “Contradict With” (8).” — Count of curated analogies per template.
- p. 24 ✓ “We specified the default effect size f = 0 .25 (i.e., indicating a moderate effect), a significance threshold α = 0.0125 (i.e., 0.05 4 , due to testing multiple hypotheses), a statistical power of (1 − β) = 0 .8, and the consideration of 5 different experimental conditions.” — Power analysis parameters.
- p. 24 ✓ “This resulted in a required sample size of 265 participants.” — Required sample size.
- p. 24 ✓ “We thereby recruited 486 participants from the crowdsourcing platform Prolific 8, in order to accommodate potential exclusion.” — Initial recruited sample size.
- p. 24 ✓ “The resulting sample of 280 participants had an average age of 37 ( SD = 13 .0) and a gender distribution (51.4% female, 48.6% male).” — Final sample size and demographics.
- p. 26 ✓ “Participants were distributed in a balanced fashion over the four experimental conditions as follows: 55 (Control), 55 (Concept), 55 (Concept-Imp), 53 (Analogy), 62 (Analogy-OD).” — Participant distribution per condition.
- p. 26 ✓ “The covariates’ distribution is as follows:ATI (M = 3.87, SD = 0.87, 6-point Likert scale, and 1: low, 6: high ), Medical Diagnosis Expertise (M = 1 .47, SD = 0 .81, 5-point Likert scale, and 1: no expertise, 5: extensive expertise), Skin Cancer Expertise (M = 1.59, SD = 0 .81, 5-point Likert scale, and 1: no expertise, 5: extensive expertise ), TiA-Propensity to Trust (M = 2 .76, SD = 0 .57, 5-point Likert scale, 1: tend to distrust , 5: tend to trust ), TiA-Familiarity (M = 2.31, SD = 1.05, 5-point Likert scale, 1: unfamiliar, 5: familiar).” — Distribution of covariates.
- p. 26 ✓ “On average across all conditions, participants achieved an accuracy of 63.3% (SD = 0 .11), which is worse than the AI accuracy ( 71.4%).” — Overall participant accuracy versus AI accuracy.
- p. 26 ✓ “The agreement fraction was found to be 0.79 (SD = 0 .16) while the switch fraction was 0.57 (SD = 0 .30).” — Agreement and switch fractions.
- p. 27 ✓ “Overall, 61.8% participants reported positive attitudes towards the provided concept-based explanations.” — Percentage of participants with positive attitudes to explanations.
- p. 28 ✓ “Meanwhile, 39.1% participants in condition Analogy and Analogy-OD found that the provided analogies were helpful to some extent.” — Percentage of participants finding analogies helpful.
- p. 28 ✓ “The Kruskal-Wallis H-test results are: H(279) = 1 .79, p = 0 .616.” — Test results for F1 of learned concepts.
- p. 28 ✓ “The mean and std are: M ± SD(Concept) = 0 .55 ± 0.20; M ± SD(Concept-Imp) = 0 .58 ± 0.19; M ± SD(Analogy) = 0 .56 ± 0.21; M ± SD(Analogy-OD) = 0 .52 ± 0.22.” — Descriptive stats for F1 of learned concepts by condition.
- p. 29 ✓ “The results show a significant difference: H(279) = 23 .73, p = .000.” — Kruskal-Wallis H-test for task completion time.
- p. 29 ✓ “M ± SD(Control) = 462 ± 309; M ± SD(Concept) = 548 ± 210; M ± SD(Concept-Imp) = 575 ± 209; M ± SD(Analogy) = 574 ± 242; M ± SD(Analogy-OD) = 658 ± 341.” — Mean and standard deviation of time spent making decisions per condition.
- p. 30 ✓ “With Spearman rank-order test, we found that TiA-Propensity to Trust positively correlated with all trust measures: TiA-R/C, r(278) = .650, p = .000; TiA-U/P, r(278) = .344, p = .000; TiA-IoD, r(278) = .283, p = .000; TiA-Trust, r(278) = .677, p = .000.” — Correlations between propensity to trust and trust measures.
- p. 30 ✓ “Meanwhile, TiA-Propensity to Trust also showed significant positive correlation with performance and appropriate reliance measures: Agreement Fraction, r(278) = .227, p = .000; Switch Fraction, r(278) = .220, p = .000; RAIR, r(278) = .183, p = .002; RSR, r(278) = −.216, p = .000.” — Correlations between propensity to trust and reliance measures.
- p. 30 ✓ “For TiA-Familiarity, we found a strong positive correlation with some trust measures: TiA-R/C, r(278) = .232, p = .000; TiA-Trust, r(278) = .286, p = .000.” — Correlation of familiarity with trust measures.
- p. 30 ✓ “For ATI, we found a strong positive correction with TiA-Trust, r(278) = .149, p = .012.” — Correlation of ATI with TiA-Trust.
- p. 30 ✓ “We found a strong negative correlation with the skin cancer expertise and 146” — Correlation between skin cancer expertise and Switch Fraction.
- p. 31 ✓ “Among 280 participants, 166 reported zero skin cancer experience or expertise, which confirms that most participants are laypeople.” — Number of participants with zero skin cancer expertise.
- p. 31 ✓ “The results show that, the perceived helpfulness of explanations is positively correlated with user trust: TiA-R/C, r(223) = .400, p = .000; TiA-U/P, r(223) = .397, p = .000; TiA-IoD, r(223) = .249, p = .000; TiA-Trust, r(223) = .407, p = .000.” — Correlation between helpfulness of explanations and user trust.
- p. 31 ✓ “The results show that the perceived helpfulness of analogies is positively correlated with user trust: TiA-R/C, r(113) = .303, p = .001; TiA-U/P, r(113) = .290, p = .002; TiA-IoD, r(113) = .368, p = .000; TiA-Trust, r(113) = .297, p = .001.” — Correlation between helpfulness of analogies and user trust.
- p. 32 ✓ “24.5% participants in the Analogy condition found the analogies to be helpful (perceived helpfulness > 0), while 51.6% participants in the Analogy-OD condition thought the analogies are helpful.” — Percentages of participants finding analogies helpful in Analogy vs. Analogy-OD conditions.
- p. 35 ✓ “In our study, we found that the Agreement Fraction is relatively high (on average, around 0.80 across all conditions), while RSR is low for most conditions.” — Average agreement fraction.
- p. 36 ✓ “They achieved only 4.3 % accuracy on this task.” — Participant accuracy on task ISIC-0032557.

## c. The estimates mapped to the estimands

### E1 — In Skin cancer detection task, Concept versus Control on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_Table9 | main | Table 9, col Accuracy, row M(Concept) | Mean value per condition |  | 0.63 |  |  | 0.64 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Concept) \| 0.64 \| 0.76 \| 0.51 \| 0.49 \| 0.49 \| 0.48” |  |

*Why E1_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E2 — In Skin cancer detection task, Concept-Imp versus Control on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_Table9 | main | Table 9, col Accuracy, row M(Concept-Imp) | Mean value per condition |  | 0.63 |  |  | 0.65 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Concept-Imp) \| 0.65 \| 0.83 \| 0.67 \| 0.65 \| 0.70 \| 0.35” |  |

*Why E2_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E3 — In Skin cancer detection task, Analogy versus Control on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_Table9 | main | Table 9, col Accuracy, row M(Analogy) | Mean value per condition |  | 0.63 |  |  | 0.62 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Analogy) \| 0.62 \| 0.77 \| 0.55 \| 0.51 \| 0.54 \| 0.39” |  |

*Why E3_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E4 — In Skin cancer detection task, Analogy-OD versus Control on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_Table9 | main | Table 9, col Accuracy, row M(Analogy-OD) | Mean value per condition |  | 0.63 |  |  | 0.63 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Analogy-OD) \| 0.63 \| 0.78 \| 0.58 \| 0.55 \| 0.58 \| 0.43” |  |

*Why E4_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E5 — In Skin cancer detection task, Concept versus Control on Agreement Fraction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_Table9 | main | Table 9, col Agreement Fraction, row M(Concept) | Mean value per condition |  | 0.83 |  |  | 0.76 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Concept) \| 0.64 \| 0.76 \| 0.51 \| 0.49 \| 0.49 \| 0.48” |  |

*Why E5_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E6 — In Skin cancer detection task, Concept-Imp versus Control on Agreement Fraction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_Table9 | main | Table 9, col Agreement Fraction, row M(Concept-Imp) | Mean value per condition |  | 0.83 |  |  | 0.83 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Concept-Imp) \| 0.65 \| 0.83 \| 0.67 \| 0.65 \| 0.70 \| 0.35” |  |

*Why E6_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E7 — In Skin cancer detection task, Analogy versus Control on Agreement Fraction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_Table9 | main | Table 9, col Agreement Fraction, row M(Analogy) | Mean value per condition |  | 0.83 |  |  | 0.77 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Analogy) \| 0.62 \| 0.77 \| 0.55 \| 0.51 \| 0.54 \| 0.39” |  |

*Why E7_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E8 — In Skin cancer detection task, Analogy-OD versus Control on Agreement Fraction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_Table9 | main | Table 9, col Agreement Fraction, row M(Analogy-OD) | Mean value per condition |  | 0.83 |  |  | 0.78 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Analogy-OD) \| 0.63 \| 0.78 \| 0.58 \| 0.55 \| 0.58 \| 0.43” |  |

*Why E8_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E9 — In Skin cancer detection task, Concept versus Control on Switch Fraction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_Table9 | main | Table 9, col Switch Fraction, row M(Concept) | Mean value per condition |  | 0.55 |  |  | 0.51 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Concept) \| 0.64 \| 0.76 \| 0.51 \| 0.49 \| 0.49 \| 0.48” |  |

*Why E9_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E10 — In Skin cancer detection task, Concept-Imp versus Control on Switch Fraction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_Table9 | main | Table 9, col Switch Fraction, row M(Concept-Imp) | Mean value per condition |  | 0.55 |  |  | 0.67 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Concept-Imp) \| 0.65 \| 0.83 \| 0.67 \| 0.65 \| 0.70 \| 0.35” |  |

*Why E10_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E11 — In Skin cancer detection task, Analogy versus Control on Switch Fraction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_Table9 | main | Table 9, col Switch Fraction, row M(Analogy) | Mean value per condition |  | 0.55 |  |  | 0.55 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Analogy) \| 0.62 \| 0.77 \| 0.55 \| 0.51 \| 0.54 \| 0.39” |  |

*Why E11_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E12 — In Skin cancer detection task, Analogy-OD versus Control on Switch Fraction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_Table9 | main | Table 9, col Switch Fraction, row M(Analogy-OD) | Mean value per condition |  | 0.55 |  |  | 0.58 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Analogy-OD) \| 0.63 \| 0.78 \| 0.58 \| 0.55 \| 0.58 \| 0.43” |  |

*Why E12_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E13 — In Skin cancer detection task, Concept versus Control on Accuracy-wid.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_Table9 | main | Table 9, col Accuracy-wid, row M(Concept) | Mean value per condition |  | 0.5 |  |  | 0.49 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Concept) \| 0.64 \| 0.76 \| 0.51 \| 0.49 \| 0.49 \| 0.48” |  |

*Why E13_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E14 — In Skin cancer detection task, Concept-Imp versus Control on Accuracy-wid.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_Table9 | main | Table 9, col Accuracy-wid, row M(Concept-Imp) | Mean value per condition |  | 0.5 |  |  | 0.65 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Concept-Imp) \| 0.65 \| 0.83 \| 0.67 \| 0.65 \| 0.70 \| 0.35” |  |

*Why E14_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E15 — In Skin cancer detection task, Analogy versus Control on Accuracy-wid.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_Table9 | main | Table 9, col Accuracy-wid, row M(Analogy) | Mean value per condition |  | 0.5 |  |  | 0.51 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Analogy) \| 0.62 \| 0.77 \| 0.55 \| 0.51 \| 0.54 \| 0.39” |  |

*Why E15_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E16 — In Skin cancer detection task, Analogy-OD versus Control on Accuracy-wid.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_Table9 | main | Table 9, col Accuracy-wid, row M(Analogy-OD) | Mean value per condition |  | 0.5 |  |  | 0.55 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Analogy-OD) \| 0.63 \| 0.78 \| 0.58 \| 0.55 \| 0.58 \| 0.43” |  |

*Why E16_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E17 — In Skin cancer detection task, Concept versus Control on Relative positive AI reliance (RAIR).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_Table9 | main | Table 9, col RAIR, row M(Concept) | Mean value per condition |  | 0.53 |  |  | 0.49 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Concept) \| 0.64 \| 0.76 \| 0.51 \| 0.49 \| 0.49 \| 0.48” |  |

*Why E17_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E18 — In Skin cancer detection task, Concept-Imp versus Control on Relative positive AI reliance (RAIR).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_Table9 | main | Table 9, col RAIR, row M(Concept-Imp) | Mean value per condition |  | 0.53 |  |  | 0.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Concept-Imp) \| 0.65 \| 0.83 \| 0.67 \| 0.65 \| 0.70 \| 0.35” |  |

*Why E18_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E19 — In Skin cancer detection task, Analogy versus Control on Relative positive AI reliance (RAIR).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_Table9 | main | Table 9, col RAIR, row M(Analogy) | Mean value per condition |  | 0.53 |  |  | 0.54 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Analogy) \| 0.62 \| 0.77 \| 0.55 \| 0.51 \| 0.54 \| 0.39” |  |

*Why E19_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E20 — In Skin cancer detection task, Analogy-OD versus Control on Relative positive AI reliance (RAIR).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_Table9 | main | Table 9, col RAIR, row M(Analogy-OD) | Mean value per condition |  | 0.53 |  |  | 0.58 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Analogy-OD) \| 0.63 \| 0.78 \| 0.58 \| 0.55 \| 0.58 \| 0.43” |  |

*Why E20_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E21 — In Skin cancer detection task, Concept versus Control on Relative positive self-reliance (RSR).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_Table9 | main | Table 9, col RSR, row M(Concept) | Mean value per condition |  | 0.32 |  |  | 0.48 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Concept) \| 0.64 \| 0.76 \| 0.51 \| 0.49 \| 0.49 \| 0.48” |  |

*Why E21_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E22 — In Skin cancer detection task, Concept-Imp versus Control on Relative positive self-reliance (RSR).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_Table9 | main | Table 9, col RSR, row M(Concept-Imp) | Mean value per condition |  | 0.32 |  |  | 0.35 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Concept-Imp) \| 0.65 \| 0.83 \| 0.67 \| 0.65 \| 0.70 \| 0.35” |  |

*Why E22_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E23 — In Skin cancer detection task, Analogy versus Control on Relative positive self-reliance (RSR).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_Table9 | main | Table 9, col RSR, row M(Analogy) | Mean value per condition |  | 0.32 |  |  | 0.39 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Analogy) \| 0.62 \| 0.77 \| 0.55 \| 0.51 \| 0.54 \| 0.39” |  |

*Why E23_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E24 — In Skin cancer detection task, Analogy-OD versus Control on Relative positive self-reliance (RSR).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_Table9 | main | Table 9, col RSR, row M(Analogy-OD) | Mean value per condition |  | 0.32 |  |  | 0.43 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “M(Analogy-OD) \| 0.63 \| 0.78 \| 0.58 \| 0.55 \| 0.58 \| 0.43” |  |

*Why E24_Table9 is the main estimate:* Main table reporting the performance and reliance dependent variables.

### E25 — In Skin cancer detection task, Concept versus Control on Cognitive Load - Avg.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_Table10 | main | Table 10, col Avg, row M(Concept) | Mean value per condition |  | -2.25 |  |  | -1.42 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Concept) \| -1.42 \| 2.05 \| -4.45 \| -4.33 \| -1.11 \| 1.85 \| -2.53” |  |

*Why E25_Table10 is the main estimate:* Main results table for cognitive load.

### E26 — In Skin cancer detection task, Concept-Imp versus Control on Cognitive Load - Avg.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_Table10 | main | Table 10, col Avg, row M(Concept-Imp) | Mean value per condition |  | -2.25 |  |  | -0.88 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Concept-Imp) \| -0.88 \| 2.62 \| -4.89 \| -3.85 \| -0.13 \| 2.82 \| -1.85” |  |

*Why E26_Table10 is the main estimate:* Main results table for cognitive load.

### E27 — In Skin cancer detection task, Analogy versus Control on Cognitive Load - Avg.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_Table10 | main | Table 10, col Avg, row M(Analogy) | Mean value per condition |  | -2.25 |  |  | -1.07 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Analogy) \| -1.07 \| 2.13 \| -4.53 \| -3.85 \| -0.32 \| 2.04 \| -1.91” |  |

*Why E27_Table10 is the main estimate:* Main results table for cognitive load.

### E28 — In Skin cancer detection task, Analogy-OD versus Control on Cognitive Load - Avg.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_Table10 | main | Table 10, col Avg, row M(Analogy-OD) | Mean value per condition |  | -2.25 |  |  | -0.98 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Analogy-OD) \| -0.98 \| 2.95 \| -4.68 \| -4.32 \| 0.11 \| 2.35 \| -2.31” |  |

*Why E28_Table10 is the main estimate:* Main results table for cognitive load.

### E29 — In Skin cancer detection task, Concept versus Control on Cognitive Load - Mental Demand.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_Table10 | main | Table 10, col Mental, row M(Concept) | Mean value per condition |  | -0.02 |  |  | 2.05 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Concept) \| -1.42 \| 2.05 \| -4.45 \| -4.33 \| -1.11 \| 1.85 \| -2.53” |  |

*Why E29_Table10 is the main estimate:* Main results table for cognitive load.

### E30 — In Skin cancer detection task, Concept-Imp versus Control on Cognitive Load - Mental Demand.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_Table10 | main | Table 10, col Mental, row M(Concept-Imp) | Mean value per condition |  | -0.02 |  |  | 2.62 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Concept-Imp) \| -0.88 \| 2.62 \| -4.89 \| -3.85 \| -0.13 \| 2.82 \| -1.85” |  |

*Why E30_Table10 is the main estimate:* Main results table for cognitive load.

### E31 — In Skin cancer detection task, Analogy versus Control on Cognitive Load - Mental Demand.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_Table10 | main | Table 10, col Mental, row M(Analogy) | Mean value per condition |  | -0.02 |  |  | 2.13 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Analogy) \| -1.07 \| 2.13 \| -4.53 \| -3.85 \| -0.32 \| 2.04 \| -1.91” |  |

*Why E31_Table10 is the main estimate:* Main results table for cognitive load.

### E32 — In Skin cancer detection task, Analogy-OD versus Control on Cognitive Load - Mental Demand.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_Table10 | main | Table 10, col Mental, row M(Analogy-OD) | Mean value per condition |  | -0.02 |  |  | 2.95 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Analogy-OD) \| -0.98 \| 2.95 \| -4.68 \| -4.32 \| 0.11 \| 2.35 \| -2.31” |  |

*Why E32_Table10 is the main estimate:* Main results table for cognitive load.

### E33 — In Skin cancer detection task, Concept versus Control on Cognitive Load - Physical Demand.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_Table10 | main | Table 10, col Physical, row M(Concept) | Mean value per condition |  | -5.25 |  |  | -4.45 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Concept) \| -1.42 \| 2.05 \| -4.45 \| -4.33 \| -1.11 \| 1.85 \| -2.53” |  |

*Why E33_Table10 is the main estimate:* Main results table for cognitive load.

### E34 — In Skin cancer detection task, Concept-Imp versus Control on Cognitive Load - Physical Demand.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_Table10 | main | Table 10, col Physical, row M(Concept-Imp) | Mean value per condition |  | -5.25 |  |  | -4.89 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Concept-Imp) \| -0.88 \| 2.62 \| -4.89 \| -3.85 \| -0.13 \| 2.82 \| -1.85” |  |

*Why E34_Table10 is the main estimate:* Main results table for cognitive load.

### E35 — In Skin cancer detection task, Analogy versus Control on Cognitive Load - Physical Demand.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_Table10 | main | Table 10, col Physical, row M(Analogy) | Mean value per condition |  | -5.25 |  |  | -4.53 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Analogy) \| -1.07 \| 2.13 \| -4.53 \| -3.85 \| -0.32 \| 2.04 \| -1.91” |  |

*Why E35_Table10 is the main estimate:* Main results table for cognitive load.

### E36 — In Skin cancer detection task, Analogy-OD versus Control on Cognitive Load - Physical Demand.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_Table10 | main | Table 10, col Physical, row M(Analogy-OD) | Mean value per condition |  | -5.25 |  |  | -4.68 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Analogy-OD) \| -0.98 \| 2.95 \| -4.68 \| -4.32 \| 0.11 \| 2.35 \| -2.31” |  |

*Why E36_Table10 is the main estimate:* Main results table for cognitive load.

### E37 — In Skin cancer detection task, Concept versus Control on Cognitive Load - Temporal Demand.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_Table10 | main | Table 10, col Temporal, row M(Concept) | Mean value per condition |  | -4.35 |  |  | -4.33 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Concept) \| -1.42 \| 2.05 \| -4.45 \| -4.33 \| -1.11 \| 1.85 \| -2.53” |  |

*Why E37_Table10 is the main estimate:* Main results table for cognitive load.

### E38 — In Skin cancer detection task, Concept-Imp versus Control on Cognitive Load - Temporal Demand.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_Table10 | main | Table 10, col Temporal, row M(Concept-Imp) | Mean value per condition |  | -4.35 |  |  | -3.85 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Concept-Imp) \| -0.88 \| 2.62 \| -4.89 \| -3.85 \| -0.13 \| 2.82 \| -1.85” |  |

*Why E38_Table10 is the main estimate:* Main results table for cognitive load.

### E39 — In Skin cancer detection task, Analogy versus Control on Cognitive Load - Temporal Demand.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_Table10 | main | Table 10, col Temporal, row M(Analogy) | Mean value per condition |  | -4.35 |  |  | -3.85 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Analogy) \| -1.07 \| 2.13 \| -4.53 \| -3.85 \| -0.32 \| 2.04 \| -1.91” |  |

*Why E39_Table10 is the main estimate:* Main results table for cognitive load.

### E40 — In Skin cancer detection task, Analogy-OD versus Control on Cognitive Load - Temporal Demand.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_Table10 | main | Table 10, col Temporal, row M(Analogy-OD) | Mean value per condition |  | -4.35 |  |  | -4.32 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Analogy-OD) \| -0.98 \| 2.95 \| -4.68 \| -4.32 \| 0.11 \| 2.35 \| -2.31” |  |

*Why E40_Table10 is the main estimate:* Main results table for cognitive load.

### E41 — In Skin cancer detection task, Concept versus Control on Cognitive Load - Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_Table10 | main | Table 10, col Performance, row M(Concept) | Mean value per condition |  | -1.04 |  |  | -1.11 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Concept) \| -1.42 \| 2.05 \| -4.45 \| -4.33 \| -1.11 \| 1.85 \| -2.53” |  |

*Why E41_Table10 is the main estimate:* Main results table for cognitive load.

### E42 — In Skin cancer detection task, Concept-Imp versus Control on Cognitive Load - Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_Table10 | main | Table 10, col Performance, row M(Concept-Imp) | Mean value per condition |  | -1.04 |  |  | -0.13 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Concept-Imp) \| -0.88 \| 2.62 \| -4.89 \| -3.85 \| -0.13 \| 2.82 \| -1.85” |  |

*Why E42_Table10 is the main estimate:* Main results table for cognitive load.

### E43 — In Skin cancer detection task, Analogy versus Control on Cognitive Load - Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_Table10 | main | Table 10, col Performance, row M(Analogy) | Mean value per condition |  | -1.04 |  |  | -0.32 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Analogy) \| -1.07 \| 2.13 \| -4.53 \| -3.85 \| -0.32 \| 2.04 \| -1.91” |  |

*Why E43_Table10 is the main estimate:* Main results table for cognitive load.

### E44 — In Skin cancer detection task, Analogy-OD versus Control on Cognitive Load - Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_Table10 | main | Table 10, col Performance, row M(Analogy-OD) | Mean value per condition |  | -1.04 |  |  | 0.11 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Analogy-OD) \| -0.98 \| 2.95 \| -4.68 \| -4.32 \| 0.11 \| 2.35 \| -2.31” |  |

*Why E44_Table10 is the main estimate:* Main results table for cognitive load.

### E45 — In Skin cancer detection task, Concept versus Control on Cognitive Load - Effort.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_Table10 | main | Table 10, col Effort, row M(Concept) | Mean value per condition |  | 0.87 |  |  | 1.85 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Concept) \| -1.42 \| 2.05 \| -4.45 \| -4.33 \| -1.11 \| 1.85 \| -2.53” |  |

*Why E45_Table10 is the main estimate:* Main results table for cognitive load.

### E46 — In Skin cancer detection task, Concept-Imp versus Control on Cognitive Load - Effort.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_Table10 | main | Table 10, col Effort, row M(Concept-Imp) | Mean value per condition |  | 0.87 |  |  | 2.82 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Concept-Imp) \| -0.88 \| 2.62 \| -4.89 \| -3.85 \| -0.13 \| 2.82 \| -1.85” |  |

*Why E46_Table10 is the main estimate:* Main results table for cognitive load.

### E47 — In Skin cancer detection task, Analogy versus Control on Cognitive Load - Effort.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_Table10 | main | Table 10, col Effort, row M(Analogy) | Mean value per condition |  | 0.87 |  |  | 2.04 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Analogy) \| -1.07 \| 2.13 \| -4.53 \| -3.85 \| -0.32 \| 2.04 \| -1.91” |  |

*Why E47_Table10 is the main estimate:* Main results table for cognitive load.

### E48 — In Skin cancer detection task, Analogy-OD versus Control on Cognitive Load - Effort.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_Table10 | main | Table 10, col Effort, row M(Analogy-OD) | Mean value per condition |  | 0.87 |  |  | 2.35 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Analogy-OD) \| -0.98 \| 2.95 \| -4.68 \| -4.32 \| 0.11 \| 2.35 \| -2.31” |  |

*Why E48_Table10 is the main estimate:* Main results table for cognitive load.

### E49 — In Skin cancer detection task, Concept versus Control on Cognitive Load - Frustration.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_Table10 | main | Table 10, col Frustration, row M(Concept) | Mean value per condition |  | -3.69 |  |  | -2.53 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Concept) \| -1.42 \| 2.05 \| -4.45 \| -4.33 \| -1.11 \| 1.85 \| -2.53” |  |

*Why E49_Table10 is the main estimate:* Main results table for cognitive load.

### E50 — In Skin cancer detection task, Concept-Imp versus Control on Cognitive Load - Frustration.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_Table10 | main | Table 10, col Frustration, row M(Concept-Imp) | Mean value per condition |  | -3.69 |  |  | -1.85 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Concept-Imp) \| -0.88 \| 2.62 \| -4.89 \| -3.85 \| -0.13 \| 2.82 \| -1.85” |  |

*Why E50_Table10 is the main estimate:* Main results table for cognitive load.

### E51 — In Skin cancer detection task, Analogy versus Control on Cognitive Load - Frustration.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_Table10 | main | Table 10, col Frustration, row M(Analogy) | Mean value per condition |  | -3.69 |  |  | -1.91 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Analogy) \| -1.07 \| 2.13 \| -4.53 \| -3.85 \| -0.32 \| 2.04 \| -1.91” |  |

*Why E51_Table10 is the main estimate:* Main results table for cognitive load.

### E52 — In Skin cancer detection task, Analogy-OD versus Control on Cognitive Load - Frustration.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_Table10 | main | Table 10, col Frustration, row M(Analogy-OD) | Mean value per condition |  | -3.69 |  |  | -2.31 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “M(Analogy-OD) \| -0.98 \| 2.95 \| -4.68 \| -4.32 \| 0.11 \| 2.35 \| -2.31” |  |

*Why E52_Table10 is the main estimate:* Main results table for cognitive load.

### E53 — In Skin cancer detection task, Concept versus Control on Time of decision making.

*No estimate mapped.*

### E54 — In Skin cancer detection task, Concept-Imp versus Control on Time of decision making.

*No estimate mapped.*

### E55 — In Skin cancer detection task, Analogy versus Control on Time of decision making.

*No estimate mapped.*

### E56 — In Skin cancer detection task, Analogy-OD versus Control on Time of decision making.

*No estimate mapped.*

### E57 — In Skin cancer detection task, Concept versus Control on Trust - TiA-R/C.

*No estimate mapped.*

### E58 — In Skin cancer detection task, Concept-Imp versus Control on Trust - TiA-R/C.

*No estimate mapped.*

### E59 — In Skin cancer detection task, Analogy versus Control on Trust - TiA-R/C.

*No estimate mapped.*

### E60 — In Skin cancer detection task, Analogy-OD versus Control on Trust - TiA-R/C.

*No estimate mapped.*

### E61 — In Skin cancer detection task, Concept versus Control on Trust - TiA-U/P.

*No estimate mapped.*

### E62 — In Skin cancer detection task, Concept-Imp versus Control on Trust - TiA-U/P.

*No estimate mapped.*

### E63 — In Skin cancer detection task, Analogy versus Control on Trust - TiA-U/P.

*No estimate mapped.*

### E64 — In Skin cancer detection task, Analogy-OD versus Control on Trust - TiA-U/P.

*No estimate mapped.*

### E65 — In Skin cancer detection task, Concept versus Control on Trust - TiA-IoD.

*No estimate mapped.*

### E66 — In Skin cancer detection task, Concept-Imp versus Control on Trust - TiA-IoD.

*No estimate mapped.*

### E67 — In Skin cancer detection task, Analogy versus Control on Trust - TiA-IoD.

*No estimate mapped.*

### E68 — In Skin cancer detection task, Analogy-OD versus Control on Trust - TiA-IoD.

*No estimate mapped.*

### E69 — In Skin cancer detection task, Concept versus Control on Trust - TiA-Trust.

*No estimate mapped.*

### E70 — In Skin cancer detection task, Concept-Imp versus Control on Trust - TiA-Trust.

*No estimate mapped.*

### E71 — In Skin cancer detection task, Analogy versus Control on Trust - TiA-Trust.

*No estimate mapped.*

### E72 — In Skin cancer detection task, Analogy-OD versus Control on Trust - TiA-Trust.

*No estimate mapped.*

### E73 — In Skin cancer detection task, Final decision versus Initial decision on Accuracy.

*No estimate mapped.*

### E74 — In Skin cancer detection task, Final decision versus Initial decision on Confidence.

*No estimate mapped.*

### Estimands without a number

- E53: The exhibit does not print the pooled values per arm for average time per task, and does not print pairwise comparisons for this outcome.
- E54: The exhibit does not print the pooled values per arm for average time per task, and does not print pairwise comparisons for this outcome.
- E55: The exhibit does not print the pooled values per arm for average time per task, and does not print pairwise comparisons for this outcome.
- E56: The exhibit does not print the pooled values per arm for average time per task, and does not print pairwise comparisons for this outcome.
- E57: Table 12 does not print means per arm or pairwise effects, only an omnibus F test for condition.
- E58: Table 12 does not print means per arm or pairwise effects, only an omnibus F test for condition.
- E59: Table 12 does not print means per arm or pairwise effects, only an omnibus F test for condition.
- E60: Table 12 does not print means per arm or pairwise effects, only an omnibus F test for condition.
- E61: Table 12 does not print means per arm or pairwise effects, only an omnibus F test for condition.
- E62: Table 12 does not print means per arm or pairwise effects, only an omnibus F test for condition.
- E63: Table 12 does not print means per arm or pairwise effects, only an omnibus F test for condition.
- E64: Table 12 does not print means per arm or pairwise effects, only an omnibus F test for condition.
- E65: Table 12 does not print means per arm or pairwise effects, only an omnibus F test for condition.
- E66: Table 12 does not print means per arm or pairwise effects, only an omnibus F test for condition.
- E67: Table 12 does not print means per arm or pairwise effects, only an omnibus F test for condition.
- E68: Table 12 does not print means per arm or pairwise effects, only an omnibus F test for condition.
- E69: Table 12 does not print means per arm or pairwise effects, only an omnibus F test for condition.
- E70: Table 12 does not print means per arm or pairwise effects, only an omnibus F test for condition.
- E71: Table 12 does not print means per arm or pairwise effects, only an omnibus F test for condition.
- E72: Table 12 does not print means per arm or pairwise effects, only an omnibus F test for condition.
- E73: Table 8 prints means for each individual task, but does not print the pooled full-sample values per arm or effect.
- E74: Table 8 prints means for each individual task, but does not print the pooled full-sample values per arm or effect.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 37 ✓) |
| research_design | "online_rct" (p. 24 ✓) |
| identification_strategy | "random_assignment" (p. 26 ✓) |
| experimental_design | "within_person" (p. 25 ✓) |
| unit_of_analysis | "individual" (p. 28 ✓) |
| data_source | ["experimental_data"] (p. 37 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 280 (p. 24 ✓) |
| preregistered | "yes" (p. 18 ✓) |
| preregistration_id | "https://osf.io/jm3ap" (p. 18 ✓) |
| also_reported_in | null |
| incentivized | "yes" (p. 24 ✓) |
| focus_topic | "substitute_complement" (p. 37 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 37 ✓) |
| study_notes | "The study employs a two-stage within-person design to evaluate the AI effect (initial decision without AI vs final decision with AI), and a between-subjects design to compare different explanation conditions." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "skin cancer detection" |
| task_label | "evaluating_classifying" (p. 19 ✓) |
| soc_major_group | "29" (p. 19 ✓) |
| task_structure | "closed" (p. 19 ✓) |
| task_embodiment | "remote" (p. 24 ✓) |
| task_notes | "The task compares initial unassisted decisions with final AI-assisted decisions, and further compares AI assistance types." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "other_ai" (p. 21 ✓) |
| sample_population | "participants from the crowdsourcing platform Prolific" (p. 24 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 24 ✓) |
| sample_expertise | "novice" (p. 31 ✓) |
| sample_representativeness | "non_representative_sample" (p. 24 ✓) |
| countries | ["online, unspecified"] (p. 24 ✓) |
| n_arm | 55 (p. 26 ✓) |
| arm_description | "AI advice without any additional explanation." (p. 21 ✓) |
| arm_notes | null |
| ai_model | "post-hoc concept bottleneck model" (p. 21 ✓) |
| ai_role | "ai_advice" (p. 25 ✗) |
| ai_use_required | "required" (p. 25 ✓) |
| is_agentic | false (p. 21 ✓) |
| ai_measure | "experimental_access" (p. 25 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Concept" |
| is_baseline | false |
| control_type | null (p. 21 ✓) |
| sample_population | "participants from the crowdsourcing platform Prolific" (p. 24 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 24 ✓) |
| sample_expertise | "novice" (p. 31 ✓) |
| sample_representativeness | "non_representative_sample" (p. 24 ✓) |
| countries | ["online, unspecified"] (p. 24 ✓) |
| n_arm | 55 (p. 26 ✓) |
| arm_description | "AI advice with concept-based explanation from post-hoc Concept Bottleneck Models." (p. 21 ✓) |
| arm_notes | null |
| ai_model | "post-hoc concept bottleneck model" (p. 21 ✓) |
| ai_role | "ai_advice" (p. 25 ✗) |
| ai_use_required | "required" (p. 25 ✓) |
| is_agentic | false (p. 21 ✓) |
| ai_measure | "experimental_access" (p. 25 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Concept-Imp" |
| is_baseline | false |
| control_type | null (p. 21 ✓) |
| sample_population | "participants from the crowdsourcing platform Prolific" (p. 24 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 24 ✓) |
| sample_expertise | "novice" (p. 31 ✓) |
| sample_representativeness | "non_representative_sample" (p. 24 ✓) |
| countries | ["online, unspecified"] (p. 24 ✓) |
| n_arm | 55 (p. 26 ✓) |
| arm_description | "AI advice with details about how important each concept is." (p. 21 ✓) |
| arm_notes | null |
| ai_model | "post-hoc concept bottleneck model" (p. 21 ✓) |
| ai_role | "ai_advice" (p. 25 ✗) |
| ai_use_required | "required" (p. 25 ✓) |
| is_agentic | false (p. 21 ✓) |
| ai_measure | "experimental_access" (p. 25 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Analogy" |
| is_baseline | false |
| control_type | null (p. 21 ✓) |
| sample_population | "participants from the crowdsourcing platform Prolific" (p. 24 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 24 ✓) |
| sample_expertise | "novice" (p. 31 ✓) |
| sample_representativeness | "non_representative_sample" (p. 24 ✓) |
| countries | ["online, unspecified"] (p. 24 ✓) |
| n_arm | 53 (p. 26 ✓) |
| arm_description | "AI advice with an analogy-based explanation for each concept." (p. 21 ✓) |
| arm_notes | null |
| ai_model | "post-hoc concept bottleneck model" (p. 21 ✓) |
| ai_role | "ai_advice" (p. 25 ✗) |
| ai_use_required | "required" (p. 25 ✓) |
| is_agentic | false (p. 21 ✓) |
| ai_measure | "experimental_access" (p. 25 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Analogy-OD" |
| is_baseline | false |
| control_type | null (p. 21 ✓) |
| sample_population | "participants from the crowdsourcing platform Prolific" (p. 24 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 24 ✓) |
| sample_expertise | "novice" (p. 31 ✓) |
| sample_representativeness | "non_representative_sample" (p. 24 ✓) |
| countries | ["online, unspecified"] (p. 24 ✓) |
| n_arm | 62 (p. 26 ✓) |
| arm_description | "AI advice with analogies provided on demand when the user clicks 'Clarify'." (p. 21 ✓) |
| arm_notes | null |
| ai_model | "post-hoc concept bottleneck model" (p. 21 ✓) |
| ai_role | "ai_advice" (p. 25 ✗) |
| ai_use_required | "required" (p. 25 ✓) |
| is_agentic | false (p. 21 ✓) |
| ai_measure | "experimental_access" (p. 25 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Initial decision" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 25 ✓) |
| sample_population | "participants from the crowdsourcing platform Prolific" (p. 24 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 24 ✓) |
| sample_expertise | "novice" (p. 31 ✓) |
| sample_representativeness | "non_representative_sample" (p. 24 ✓) |
| countries | ["online, unspecified"] (p. 24 ✓) |
| n_arm | 280 (p. 24 ✓) |
| arm_description | "Participants worked on the task without any extra information." (p. 25 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 25 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Final decision" |
| is_baseline | false |
| control_type | null (p. 25 ✓) |
| sample_population | "participants from the crowdsourcing platform Prolific" (p. 24 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 24 ✓) |
| sample_expertise | "novice" (p. 31 ✓) |
| sample_representativeness | "non_representative_sample" (p. 24 ✓) |
| countries | ["online, unspecified"] (p. 24 ✓) |
| n_arm | 280 (p. 24 ✓) |
| arm_description | "Participants received AI advice and could alter their decision (pooled across all conditions)." (p. 25 ✓) |
| arm_notes | null |
| ai_model | "post-hoc concept bottleneck model" (p. 21 ✓) |
| ai_role | "ai_advice" (p. 25 ✗) |
| ai_use_required | "required" (p. 25 ✓) |
| is_agentic | false (p. 21 ✓) |
| ai_measure | "experimental_access" (p. 25 ✓) |

## The assembled record and its checks

1 task(s), 7 arm(s), 65 result row(s) (13 reference-arm rows, 65 marked main). Quotes found: 218/224.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Accuracy | full sample |  | reference | ✓ |  | 0.63 |  |  |  |  | Table 9, col Accuracy, row M(Concept) |
| T1 | T1 | C | Accuracy | full sample |  | main | ✓ |  | 0.64 |  |  |  |  | Table 9, col Accuracy, row M(Concept) |
| T1 | T2 | C | Accuracy | full sample |  | main | ✓ |  | 0.65 |  |  |  |  | Table 9, col Accuracy, row M(Concept-Imp) |
| T1 | T3 | C | Accuracy | full sample |  | main | ✓ |  | 0.62 |  |  |  |  | Table 9, col Accuracy, row M(Analogy) |
| T1 | T4 | C | Accuracy | full sample |  | main | ✓ |  | 0.63 |  |  |  |  | Table 9, col Accuracy, row M(Analogy-OD) |
| T1 | C |  | Agreement Fraction | full sample |  | reference | ✓ |  | 0.83 |  |  |  |  | Table 9, col Agreement Fraction, row M(Concept) |
| T1 | T1 | C | Agreement Fraction | full sample |  | main | ✓ |  | 0.76 |  |  |  |  | Table 9, col Agreement Fraction, row M(Concept) |
| T1 | T2 | C | Agreement Fraction | full sample |  | main | ✓ |  | 0.83 |  |  |  |  | Table 9, col Agreement Fraction, row M(Concept-Imp) |
| T1 | T3 | C | Agreement Fraction | full sample |  | main | ✓ |  | 0.77 |  |  |  |  | Table 9, col Agreement Fraction, row M(Analogy) |
| T1 | T4 | C | Agreement Fraction | full sample |  | main | ✓ |  | 0.78 |  |  |  |  | Table 9, col Agreement Fraction, row M(Analogy-OD) |
| T1 | C |  | Switch Fraction | full sample |  | reference | ✓ |  | 0.55 |  |  |  |  | Table 9, col Switch Fraction, row M(Concept) |
| T1 | T1 | C | Switch Fraction | full sample |  | main | ✓ |  | 0.51 |  |  |  |  | Table 9, col Switch Fraction, row M(Concept) |
| T1 | T2 | C | Switch Fraction | full sample |  | main | ✓ |  | 0.67 |  |  |  |  | Table 9, col Switch Fraction, row M(Concept-Imp) |
| T1 | T3 | C | Switch Fraction | full sample |  | main | ✓ |  | 0.55 |  |  |  |  | Table 9, col Switch Fraction, row M(Analogy) |
| T1 | T4 | C | Switch Fraction | full sample |  | main | ✓ |  | 0.58 |  |  |  |  | Table 9, col Switch Fraction, row M(Analogy-OD) |
| T1 | C |  | Accuracy-wid | full sample |  | reference | ✓ |  | 0.5 |  |  |  |  | Table 9, col Accuracy-wid, row M(Concept) |
| T1 | T1 | C | Accuracy-wid | full sample |  | main | ✓ |  | 0.49 |  |  |  |  | Table 9, col Accuracy-wid, row M(Concept) |
| T1 | T2 | C | Accuracy-wid | full sample |  | main | ✓ |  | 0.65 |  |  |  |  | Table 9, col Accuracy-wid, row M(Concept-Imp) |
| T1 | T3 | C | Accuracy-wid | full sample |  | main | ✓ |  | 0.51 |  |  |  |  | Table 9, col Accuracy-wid, row M(Analogy) |
| T1 | T4 | C | Accuracy-wid | full sample |  | main | ✓ |  | 0.55 |  |  |  |  | Table 9, col Accuracy-wid, row M(Analogy-OD) |
| T1 | C |  | Relative positive AI reliance (RAIR) | full sample |  | reference | ✓ |  | 0.53 |  |  |  |  | Table 9, col RAIR, row M(Concept) |
| T1 | T1 | C | Relative positive AI reliance (RAIR) | full sample |  | main | ✓ |  | 0.49 |  |  |  |  | Table 9, col RAIR, row M(Concept) |
| T1 | T2 | C | Relative positive AI reliance (RAIR) | full sample |  | main | ✓ |  | 0.7 |  |  |  |  | Table 9, col RAIR, row M(Concept-Imp) |
| T1 | T3 | C | Relative positive AI reliance (RAIR) | full sample |  | main | ✓ |  | 0.54 |  |  |  |  | Table 9, col RAIR, row M(Analogy) |
| T1 | T4 | C | Relative positive AI reliance (RAIR) | full sample |  | main | ✓ |  | 0.58 |  |  |  |  | Table 9, col RAIR, row M(Analogy-OD) |
| T1 | C |  | Relative positive self-reliance (RSR) | full sample |  | reference | ✓ |  | 0.32 |  |  |  |  | Table 9, col RSR, row M(Concept) |
| T1 | T1 | C | Relative positive self-reliance (RSR) | full sample |  | main | ✓ |  | 0.48 |  |  |  |  | Table 9, col RSR, row M(Concept) |
| T1 | T2 | C | Relative positive self-reliance (RSR) | full sample |  | main | ✓ |  | 0.35 |  |  |  |  | Table 9, col RSR, row M(Concept-Imp) |
| T1 | T3 | C | Relative positive self-reliance (RSR) | full sample |  | main | ✓ |  | 0.39 |  |  |  |  | Table 9, col RSR, row M(Analogy) |
| T1 | T4 | C | Relative positive self-reliance (RSR) | full sample |  | main | ✓ |  | 0.43 |  |  |  |  | Table 9, col RSR, row M(Analogy-OD) |
| T1 | C |  | Cognitive Load - Avg | full sample |  | reference | ✓ |  | -2.25 |  |  |  |  | Table 10, col Avg, row M(Concept) |
| T1 | T1 | C | Cognitive Load - Avg | full sample |  | main | ✓ |  | -1.42 |  |  |  |  | Table 10, col Avg, row M(Concept) |
| T1 | T2 | C | Cognitive Load - Avg | full sample |  | main | ✓ |  | -0.88 |  |  |  |  | Table 10, col Avg, row M(Concept-Imp) |
| T1 | T3 | C | Cognitive Load - Avg | full sample |  | main | ✓ |  | -1.07 |  |  |  |  | Table 10, col Avg, row M(Analogy) |
| T1 | T4 | C | Cognitive Load - Avg | full sample |  | main | ✓ |  | -0.98 |  |  |  |  | Table 10, col Avg, row M(Analogy-OD) |
| T1 | C |  | Cognitive Load - Mental Demand | full sample |  | reference | ✓ |  | -0.02 |  |  |  |  | Table 10, col Mental, row M(Concept) |
| T1 | T1 | C | Cognitive Load - Mental Demand | full sample |  | main | ✓ |  | 2.05 |  |  |  |  | Table 10, col Mental, row M(Concept) |
| T1 | T2 | C | Cognitive Load - Mental Demand | full sample |  | main | ✓ |  | 2.62 |  |  |  |  | Table 10, col Mental, row M(Concept-Imp) |
| T1 | T3 | C | Cognitive Load - Mental Demand | full sample |  | main | ✓ |  | 2.13 |  |  |  |  | Table 10, col Mental, row M(Analogy) |
| T1 | T4 | C | Cognitive Load - Mental Demand | full sample |  | main | ✓ |  | 2.95 |  |  |  |  | Table 10, col Mental, row M(Analogy-OD) |
| T1 | C |  | Cognitive Load - Physical Demand | full sample |  | reference | ✓ |  | -5.25 |  |  |  |  | Table 10, col Physical, row M(Concept) |
| T1 | T1 | C | Cognitive Load - Physical Demand | full sample |  | main | ✓ |  | -4.45 |  |  |  |  | Table 10, col Physical, row M(Concept) |
| T1 | T2 | C | Cognitive Load - Physical Demand | full sample |  | main | ✓ |  | -4.89 |  |  |  |  | Table 10, col Physical, row M(Concept-Imp) |
| T1 | T3 | C | Cognitive Load - Physical Demand | full sample |  | main | ✓ |  | -4.53 |  |  |  |  | Table 10, col Physical, row M(Analogy) |
| T1 | T4 | C | Cognitive Load - Physical Demand | full sample |  | main | ✓ |  | -4.68 |  |  |  |  | Table 10, col Physical, row M(Analogy-OD) |
| T1 | C |  | Cognitive Load - Temporal Demand | full sample |  | reference | ✓ |  | -4.35 |  |  |  |  | Table 10, col Temporal, row M(Concept) |
| T1 | T1 | C | Cognitive Load - Temporal Demand | full sample |  | main | ✓ |  | -4.33 |  |  |  |  | Table 10, col Temporal, row M(Concept) |
| T1 | T2 | C | Cognitive Load - Temporal Demand | full sample |  | main | ✓ |  | -3.85 |  |  |  |  | Table 10, col Temporal, row M(Concept-Imp) |
| T1 | T3 | C | Cognitive Load - Temporal Demand | full sample |  | main | ✓ |  | -3.85 |  |  |  |  | Table 10, col Temporal, row M(Analogy) |
| T1 | T4 | C | Cognitive Load - Temporal Demand | full sample |  | main | ✓ |  | -4.32 |  |  |  |  | Table 10, col Temporal, row M(Analogy-OD) |
| T1 | C |  | Cognitive Load - Performance | full sample |  | reference | ✓ |  | -1.04 |  |  |  |  | Table 10, col Performance, row M(Concept) |
| T1 | T1 | C | Cognitive Load - Performance | full sample |  | main | ✓ |  | -1.11 |  |  |  |  | Table 10, col Performance, row M(Concept) |
| T1 | T2 | C | Cognitive Load - Performance | full sample |  | main | ✓ |  | -0.13 |  |  |  |  | Table 10, col Performance, row M(Concept-Imp) |
| T1 | T3 | C | Cognitive Load - Performance | full sample |  | main | ✓ |  | -0.32 |  |  |  |  | Table 10, col Performance, row M(Analogy) |
| T1 | T4 | C | Cognitive Load - Performance | full sample |  | main | ✓ |  | 0.11 |  |  |  |  | Table 10, col Performance, row M(Analogy-OD) |
| T1 | C |  | Cognitive Load - Effort | full sample |  | reference | ✓ |  | 0.87 |  |  |  |  | Table 10, col Effort, row M(Concept) |
| T1 | T1 | C | Cognitive Load - Effort | full sample |  | main | ✓ |  | 1.85 |  |  |  |  | Table 10, col Effort, row M(Concept) |
| T1 | T2 | C | Cognitive Load - Effort | full sample |  | main | ✓ |  | 2.82 |  |  |  |  | Table 10, col Effort, row M(Concept-Imp) |
| T1 | T3 | C | Cognitive Load - Effort | full sample |  | main | ✓ |  | 2.04 |  |  |  |  | Table 10, col Effort, row M(Analogy) |
| T1 | T4 | C | Cognitive Load - Effort | full sample |  | main | ✓ |  | 2.35 |  |  |  |  | Table 10, col Effort, row M(Analogy-OD) |
| T1 | C |  | Cognitive Load - Frustration | full sample |  | reference | ✓ |  | -3.69 |  |  |  |  | Table 10, col Frustration, row M(Concept) |
| T1 | T1 | C | Cognitive Load - Frustration | full sample |  | main | ✓ |  | -2.53 |  |  |  |  | Table 10, col Frustration, row M(Concept) |
| T1 | T2 | C | Cognitive Load - Frustration | full sample |  | main | ✓ |  | -1.85 |  |  |  |  | Table 10, col Frustration, row M(Concept-Imp) |
| T1 | T3 | C | Cognitive Load - Frustration | full sample |  | main | ✓ |  | -1.91 |  |  |  |  | Table 10, col Frustration, row M(Analogy) |
| T1 | T4 | C | Cognitive Load - Frustration | full sample |  | main | ✓ |  | -2.31 |  |  |  |  | Table 10, col Frustration, row M(Analogy-OD) |

### Checks: 19 failing, 171 warnings

- **fail** `tasks[0].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 25): "participants ... received AI advice and could alter their decision"
- **fail** `tasks[0].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 25): "participants ... received AI advice and could alter their decision"
- **fail** `tasks[0].arms[2].ai_role` quote_not_found: quote not found in the PDF text (p. 25): "participants ... received AI advice and could alter their decision"
- **fail** `tasks[0].arms[3].ai_role` quote_not_found: quote not found in the PDF text (p. 25): "participants ... received AI advice and could alter their decision"
- **fail** `tasks[0].arms[4].ai_role` quote_not_found: quote not found in the PDF text (p. 25): "participants ... received AI advice and could alter their decision"
- **fail** `tasks[0].arms[6].ai_role` quote_not_found: quote not found in the PDF text (p. 25): "participants ... received AI advice and could alter their decision"
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 0.63 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = 0.83 does not appear in its quote
- **fail** `tasks[0].results[10].stats:mean` number_not_in_quote: mean = 0.55 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 0.5 does not appear in its quote
- **fail** `tasks[0].results[20].stats:mean` number_not_in_quote: mean = 0.53 does not appear in its quote
- **fail** `tasks[0].results[25].stats:mean` number_not_in_quote: mean = 0.32 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = -2.25 does not appear in its quote
- **fail** `tasks[0].results[35].stats:mean` number_not_in_quote: mean = -0.02 does not appear in its quote
- **fail** `tasks[0].results[40].stats:mean` number_not_in_quote: mean = -5.25 does not appear in its quote
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = -4.35 does not appear in its quote
- **fail** `tasks[0].results[50].stats:mean` number_not_in_quote: mean = -1.04 does not appear in its quote
- **fail** `tasks[0].results[55].stats:mean` number_not_in_quote: mean = 0.87 does not appear in its quote
- **fail** `tasks[0].results[60].stats:mean` number_not_in_quote: mean = -3.69 does not appear in its quote
- **warn** `estimates[E1_Table9]` number_not_in_source_row: mean_ref = 0.63 is not in the cited row “M(Concept)” nor its SE row
- **warn** `estimates[E2_Table9]` number_not_in_source_row: mean_ref = 0.63 is not in the cited row “M(Concept-Imp)” nor its SE row
- **warn** `estimates[E3_Table9]` number_not_in_source_row: mean_ref = 0.63 is not in the cited row “M(Analogy)” nor its SE row
- **warn** `estimates[E5_Table9]` number_not_in_source_row: mean_ref = 0.83 is not in the cited row “M(Concept)” nor its SE row
- **warn** `estimates[E7_Table9]` number_not_in_source_row: mean_ref = 0.83 is not in the cited row “M(Analogy)” nor its SE row
- **warn** `estimates[E8_Table9]` number_not_in_source_row: mean_ref = 0.83 is not in the cited row “M(Analogy-OD)” nor its SE row
- **warn** `estimates[E9_Table9]` number_not_in_source_row: mean_ref = 0.55 is not in the cited row “M(Concept)” nor its SE row
- **warn** `estimates[E10_Table9]` number_not_in_source_row: mean_ref = 0.55 is not in the cited row “M(Concept-Imp)” nor its SE row
- **warn** `estimates[E13_Table9]` number_not_in_source_row: mean_ref = 0.5 is not in the cited row “M(Concept)” nor its SE row
- **warn** `estimates[E14_Table9]` number_not_in_source_row: mean_ref = 0.5 is not in the cited row “M(Concept-Imp)” nor its SE row
- **warn** `estimates[E15_Table9]` number_not_in_source_row: mean_ref = 0.5 is not in the cited row “M(Analogy)” nor its SE row
- **warn** `estimates[E16_Table9]` number_not_in_source_row: mean_ref = 0.5 is not in the cited row “M(Analogy-OD)” nor its SE row
- **warn** `estimates[E17_Table9]` number_not_in_source_row: mean_ref = 0.53 is not in the cited row “M(Concept)” nor its SE row
- **warn** `estimates[E18_Table9]` number_not_in_source_row: mean_ref = 0.53 is not in the cited row “M(Concept-Imp)” nor its SE row
- **warn** `estimates[E19_Table9]` number_not_in_source_row: mean_ref = 0.53 is not in the cited row “M(Analogy)” nor its SE row
- **warn** `estimates[E20_Table9]` number_not_in_source_row: mean_ref = 0.53 is not in the cited row “M(Analogy-OD)” nor its SE row
- **warn** `estimates[E21_Table9]` number_not_in_source_row: mean_ref = 0.32 is not in the cited row “M(Concept)” nor its SE row
- **warn** `estimates[E22_Table9]` number_not_in_source_row: mean_ref = 0.32 is not in the cited row “M(Concept-Imp)” nor its SE row
- **warn** `estimates[E23_Table9]` number_not_in_source_row: mean_ref = 0.32 is not in the cited row “M(Analogy)” nor its SE row
- **warn** `estimates[E24_Table9]` number_not_in_source_row: mean_ref = 0.32 is not in the cited row “M(Analogy-OD)” nor its SE row
- **warn** `estimates[E25_Table10]` number_not_in_source_row: mean_ref = -2.25 is not in the cited row “M(Concept)” nor its SE row
- **warn** `estimates[E26_Table10]` number_not_in_source_row: mean_ref = -2.25 is not in the cited row “M(Concept-Imp)” nor its SE row
- **warn** `estimates[E27_Table10]` number_not_in_source_row: mean_ref = -2.25 is not in the cited row “M(Analogy)” nor its SE row
- **warn** `estimates[E28_Table10]` number_not_in_source_row: mean_ref = -2.25 is not in the cited row “M(Analogy-OD)” nor its SE row
- **warn** `estimates[E29_Table10]` number_not_in_source_row: mean_ref = -0.02 is not in the cited row “M(Concept)” nor its SE row
- **warn** `estimates[E30_Table10]` number_not_in_source_row: mean_ref = -0.02 is not in the cited row “M(Concept-Imp)” nor its SE row
- **warn** `estimates[E31_Table10]` number_not_in_source_row: mean_ref = -0.02 is not in the cited row “M(Analogy)” nor its SE row
- **warn** `estimates[E32_Table10]` number_not_in_source_row: mean_ref = -0.02 is not in the cited row “M(Analogy-OD)” nor its SE row
- **warn** `estimates[E33_Table10]` number_not_in_source_row: mean_ref = -5.25 is not in the cited row “M(Concept)” nor its SE row
- **warn** `estimates[E34_Table10]` number_not_in_source_row: mean_ref = -5.25 is not in the cited row “M(Concept-Imp)” nor its SE row
- **warn** `estimates[E35_Table10]` number_not_in_source_row: mean_ref = -5.25 is not in the cited row “M(Analogy)” nor its SE row
- **warn** `estimates[E36_Table10]` number_not_in_source_row: mean_ref = -5.25 is not in the cited row “M(Analogy-OD)” nor its SE row
- **warn** `estimates[E37_Table10]` number_not_in_source_row: mean_ref = -4.35 is not in the cited row “M(Concept)” nor its SE row
- **warn** `estimates[E38_Table10]` number_not_in_source_row: mean_ref = -4.35 is not in the cited row “M(Concept-Imp)” nor its SE row
- **warn** `estimates[E39_Table10]` number_not_in_source_row: mean_ref = -4.35 is not in the cited row “M(Analogy)” nor its SE row
- **warn** `estimates[E40_Table10]` number_not_in_source_row: mean_ref = -4.35 is not in the cited row “M(Analogy-OD)” nor its SE row
- **warn** `estimates[E41_Table10]` number_not_in_source_row: mean_ref = -1.04 is not in the cited row “M(Concept)” nor its SE row
- **warn** `estimates[E42_Table10]` number_not_in_source_row: mean_ref = -1.04 is not in the cited row “M(Concept-Imp)” nor its SE row
- **warn** `estimates[E43_Table10]` number_not_in_source_row: mean_ref = -1.04 is not in the cited row “M(Analogy)” nor its SE row
- **warn** `estimates[E44_Table10]` number_not_in_source_row: mean_ref = -1.04 is not in the cited row “M(Analogy-OD)” nor its SE row
- **warn** `estimates[E45_Table10]` number_not_in_source_row: mean_ref = 0.87 is not in the cited row “M(Concept)” nor its SE row
- **warn** `estimates[E46_Table10]` number_not_in_source_row: mean_ref = 0.87 is not in the cited row “M(Concept-Imp)” nor its SE row
- **warn** `estimates[E47_Table10]` number_not_in_source_row: mean_ref = 0.87 is not in the cited row “M(Analogy)” nor its SE row
- **warn** `estimates[E48_Table10]` number_not_in_source_row: mean_ref = 0.87 is not in the cited row “M(Analogy-OD)” nor its SE row
- **warn** `estimates[E49_Table10]` number_not_in_source_row: mean_ref = -3.69 is not in the cited row “M(Concept)” nor its SE row
- **warn** `estimates[E50_Table10]` number_not_in_source_row: mean_ref = -3.69 is not in the cited row “M(Concept-Imp)” nor its SE row
- **warn** `estimates[E51_Table10]` number_not_in_source_row: mean_ref = -3.69 is not in the cited row “M(Analogy)” nor its SE row
- **warn** `estimates[E52_Table10]` number_not_in_source_row: mean_ref = -3.69 is not in the cited row “M(Analogy-OD)” nor its SE row
- **warn** `exhibits[Table 9].panels[0].rows[0]` exhibit_row_unreferenced: row “H” of Table 9 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 9].panels[0].rows[1]` exhibit_row_unreferenced: row “p” of Table 9 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 9].panels[0].rows[2]` exhibit_row_unreferenced: row “M(Control)” of Table 9 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 10].panels[0].rows[0]` exhibit_row_unreferenced: row “F” of Table 10 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 10].panels[0].rows[1]` exhibit_row_unreferenced: row “p” of Table 10 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 10].panels[0].rows[2]` exhibit_row_unreferenced: row “M(Control)” of Table 10 carries coefficients but no estimate cites it
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O19
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O16
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 7 of 7; outcomes 19 of 19
- estimands: 74 in both runs, 0 only here, 0 only in r2
- estimates: 52 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 56/56
- design cells over 0 runs and the primary: 73 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'substitute_complement' by 2 of 3 readings; also other (1)
