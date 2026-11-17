# Split extraction, a trial — Partnering with Generative AI: Experimental Evaluation of Model-Led and Human-Led Interaction in Human-AI Co-Creation (21a66e7a8bf8)

Four passes run 2026-11-17 04:56 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 197,093 input and 153,824 output tokens, about $2.24. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Alternative Uses Test (AUT) - Car Sensors | Participants generated and refined creative ideas for repurposing existing vehicle features like cameras, sensors, or lights. | N = 486 adults from the U.K. recruited via Prolific | p. 3 ✓ “Participants were asked to generate creative ideas using an established task, namely, the Alternative Uses Test (AUT) [31], which involves repurposing existing objects (i.e., finding new applications for car sensors).” |
| T2 | Product Ideation for UK Students | Participants generated product ideas for a physical good targeted at university students in the UK. | N = 640 participants via Prolific | p. 10 ✓ “Specifically, we adapted the product ideation task from Girotra et al. [28], asking participants to generate a product idea for a physical good that is targeted for university students in the United Kingdom” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control (T1) | Participants generated and refined their idea without any LLM support. | U.K. adults on Prolific | 99 | p. 12 ✓ “C Control 99 2.68 0.85 0.343” | p. 7 ✓ “Control (C): Participants generated and refined their idea without any LLM support.” |
| C2 | T1 | yes | other_ai | Vanilla LLM (T1) | Standard GPT-4.1 chat interface without additional system prompts or intervention logic. | U.K. adults on Prolific | 95 | p. 12 ✓ “V Vanilla 95 2.70 0.87 0.378” | p. 7 ✓ “Vanilla LLM (V): Same chat interface as in the question-mode, but without additional system prompts or intervention logic.” |
| C3 | T1 | yes | other_ai | Model-led LLM (T1) | LLM generated ideas using a one-shot prompt to enhance originality and usefulness. | U.K. adults on Prolific | 101 | p. 12 ✓ “M Model-Led 101 3.11 0.74 0.309” | p. 6 ✓ “Model-led LLM (M): Participants provided an initial idea (max. 10 words)... A one-shot prompt was used to enhance originality and usefulness” |
| T1 | T1 |  |  | Suggestion-mode LLM (T1) | LLM generated alternative ideas and provided three elaboration suggestions. | U.K. adults on Prolific | 95 | p. 12 ✓ “S Suggestion Mode 95 2.78 0.63 0.333” | p. 6 ✓ “Suggestion-mode (S): The LLM generated three alternative ideas in the first phase and three elaboration suggestions in the second phase.” |
| T2 | T1 |  |  | Question-mode LLM (T1) | LLM generated alternative ideas and asked targeted questions to develop the idea further. | U.K. adults on Prolific | 96 | p. 12 ✓ “Q Question Mode 96 2.96 0.78 0.379” | p. 7 ✓ “Question-mode (Q): The LLM generated three alternative ideas in the first phase using cross-domain analogical reasoning... the model asked targeted questions” |
| C4 | T1 | yes | no_ai_prior | Initial Idea - Question-mode (T1) | Generated an initial idea without any LLM assistance. | U.K. adults on Prolific in Question-mode | 96 |  | p. 6 ✓ “Participants in both the model-led and human-led conditions first generated an initial idea without any LLM assistance.” |
| C5 | T1 | yes | no_ai_prior | Initial Idea - Suggestion-mode (T1) | Generated an initial idea without any LLM assistance. | U.K. adults on Prolific in Suggestion-mode | 95 |  | p. 6 ✓ “Participants in both the model-led and human-led conditions first generated an initial idea without any LLM assistance.” |
| C6 | T1 | yes | no_ai_prior | Initial Idea - Model-led (T1) | Generated an initial idea without any LLM assistance. | U.K. adults on Prolific in Model-led mode | 101 |  | p. 6 ✓ “Participants in both the model-led and human-led conditions first generated an initial idea without any LLM assistance.” |
| C7 | T2 | yes | no_ai_concurrent | Control (T2) | Participants worked on the product ideation task without LLM assistance. | Participants on Prolific |  |  | p. 11 ✓ “Our final sample in the validation study consisted of N = 640 participants across six conditions.” |
| C8 | T2 | yes | other_ai | Vanilla LLM (T2) | Standard GPT-4.1 chat interface. | Participants on Prolific |  |  | p. 11 ✓ “Our final sample in the validation study consisted of N = 640 participants across six conditions.” |
| C9 | T2 | yes | other_ai | Model-led one-shot (T2) | LLM generated ideas using a one-shot prompt. | Participants on Prolific |  |  | p. 11 ✓ “Our final sample in the validation study consisted of N = 640 participants across six conditions.” |
| C10 | T2 | yes | other_ai | Model-led iterative (T2) | Model-led condition mirroring a multi-step structure. | Participants on Prolific |  |  | p. 11 ✓ “We also implemented an additional model-led iterative condition. This condition mirrored the multi-step structure used in the suggestion-mode and question-mode” |
| T3 | T2 |  |  | Suggestion-mode LLM (T2) | LLM provided alternative ideas and elaboration suggestions. | Participants on Prolific |  |  | p. 11 ✓ “Our final sample in the validation study consisted of N = 640 participants across six conditions.” |
| T4 | T2 |  |  | Question-mode LLM (T2) | LLM asked reflective questions to develop the idea. | Participants on Prolific |  |  | p. 11 ✓ “Our final sample in the validation study consisted of N = 640 participants across six conditions.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Idea Quality | 1-7 scale | up | performance | rating | productivity_quality | output | Assessed by expert raters averaging originality and usefulness scales. | p. 2 ✓ “idea quality was assessed by expert raters with domain expertise in the automotive industry” |
| O2 | Idea Diversity | Cosine distance | up | performance | dispersion | performance_dispersion | output | Cosine distance to the leave-one-out centroid within the same experimental condition. | p. 2 ✓ “idea diversity was measured via text-embedding similarity of idea descriptions” |
| O3 | Perceived Idea Ownership | 1-7 Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported by participants using five items. | p. 2 ✓ “perceived ownership was self-reported by participants for the ideas they generated.” |
| O4 | Perceived Cognitive Workload | 0-100 scale | neutral | subjective |  | secondary_outcome | worker | Adapted from NASA-TLX, assessing perceived mental demand and effort. | p. 7 ✓ “To measure perceived cognitive workload, we adapted two items from the NASA-TLX [32], namely, perceived mental demand and effort.” |
| O5 | Creative Self-Efficacy | 1-7 Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported using three items adopted from Tierney and Farmer. | p. 7 ✓ “We also assessed creative self-efficacy via three items adopted from Tierney and Farmer” |
| O6 | Performance Expectancy | 1-7 Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported using items adopted from the UTAUT questionnaire. | p. 7 ✓ “We further adopted three user experience-related scales, namely, performance expectancy, effort expectancy, and hedonic motivation” |
| O7 | Effort Expectancy | 1-7 Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported using items adopted from the UTAUT questionnaire. | p. 7 ✓ “We further adopted three user experience-related scales, namely, performance expectancy, effort expectancy, and hedonic motivation” |
| O8 | Hedonic Motivation | 1-7 Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported using items adopted from the UTAUT questionnaire. | p. 7 ✓ “We further adopted three user experience-related scales, namely, performance expectancy, effort expectancy, and hedonic motivation” |
| O9 | Elaboration Depth | 1-5 ordinal scale | up | performance | rating | productivity_quality | output | Inductive qualitative content analysis of interaction logs by coders. | p. 7 ✓ “”; 𝛼 = .89). Additionally, we performed an inductive qualitative content analysis [35] to assess the participants’ elaboration depth in their interactions” |
| O10 | Purchase Intent | 1-7 scale | up | performance | rating | productivity_quality | output | Single intention-to-buy item rated by target consumer evaluators. | p. 11 ✓ “Following prior work, we added a single intention-to-buy item to the rating instrument [28].” |
| O11 | Attribution of Creative Thinking | 0 to 100 slider scale | neutral | subjective |  | secondary_outcome | worker | Self-reported perceived contribution using a slider (0=Human, 100=AI). | p. 11 ✓ “We also included one item assessing perceived contribution (“self vs. AI”) using a 0–100 slider scale to capture how participants attributed authorship” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3, Table 14, Figure 3 | In T1, Q versus C on O1. | p. 8 ✓ “Participants interacting with the question-mode (H1a: 𝑡 (481) = 2.49, 𝑝 = .020, 𝑑 = 0.36) and the model-led mode ... produced significantly higher quality ideas compared to the control condition without support.” |
| E2 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3, Table 14, Figure 3 | In T1, S versus C on O1. | p. 8 ✓ “In contrast, participants interacting with the suggestion-mode LLM ... and the vanilla LLM ... did not produce significantly higher quality ideas compared to the control condition without support.” |
| E3 | T1 | C3 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3, Table 14, Figure 3 | In T1, M versus C on O1. | p. 8 ✓ “Participants interacting with the question-mode (H1a: 𝑡 (481) = 2.49, 𝑝 = .020, 𝑑 = 0.36) and the model-led mode ... produced significantly higher quality ideas compared to the control condition without support.” |
| E4 | T1 | C2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3, Table 14, Figure 3 | In T1, V versus C on O1. | p. 8 ✓ “In contrast, participants interacting with the suggestion-mode LLM ... and the vanilla LLM ... did not produce significantly higher quality ideas compared to the control condition without support.” |
| E5 | T1 | T2 vs C3 | O2 | full sample |  | ai_vs_ai |  | Table 2, Table 3, Table 15, Figure 3 | In T1, Q versus M on O2. | p. 8 ✓ “participants using the question-mode LLM showed significantly higher diversity compared to the model-led LLM (H2a: 𝑡 (481) = 5.33, 𝑝 < .001, 𝑑 = 0.76).” |
| E6 | T1 | T2 vs C2 | O2 | full sample |  | ai_vs_ai |  | Table 2, Table 3, Table 15, Figure 3 | In T1, Q versus V on O2. | p. 8 ✓ “However, no significant differences in diversity were found between participants using the question-mode LLM and the vanilla LLM” |
| E7 | T1 | T1 vs C3 | O2 | full sample |  | ai_vs_ai |  | Table 2, Table 3, Table 15, Figure 3 | In T1, S versus M on O2. | p. 8 ✓ “Contrary to expectations, the suggestion-mode did not enhance idea diversity, as it showed no significant advantage over either the model-led (H3a... or the vanilla LLM (H3b...” |
| E8 | T1 | T1 vs C2 | O2 | full sample |  | ai_vs_ai |  | Table 2, Table 3, Table 15, Figure 3 | In T1, S versus V on O2. | p. 8 ✓ “Contrary to expectations, the suggestion-mode did not enhance idea diversity, as it showed no significant advantage over either the model-led (H3a... or the vanilla LLM (H3b...” |
| E9 | T1 | T2 vs C3 | O3 | full sample |  | ai_vs_ai |  | Table 2, Table 3, Table 16, Figure 3 | In T1, Q versus M on O3. | p. 8 ✓ “Participants using the question-mode LLM showed significantly higher perceived idea ownership than those interacting with a model-led LLM (H4a...” |
| E10 | T1 | T2 vs C2 | O3 | full sample |  | ai_vs_ai |  | Table 2, Table 3, Table 16, Figure 3 | In T1, Q versus V on O3. | p. 8 ✓ “Participants using the question-mode LLM showed significantly higher perceived idea ownership than those interacting with a model-led LLM (H4a... and than those using a vanilla LLM (H4b...” |
| E11 | T1 | T1 vs C3 | O3 | full sample |  | ai_vs_ai |  | Table 2, Table 3, Table 16, Figure 3 | In T1, S versus M on O3. | p. 8 ✓ “Participants using the suggestion-mode LLM did not differ significantly from the model-led LLM (H5a...” |
| E12 | T1 | T1 vs C2 | O3 | full sample |  | ai_vs_ai |  | Table 2, Table 3, Table 16, Figure 3 | In T1, S versus V on O3. | p. 8 ✓ “Participants using the suggestion-mode LLM did not differ significantly from the model-led LLM (H5a... or from the vanilla LLM (H5b...” |
| E13 | T1 | T2 vs C3 | O4 | full sample |  | ai_vs_ai |  | Table 2, Table 10, Figure 4 | In T1, Q versus M on O4. | p. 8 ✓ “Results showed that participants using the question-mode perceived significantly higher cognitive workload than participants using the model-led LLM (𝑡 (481) = 6.04, 𝑝 < .001, 𝑑 = 0.86) or the vanilla LLM” |
| E14 | T1 | C3 vs C2 | O4 | full sample |  | ai_vs_ai |  | Table 2, Table 10, Figure 4 | In T1, M versus V on O4. | p. 23 ✗ “M Model-led vs. Q Question-mode; M Model-led vs. V Vanilla; S Suggestion-mode vs. Q Question-mode; S Suggestion-mode vs. V Vanilla” |
| E15 | T1 | T1 vs T2 | O4 | full sample |  | ai_vs_ai |  | Table 2, Table 10, Figure 4 | In T1, S versus Q on O4. | p. 8 ✓ “A similar pattern emerged for the suggestion-mode condition, which also yielded significantly higher workload compared to both model-led ... and vanilla LLM” |
| E16 | T1 | T1 vs C2 | O4 | full sample |  | ai_vs_ai |  | Table 2, Table 10, Figure 4 | In T1, S versus V on O4. | p. 8 ✓ “A similar pattern emerged for the suggestion-mode condition, which also yielded significantly higher workload compared to both model-led ... and vanilla LLM” |
| E17 | T1 | T2 vs C4 | O2 | full sample |  | pre_vs_post |  | Table 13, Figure 5, Figure 6 | In T1, Q versus Pre_Q on O2. | p. 9 ✗ “We used linear mixed-effects with planned contrasts of estimated marginal means to analyze changes in idea diversity... diversity significantly increased for the question-mode” |
| E18 | T1 | C3 vs C6 | O2 | full sample |  | pre_vs_post |  | Table 13, Figure 5, Figure 6 | In T1, M versus Pre_M on O2. | p. 9 ✗ “We used linear mixed-effects with planned contrasts of estimated marginal means to analyze changes in idea diversity... Whereas for the model-led ... diversity decreased significantly” |
| E19 | T1 | T1 vs C5 | O2 | full sample |  | pre_vs_post |  | Table 13, Figure 5, Figure 6 | In T1, S versus Pre_S on O2. | p. 9 ✗ “We used linear mixed-effects with planned contrasts of estimated marginal means to analyze changes in idea diversity... and suggestion-mode condition ... diversity decreased significantly” |
| E20 | T1 | C3 vs T2 | O2 | pre vs post |  | interaction |  | Table 12 | In T1, M versus Q on O2, for pre vs post. | p. 24 ✗ “Model-Led (vs. Question-Mode); Suggestion-Mode (vs. Question-Mode); Time (Refined – Initial); Model-Led × Time; Suggestion-Mode × Time” |
| E21 | T1 | T1 vs T2 | O2 | pre vs post |  | interaction |  | Table 12 | In T1, S versus Q on O2, for pre vs post. | p. 24 ✗ “Model-Led (vs. Question-Mode); Suggestion-Mode (vs. Question-Mode); Time (Refined – Initial); Model-Led × Time; Suggestion-Mode × Time” |
| E22 | T1 | T2 vs C2 | O5 | full sample |  | ai_vs_ai |  | Figure 7, Table 2 | In T1, Q versus V on O5. | p. 10 ✓ “Instead, here we descriptively even observed higher hedonic motivation, along with greater effort and performance expectancy compared to the other conditions.” |
| E23 | T1 | T2 vs C2 | O6 | full sample |  | ai_vs_ai |  | Figure 7 | In T1, Q versus V on O6. | p. 10 ✓ “Instead, here we descriptively even observed higher hedonic motivation, along with greater effort and performance expectancy compared to the other conditions.” |
| E24 | T1 | T2 vs C2 | O7 | full sample |  | ai_vs_ai |  | Figure 7 | In T1, Q versus V on O7. | p. 10 ✓ “Instead, here we descriptively even observed higher hedonic motivation, along with greater effort and performance expectancy compared to the other conditions.” |
| E25 | T1 | T2 vs C2 | O8 | full sample |  | ai_vs_ai |  | Figure 7 | In T1, Q versus V on O8. | p. 10 ✓ “Instead, here we descriptively even observed higher hedonic motivation, along with greater effort and performance expectancy compared to the other conditions.” |
| E26 | T1 | T2 vs C2 | O9 | full sample |  | ai_vs_ai |  | Figure 7 | In T1, Q versus V on O9. | p. 10 ✓ “Instead, here we descriptively even observed higher hedonic motivation, along with greater effort and performance expectancy compared to the other conditions.” |
| E27 | T1 | T2 vs C3 | O5 | full sample |  | ai_vs_ai |  | Figure 7, Table 2 | In T1, Q versus M on O5. | p. 10 ✓ “Instead, here we descriptively even observed higher hedonic motivation, along with greater effort and performance expectancy compared to the other conditions.” |
| E28 | T1 | T2 vs C3 | O6 | full sample |  | ai_vs_ai |  | Figure 7 | In T1, Q versus M on O6. | p. 10 ✓ “Instead, here we descriptively even observed higher hedonic motivation, along with greater effort and performance expectancy compared to the other conditions.” |
| E29 | T1 | T2 vs C3 | O7 | full sample |  | ai_vs_ai |  | Figure 7 | In T1, Q versus M on O7. | p. 10 ✓ “Instead, here we descriptively even observed higher hedonic motivation, along with greater effort and performance expectancy compared to the other conditions.” |
| E30 | T1 | T2 vs C3 | O8 | full sample |  | ai_vs_ai |  | Figure 7 | In T1, Q versus M on O8. | p. 10 ✓ “Instead, here we descriptively even observed higher hedonic motivation, along with greater effort and performance expectancy compared to the other conditions.” |
| E31 | T1 | T2 vs C3 | O9 | full sample |  | ai_vs_ai |  | Figure 7 | In T1, Q versus M on O9. | p. 9 ✓ “As depicted in Figure 7, the question-mode successfully leveraged higher mental demand and effort to drive deeper idea elaboration.” |
| E32 | T1 | T1 vs C3 | O9 | full sample |  | ai_vs_ai |  | Figure 7 | In T1, S versus M on O9. | p. 10 ✓ “In contrast, participants interacting with the suggestion-mode had high perceived cognitive workload that did not translate into high elaboration depth.” |
| E33 | T2 | T4 vs C7 | O1 | full sample |  | ai_vs_no_ai |  | Table 4, Table 17 | In T2, Q2 versus C2 on O1. | p. 13 ✓ “As in the initial study, participants interacting with a question-mode (H1a... and model-led (one-shot) interaction mode (H1c... produced an idea with higher rated idea quality compared to participants without LLM support.” |
| E34 | T2 | T3 vs C7 | O1 | full sample |  | ai_vs_no_ai |  | Table 4, Table 17 | In T2, S2 versus C2 on O1. | p. 12 ✓ “Table 4: Summary of hypothesis tests (Study 2).” |
| E35 | T2 | C9 vs C7 | O1 | full sample |  | ai_vs_no_ai |  | Table 4, Table 17 | In T2, M2_1 versus C2 on O1. | p. 13 ✓ “As in the initial study, participants interacting with a question-mode (H1a... and model-led (one-shot) interaction mode (H1c... produced an idea with higher rated idea quality compared to participants without LLM support.” |
| E36 | T2 | C10 vs C7 | O1 | full sample |  | ai_vs_no_ai |  | Table 4, Table 17 | In T2, M2_i versus C2 on O1. | p. 13 ✓ “Participants in the added model-led condition with an iterative approach also produced ideas with higher quality compared to participants in the control condition (H1d...” |
| E37 | T2 | C8 vs C7 | O1 | full sample |  | ai_vs_no_ai |  | Table 4, Table 17 | In T2, V2 versus C2 on O1. | p. 12 ✓ “Table 4: Summary of hypothesis tests (Study 2).” |
| E38 | T2 | T4 vs C9 | O2 | full sample |  | ai_vs_ai |  | Table 4, Table 18 | In T2, Q2 versus M2_1 on O2. | p. 13 ✓ “participants in the question-mode condition again produced ideas with higher diversity compared to participants in the model-led (one-shot) condition (H2a...” |
| E39 | T2 | T4 vs C10 | O2 | full sample |  | ai_vs_ai |  | Table 4, Table 18 | In T2, Q2 versus M2_i on O2. | p. 13 ✓ “Contrary to our expectations, participants interacting with the question-mode did not produce ideas with higher diversity compared to participants in the iterative model-led condition (H2b” |
| E40 | T2 | T4 vs C8 | O2 | full sample |  | ai_vs_ai |  | Table 4, Table 18 | In T2, Q2 versus V2 on O2. | p. 12 ✓ “Table 4: Summary of hypothesis tests (Study 2).” |
| E41 | T2 | T3 vs C9 | O2 | full sample |  | ai_vs_ai |  | Table 4, Table 18 | In T2, S2 versus M2_1 on O2. | p. 13 ✓ “participants in the suggestion-mode also produced ideas with higher diversity compared to participants in both model-led conditions (H3a: 𝑡 (634” |
| E42 | T2 | T3 vs C10 | O2 | full sample |  | ai_vs_ai |  | Table 4, Table 18 | In T2, S2 versus M2_i on O2. | p. 13 ✓ “participants in the suggestion-mode also produced ideas with higher diversity compared to participants in both model-led conditions (H3a: 𝑡 (634” |
| E43 | T2 | T3 vs C8 | O2 | full sample |  | ai_vs_ai |  | Table 4, Table 18 | In T2, S2 versus V2 on O2. | p. 12 ✓ “Table 4: Summary of hypothesis tests (Study 2).” |
| E44 | T2 | T4 vs C9 | O3 | full sample |  | ai_vs_ai |  | Table 4, Table 19 | In T2, Q2 versus M2_1 on O3. | p. 13 ✓ “Participants interacting with the question-mode LLM perceived higher ownership than those using both model-led one-shot (H4a... and iterative (H4b...” |
| E45 | T2 | T4 vs C10 | O3 | full sample |  | ai_vs_ai |  | Table 4, Table 19 | In T2, Q2 versus M2_i on O3. | p. 13 ✓ “Participants interacting with the question-mode LLM perceived higher ownership than those using both model-led one-shot (H4a... and iterative (H4b...” |
| E46 | T2 | T4 vs C8 | O3 | full sample |  | ai_vs_ai |  | Table 4, Table 19 | In T2, Q2 versus V2 on O3. | p. 12 ✓ “Table 4: Summary of hypothesis tests (Study 2).” |
| E47 | T2 | T3 vs C9 | O3 | full sample |  | ai_vs_ai |  | Table 4, Table 19 | In T2, S2 versus M2_1 on O3. | p. 13 ✓ “Similarly, participants interacting with the suggestion-mode LLM showed higher ownership than those using the model-led iterative approach (H5b... though the difference with the model-led one-shot approach was marginally non-significant (H5a...” |
| E48 | T2 | T3 vs C10 | O3 | full sample |  | ai_vs_ai |  | Table 4, Table 19 | In T2, S2 versus M2_i on O3. | p. 13 ✓ “Similarly, participants interacting with the suggestion-mode LLM showed higher ownership than those using the model-led iterative approach (H5b... though the difference with the model-led one-shot approach was marginally non-significant (H5a...” |
| E49 | T2 | T3 vs C8 | O3 | full sample |  | ai_vs_ai |  | Table 4, Table 19 | In T2, S2 versus V2 on O3. | p. 12 ✓ “Table 4: Summary of hypothesis tests (Study 2).” |
| E50 | T2 | T4 vs C7 | O10 | full sample |  | ai_vs_no_ai |  | Figure 8 | In T2, Q2 versus C2 on O10. | p. 13 ✓ “interaction with the question-mode (𝑀 = 2.51, 𝑆𝐷 = 0.58) and model-led iterative condition (𝑀 = 2.50, 𝑆𝐷 = 0.56) showed the highest purchase intent ratings, while the suggestion-mode showed the lowest (𝑀 = 2.20, 𝑆𝐷 = 0.53), with model-led one-shot (𝑀 = 2.24, 𝑆𝐷 = 0.49), vanilla (𝑀 = 2.30, 𝑆𝐷 = 0.55), and control” |
| E51 | T2 | T3 vs C7 | O10 | full sample |  | ai_vs_no_ai |  | Figure 8 | In T2, S2 versus C2 on O10. | p. 13 ✓ “interaction with the question-mode (𝑀 = 2.51, 𝑆𝐷 = 0.58) and model-led iterative condition (𝑀 = 2.50, 𝑆𝐷 = 0.56) showed the highest purchase intent ratings, while the suggestion-mode showed the lowest (𝑀 = 2.20, 𝑆𝐷 = 0.53), with model-led one-shot (𝑀 = 2.24, 𝑆𝐷 = 0.49), vanilla (𝑀 = 2.30, 𝑆𝐷 = 0.55), and control” |
| E52 | T2 | C9 vs C7 | O10 | full sample |  | ai_vs_no_ai |  | Figure 8 | In T2, M2_1 versus C2 on O10. | p. 13 ✓ “interaction with the question-mode (𝑀 = 2.51, 𝑆𝐷 = 0.58) and model-led iterative condition (𝑀 = 2.50, 𝑆𝐷 = 0.56) showed the highest purchase intent ratings, while the suggestion-mode showed the lowest (𝑀 = 2.20, 𝑆𝐷 = 0.53), with model-led one-shot (𝑀 = 2.24, 𝑆𝐷 = 0.49), vanilla (𝑀 = 2.30, 𝑆𝐷 = 0.55), and control” |
| E53 | T2 | C10 vs C7 | O10 | full sample |  | ai_vs_no_ai |  | Figure 8 | In T2, M2_i versus C2 on O10. | p. 13 ✓ “interaction with the question-mode (𝑀 = 2.51, 𝑆𝐷 = 0.58) and model-led iterative condition (𝑀 = 2.50, 𝑆𝐷 = 0.56) showed the highest purchase intent ratings, while the suggestion-mode showed the lowest (𝑀 = 2.20, 𝑆𝐷 = 0.53), with model-led one-shot (𝑀 = 2.24, 𝑆𝐷 = 0.49), vanilla (𝑀 = 2.30, 𝑆𝐷 = 0.55), and control” |
| E54 | T2 | C8 vs C7 | O10 | full sample |  | ai_vs_no_ai |  | Figure 8 | In T2, V2 versus C2 on O10. | p. 13 ✓ “interaction with the question-mode (𝑀 = 2.51, 𝑆𝐷 = 0.58) and model-led iterative condition (𝑀 = 2.50, 𝑆𝐷 = 0.56) showed the highest purchase intent ratings, while the suggestion-mode showed the lowest (𝑀 = 2.20, 𝑆𝐷 = 0.53), with model-led one-shot (𝑀 = 2.24, 𝑆𝐷 = 0.49), vanilla (𝑀 = 2.30, 𝑆𝐷 = 0.55), and control” |
| E55 | T2 | T4 vs C9 | O4 | full sample |  | ai_vs_ai |  | Figure 9 | In T2, Q2 versus M2_1 on O4. | p. 28 ✓ “The perceived cognitive workload showed similar patterns to the initial study, with human-led conditions (question-mode... suggestion-mode...) showing higher values compared to the model-led conditions... aligning with perceived contribution (human vs. AI)” |
| E56 | T2 | T4 vs C9 | O11 | full sample |  | ai_vs_ai |  | Figure 9 | In T2, Q2 versus M2_1 on O11. | p. 28 ✓ “The perceived cognitive workload showed similar patterns to the initial study, with human-led conditions (question-mode... suggestion-mode...) showing higher values compared to the model-led conditions... aligning with perceived contribution (human vs. AI)” |
| E57 | T2 | T3 vs C9 | O4 | full sample |  | ai_vs_ai |  | Figure 9 | In T2, S2 versus M2_1 on O4. | p. 28 ✓ “The perceived cognitive workload showed similar patterns to the initial study, with human-led conditions (question-mode... suggestion-mode...) showing higher values compared to the model-led conditions... aligning with perceived contribution (human vs. AI)” |
| E58 | T2 | T3 vs C9 | O11 | full sample |  | ai_vs_ai |  | Figure 9 | In T2, S2 versus M2_1 on O11. | p. 28 ✓ “The perceived cognitive workload showed similar patterns to the initial study, with human-led conditions (question-mode... suggestion-mode...) showing higher values compared to the model-led conditions... aligning with perceived contribution (human vs. AI)” |
| E59 | T2 | T4 vs C10 | O4 | full sample |  | ai_vs_ai |  | Figure 9 | In T2, Q2 versus M2_i on O4. | p. 28 ✓ “The perceived cognitive workload showed similar patterns to the initial study, with human-led conditions (question-mode... suggestion-mode...) showing higher values compared to the model-led conditions... aligning with perceived contribution (human vs. AI)” |
| E60 | T2 | T4 vs C10 | O11 | full sample |  | ai_vs_ai |  | Figure 9 | In T2, Q2 versus M2_i on O11. | p. 28 ✓ “The perceived cognitive workload showed similar patterns to the initial study, with human-led conditions (question-mode... suggestion-mode...) showing higher values compared to the model-led conditions... aligning with perceived contribution (human vs. AI)” |
| E61 | T2 | T3 vs C10 | O4 | full sample |  | ai_vs_ai |  | Figure 9 | In T2, S2 versus M2_i on O4. | p. 28 ✓ “The perceived cognitive workload showed similar patterns to the initial study, with human-led conditions (question-mode... suggestion-mode...) showing higher values compared to the model-led conditions... aligning with perceived contribution (human vs. AI)” |
| E62 | T2 | T3 vs C10 | O11 | full sample |  | ai_vs_ai |  | Figure 9 | In T2, S2 versus M2_i on O11. | p. 28 ✓ “The perceived cognitive workload showed similar patterns to the initial study, with human-led conditions (question-mode... suggestion-mode...) showing higher values compared to the model-led conditions... aligning with perceived contribution (human vs. AI)” |

## b. The exhibits as printed

### Table 2 (p. 12) — Descriptive Statistics for Key Measures Across Experimental Conditions

Cells found on the page: 55/55 (table_cells).

| Condition | N | Idea quality Mean | Idea quality SD | Idea diversity Mean | Idea diversity SD | Perceived Ownership Mean | Perceived Ownership SD | Perceived Cognitive load Mean | Perceived Cognitive load SD | Creative self-efficacy Mean | Creative self-efficacy SD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Q Question Mode | 96 | 2.96 | 0.78 | 0.379 | 0.079 | 5.71 | 1.08 | 60.00 | 22.02 | 5.09 | 1.40 |
| S Suggestion Mode | 95 | 2.78 | 0.63 | 0.333 | 0.104 | 5.24 | 1.14 | 58.26 | 22.18 | 4.70 | 1.29 |
| M Model-Led | 101 | 3.11 | 0.74 | 0.309 | 0.059 | 5.03 | 1.24 | 40.94 | 21.89 | 4.63 | 1.40 |
| V Vanilla | 95 | 2.70 | 0.87 | 0.378 | 0.103 | 4.99 | 1.48 | 49.97 | 22.88 | 4.68 | 1.44 |
| C Control | 99 | 2.68 | 0.85 | 0.343 | 0.108 | 6.11 | 1.03 | 57.37 | 21.81 | 4.79 | 1.49 |

*Notes:* Note: All measures are reported as means and standard deviations. Idea diversity refers to within-condition similarity measures.

### Table 3 (p. 12) — Summary of hypothesis tests. Reported are 𝑡-statistics (with degrees of freedom) and associated 𝑝-values for each planned comparison. ✓ indicates the hypothesis was supported (𝑝 < 0.05); ✗ indicates it was not. Significance levels: ∗∗∗ : 𝑝 < 0.001; ∗∗ : 𝑝 < 0.01; ∗ : 𝑝 < 0.05.

Cells found on the page: 48/48 (table_cells).

| Hyp. | Comparison | 𝑡 (df) | 𝑝 | 𝑑 | Supported? |
|---|---|---|---|---|---|
| Idea quality |  |  |  |  |  |
| H1a | Q Question-mode > C control | 2.49 (481) | .020∗ | 0.36 | ✓ |
| H1b | S Suggestion-mode > C control | 0.91 (481) | .366 | 0.13 | ✗ |
| H1c | M Model-led > C control | 3.86 (481) | < .001∗∗∗ | 0.55 | ✓ |
| H1d | V Vanilla > C control | 0.13 (481) | .449 | 0.02 | ✗ |
| Idea diversity |  |  |  |  |  |
| H2a | Q Question-mode > M Model-led | 5.33 (481) | < .001∗∗∗ | 0.76 | ✓ |
| H2b | Q Question-mode > V Vanilla | 0.02 (481) | .984 | 0.003 | ✗ |
| H3a | S Suggestion-mode > M Model-led | 1.87 (481) | .093 | 0.27 | ✗ |
| H3b | S Suggestion-mode > V Vanilla | −3.37 (481) | .999 | −0.49 | ✗ |
| Perceived idea ownership |  |  |  |  |  |
| H4a | Q Question-mode > M Model-led | 3.97 (481) | < .001∗∗∗ | 0.57 | ✓ |
| H4b | Q Question-mode > V Vanilla | 4.15 (481) | < .001∗∗∗ | 0.60 | ✓ |
| H5a | S Suggestion-mode > M Model-led | 1.22 (481) | .151 | 0.18 | ✗ |
| H5b | S Suggestion-mode > V Vanilla | 1.44 (481) | .151 | 0.21 | ✗ |

*Notes:* Reported are 𝑡-statistics (with degrees of freedom) and associated 𝑝-values for each planned comparison. ✓ indicates the hypothesis was supported (𝑝 < 0.05); ✗ indicates it was not. Significance levels: ∗∗∗ : 𝑝 < 0.001; ∗∗ : 𝑝 < 0.01; ∗ : 𝑝 < 0.05.

### Table 4 (p. 12) — Summary of hypothesis tests (Study 2). Reported are 𝑧-statistics for the ordinal mixed model (idea quality) and 𝑡-statistics with degrees of freedom for linear models (idea diversity and perceived ownership), along with associated Holm-adjusted 𝑝-values and Cohen’s 𝑑 effect sizes. ✓ indicates the hypothesis was supported (𝑝 < 0.05); ✗ indicates it was not. Significance levels: ∗∗∗ : 𝑝 < 0.001; ∗∗ : 𝑝 < 0.01; ∗ : 𝑝 < 0.05.

Cells found on the page: 60/60 (table_cells).

| Hyp. | Comparison | 𝑧/𝑡 (df) | 𝑝 | 𝑑 | Supported? |
|---|---|---|---|---|---|
| Idea quality |  |  |  |  |  |
| H1a | Q Question-mode > C Control | 5.59 | < .001∗∗∗ | 0.49 | ✓ |
| H1b | S Suggestion-mode > C Control | 0.41 | .684 | 0.04 | ✗ |
| H1c | M M-led (1-shot) > C Control | 6.38 | < .001∗∗∗ | 0.50 | ✓ |
| H1d | M-I M-led (iter.) > C Control | 4.48 | < .001∗∗∗ | 0.39 | ✓ |
| H1e | V Vanilla > C Control | −0.94 | .826 | −0.08 | ✗ |
| Idea diversity |  |  |  |  |  |
| H2a | Q Question-mode > M M-led (1-shot) | 3.01 (634) | .006∗∗ | 0.39 | ✓ |
| H2b | Q Question-mode > M-I M-led (iter.) | 1.01 (634) | .400 | 0.14 | ✗ |
| H2c | Q Question-mode > V Vanilla | −3.35 (634) | .999 | −0.48 | ✗ |
| H3a | S Suggestion-mode > M M-led (1-shot) | 8.00 (634) | < .001∗∗∗ | 1.04 | ✓ |
| H3b | S Suggestion-mode > M-I M-led (iter.) | 5.54 (634) | < .001∗∗∗ | 0.79 | ✓ |
| H3c | S Suggestion-mode > V Vanilla | 1.11 (634) | .400 | 0.16 | ✗ |
| Perceived idea ownership |  |  |  |  |  |
| H4a | Q Question-mode > M M-led (1-shot) | 3.76 (634) | < .001∗∗∗ | 0.49 | ✓ |
| H4b | Q Question-mode > M-I M-led (iter.) | 9.32 (634) | < .001∗∗∗ | 1.33 | ✓ |
| H4c | Q Question-mode > V Vanilla | 6.91 (634) | < .001∗∗∗ | 1.00 | ✓ |
| H5a | S Suggestion-mode > M M-led (1-shot) | 1.58 (634) | .058 | 0.20 | ✗ |
| H5b | S Suggestion-mode > M-I M-led (iter.) | 7.36 (634) | < .001∗∗∗ | 1.05 | ✓ |
| H5c | S Suggestion-mode > V Vanilla | 4.96 (634) | < .001∗∗∗ | 0.71 | ✓ |

*Notes:* Reported are 𝑧-statistics for the ordinal mixed model (idea quality) and 𝑡-statistics with degrees of freedom for linear models (idea diversity and perceived ownership), along with associated Holm-adjusted 𝑝-values and Cohen’s 𝑑 effect sizes. ✓ indicates the hypothesis was supported (𝑝 < 0.05); ✗ indicates it was not. Significance levels: ∗∗∗ : 𝑝 < 0.001; ∗∗ : 𝑝 < 0.01; ∗ : 𝑝 < 0.05.

### Table 8 (p. 22) — Means, standard deviations, and of the main study

Cells found on the page: 60/60 (table_cells).

| Variable | M | SD | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1. Idea Quality | 2.85 | 0.79 | — |  |  |  |  |  |  |  |  |  |  |  |  |
| 2. Perceived Idea Ownership | 5.42 | 1.27 | .02 | — |  |  |  |  |  |  |  |  |  |  |  |
| 3. Idea Diversity | 0.35 | 0.10 | −.26∗∗ | .17∗ | — |  |  |  |  |  |  |  |  |  |  |
| 4. Creative Self-Efficacy | 4.78 | 1.41 | .10∗ | .62∗∗ | .01 | — |  |  |  |  |  |  |  |  |  |
| 5. Propensity to Trust Technology | 3.68 | 0.95 | .06 | .13∗ | .02 | .23∗∗ | — |  |  |  |  |  |  |  |  |
| 6. Perceived Cognitive Workload | 53.20 | 23.19 | .04 | .17∗ | −.05 | .03 | .18∗∗ | — |  |  |  |  |  |  |  |
| 7. Perceived Technology Agency | 3.06 | 0.74 | −.06 | −.21∗∗ | −.14 | −.18∗ | −.01 | .00 | — |  |  |  |  |  |  |
| 8. Performance Expectancy | 5.49 | 1.50 | 0.11 | −.11 | −.14 | .03 | .56∗∗ | .11 | .00 | — |  |  |  |  |  |
| 9. Effort Expectancy | 5.94 | 1.07 | .07 | .13 | −.02 | .18∗∗ | .44∗∗ | −.01 | −.04 | .66∗∗ | — |  |  |  |  |
| 10. Hedonic Motivation | 5.19 | 1.62 | .08 | .02 | −.04 | .19∗∗ | .60∗∗ | .07 | −.06 | .73∗∗ | .62∗∗ | — |  |  |  |
| 11. LLM Experience | 3.22 | 1.22 | .09∗ | .12∗∗ | −.02 | .19∗∗ | .52∗∗ | 0.00 | −.03 | .28∗∗ | .20∗∗ | .31∗∗ | — |  |  |
| 12. Age | 41.34 | 12.99 | .02 | −.01 | .04 | −.05 | .04 | .23∗∗ | −.05 | .04 | −.09 | −.01 | −.17∗∗ | — |  |
| 13. Total Study Time (Seconds) | 493.33 | 418.94 | .02 | −.05 | .10∗ | .05 | .08 | 0.18∗∗ | .00 | .09 | .01 | .04 | .00 | .21∗∗ | — |

*Notes:* Note: M and SD represent mean and standard deviation, respectively. * indicates p < .05; ** indicates p < .01.

### Table 9 (p. 23) — Integrated Coding Scheme: Mapping Themes (Levels) to Codes (CIEs)

Cells found on the page: 8/8 (table_cells).

| Theme (Level) | Applicable Codes (CIEs) | Description & Criteria | Depth Move |
|---|---|---|---|
| Level 1 LLM-led Echo | None (0 CIEs) | Pure Acceptance. User accepts LLM input as-is. No new characteristics are added. | Endorsement |
| Level 2 Minor Elaboration | Feature Mechanism Constraint Audience/Context | Integration of AI details. User adds codes (≥1), but these details were already provided by the AI. Core frame remains unchanged. | Surface Tweak |
| Level 3 Substantive Elaboration | Feature Mechanism Constraint Audience/Context Principle | Independent Detailing. User independently adds codes (≥1) that were not present in the AI input. Adds concrete conceptual detailing. | Conceptual Detailing |
| Level 4 Integrative Advancement | Integration / Architecture | Incremental New Idea. User combines, syncs, or restructures components to extend the same core concept based on LLM input. | Integration + Creation |
| Level 5 Human-led Reframing | Reframing / Pivot | Radical Innovation. User replaces the core frame or value logic so the concept serves a different primary purpose or audience. | Conceptual Pivot |

*Notes:* Note. The coding process followed a two-step logic: First, we analyzed every user interaction to identify the presence of any of the seven codes (CIEs), such as adding a Feature, Mechanism, or Constraint. Second, we assigned a thematic Level (1–5) based on the assigned codes and their source (AI vs. Human).

### Table 10 (p. 23) — Contrasts of perceived cognitive workload scores across conditions

Cells found on the page: 24/24 (table_cells).

| Contrast | Estimate | SE | 95% CI | 𝑡-ratio | 𝑝-value | Cohen’s 𝑑 |
|---|---|---|---|---|---|---|
| M Model-led vs. Q Question-mode | 19.06 | 3.16 | [12.86, 25.30] | 6.04 | <.0001*** | 0.86 |
| M Model-led vs. V Vanilla | 10.03 | 3.21 | [3.73, 16.30] | 3.13 | 0.0037** | 0.45 |
| S Suggestion-mode vs. Q Question-mode | 17.32 | 3.17 | [11.10, 23.50] | 5.47 | <.0001*** | 0.78 |
| S Suggestion-mode vs. V Vanilla | 8.29 | 3.21 | [1.97, 14.60] | 2.58 | 0.0102* | 0.37 |

*Notes:* Notes: 𝑝-values are adjusted using the Holm–Bonferroni method; reported 95% confidence intervals are unadjusted; effect sizes are Cohen’s 𝑑. * 𝑝 < .05; ** 𝑝 < .01; *** 𝑝 < .001.

### Table 11 (p. 23) — Linear Regression: Perceived Ownership on Perceived Cognitive Workload

Cells found on the page: 11/11 (table_cells).

| Variable | B | 𝛽 | SE | 95% CI | 𝑡-value | 𝑝 |
|---|---|---|---|---|---|---|
| Constant | 4.92 | – | 0.14 | [4.64, 5.20] | 34.47 | <.001*** |
| Perceived cognitive workload (NASA-TLX) | 0.01 | 0.17 | 0.002 | [0.005, 0.014] | 3.83 | <.001*** |

*Notes:* Notes: 𝑅2 = .029, Adjusted 𝑅2 = .027, 𝐹 (1, 484) = 14.64, 𝑝 < .001. Standardized (𝛽 ) and unstandardized (𝐵) regression coefficients are reported. SE = standard error; CI = confidence interval. ∗𝑝 < .05, ∗∗𝑝 < .01, ∗∗∗𝑝 < .001.

### Table 12 (p. 24) — Fixed Effects from Linear Mixed-Effects Model for Idea Diversity

Cells found on the page: 34/34 (table_cells).

**Panel Fixed Effects**

**Fixed Effects**
| Effect | Estimate | SE | t | p | 95% CI |
|---|---|---|---|---|---|
| Intercept | 0.366 | 0.009 | 38.61 | <.001 | [0.347, 0.384] |
| Model-Led (vs. Question-Mode) | 0.132 | 0.013 | 9.94 | <.001 | [0.106, 0.157] |
| Suggestion-Mode (vs. Question-Mode) | 0.001 | 0.013 | 0.09 | .930 | [-0.025, 0.028] |
| Time (Refined – Initial) | 0.067 | 0.009 | 7.24 | <.001 | [0.049, 0.085] |
| Model-Led × Time | -0.157 | 0.013 | -12.06 | <.001 | [-0.182, -0.131] |
| Suggestion-Mode × Time | -0.093 | 0.013 | -7.08 | <.001 | [-0.119, -0.067] |

**Panel Random Effects**

**Random Effects**
| Component | Variance | SD |
|---|---|---|
| Participant (Intercept) | 0.0045 | 0.067 |
| Residual | 0.0041 | 0.064 |

*Notes:* Notes: Results of linear mixed-effects models predicting idea diversity change (refined–initial) as a function of LLM interaction mode (Question-Mode baseline) and time. Reported are fixed-effect estimates with standard errors, 𝑡 -values, 𝑝-values, and 95% confidence intervals, as well as random intercept variance components for participants.

### Table 13 (p. 24) — Contrasts: Within-Condition Changes in Idea Diversity

Cells found on the page: 15/15 (table_cells).

| Condition | Change | SE | t | p | 95% CI |
|---|---|---|---|---|---|
| Question-mode | 0.067 | 0.009 | 7.20 | <.001*** | [0.049, 0.086] |
| Model-Led | -0.089 | 0.009 | –9.80 | <.001*** | [–0.107, –0.071] |
| Suggestion-mode | -0.026 | 0.009 | –2.78 | .006** | [–0.045, –0.008] |

*Notes:* Notes: Estimated mean change scores in diversity (Refined–Initial) by condition. Reported are estimated changes with standard errors, 𝑡 -tests, 𝑝-values, and unadjusted 95% confidence intervals. Significance levels: * 𝑝 < .05, ** 𝑝 < .01, *** 𝑝 < .001.

### Table 14 (p. 25) — Robustness check: Hypothesis tests for idea quality with non-parametric Kruskal–Wallis test

Cells found on the page: 20/20 (table_cells).

| Hyp. | Comparison | 𝑧 | 𝑟 | 𝑝 | 𝑝adj |
|---|---|---|---|---|---|
| Idea quality |  |  |  |  |  |
| H1a | Q Question-mode > C Control | 2.23 | 0.16 | .013∗ | .090 |
| H1b | S Suggestion-mode > C Control | 1.07 | 0.08 | .143 | .500 |
| H1c | M Model-led > C Control | 3.88 | 0.28 | < .001∗∗∗ | .001∗∗ |
| H1d | V Vanilla > C Control | 0.21 | 0.02 | .415 | .500 |

*Notes:* Notes: An omnibus Kruskal–Wallis test revealed significant differences in idea quality across interaction modes (𝜒 2 (4) = 20.50, 𝑝 < .001). Pairwise comparisons were conducted using Dunn’s post hoc test. Reported are 𝑧-statistics, Holm-adjusted one-sided 𝑝-values (across all 10 pairwise comparisons), and 𝑟 effect sizes; only hypothesis-relevant comparisons are shown. Significance levels: * 𝑝 < .05, ** 𝑝 < .01, *** 𝑝 < .001. The non-significant adjusted 𝑝-value for idea quality is likely a consequence of correcting for all 10 pairwise comparisons. Only hypothesis-relevant comparisons are reported.

### Table 15 (p. 25) — Robustness check: Hypothesis tests for idea diversity with non-parametric Kruskal–Wallis test

Cells found on the page: 32/32 (table_cells).

| Hyp. | Comparison | Parametric test 𝑡 (df) | Parametric test 𝑝 | Parametric test 𝑑 | Dunn’s test 𝑧 | Dunn’s test 𝑝 | Dunn’s test 𝑝adj | Dunn’s test 𝑟 |
|---|---|---|---|---|---|---|---|---|
| Idea diversity |  |  |  |  |  |  |  |  |
| H2a | Q Question-mode > M Model-led | 5.20 (481) | < .001∗∗∗ | 0.74 | 5.72 | < .001∗∗∗ | < .001∗∗∗ | 0.41 |
| H2b | Q Question-mode > V Vanilla | 0.27 (481) | .791 | 0.04 | 0.14 | .444 | .500 | 0.01 |
| H3a | S Suggestion-mode > M Model-led | 1.45 (481) | .223 | 0.21 | 2.40 | .008∗∗ | .024∗ | 0.17 |
| H3b | S Suggestion-mode > V Vanilla | −3.42 (481) | .999 | −0.49 | −3.11 | .999 | .993 | −0.23 |

*Notes:* Notes: An omnibus Kruskal–Wallis test revealed significant differences in idea diversity across interaction modes (𝜒 2 (4) = 46.11, 𝑝 < .001). Pairwise comparisons were conducted using Dunn’s post hoc test. Reported are 𝑧-statistics, unadjusted and Holm-adjusted one-sided 𝑝-values (across all 10 pairwise comparisons), and 𝑟 effect sizes; only hypothesis-relevant comparisons are shown. Significance levels: * 𝑝 < .05, ** 𝑝 < .01, *** 𝑝 < .001.

### Table 16 (p. 25) — Robustness check: Hypothesis tests for perceived idea ownership with non-parametric Kruskal–Wallis test

Cells found on the page: 20/20 (table_cells).

| Hyp. | Comparison | 𝑧 | 𝑝 | 𝑝adj | 𝑟 |
|---|---|---|---|---|---|
| Perceived idea ownership |  |  |  |  |  |
| H4a | Q Question-mode > M Model-led | 3.88 | < .001∗∗∗ | < .001∗∗∗ | 0.28 |
| H4b | Q Question-mode > V Vanilla | 3.42 | < .001∗∗∗ | .002∗∗ | 0.25 |
| H5a | S Suggestion-mode > M Model-led | 0.93 | .177 | .500 | 0.07 |
| H5b | S Suggestion-mode > V Vanilla | 0.52 | .301 | .500 | 0.04 |

*Notes:* Notes: An omnibus Kruskal–Wallis test revealed significant differences in perceived idea ownership across interaction modes (𝜒 2 (4) = 61.96, 𝑝 < .001). Pairwise comparisons were conducted using Dunn’s post hoc test. Reported are 𝑧-statistics, unadjusted and Holm-adjusted one-sided 𝑝-values (across all 10 pairwise comparisons), and 𝑟 effect sizes; only hypothesis-relevant comparisons are shown. Significance levels: * 𝑝 < .05, ** 𝑝 < .01, *** 𝑝 < .001.

### Table 17 (p. 26) — Robustness check: Hypothesis tests for idea quality with ordinal mixed model

Cells found on the page: 26/26 (table_cells).

| Hyp. | Comparison | Estimate | SE | 𝑧 | 𝑝 |
|---|---|---|---|---|---|
| Idea quality |  |  |  |  |  |
| H1a | Q Question-mode > C Control | 0.86 | 0.16 | 5.55 | < .001∗∗∗ |
| H1b | S Suggestion-mode > C Control | 0.02 | 0.15 | 0.13 | .899 |
| H1c | M M-led (1-shot) > C Control | 0.87 | 0.14 | 6.21 | < .001∗∗∗ |
| H1d | M-I M-led (iter.) > C Control | 0.68 | 0.15 | 4.38 | < .001∗∗∗ |
| H1e | V Vanilla > C Control | −0.17 | 0.16 | −1.09 | .899 |

*Notes:* Notes: Pairwise comparisons of interaction modes on idea quality using an ordinal mixed model approach (cumulative link mixed model with random intercepts for idea and evaluator). Reported are estimates on the log-odds scale, standard errors, 𝑧-statistics, and Holm-adjusted 𝑝-values (one-sided, right-tailed tests). Estimates represent the change in log-odds of being in a higher quality category compared to the control condition. The overall support for the hypotheses is robust and equivalent to the parametric linear mixed model test. Significance levels: * 𝑝 < .05, ** 𝑝 < .01, *** 𝑝 < .001.

### Table 18 (p. 26) — Robustness check: Hypothesis tests for idea diversity with logit-transformed values

Cells found on the page: 50/50 (table_cells).

| Hyp. | Comparison | Parametric test 𝑡 (df) | Parametric test 𝑝 | Parametric test 𝑑 | Dunn’s test 𝑧 | Dunn’s test 𝑝 | Dunn’s test 𝑝adj | Dunn’s test 𝑟 |
|---|---|---|---|---|---|---|---|---|
| Idea diversity |  |  |  |  |  |  |  |  |
| H2a | Q Question-mode > M M-led (1-shot) | 3.34 (634) | .002∗∗ | 0.44 | 3.28 | .001∗∗ | .004∗∗ | 0.21 |
| H2b | Q Question-mode > M-I M-led (iter.) | 1.11 (634) | .396 | 0.16 | 0.95 | .171 | .218 | 0.07 |
| H2c | Q Question-mode > V Vanilla | −3.22 (634) | .999 | −0.47 | −2.51 | .994 | .969 | −0.18 |
| H3a | S Suggestion-mode > M M-led (1-shot) | 8.20 (634) | < .001∗∗∗ | 1.06 | 7.72 | < .001∗∗∗ | < .001∗∗∗ | 0.49 |
| H3b | S Suggestion-mode > M-I M-led (iter.) | 5.51 (634) | < .001∗∗∗ | 0.78 | 4.97 | < .001∗∗∗ | < .001∗∗∗ | 0.35 |
| H3c | S Suggestion-mode > V Vanilla | 1.12 (634) | .396 | 0.16 | 1.46 | .073 | .218 | 0.10 |

*Notes:* Notes: An omnibus Kruskal–Wallis test revealed significant differences in idea diversity across interaction modes (𝜒 2 (5) = 117.72, 𝑝 < .001). Pairwise comparisons were conducted using parametric (linear mixed model) and non-parametric (Dunn’s test) approaches. For the parametric test, reported are 𝑡 -statistics with degrees of freedom, Holm-adjusted one-sided 𝑝-values (across the 6 contrasts), and Cohen’s 𝑑 effect sizes. For the non-parametric test, reported are 𝑧-statistics, Holm-adjusted one-sided 𝑝-values (across all 15 pairwise comparisons), and 𝑟 effect sizes; only hypothesis-relevant comparisons are shown. Significance levels: * 𝑝 < .05, ** 𝑝 < .01, *** 𝑝 < .001.

### Table 19 (p. 26) — Robustness check: Hypothesis tests for perceived idea ownership with non-parametric Kruskal–Wallis test

Cells found on the page: 32/32 (table_cells).

| Hyp. | Comparison | 𝑧 | 𝑝 | 𝑝adj | 𝑟 |
|---|---|---|---|---|---|
| Perceived idea ownership |  |  |  |  |  |
| H3a | Q Question-mode > M M-led (1-shot) | 7.82 | < .001∗∗∗ | < .001∗∗∗ | 0.56 |
| H3b | Q Question-mode > M-I M-led (iter.) | 3.52 | < .001∗∗∗ | .001∗∗ | 0.22 |
| H3c | Q Question-mode > V Vanilla | 5.57 | < .001∗∗∗ | < .001∗∗∗ | 0.40 |
| H4a | S Suggestion-mode > M M-led (1-shot) | 5.93 | < .001∗∗∗ | < .001∗∗∗ | 0.42 |
| H4b | S Suggestion-mode > M-I M-led (iter.) | 1.43 | .076 | .076 | 0.09 |
| H4c | S Suggestion-mode > V Vanilla | 3.70 | < .001∗∗∗ | .001∗∗ | 0.27 |

*Notes:* Notes: An omnibus Kruskal–Wallis test revealed significant differences in perceived idea ownership across interaction modes (𝜒 2 (5) = 130.38, 𝑝 < .001). Pairwise comparisons were conducted using Dunn’s post hoc test. Reported are 𝑧-statistics, Holm-adjusted one-sided 𝑝-values (across all 15 pairwise comparisons), and 𝑟 effect sizes; only hypothesis-relevant comparisons are shown. Significance levels: * 𝑝 < .05, ** 𝑝 < .01, *** 𝑝 < .001.

### Figure 1 (p. 2) — Figure 1: Overview of the study procedure of the main study. (A) Participants (𝑁 = 486) were randomly assigned to one of five conditions: four LLM variants (vanilla, model-led, suggestion, question) or a control group without support. (B) Before submitting their final ideas, all participants were instructed to refine their idea using the LLM. (C) Finally, idea quality was assessed by expert raters with domain expertise in the automotive industry; idea diversity was measured via text-embedding similarity of idea descriptions; and perceived ownership was self-reported by participants for the ideas they generated.

The figure illustrates the study procedure, including sample size and suggestion labels.

| label | value |
|---|---|
| Participants | 𝑁 = 486 |
| Suggestion | 1 |
| Suggestion | 2 |
| Suggestion | 3 |

Numbers found on the page: 4/4.

### Figure 3 (p. 9) — Figure 3: Distribution of idea diversity, idea quality, and perceived idea ownership across experimental conditions. Violin plots show the probability density of each measure, with wider sections indicating more frequent values. The boxplots show the interquartile ranges as well as the min/max, and the white dots indicate the medians.

Violin plots for Idea Quality, Idea Diversity, and Perceived Idea Ownership across conditions, showing scale axes.

| label | value |
|---|---|
| Idea Quality Axis | 0 |
| Idea Quality Axis | 1 |
| Idea Quality Axis | 2 |
| Idea Quality Axis | 3 |
| Idea Quality Axis | 4 |
| Idea Quality Axis | 5 |
| Idea Quality Axis | 6 |
| Idea Quality Axis | 7 |
| Idea Diversity Axis | 0.00 |
| Idea Diversity Axis | 0.25 |
| Idea Diversity Axis | 0.50 |
| Idea Diversity Axis | 0.75 |
| Perceived Idea Ownership Axis | 0 |
| Perceived Idea Ownership Axis | 2 |
| Perceived Idea Ownership Axis | 4 |
| Perceived Idea Ownership Axis | 6 |

Numbers found on the page: 16/16.

### Figure 4 (p. 9) — Figure 4: Distribution of perceived cognitive workload across experimental conditions. Violin plots show the probability density of each measure, with wider sections indicating more frequent values. The boxplots show the interquartile ranges as well as the min/max, and the white dots indicate the medians.

Violin plots of perceived cognitive workload across conditions, with y-axis values from 0 to 100.

| label | value |
|---|---|
| Perceived Cognitive Workload Axis | 0 |
| Perceived Cognitive Workload Axis | 20 |
| Perceived Cognitive Workload Axis | 40 |
| Perceived Cognitive Workload Axis | 60 |
| Perceived Cognitive Workload Axis | 80 |
| Perceived Cognitive Workload Axis | 100 |

Numbers found on the page: 6/6.

### Figure 6 (p. 10) — Figure 6: Within-subject in idea diversity from initial to refined ideas. Both initial and refined ideas are measured against the centroid of initial ideas within each condition to track within-subject movement (which we refer to as “diversity score”). Gray lines show individual participant trajectories, thick colored lines show condition averages, and the dotted line represents the overall average across all conditions.

Line plots for idea diversity across three conditions, showing diversity scores on the y-axis from 0.2 to 0.8.

| label | value |
|---|---|
| Diversity Score Axis | 0.2 |
| Diversity Score Axis | 0.4 |
| Diversity Score Axis | 0.6 |
| Diversity Score Axis | 0.8 |

Numbers found on the page: 4/4.

### Figure 7 (p. 11) — Figure 7: Comparative profile of user experience and cognitive demand. The radar chart displays mean scores across seven dimensions for each interaction mode (distinguished by color). The user experience-related measures as well as perceived ownership and creative self-efficacy were measured on 7-point Likert scales. Elaboration depth (derived from coding levels 1–5) and perceived cognitive workload (mean of mental demand and mental effort, 0–100) were linearly rescaled to a 1–7 range to facilitate visual comparison.

Radar chart showing mean scores for user experience and cognitive demand, mapped to a 1 to 7 scale.

| label | value |
|---|---|
| Scale axis | 1 |
| Scale axis | 2 |
| Scale axis | 3 |
| Scale axis | 4 |
| Scale axis | 5 |
| Scale axis | 6 |
| Scale axis | 7 |

Numbers found on the page: 7/7.

### Figure 8 (p. 27) — Figure 8: Purchase intent varies across AI interaction modes. Mean purchase intent ratings with 95% confidence intervals across five conditions (scale: 1–7).

Bar chart with error bars showing purchase intent means from 2.1 to 2.6 on the y-axis.

| label | value |
|---|---|
| Purchase Intent Mean | 2.1 |
| Purchase Intent Mean | 2.2 |
| Purchase Intent Mean | 2.3 |
| Purchase Intent Mean | 2.4 |
| Purchase Intent Mean | 2.5 |
| Purchase Intent Mean | 2.6 |

Numbers found on the page: 6/6.

### Figure 9 (p. 28) — Figure 9: Perceived cognitive workload (bars) and attribution of creative thinking (blue line) across conditions. Cognitive workload was measured using NASA-TLX on a 0–100 scale. Attribution of creative thinking was assessed with the question “Who did more of the creative thinking required to develop the idea?” (0 = Human did most of the thinking, 100 = AI did most of the thinking). Error bars represent standard errors. The perceived cognitive workload showed similar patterns to the initial study, with human-led conditions (question-mode 𝑀 = 57.14, 𝑆𝐷 = 17.91; suggestion-mode 𝑀 = 52.42, 𝑆𝐷 = 21.87) showing higher values compared to the model-led conditions (model-led iterative 𝑀 = 46.01, 𝑆𝐷 = 23.03; model-led one-shot 𝑀 = 44.04, 𝑆𝐷 = 22.46), aligning with perceived contribution (human vs. AI) except for the model-led one-shot condition (𝑀 = 39.98, 𝑆𝐷 = 25.72) which showed similar perceived AI contribution to suggestion-mode (𝑀 = 40.34, 𝑆𝐷 = 27.12).

Bar chart with a line overlay, measuring cognitive workload and attribution of creative thinking on axes from 0 to 100.

| label | value |
|---|---|
| Cognitive Workload Axis / Attribution Axis | 0 |
| Cognitive Workload Axis / Attribution Axis | 25 |
| Cognitive Workload Axis / Attribution Axis | 50 |
| Cognitive Workload Axis / Attribution Axis | 75 |
| Cognitive Workload Axis / Attribution Axis | 100 |

Numbers found on the page: 5/5.

### Numbers stated in the text

- p. 1 ✓ “To address this research question, we conducted a pre-registered randomized controlled experiment (𝑁 = 486).” — Sample size for the initial randomized controlled experiment.
- p. 1 ✓ “In particular, we compared five different conditions: (1) a human-led question-mode, where the LLM asked reflective questions that should trigger human thinking; (2) a human-led suggestion-mode, where the LLM provided tips to refine the idea; (3) a model-led mode in which LLMs proactively refined participants’ ideas; (4) a vanilla LLM, with the default behavior of the LLM that was left unchanged; and (5) a control group without any LLM support.” — The five experimental conditions compared in the study.
- p. 1 ✓ “We independently validated our findings on LLM-enabled co-creation in the more naturalistic setting of product ideation (i.e., in a second, preregistered experiment with 𝑁 = 640 participants).” — Sample size for the validation experiment.
- p. 3 ✓ “(1) Empirically, we provide the first large-scale controlled experimental evaluation (total 𝑁 = 1, 126) directly comparing model-led and human-led interaction modes with LLMs in a complex creativity task, which shows that model-led idea refinement improves idea quality at the cost of idea diversity and perceived idea ownership.” — Total sample size combined for both experiments.
- p. 5 ✓ “To empirically assess our hypotheses, we performed a preregistered (https://aspredicted.org/nf5r-cmrt.pdf ) randomized controlled experiment with 𝑁 = 502 participants.” — The original recruited sample size for the first experiment before exclusions.
- p. 5 ✓ “To detect at least a medium effect size (𝑑 = 0.5) with 80% power and 𝛼 = 0.0125 (Bonferroni correction as a conservative proxy for Holm), we needed approximately 78 participants per group.” — Power analysis specifying effect size, power, alpha, and required sample per group.
- p. 5 ✓ “To account for potential exclusions such as due to attention checks, we aimed for 100 participants per group as preregistered.” — Target sample size per group for the experiment.
- p. 5 ✓ “Overall, N = 502 participants from the U.K. were recruited via the platform Prolific.” — The initial number of participants recruited.
- p. 5 ✓ “Inclusion criteria for our experiment were a minimum age of 18, English as a first language, an approval rate of at least 98%, and at least 50 previous submissions.” — Participant inclusion criteria constraints on age, approval rate, and submission count.
- p. 5 ✓ “The final sample consisted of participants with an age range of 18 to 78 years (M = 41.34, SD = 12.99); 49.21% identified as female, 50.61% as male, and one participant preferred not to disclose their gender.” — Age demographics and gender breakdown of the final sample.
- p. 5 ✓ “Following our preregistered exclusion criteria, we removed participants who failed at least one attention check (10 participants), acknowledged unauthorized AI use during the study (2 participants), provided nonsense answers (2 participants), participated more than once (1 participant), or did not finish the questionnaire (1 participant).” — Number of participants excluded based on specific criteria.
- p. 5 ✓ “This resulted in a final sample of N = 486 participants.” — Final usable sample size for the main experiment.
- p. 7 ✓ “As recommended, four domain experts—each with at least five months of experience in the innovation department of a major automotive manufacturer—rated all ideas independently on an originality and usefulness scale (the scale was adapted from Lee and Chung [51]).” — Number of expert raters and their minimum experience time.
- p. 7 ✓ “The consistency between the raters reached an ICC (3,k) = .60 and is thus considered “good” according to Cicchetti [10].” — Intraclass correlation coefficient representing inter-rater reliability.
- p. 7 ✓ “Participants indicate their ratings on a 7-point Likert scale (i.e., “I have made substantial contributions to the content of the resulting idea”).” — Scale points for the perceived idea ownership questionnaire.
- p. 7 ✓ “The items showed an internal consistency of 𝛼 = .87.” — Cronbach's alpha for perceived idea ownership items.
- p. 7 ✓ “Participants provided their ratings on a 0–100 slider scale (e.g., “How mentally demanding was the task?”). The two items were strongly correlated (𝑟 = .77).” — Slider scale range and correlation between the two cognitive workload items.
- p. 7 ✓ “These scales were adopted from the UTAUT questionnaire [83] and internal consistency for the scales ranged from 𝛼 = .92 to .97.” — Cronbach's alpha range for user experience-related scales.
- p. 7 ✓ “We also assessed creative self-efficacy via three items adopted from Tierney and Farmer [79] (i.e., “I was good at coming up with novel ways to repurpose vehicle features”; 𝛼 = .89).” — Cronbach's alpha for the creative self-efficacy scale.
- p. 8 ✓ “Statistical significance for all hypothesis tests was set at 𝛼 = .05.” — Alpha level used for hypothesis testing significance.
- p. 8 ✓ “Participants interacting with the question-mode (H1a: 𝑡 (481) = 2.49, 𝑝 = .020, 𝑑 = 0.36) and the model-led mode (H1c: 𝑡 (481) = 3.86, 𝑝 < .001, 𝑑 = 0.55) produced significantly higher quality ideas compared to the control condition without support.” — Effect estimates and test statistics for idea quality improvements (H1a and H1c).
- p. 8 ✓ “In contrast, participants interacting with the suggestion-mode LLM (H1b: 𝑡 (481) = 0.91, 𝑝 = .366, 𝑑 = 0.13) and the vanilla LLM (H1d: 𝑡 (481) = 0.13, 𝑝 = .449, 𝑑 = 0.02) did not produce significantly higher quality ideas compared to the control condition without support.” — Non-significant effect estimates and test statistics for idea quality (H1b and H1d).
- p. 8 ✓ “As expected, participants using the question-mode LLM showed significantly higher diversity compared to the model-led LLM (H2a: 𝑡 (481) = 5.33, 𝑝 < .001, 𝑑 = 0.76).” — Effect estimate and test statistics for increased diversity in question-mode vs model-led (H2a).
- p. 8 ✓ “However, no significant differences in diversity were found between participants using the question-mode LLM and the vanilla LLM (H2b: 𝑡 (481) = 0.02, 𝑝 = .983, 𝑑 = 0.003).” — Non-significant difference in diversity between question-mode and vanilla (H2b).
- p. 8 ✓ “Contrary to expectations, the suggestion-mode did not enhance idea diversity, as it showed no significant advantage over either the model-led (H3a: 𝑡 (481) = 1.87, 𝑝 = .093, 𝑑 = 0.29) or the vanilla LLM (H3b: 𝑡 (481) = −3.37, 𝑝 = .999, 𝑑 = −0.49).” — Non-significant effect estimates for idea diversity using suggestion-mode (H3a and H3b).
- p. 8 ✓ “Participants using the question-mode LLM showed significantly higher perceived idea ownership than those interacting with a model-led LLM (H4a: 𝑡 (481) = 3.97, 𝑝 < .001, 𝑑 = 0.57) and than those using a vanilla LLM (H4b: 𝑡 (481) = 4.15, 𝑝 < .001, 𝑑 = 0.60).” — Effect estimates and test statistics for higher perceived ownership in question-mode (H4a, H4b).
- p. 8 ✓ “Participants using the suggestion-mode LLM did not differ significantly from the model-led LLM (H5a: 𝑡 (481) = 1.22, 𝑝 = .151, 𝑑 = 0.18) or from the vanilla LLM (H5b: 𝑡 (481) = 1.44, 𝑝 = .151, 𝑑 = 0.21).” — Non-significant differences in perceived ownership for suggestion-mode vs others (H5a, H5b).
- p. 8 ✓ “Results showed that participants using the question-mode perceived significantly higher cognitive workload than participants using the model-led LLM (𝑡 (481) = 6.04, 𝑝 < .001, 𝑑 = 0.86) or the vanilla LLM (𝑡 (481) = 3.13, 𝑝 = .004, 𝑑 = 0.45).” — Effect estimates and test statistics showing higher cognitive workload for the question-mode.
- p. 8 ✓ “A similar pattern emerged for the suggestion-mode condition, which also yielded significantly higher workload compared to both model-led (𝑡 (481) = 5.47, 𝑝 < .001, 𝑑 = 0.78) and vanilla LLM (𝑡 (481) = 2.58, 𝑝 = .010, 𝑑 = 0.37).” — Effect estimates and test statistics showing higher cognitive workload for the suggestion-mode.
- p. 8 ✓ “We further ran a linear regression predicting perceived ownership from cognitive workload, which was a significant positive predictor (𝛽 = 0.17, 𝑡 (484) = 3.83, 𝑝 < .001).” — Regression results predicting perceived ownership based on cognitive workload.
- p. 8 ✓ “However, the model explained only a small proportion of the variance in perceived ownership (𝑅 2 = .03).” — R-squared value showing explained variance for the perceived ownership model.
- p. 9 ✓ “Whereas for the model-led (Δ = −0.09, 95% CI [−0.11, −0.07], 𝑡 (295) = −9.80, 𝑝 < .001) and suggestion-mode condition (Δ = −0.03, 95% CI [−0.04, −0.01], 𝑡 (295) = −2.67, 𝑝 = .006), diversity decreased significantly, diversity significantly increased for the question-mode (Δ = 0.07, 95% CI [0.05, 0.09], 𝑡 (295) = 7.20, 𝑝 < .001).” — Within-subject changes in idea diversity estimated through mixed models.
- p. 9 ✓ “To obtain further insights into the user interactions, we qualitatively coded a randomly selected subset of 20 conversations per condition (80 ideas in total) to assess the elaboration depth of participants’ contributions.” — Sample size for the qualitative coding to assess participant elaboration depth.
- p. 9 ✓ “Two trained raters independently assessed all ideas. Initial inter-rater agreement was substantial (weighted 𝜅 = 0.628).” — Inter-rater reliability score for the qualitative coding of elaboration depth.
- p. 9 ✓ “The majority of participants in the model-led condition tended to simply accept the model refinement without further elaboration (90% of participants).” — Percentage of participants in the model-led condition who accepted model refinement directly.
- p. 9 ✓ “Interestingly, people in the suggestion-mode condition did not deeply elaborate on the LLM suggestions but rather added some details, like additional features, to their ideas, which were already suggested by the LLM (25% did not elaborate at all, 55% with minor elaboration).” — Breakdown of elaboration depth levels within the suggestion-mode condition.
- p. 9 ✓ “In the question-mode, however, people substantially elaborated based on the interaction with the LLM (60%), and 40% even went further and added an incrementally new idea.” — Breakdown of elaboration depth levels within the question-mode condition.
- p. 10 ✓ “Results showed that deeper elaboration was associated with greater idea diversity (𝑟 = 0.28, 𝑝 = .032), but not with quality or ownership (both 𝑝 > .15).” — Correlation values linking elaboration depth to idea diversity.
- p. 10 ✓ “Specifically, we adapted the product ideation task from Girotra et al. [28], asking participants to generate a product idea for a physical good that is targeted for university students in the United Kingdom, with a retail price of less than GBP 40.” — Task constraints for the validation study product ideation (retail price under 40 GBP).
- p. 11 ✓ “For the evaluation of idea quality and intention-to-buy, we recruited 𝑁 = 320 raters with active student status via Prolific (each rating 20 ideas).” — Sample size of raters evaluating product ideas and the number of ideas rated per evaluator.
- p. 11 ✓ “Our final sample in the validation study consisted of 𝑁 = 640 participants across six conditions.” — Final sample size for the validation study across conditions.
- p. 13 ✓ “As in the initial study, we evaluated our preregistered directional hypotheses at 𝛼 = .05, applied Holm-adjusted 𝑝-values to control the family-wise error rate, and used simple linear regressions for our analyses regarding idea diversity and perceived idea ownership.” — Alpha level setting used for the validation study analyses.
- p. 13 ✓ “As in the initial study, participants interacting with a question-mode (H1a: 𝑧 = 5.59, 𝑝 < .001, 𝑑 = 0.49) and model-led (one-shot) interaction mode (H1c: 𝑧 = 6.38, 𝑝 < .001, 𝑑 = 0.50) produced an idea with higher rated idea quality compared to participants without LLM support.” — Effect estimates and test statistics for idea quality in the validation study (H1a, H1c).
- p. 13 ✓ “Participants in the added model-led condition with an iterative approach also produced ideas with higher quality compared to participants in the control condition (H1d: 𝑧 = 4.48, 𝑝 < .001, 𝑑 = 0.39), though the effect size was slightly smaller compared to the model-led one-shot condition.” — Effect estimates and test statistics for idea quality with the iterative model-led mode (H1d).
- p. 13 ✓ “For idea diversity, participants in the question-mode condition again produced ideas with higher diversity compared to participants in the model-led (one-shot) condition (H2a: 𝑡 (634) = 3.01, 𝑝 = .006, 𝑑 = 0.39).” — Effect estimates and test statistics for diversity using question-mode vs model-led (H2a) in validation.
- p. 13 ✓ “In contrast to the initial experiment, participants in the suggestion-mode also produced ideas with higher diversity compared to participants in both model-led conditions (H3a: 𝑡 (634) = 8.00, 𝑝 < .001, 𝑑 = 1.04 for one-shot; H3b: 𝑡 (634) = 5.54, 𝑝 < .001, 𝑑 = 0.79 for iterative).” — Effect estimates and test statistics for diversity using suggestion-mode vs both model-led forms (H3a, H3b).
- p. 13 ✓ “Contrary to our expectations, participants interacting with the question-mode did not produce ideas with higher diversity compared to participants in the iterative model-led condition (H2b: 𝑡 (634) = 1.01, 𝑝 = .400 , 𝑑 = 0.14).” — Non-significant difference in diversity between question-mode and iterative model-led (H2b) in validation.
- p. 13 ✓ “Participants interacting with the question-mode LLM perceived higher ownership than those using both model-led one-shot (H4a: 𝑡 (634) = 3.76, 𝑝 < .001, 𝑑 = 0.49) and iterative (H4b: 𝑡 (634) = 9.32, 𝑝 < .001, 𝑑 = 1.33) approaches.” — Effect estimates and test statistics for perceived ownership in question-mode vs model-led conditions (H4a, H4b).
- p. 13 ✓ “Similarly, participants interacting with the suggestion-mode LLM showed higher ownership than those using the model-led iterative approach (H5b: 𝑡 (634) = 7.36, 𝑝 < .001, 𝑑 = 1.05), though the difference with the model-led one-shot approach was marginally non-significant (H5a: 𝑡 (634) = 1.58, 𝑝 = .058, 𝑑 = 0.20).” — Effect estimates for perceived ownership in suggestion-mode vs iterative (H5b) and one-shot (H5a).
- p. 13 ✓ “Ideas created in interaction with the question-mode (𝑀 = 2.51, 𝑆𝐷 = 0.58) and model-led iterative condition (𝑀 = 2.50, 𝑆𝐷 = 0.56) showed the highest purchase intent ratings, while the suggestion-mode showed the lowest (𝑀 = 2.20, 𝑆𝐷 = 0.53), with model-led one-shot (𝑀 = 2.24, 𝑆𝐷 = 0.49), vanilla (𝑀 = 2.30, 𝑆𝐷 = 0.55), and control (𝑀 = 2.34, 𝑆𝐷 = 0.62) conditions falling in between.” — Means and standard deviations for purchase intent ratings across all interaction modes.
- p. 28 ✓ “The perceived cognitive workload showed similar patterns to the initial study, with human-led conditions (question-mode 𝑀 = 57.14, 𝑆𝐷 = 17.91; suggestion-mode 𝑀 = 52.42, 𝑆𝐷 = 21.87) showing higher values compared to the model-led conditions (model-led iterative 𝑀 = 46.01, 𝑆𝐷 = 23.03; model-led one-shot 𝑀 = 44.04, 𝑆𝐷 = 22.46), aligning with perceived contribution (human vs. AI) except for the model-led one-shot condition (𝑀 = 39.98, 𝑆𝐷 = 25.72) which showed similar perceived AI contribution to suggestion-mode (𝑀 = 40.34, 𝑆𝐷 = 27.12).” — Means and standard deviations of perceived cognitive workload across human-led and model-led conditions in Study 2.

## c. The estimates mapped to the estimands

### E1 — In T1, Q versus C on O1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_main | main | Table 3, panel Idea quality, col d, row H1a \| Q Question-mode > C control | Parametric t-test | 99 | 2.68 | 0.85 | 96 | 2.96 | 0.78 |  | 0.36 | 0.36 | standardized_difference |  |  |  | 0.02 | .020∗ | 2.49 |  | p. 12 ✓ “H1a \| Q Question-mode > C control \| 2.49 (481) \| .020∗ \| 0.36” | p. 8 ✓ “Participants interacting with the question-mode (H1a: 𝑡 (481) = 2.49, 𝑝 = .020, 𝑑 = 0.36) ... produced significantly higher quality ideas compared to the control condition without support.” |
| est_E1_rob | robustness | Table 14, panel Idea quality, col r, row H1a \| Q Question-mode > C Control | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.16 | 0.16 | other |  |  |  | 0.013 | .013∗ | 2.23 |  | p. 25 ✓ “H1a \| Q Question-mode > C Control \| 2.23 \| 0.16 \| .013∗ \| .090” |  |

*Why est_E1_main is the main estimate:* Primary parametric t-test results reported in the main text and Table 3.

### E2 — In T1, S versus C on O1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_main | main | Table 3, panel Idea quality, col d, row H1b \| S Suggestion-mode > C control | Parametric t-test | 99 | 2.68 | 0.85 | 95 | 2.78 | 0.63 |  | 0.13 | 0.13 | standardized_difference |  |  |  | 0.366 | .366 | 0.91 |  | p. 12 ✓ “H1b \| S Suggestion-mode > C control \| 0.91 (481) \| .366 \| 0.13” | p. 8 ✓ “In contrast, participants interacting with the suggestion-mode LLM (H1b: 𝑡 (481) = 0.91, 𝑝 = .366, 𝑑 = 0.13) ... did not produce significantly higher quality ideas compared to the control condition without support.” |
| est_E2_rob | robustness | Table 14, panel Idea quality, col r, row H1b \| S Suggestion-mode > C Control | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.08 | 0.08 | other |  |  |  | 0.143 | .143 | 1.07 |  | p. 25 ✓ “H1b \| S Suggestion-mode > C Control \| 1.07 \| 0.08 \| .143 \| .500” |  |

*Why est_E2_main is the main estimate:* Primary parametric t-test results reported in the main text and Table 3.

### E3 — In T1, M versus C on O1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_main | main | Table 3, panel Idea quality, col d, row H1c \| M Model-led > C control | Parametric t-test | 99 | 2.68 | 0.85 | 101 | 3.11 | 0.74 |  | 0.55 | 0.55 | standardized_difference |  |  |  |  | < .001∗∗∗ | 3.86 |  | p. 12 ✓ “H1c \| M Model-led > C control \| 3.86 (481) \| < .001∗∗∗ \| 0.55” | p. 8 ✓ “Participants interacting with the question-mode ... and the model-led mode (H1c: 𝑡 (481) = 3.86, 𝑝 < .001, 𝑑 = 0.55) produced significantly higher quality ideas compared to the control condition without support.” |
| est_E3_rob | robustness | Table 14, panel Idea quality, col r, row H1c \| M Model-led > C Control | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.28 | 0.28 | other |  |  |  |  | < .001∗∗∗ | 3.88 |  | p. 25 ✓ “H1c \| M Model-led > C Control \| 3.88 \| 0.28 \| < .001∗∗∗ \| .001∗∗” |  |

*Why est_E3_main is the main estimate:* Primary parametric t-test results reported in the main text and Table 3.

### E4 — In T1, V versus C on O1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_main | main | Table 3, panel Idea quality, col d, row H1d \| V Vanilla > C control | Parametric t-test | 99 | 2.68 | 0.85 | 95 | 2.7 | 0.87 |  | 0.02 | 0.02 | standardized_difference |  |  |  | 0.449 | .449 | 0.13 |  | p. 12 ✓ “H1d \| V Vanilla > C control \| 0.13 (481) \| .449 \| 0.02” | p. 8 ✓ “In contrast, participants interacting with the suggestion-mode LLM ... and the vanilla LLM (H1d: 𝑡 (481) = 0.13, 𝑝 = .449, 𝑑 = 0.02) did not produce significantly higher quality ideas compared to the control condition without support.” |
| est_E4_rob | robustness | Table 14, panel Idea quality, col r, row H1d \| V Vanilla > C Control | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.02 | 0.02 | other |  |  |  | 0.415 | .415 | 0.21 |  | p. 25 ✓ “H1d \| V Vanilla > C Control \| 0.21 \| 0.02 \| .415 \| .500” |  |

*Why est_E4_main is the main estimate:* Primary parametric t-test results reported in the main text and Table 3.

### E5 — In T1, Q versus M on O2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_main | main | Table 3, panel Idea diversity, col d, row H2a \| Q Question-mode > M Model-led | Parametric t-test | 101 | 0.309 | 0.059 | 96 | 0.379 | 0.079 |  | 0.76 | 0.76 | standardized_difference |  |  |  |  | < .001∗∗∗ | 5.33 |  | p. 12 ✓ “H2a \| Q Question-mode > M Model-led \| 5.33 (481) \| < .001∗∗∗ \| 0.76” | p. 8 ✓ “As expected, participants using the question-mode LLM showed significantly higher diversity compared to the model-led LLM (H2a: 𝑡 (481) = 5.33, 𝑝 < .001, 𝑑 = 0.76).” |
| est_E5_rob1 | robustness | Table 15, panel Idea diversity, col Parametric test 𝑑, row H2a \| Q Question-mode > M Model-led | Parametric test (logit transformed) |  |  |  |  |  |  |  | 0.74 | 0.74 | standardized_difference |  |  |  |  | < .001∗∗∗ | 5.20 |  | p. 25 ✓ “H2a \| Q Question-mode > M Model-led \| 5.20 (481) \| < .001∗∗∗ \| 0.74” |  |
| est_E5_rob2 | robustness | Table 15, panel Idea diversity, col Dunn’s test 𝑟, row H2a \| Q Question-mode > M Model-led | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.41 | 0.41 | other |  |  |  |  | < .001∗∗∗ | 5.72 |  | p. 25 ✓ “H2a Q Question-mode > M Model-led 5.20 (481) < .001∗∗∗ 0.74” |  |

*Why est_E5_main is the main estimate:* Primary parametric t-test results reported in the main text and Table 3.

### E6 — In T1, Q versus V on O2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_main | main | Table 3, panel Idea diversity, col d, row H2b \| Q Question-mode > V Vanilla | Parametric t-test | 95 | 0.378 | 0.103 | 96 | 0.379 | 0.079 |  | 0.003 | 0.003 | standardized_difference |  |  |  | 0.984 | .984 | 0.02 |  | p. 12 ✓ “H2b \| Q Question-mode > V Vanilla \| 0.02 (481) \| .984 \| 0.003” | p. 8 ✓ “However, no significant differences in diversity were found between participants using the question-mode LLM and the vanilla LLM (H2b: 𝑡 (481) = 0.02, 𝑝 = .983, 𝑑 = 0.003).” |
| est_E6_rob1 | robustness | Table 15, panel Idea diversity, col Parametric test 𝑑, row H2b \| Q Question-mode > V Vanilla | Parametric test (logit transformed) |  |  |  |  |  |  |  | 0.04 | 0.04 | standardized_difference |  |  |  | 0.791 | .791 | 0.27 |  | p. 25 ✓ “H2b \| Q Question-mode > V Vanilla \| 0.27 (481) \| .791 \| 0.04” |  |
| est_E6_rob2 | robustness | Table 15, panel Idea diversity, col Dunn’s test 𝑟, row H2b \| Q Question-mode > V Vanilla | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.01 | 0.01 | other |  |  |  | 0.444 | .444 | 0.14 |  | p. 12 ✓ “H2b Q Question-mode > V Vanilla 0.02 (481) .984 0.003” |  |

*Why est_E6_main is the main estimate:* Primary parametric t-test results reported in the main text and Table 3.

### E7 — In T1, S versus M on O2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_main | main | Table 3, panel Idea diversity, col d, row H3a \| S Suggestion-mode > M Model-led | Parametric t-test | 101 | 0.309 | 0.059 | 95 | 0.333 | 0.104 |  | 0.27 | 0.27 | standardized_difference |  |  |  | 0.093 | .093 | 1.87 |  | p. 12 ✓ “H3a \| S Suggestion-mode > M Model-led \| 1.87 (481) \| .093 \| 0.27” | p. 8 ✓ “Contrary to expectations, the suggestion-mode did not enhance idea diversity, as it showed no significant advantage over either the model-led (H3a: 𝑡 (481) = 1.87, 𝑝 = .093, 𝑑 = 0.29)...” |
| est_E7_rob1 | robustness | Table 15, panel Idea diversity, col Parametric test 𝑑, row H3a \| S Suggestion-mode > M Model-led | Parametric test (logit transformed) |  |  |  |  |  |  |  | 0.21 | 0.21 | standardized_difference |  |  |  | 0.223 | .223 | 1.45 |  | p. 25 ✓ “H3a \| S Suggestion-mode > M Model-led \| 1.45 (481) \| .223 \| 0.21” |  |
| est_E7_rob2 | robustness | Table 15, panel Idea diversity, col Dunn’s test 𝑟, row H3a \| S Suggestion-mode > M Model-led | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.17 | 0.17 | other |  |  |  | 0.008 | .008∗∗ | 2.40 |  | p. 12 ✓ “H3a S Suggestion-mode > M Model-led 1.87 (481) .093 0.27” |  |

*Why est_E7_main is the main estimate:* Primary parametric t-test results reported in the main text and Table 3.

### E8 — In T1, S versus V on O2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_main | main | Table 3, panel Idea diversity, col d, row H3b \| S Suggestion-mode > V Vanilla | Parametric t-test | 95 | 0.378 | 0.103 | 95 | 0.333 | 0.104 |  | −0.49 | -0.49 | standardized_difference |  |  |  | 0.999 | .999 | −3.37 |  | p. 12 ✓ “H3b \| S Suggestion-mode > V Vanilla \| −3.37 (481) \| .999 \| −0.49” | p. 8 ✓ “... or the vanilla LLM (H3b: 𝑡 (481) = −3.37, 𝑝 = .999, 𝑑 = −0.49).” |
| est_E8_rob1 | robustness | Table 15, panel Idea diversity, col Parametric test 𝑑, row H3b \| S Suggestion-mode > V Vanilla | Parametric test (logit transformed) |  |  |  |  |  |  |  | −0.49 | -0.49 | standardized_difference |  |  |  | 0.999 | .999 | −3.42 |  | p. 25 ✓ “H3b \| S Suggestion-mode > V Vanilla \| −3.42 (481) \| .999 \| −0.49” |  |
| est_E8_rob2 | robustness | Table 15, panel Idea diversity, col Dunn’s test 𝑟, row H3b \| S Suggestion-mode > V Vanilla | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | −0.23 | -0.23 | other |  |  |  | 0.999 | .999 | −3.11 |  | p. 12 ✓ “H3b S Suggestion-mode > V Vanilla −3.37 (481) .999 −0.49” |  |

*Why est_E8_main is the main estimate:* Primary parametric t-test results reported in the main text and Table 3.

### E9 — In T1, Q versus M on O3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_main | main | Table 3, panel Perceived idea ownership, col d, row H4a \| Q Question-mode > M Model-led | Parametric t-test | 101 | 5.03 | 1.24 | 96 | 5.71 | 1.08 |  | 0.57 | 0.57 | standardized_difference |  |  |  |  | < .001∗∗∗ | 3.97 |  | p. 12 ✓ “H4a \| Q Question-mode > M Model-led \| 3.97 (481) \| < .001∗∗∗ \| 0.57” | p. 8 ✓ “Participants using the question-mode LLM showed significantly higher perceived idea ownership than those interacting with a model-led LLM (H4a: 𝑡 (481) = 3.97, 𝑝 < .001, 𝑑 = 0.57)...” |
| est_E9_rob | robustness | Table 16, panel Perceived idea ownership, col 𝑟, row H4a \| Q Question-mode > M Model-led | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.28 | 0.28 | other |  |  |  |  | < .001∗∗∗ | 3.88 |  | p. 25 ✓ “H4a \| Q Question-mode > M Model-led \| 3.88 \| < .001∗∗∗ \| < .001∗∗∗ \| 0.28” |  |

*Why est_E9_main is the main estimate:* Primary parametric t-test results reported in the main text and Table 3.

### E10 — In T1, Q versus V on O3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_main | main | Table 3, panel Perceived idea ownership, col d, row H4b \| Q Question-mode > V Vanilla | Parametric t-test | 95 | 4.99 | 1.48 | 96 | 5.71 | 1.08 |  | 0.60 | 0.6 | standardized_difference |  |  |  |  | < .001∗∗∗ | 4.15 |  | p. 12 ✓ “H4b \| Q Question-mode > V Vanilla \| 4.15 (481) \| < .001∗∗∗ \| 0.60” | p. 8 ✓ “... and than those using a vanilla LLM (H4b: 𝑡 (481) = 4.15, 𝑝 < .001, 𝑑 = 0.60).” |
| est_E10_rob | robustness | Table 16, panel Perceived idea ownership, col 𝑟, row H4b \| Q Question-mode > V Vanilla | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.25 | 0.25 | other |  |  |  |  | < .001∗∗∗ | 3.42 |  | p. 25 ✓ “H4b \| Q Question-mode > V Vanilla \| 3.42 \| < .001∗∗∗ \| .002∗∗ \| 0.25” |  |

*Why est_E10_main is the main estimate:* Primary parametric t-test results reported in the main text and Table 3.

### E11 — In T1, S versus M on O3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_main | main | Table 3, panel Perceived idea ownership, col d, row H5a \| S Suggestion-mode > M Model-led | Parametric t-test | 101 | 5.03 | 1.24 | 95 | 5.24 | 1.14 |  | 0.18 | 0.18 | standardized_difference |  |  |  | 0.151 | .151 | 1.22 |  | p. 12 ✓ “H5a \| S Suggestion-mode > M Model-led \| 1.22 (481) \| .151 \| 0.18” | p. 8 ✓ “Participants using the suggestion-mode LLM did not differ significantly from the model-led LLM (H5a: 𝑡 (481) = 1.22, 𝑝 = .151, 𝑑 = 0.18)...” |
| est_E11_rob | robustness | Table 16, panel Perceived idea ownership, col 𝑟, row H5a \| S Suggestion-mode > M Model-led | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.07 | 0.07 | other |  |  |  | 0.177 | .177 | 0.93 |  | p. 25 ✓ “H5a \| S Suggestion-mode > M Model-led \| 0.93 \| .177 \| .500 \| 0.07” |  |

*Why est_E11_main is the main estimate:* Primary parametric t-test results reported in the main text and Table 3.

### E12 — In T1, S versus V on O3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_main | main | Table 3, panel Perceived idea ownership, col d, row H5b \| S Suggestion-mode > V Vanilla | Parametric t-test | 95 | 4.99 | 1.48 | 95 | 5.24 | 1.14 |  | 0.21 | 0.21 | standardized_difference |  |  |  | 0.151 | .151 | 1.44 |  | p. 12 ✓ “H5b \| S Suggestion-mode > V Vanilla \| 1.44 (481) \| .151 \| 0.21” | p. 8 ✓ “... or from the vanilla LLM (H5b: 𝑡 (481) = 1.44, 𝑝 = .151, 𝑑 = 0.21).” |
| est_E12_rob | robustness | Table 16, panel Perceived idea ownership, col 𝑟, row H5b \| S Suggestion-mode > V Vanilla | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.04 | 0.04 | other |  |  |  | 0.301 | .301 | 0.52 |  | p. 25 ✓ “H5b \| S Suggestion-mode > V Vanilla \| 0.52 \| .301 \| .500 \| 0.04” |  |

*Why est_E12_main is the main estimate:* Primary parametric t-test results reported in the main text and Table 3.

### E13 — In T1, Q versus M on O4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13 | main | Table 10, col Estimate, row M Model-led vs. Q Question-mode | Contrast of estimated marginal means |  |  |  |  |  |  |  | 19.06 | 19.06 | mean_difference |  | 3.16 | [12.86, 25.3] |  | <.0001*** | 6.04 |  | p. 23 ✓ “M Model-led vs. Q Question-mode \| 19.06 \| 3.16 \| [12.86, 25.30] \| 6.04 \| <.0001*** \| 0.86” | p. 8 ✓ “Results showed that participants using the question-mode perceived significantly higher cognitive workload than participants using the model-led LLM (𝑡 (481) = 6.04, 𝑝 < .001, 𝑑 = 0.86)” |

*Why est_E13 is the main estimate:* Main contrast for cognitive workload reported in Table 10.

### E14 — In T1, M versus V on O4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | Table 10, col Estimate, row M Model-led vs. V Vanilla | Contrast of estimated marginal means |  |  |  |  |  |  |  | 10.03 | 10.03 | mean_difference |  | 3.21 | [3.73, 16.3] | 0.0037 | 0.0037** | 3.13 |  | p. 23 ✓ “M Model-led vs. V Vanilla \| 10.03 \| 3.21 \| [3.73, 16.30] \| 3.13 \| 0.0037** \| 0.45” | p. 8 ✓ “... or the vanilla LLM (𝑡 (481) = 3.13, 𝑝 = .004, 𝑑 = 0.45).” |

*Why est_E14 is the main estimate:* Main contrast for cognitive workload reported in Table 10.

### E15 — In T1, S versus Q on O4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15 | main | Table 10, col Estimate, row S Suggestion-mode vs. Q Question-mode | Contrast of estimated marginal means |  |  |  |  |  |  |  | 17.32 | 17.32 | mean_difference |  | 3.17 | [11.1, 23.5] |  | <.0001*** | 5.47 |  | p. 23 ✓ “S Suggestion-mode vs. Q Question-mode \| 17.32 \| 3.17 \| [11.10, 23.50] \| 5.47 \| <.0001*** \| 0.78” | p. 8 ✓ “A similar pattern emerged for the suggestion-mode condition, which also yielded significantly higher workload compared to both model-led (𝑡 (481) = 5.47, 𝑝 < .001, 𝑑 = 0.78)” |

*Why est_E15 is the main estimate:* Main contrast for cognitive workload reported in Table 10.

### E16 — In T1, S versus V on O4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16 | main | Table 10, col Estimate, row S Suggestion-mode vs. V Vanilla | Contrast of estimated marginal means |  |  |  |  |  |  |  | 8.29 | 8.29 | mean_difference |  | 3.21 | [1.97, 14.6] | 0.0102 | 0.0102* | 2.58 |  | p. 23 ✓ “S Suggestion-mode vs. V Vanilla \| 8.29 \| 3.21 \| [1.97, 14.60] \| 2.58 \| 0.0102* \| 0.37” | p. 8 ✓ “... and vanilla LLM (𝑡 (481) = 2.58, 𝑝 = .010, 𝑑 = 0.37).” |

*Why est_E16 is the main estimate:* Main contrast for cognitive workload reported in Table 10.

### E17 — In T1, Q versus Pre_Q on O2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17 | main | Table 13, col Change, row Question-mode | Within-subject change (Refined - Initial) |  |  |  |  |  |  |  | 0.067 | 0.067 | mean_difference |  | 0.009 | [0.049, 0.086] |  | <.001*** | 7.20 |  | p. 24 ✓ “Question-mode \| 0.067 \| 0.009 \| 7.20 \| <.001*** \| [0.049, 0.086]” | p. 9 ✓ “... diversity significantly increased for the question-mode (Δ = 0.07, 95% CI [0.05, 0.09], 𝑡 (295) = 7.20, 𝑝 < .001).” |

*Why est_E17 is the main estimate:* Main within-subject change in diversity reported in Table 13.

### E18 — In T1, M versus Pre_M on O2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18 | main | Table 13, col Change, row Model-Led | Within-subject change (Refined - Initial) |  |  |  |  |  |  |  | −0.089 | -0.089 | mean_difference |  | 0.009 | [-0.107, -0.071] |  | <.001*** | –9.80 |  | p. 24 ✓ “Model-Led \| -0.089 \| 0.009 \| –9.80 \| <.001*** \| [–0.107, –0.071]” | p. 9 ✓ “Whereas for the model-led (Δ = −0.09, 95% CI [−0.11, −0.07], 𝑡 (295) = −9.80, 𝑝 < .001) ... diversity decreased significantly” |

*Why est_E18 is the main estimate:* Main within-subject change in diversity reported in Table 13.

### E19 — In T1, S versus Pre_S on O2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19 | main | Table 13, col Change, row Suggestion-mode | Within-subject change (Refined - Initial) |  |  |  |  |  |  |  | −0.026 | -0.026 | mean_difference |  | 0.009 | [-0.045, -0.008] | 0.006 | .006** | –2.78 |  | p. 24 ✓ “Suggestion-mode \| -0.026 \| 0.009 \| –2.78 \| .006** \| [–0.045, –0.008]” | p. 9 ✓ “... and suggestion-mode condition (Δ = −0.03, 95% CI [−0.04, −0.01], 𝑡 (295) = −2.67, 𝑝 = .006), diversity decreased significantly” |

*Why est_E19 is the main estimate:* Main within-subject change in diversity reported in Table 13.

### E20 — In T1, M versus Q on O2, for pre vs post.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20 | main | Table 12, panel Fixed Effects, col Estimate, row Model-Led × Time | Linear mixed-effects model fixed effects |  |  |  |  |  |  |  | -0.157 | -0.157 | difference_in_differences |  | 0.013 | [-0.182, -0.131] |  | <.001 | -12.06 |  | p. 24 ✓ “Model-Led × Time \| -0.157 \| 0.013 \| -12.06 \| <.001 \| [-0.182, -0.131]” |  |

*Why est_E20 is the main estimate:* Main linear mixed-effects model fixed effects reported in Table 12.

### E21 — In T1, S versus Q on O2, for pre vs post.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21 | main | Table 12, panel Fixed Effects, col Estimate, row Suggestion-Mode × Time | Linear mixed-effects model fixed effects |  |  |  |  |  |  |  | -0.093 | -0.093 | difference_in_differences |  | 0.013 | [-0.119, -0.067] |  | <.001 | -7.08 |  | p. 24 ✓ “Suggestion-Mode × Time \| -0.093 \| 0.013 \| -7.08 \| <.001 \| [-0.119, -0.067]” |  |

*Why est_E21 is the main estimate:* Main linear mixed-effects model fixed effects reported in Table 12.

### E22 — In T1, Q versus V on O5.

*No estimate mapped.*

### E23 — In T1, Q versus V on O6.

*No estimate mapped.*

### E24 — In T1, Q versus V on O7.

*No estimate mapped.*

### E25 — In T1, Q versus V on O8.

*No estimate mapped.*

### E26 — In T1, Q versus V on O9.

*No estimate mapped.*

### E27 — In T1, Q versus M on O5.

*No estimate mapped.*

### E28 — In T1, Q versus M on O6.

*No estimate mapped.*

### E29 — In T1, Q versus M on O7.

*No estimate mapped.*

### E30 — In T1, Q versus M on O8.

*No estimate mapped.*

### E31 — In T1, Q versus M on O9.

*No estimate mapped.*

### E32 — In T1, S versus M on O9.

*No estimate mapped.*

### E33 — In T2, Q2 versus C2 on O1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E33_main | main | Table 4, panel Idea quality, col 𝑑, row H1a \| Q Question-mode > C Control | Ordinal mixed model |  |  |  |  |  |  |  | 0.49 | 0.49 | standardized_difference |  |  |  |  | < .001∗∗∗ | 5.59 |  | p. 12 ✓ “H1a \| Q Question-mode > C Control \| 5.59 \| < .001∗∗∗ \| 0.49” | p. 13 ✓ “As in the initial study, participants interacting with a question-mode (H1a: 𝑧 = 5.59, 𝑝 < .001, 𝑑 = 0.49) ... produced an idea with higher rated idea quality compared to participants without LLM support.” |
| est_E33_rob | robustness | Table 17, panel Idea quality, col Estimate, row H1a \| Q Question-mode > C Control | Ordinal mixed model (log-odds scale) |  |  |  |  |  |  |  | 0.86 | 0.86 | other |  | 0.16 |  |  | < .001∗∗∗ | 5.55 |  | p. 26 ✓ “H1a \| Q Question-mode > C Control \| 0.86 \| 0.16 \| 5.55 \| < .001∗∗∗” |  |

*Why est_E33_main is the main estimate:* Primary hypothesis test for validation study idea quality reported in Table 4.

### E34 — In T2, S2 versus C2 on O1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34_main | main | Table 4, panel Idea quality, col 𝑑, row H1b \| S Suggestion-mode > C Control | Ordinal mixed model |  |  |  |  |  |  |  | 0.04 | 0.04 | standardized_difference |  |  |  | 0.684 | .684 | 0.41 |  | p. 12 ✓ “H1b \| S Suggestion-mode > C Control \| 0.41 \| .684 \| 0.04” |  |
| est_E34_rob | robustness | Table 17, panel Idea quality, col Estimate, row H1b \| S Suggestion-mode > C Control | Ordinal mixed model (log-odds scale) |  |  |  |  |  |  |  | 0.02 | 0.02 | other |  | 0.15 |  | 0.899 | .899 | 0.13 |  | p. 26 ✓ “H1b \| S Suggestion-mode > C Control \| 0.02 \| 0.15 \| 0.13 \| .899” |  |

*Why est_E34_main is the main estimate:* Primary hypothesis test for validation study idea quality reported in Table 4.

### E35 — In T2, M2_1 versus C2 on O1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E35_main | main | Table 4, panel Idea quality, col 𝑑, row H1c \| M M-led (1-shot) > C Control | Ordinal mixed model |  |  |  |  |  |  |  | 0.50 | 0.5 | standardized_difference |  |  |  |  | < .001∗∗∗ | 6.38 |  | p. 12 ✓ “H1c \| M M-led (1-shot) > C Control \| 6.38 \| < .001∗∗∗ \| 0.50” | p. 13 ✓ “... and model-led (one-shot) interaction mode (H1c: 𝑧 = 6.38, 𝑝 < .001, 𝑑 = 0.50) produced an idea with higher rated idea quality compared to participants without LLM support.” |
| est_E35_rob | robustness | Table 17, panel Idea quality, col Estimate, row H1c \| M M-led (1-shot) > C Control | Ordinal mixed model (log-odds scale) |  |  |  |  |  |  |  | 0.87 | 0.87 | other |  | 0.14 |  |  | < .001∗∗∗ | 6.21 |  | p. 26 ✓ “H1c \| M M-led (1-shot) > C Control \| 0.87 \| 0.14 \| 6.21 \| < .001∗∗∗” |  |

*Why est_E35_main is the main estimate:* Primary hypothesis test for validation study idea quality reported in Table 4.

### E36 — In T2, M2_i versus C2 on O1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E36_main | main | Table 4, panel Idea quality, col 𝑑, row H1d \| M-I M-led (iter.) > C Control | Ordinal mixed model |  |  |  |  |  |  |  | 0.39 | 0.39 | standardized_difference |  |  |  |  | < .001∗∗∗ | 4.48 |  | p. 12 ✓ “H1d \| M-I M-led (iter.) > C Control \| 4.48 \| < .001∗∗∗ \| 0.39” | p. 13 ✓ “Participants in the added model-led condition with an iterative approach also produced ideas with higher quality compared to participants in the control condition (H1d: 𝑧 = 4.48, 𝑝 < .001, 𝑑 = 0.39)” |
| est_E36_rob | robustness | Table 17, panel Idea quality, col Estimate, row H1d \| M-I M-led (iter.) > C Control | Ordinal mixed model (log-odds scale) |  |  |  |  |  |  |  | 0.68 | 0.68 | other |  | 0.15 |  |  | < .001∗∗∗ | 4.38 |  | p. 26 ✓ “H1d \| M-I M-led (iter.) > C Control \| 0.68 \| 0.15 \| 4.38 \| < .001∗∗∗” |  |

*Why est_E36_main is the main estimate:* Primary hypothesis test for validation study idea quality reported in Table 4.

### E37 — In T2, V2 versus C2 on O1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E37_main | main | Table 4, panel Idea quality, col 𝑑, row H1e \| V Vanilla > C Control | Ordinal mixed model |  |  |  |  |  |  |  | −0.08 | -0.08 | standardized_difference |  |  |  | 0.826 | .826 | −0.94 |  | p. 12 ✓ “H1e \| V Vanilla > C Control \| −0.94 \| .826 \| −0.08” |  |
| est_E37_rob | robustness | Table 17, panel Idea quality, col Estimate, row H1e \| V Vanilla > C Control | Ordinal mixed model (log-odds scale) |  |  |  |  |  |  |  | −0.17 | -0.17 | other |  | 0.16 |  | 0.899 | .899 | −1.09 |  | p. 26 ✓ “H1e \| V Vanilla > C Control \| −0.17 \| 0.16 \| −1.09 \| .899” |  |

*Why est_E37_main is the main estimate:* Primary hypothesis test for validation study idea quality reported in Table 4.

### E38 — In T2, Q2 versus M2_1 on O2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E38_main | main | Table 4, panel Idea diversity, col 𝑑, row H2a \| Q Question-mode > M M-led (1-shot) | Linear model |  |  |  |  |  |  |  | 0.39 | 0.39 | standardized_difference |  |  |  | 0.006 | .006∗∗ | 3.01 |  | p. 12 ✓ “H2a \| Q Question-mode > M M-led (1-shot) \| 3.01 (634) \| .006∗∗ \| 0.39” | p. 13 ✓ “For idea diversity, participants in the question-mode condition again produced ideas with higher diversity compared to participants in the model-led (one-shot) condition (H2a: 𝑡 (634) = 3.01, 𝑝 = .006, 𝑑 = 0.39).” |
| est_E38_rob1 | robustness | Table 18, panel Idea diversity, col Parametric test 𝑑, row H2a \| Q Question-mode > M M-led (1-shot) | Linear mixed model (logit transformed) |  |  |  |  |  |  |  | 0.44 | 0.44 | standardized_difference |  |  |  | 0.002 | .002∗∗ | 3.34 |  | p. 26 ✓ “H2a \| Q Question-mode > M M-led (1-shot) \| 3.34 (634) \| .002∗∗ \| 0.44” |  |
| est_E38_rob2 | robustness | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H2a \| Q Question-mode > M M-led (1-shot) | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.21 | 0.21 | other |  |  |  | 0.001 | .001∗∗ | 3.28 |  | p. 26 ✓ “H2a \| Q Question-mode > M M-led (1-shot) \| 3.28 \| .001∗∗ \| .004∗∗ \| 0.21” |  |

*Why est_E38_main is the main estimate:* Primary hypothesis test for validation study idea diversity reported in Table 4.

### E39 — In T2, Q2 versus M2_i on O2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E39_main | main | Table 4, panel Idea diversity, col 𝑑, row H2b \| Q Question-mode > M-I M-led (iter.) | Linear model |  |  |  |  |  |  |  | 0.14 | 0.14 | standardized_difference |  |  |  | 0.4 | .400 | 1.01 |  | p. 12 ✓ “H2b \| Q Question-mode > M-I M-led (iter.) \| 1.01 (634) \| .400 \| 0.14” | p. 13 ✓ “Contrary to our expectations, participants interacting with the question-mode did not produce ideas with higher diversity compared to participants in the iterative model-led condition (H2b: 𝑡 (634) = 1.01, 𝑝 = .400 , 𝑑 = 0.14).” |
| est_E39_rob1 | robustness | Table 18, panel Idea diversity, col Parametric test 𝑑, row H2b \| Q Question-mode > M-I M-led (iter.) | Linear mixed model (logit transformed) |  |  |  |  |  |  |  | 0.16 | 0.16 | standardized_difference |  |  |  | 0.396 | .396 | 1.11 |  | p. 26 ✓ “H2b \| Q Question-mode > M-I M-led (iter.) \| 1.11 (634) \| .396 \| 0.16” |  |
| est_E39_rob2 | robustness | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H2b \| Q Question-mode > M-I M-led (iter.) | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.07 | 0.07 | other |  |  |  | 0.171 | .171 | 0.95 |  | p. 12 ✓ “H2b Q Question-mode > M-I M-led (iter.) 1.01 (634) .400” |  |

*Why est_E39_main is the main estimate:* Primary hypothesis test for validation study idea diversity reported in Table 4.

### E40 — In T2, Q2 versus V2 on O2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E40_main | main | Table 4, panel Idea diversity, col 𝑑, row H2c \| Q Question-mode > V Vanilla | Linear model |  |  |  |  |  |  |  | −0.48 | -0.48 | standardized_difference |  |  |  | 0.999 | .999 | −3.35 |  | p. 12 ✓ “H2c \| Q Question-mode > V Vanilla \| −3.35 (634) \| .999 \| −0.48” |  |
| est_E40_rob1 | robustness | Table 18, panel Idea diversity, col Parametric test 𝑑, row H2c \| Q Question-mode > V Vanilla | Linear mixed model (logit transformed) |  |  |  |  |  |  |  | −0.47 | -0.47 | standardized_difference |  |  |  | 0.999 | .999 | −3.22 |  | p. 26 ✓ “H2c \| Q Question-mode > V Vanilla \| −3.22 (634) \| .999 \| −0.47” |  |
| est_E40_rob2 | robustness | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H2c \| Q Question-mode > V Vanilla | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | −0.18 | -0.18 | other |  |  |  | 0.994 | .994 | −2.51 |  | p. 12 ✓ “H2c Q Question-mode > V Vanilla −3.35 (634) .999 −0.48” |  |

*Why est_E40_main is the main estimate:* Primary hypothesis test for validation study idea diversity reported in Table 4.

### E41 — In T2, S2 versus M2_1 on O2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E41_main | main | Table 4, panel Idea diversity, col 𝑑, row H3a \| S Suggestion-mode > M M-led (1-shot) | Linear model |  |  |  |  |  |  |  | 1.04 | 1.04 | standardized_difference |  |  |  |  | < .001∗∗∗ | 8.00 |  | p. 12 ✓ “H3a \| S Suggestion-mode > M M-led (1-shot) \| 8.00 (634) \| < .001∗∗∗ \| 1.04” | p. 13 ✓ “In contrast to the initial experiment, participants in the suggestion-mode also produced ideas with higher diversity compared to participants in both model-led conditions (H3a: 𝑡 (634) = 8.00, 𝑝 < .001, 𝑑 = 1.04 for one-shot ...)” |
| est_E41_rob1 | robustness | Table 18, panel Idea diversity, col Parametric test 𝑑, row H3a \| S Suggestion-mode > M M-led (1-shot) | Linear mixed model (logit transformed) |  |  |  |  |  |  |  | 1.06 | 1.06 | standardized_difference |  |  |  |  | < .001∗∗∗ | 8.20 |  | p. 26 ✓ “H3a \| S Suggestion-mode > M M-led (1-shot) \| 8.20 (634) \| < .001∗∗∗ \| 1.06” |  |
| est_E41_rob2 | robustness | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H3a \| S Suggestion-mode > M M-led (1-shot) | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.49 | 0.49 | other |  |  |  |  | < .001∗∗∗ | 7.72 |  | p. 12 ✓ “H3a S Suggestion-mode > M M-led (1-shot) 8.00 (634) < .001∗∗∗ 1.04” |  |

*Why est_E41_main is the main estimate:* Primary hypothesis test for validation study idea diversity reported in Table 4.

### E42 — In T2, S2 versus M2_i on O2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E42_main | main | Table 4, panel Idea diversity, col 𝑑, row H3b \| S Suggestion-mode > M-I M-led (iter.) | Linear model |  |  |  |  |  |  |  | 0.79 | 0.79 | standardized_difference |  |  |  |  | < .001∗∗∗ | 5.54 |  | p. 12 ✓ “H3b \| S Suggestion-mode > M-I M-led (iter.) \| 5.54 (634) \| < .001∗∗∗ \| 0.79” | p. 13 ✓ “... H3b: 𝑡 (634) = 5.54, 𝑝 < .001, 𝑑 = 0.79 for iterative).” |
| est_E42_rob1 | robustness | Table 18, panel Idea diversity, col Parametric test 𝑑, row H3b \| S Suggestion-mode > M-I M-led (iter.) | Linear mixed model (logit transformed) |  |  |  |  |  |  |  | 0.78 | 0.78 | standardized_difference |  |  |  |  | < .001∗∗∗ | 5.51 |  | p. 26 ✓ “H3b \| S Suggestion-mode > M-I M-led (iter.) \| 5.51 (634) \| < .001∗∗∗ \| 0.78” |  |
| est_E42_rob2 | robustness | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H3b \| S Suggestion-mode > M-I M-led (iter.) | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.35 | 0.35 | other |  |  |  |  | < .001∗∗∗ | 4.97 |  | p. 12 ✓ “H3b S Suggestion-mode > M-I M-led (iter.) 5.54 (634) < .001∗∗∗ 0.79 ✓ H3c” |  |

*Why est_E42_main is the main estimate:* Primary hypothesis test for validation study idea diversity reported in Table 4.

### E43 — In T2, S2 versus V2 on O2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E43_main | main | Table 4, panel Idea diversity, col 𝑑, row H3c \| S Suggestion-mode > V Vanilla | Linear model |  |  |  |  |  |  |  | 0.16 | 0.16 | standardized_difference |  |  |  | 0.4 | .400 | 1.11 |  | p. 12 ✓ “H3c \| S Suggestion-mode > V Vanilla \| 1.11 (634) \| .400 \| 0.16” |  |
| est_E43_rob1 | robustness | Table 18, panel Idea diversity, col Parametric test 𝑑, row H3c \| S Suggestion-mode > V Vanilla | Linear mixed model (logit transformed) |  |  |  |  |  |  |  | 0.16 | 0.16 | standardized_difference |  |  |  | 0.396 | .396 | 1.12 |  | p. 26 ✓ “H3c \| S Suggestion-mode > V Vanilla \| 1.12 (634) \| .396 \| 0.16” |  |
| est_E43_rob2 | robustness | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H3c \| S Suggestion-mode > V Vanilla | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.10 | 0.1 | other |  |  |  | 0.073 | .073 | 1.46 |  | p. 12 ✓ “H3c S Suggestion-mode > V Vanilla 1.11 (634) .400 0.16” |  |

*Why est_E43_main is the main estimate:* Primary hypothesis test for validation study idea diversity reported in Table 4.

### E44 — In T2, Q2 versus M2_1 on O3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E44_main | main | Table 4, panel Perceived idea ownership, col 𝑑, row H4a \| Q Question-mode > M M-led (1-shot) | Linear model |  |  |  |  |  |  |  | 0.49 | 0.49 | standardized_difference |  |  |  |  | < .001∗∗∗ | 3.76 |  | p. 12 ✓ “H4a \| Q Question-mode > M M-led (1-shot) \| 3.76 (634) \| < .001∗∗∗ \| 0.49” | p. 13 ✓ “Participants interacting with the question-mode LLM perceived higher ownership than those using both model-led one-shot (H4a: 𝑡 (634) = 3.76, 𝑝 < .001, 𝑑 = 0.49) ... approaches.” |
| est_E44_rob | robustness | Table 19, panel Perceived idea ownership, col 𝑟, row H3a \| Q Question-mode > M M-led (1-shot) | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.56 | 0.56 | other |  |  |  |  | < .001∗∗∗ | 7.82 |  | p. 26 ✓ “H3a \| Q Question-mode > M M-led (1-shot) \| 7.82 \| < .001∗∗∗ \| < .001∗∗∗ \| 0.56” |  |

*Why est_E44_main is the main estimate:* Primary hypothesis test for validation study perceived ownership reported in Table 4.

### E45 — In T2, Q2 versus M2_i on O3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E45_main | main | Table 4, panel Perceived idea ownership, col 𝑑, row H4b \| Q Question-mode > M-I M-led (iter.) | Linear model |  |  |  |  |  |  |  | 1.33 | 1.33 | standardized_difference |  |  |  |  | < .001∗∗∗ | 9.32 |  | p. 12 ✓ “H4b \| Q Question-mode > M-I M-led (iter.) \| 9.32 (634) \| < .001∗∗∗ \| 1.33” | p. 13 ✓ “... and iterative (H4b: 𝑡 (634) = 9.32, 𝑝 < .001, 𝑑 = 1.33) approaches.” |
| est_E45_rob | robustness | Table 19, panel Perceived idea ownership, col 𝑟, row H3b \| Q Question-mode > M-I M-led (iter.) | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.22 | 0.22 | other |  |  |  |  | < .001∗∗∗ | 3.52 |  | p. 26 ✓ “H3b \| Q Question-mode > M-I M-led (iter.) \| 3.52 \| < .001∗∗∗ \| .001∗∗ \| 0.22” |  |

*Why est_E45_main is the main estimate:* Primary hypothesis test for validation study perceived ownership reported in Table 4.

### E46 — In T2, Q2 versus V2 on O3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E46_main | main | Table 4, panel Perceived idea ownership, col 𝑑, row H4c \| Q Question-mode > V Vanilla | Linear model |  |  |  |  |  |  |  | 1.00 | 1.0 | standardized_difference |  |  |  |  | < .001∗∗∗ | 6.91 |  | p. 12 ✓ “H4c \| Q Question-mode > V Vanilla \| 6.91 (634) \| < .001∗∗∗ \| 1.00” |  |
| est_E46_rob | robustness | Table 19, panel Perceived idea ownership, col 𝑟, row H3c \| Q Question-mode > V Vanilla | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.40 | 0.4 | other |  |  |  |  | < .001∗∗∗ | 5.57 |  | p. 26 ✓ “H3c \| Q Question-mode > V Vanilla \| 5.57 \| < .001∗∗∗ \| < .001∗∗∗ \| 0.40” |  |

*Why est_E46_main is the main estimate:* Primary hypothesis test for validation study perceived ownership reported in Table 4.

### E47 — In T2, S2 versus M2_1 on O3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E47_main | main | Table 4, panel Perceived idea ownership, col 𝑑, row H5a \| S Suggestion-mode > M M-led (1-shot) | Linear model |  |  |  |  |  |  |  | 0.20 | 0.2 | standardized_difference |  |  |  | 0.058 | .058 | 1.58 |  | p. 12 ✓ “H5a \| S Suggestion-mode > M M-led (1-shot) \| 1.58 (634) \| .058 \| 0.20” | p. 13 ✓ “... though the difference with the model-led one-shot approach was marginally non-significant (H5a: 𝑡 (634) = 1.58, 𝑝 = .058, 𝑑 = 0.20).” |
| est_E47_rob | robustness | Table 19, panel Perceived idea ownership, col 𝑟, row H4a \| S Suggestion-mode > M M-led (1-shot) | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.42 | 0.42 | other |  |  |  |  | < .001∗∗∗ | 5.93 |  | p. 26 ✓ “H4a \| S Suggestion-mode > M M-led (1-shot) \| 5.93 \| < .001∗∗∗ \| < .001∗∗∗ \| 0.42” |  |

*Why est_E47_main is the main estimate:* Primary hypothesis test for validation study perceived ownership reported in Table 4.

### E48 — In T2, S2 versus M2_i on O3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E48_main | main | Table 4, panel Perceived idea ownership, col 𝑑, row H5b \| S Suggestion-mode > M-I M-led (iter.) | Linear model |  |  |  |  |  |  |  | 1.05 | 1.05 | standardized_difference |  |  |  |  | < .001∗∗∗ | 7.36 |  | p. 12 ✓ “H5b \| S Suggestion-mode > M-I M-led (iter.) \| 7.36 (634) \| < .001∗∗∗ \| 1.05” | p. 13 ✓ “Similarly, participants interacting with the suggestion-mode LLM showed higher ownership than those using the model-led iterative approach (H5b: 𝑡 (634) = 7.36, 𝑝 < .001, 𝑑 = 1.05)” |
| est_E48_rob | robustness | Table 19, panel Perceived idea ownership, col 𝑟, row H4b \| S Suggestion-mode > M-I M-led (iter.) | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.09 | 0.09 | other |  |  |  | 0.076 | .076 | 1.43 |  | p. 26 ✓ “H4b \| S Suggestion-mode > M-I M-led (iter.) \| 1.43 \| .076 \| .076 \| 0.09” |  |

*Why est_E48_main is the main estimate:* Primary hypothesis test for validation study perceived ownership reported in Table 4.

### E49 — In T2, S2 versus V2 on O3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E49_main | main | Table 4, panel Perceived idea ownership, col 𝑑, row H5c \| S Suggestion-mode > V Vanilla | Linear model |  |  |  |  |  |  |  | 0.71 | 0.71 | standardized_difference |  |  |  |  | < .001∗∗∗ | 4.96 |  | p. 12 ✓ “H5c \| S Suggestion-mode > V Vanilla \| 4.96 (634) \| < .001∗∗∗ \| 0.71” |  |
| est_E49_rob | robustness | Table 19, panel Perceived idea ownership, col 𝑟, row H4c \| S Suggestion-mode > V Vanilla | Dunn's post hoc test (non-parametric) |  |  |  |  |  |  |  | 0.27 | 0.27 | other |  |  |  |  | < .001∗∗∗ | 3.70 |  | p. 26 ✓ “H4c \| S Suggestion-mode > V Vanilla \| 3.70 \| < .001∗∗∗ \| .001∗∗ \| 0.27” |  |

*Why est_E49_main is the main estimate:* Primary hypothesis test for validation study perceived ownership reported in Table 4.

### E50 — In T2, Q2 versus C2 on O10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E50 | main | text | Unmatched estimand levels |  | 2.34 | 0.62 |  | 2.51 | 0.58 |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “Ideas created in interaction with the question-mode (𝑀 = 2.51, 𝑆𝐷 = 0.58) ... and control (𝑀 = 2.34, 𝑆𝐷 = 0.62) conditions” |  |

*Why est_E50 is the main estimate:* Per-arm means reported in the text for purchase intent.

### E51 — In T2, S2 versus C2 on O10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E51 | main | text | Unmatched estimand levels |  | 2.34 | 0.62 |  | 2.2 | 0.53 |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “while the suggestion-mode showed the lowest (𝑀 = 2.20, 𝑆𝐷 = 0.53) ... and control (𝑀 = 2.34, 𝑆𝐷 = 0.62) conditions” |  |

*Why est_E51 is the main estimate:* Per-arm means reported in the text for purchase intent.

### E52 — In T2, M2_1 versus C2 on O10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E52 | main | text | Unmatched estimand levels |  | 2.34 | 0.62 |  | 2.24 | 0.49 |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “with model-led one-shot (𝑀 = 2.24, 𝑆𝐷 = 0.49) ... and control (𝑀 = 2.34, 𝑆𝐷 = 0.62) conditions” |  |

*Why est_E52 is the main estimate:* Per-arm means reported in the text for purchase intent.

### E53 — In T2, M2_i versus C2 on O10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E53 | main | text | Unmatched estimand levels |  | 2.34 | 0.62 |  | 2.5 | 0.56 |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “and model-led iterative condition (𝑀 = 2.50, 𝑆𝐷 = 0.56) ... and control (𝑀 = 2.34, 𝑆𝐷 = 0.62) conditions” |  |

*Why est_E53 is the main estimate:* Per-arm means reported in the text for purchase intent.

### E54 — In T2, V2 versus C2 on O10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E54 | main | text | Unmatched estimand levels |  | 2.34 | 0.62 |  | 2.3 | 0.55 |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “vanilla (𝑀 = 2.30, 𝑆𝐷 = 0.55), and control (𝑀 = 2.34, 𝑆𝐷 = 0.62) conditions” |  |

*Why est_E54 is the main estimate:* Per-arm means reported in the text for purchase intent.

### E55 — In T2, Q2 versus M2_1 on O4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E55 | main | text | Unmatched estimand levels |  | 44.04 | 22.46 |  | 57.14 | 17.91 |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “question-mode 𝑀 = 57.14, 𝑆𝐷 = 17.91 ... model-led one-shot 𝑀 = 44.04, 𝑆𝐷 = 22.46” |  |

*Why est_E55 is the main estimate:* Per-arm means reported in the text for cognitive workload in Study 2.

### E56 — In T2, Q2 versus M2_1 on O11.

*No estimate mapped.*

### E57 — In T2, S2 versus M2_1 on O4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E57 | main | text | Unmatched estimand levels |  | 44.04 | 22.46 |  | 52.42 | 21.87 |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “suggestion-mode 𝑀 = 52.42, 𝑆𝐷 = 21.87 ... model-led one-shot 𝑀 = 44.04, 𝑆𝐷 = 22.46” |  |

*Why est_E57 is the main estimate:* Per-arm means reported in the text for cognitive workload in Study 2.

### E58 — In T2, S2 versus M2_1 on O11.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E58 | main | text | Unmatched estimand levels |  | 39.98 | 25.72 |  | 40.34 | 27.12 |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “model-led one-shot condition (𝑀 = 39.98, 𝑆𝐷 = 25.72) which showed similar perceived AI contribution to suggestion-mode (𝑀 = 40.34, 𝑆𝐷 = 27.12)” |  |

*Why est_E58 is the main estimate:* Per-arm means reported in the text for creative thinking attribution in Study 2.

### E59 — In T2, Q2 versus M2_i on O4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E59 | main | text | Unmatched estimand levels |  | 46.01 | 23.03 |  | 57.14 | 17.91 |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “question-mode 𝑀 = 57.14, 𝑆𝐷 = 17.91 ... model-led iterative 𝑀 = 46.01, 𝑆𝐷 = 23.03” |  |

*Why est_E59 is the main estimate:* Per-arm means reported in the text for cognitive workload in Study 2.

### E60 — In T2, Q2 versus M2_i on O11.

*No estimate mapped.*

### E61 — In T2, S2 versus M2_i on O4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E61 | main | text | Unmatched estimand levels |  | 46.01 | 23.03 |  | 52.42 | 21.87 |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “suggestion-mode 𝑀 = 52.42, 𝑆𝐷 = 21.87 ... model-led iterative 𝑀 = 46.01, 𝑆𝐷 = 23.03” |  |

*Why est_E61 is the main estimate:* Per-arm means reported in the text for cognitive workload in Study 2.

### E62 — In T2, S2 versus M2_i on O11.

*No estimate mapped.*

### Estimands without a number

- E22: Figure 7 is a radar chart and prints no numbers for this contrast on creative self-efficacy.
- E23: Figure 7 is a radar chart and prints no numbers for this contrast on performance expectancy.
- E24: Figure 7 is a radar chart and prints no numbers for this contrast on effort expectancy.
- E25: Figure 7 is a radar chart and prints no numbers for this contrast on hedonic motivation.
- E26: Figure 7 is a radar chart and prints no numbers for this contrast on elaboration depth.
- E27: Figure 7 is a radar chart and prints no numbers for this contrast on creative self-efficacy.
- E28: Figure 7 is a radar chart and prints no numbers for this contrast on performance expectancy.
- E29: Figure 7 is a radar chart and prints no numbers for this contrast on effort expectancy.
- E30: Figure 7 is a radar chart and prints no numbers for this contrast on hedonic motivation.
- E31: Figure 7 is a radar chart and prints no numbers for this contrast on elaboration depth.
- E32: Figure 7 is a radar chart and prints no numbers for this contrast on elaboration depth.
- E56: The text describes patterns for creative thinking attribution (O11) but provides no exact numbers or tests for the Question-mode vs Model-led one-shot.
- E60: The text describes patterns for creative thinking attribution (O11) but provides no exact numbers or tests for the Question-mode vs Model-led iterative.
- E62: The text describes patterns for creative thinking attribution (O11) but provides no exact numbers or tests for the Suggestion-mode vs Model-led iterative.

### Effect estimates in the exhibits that belong to no estimand

- Table 8, Correlation matrix: Correlations between different survey measures.
- Table 11, Row 2: Perceived cognitive workload (NASA-TLX): Observational association between perceived ownership and cognitive workload.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 640 (p. 11 ✓) |
| preregistered | "yes" (p. 5 ✓) |
| incentivized | "not_stated" (p. 5 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Alternative Uses Test (AUT)" |
| task_label | "ideation" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Participants generated an initial idea with a word limit before getting AI support in some conditions." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (T1)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "participants from the U.K. were recruited via the platform Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United Kingdom"] (p. 5 ✓) |
| n_arm | 99 (p. 12 ✓) |
| arm_description | "Participants generated and refined their idea without any LLM support." (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Vanilla LLM (T1)" |
| is_baseline | true |
| control_type | "other_ai" (p. 7 ✓) |
| sample_population | "participants from the U.K. were recruited via the platform Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United Kingdom"] (p. 5 ✓) |
| n_arm | 95 (p. 12 ✓) |
| arm_description | "Standard GPT-4.1 chat interface without additional system prompts or intervention logic." (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Model-led LLM (T1)" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "participants from the U.K. were recruited via the platform Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United Kingdom"] (p. 5 ✓) |
| n_arm | 101 (p. 12 ✓) |
| arm_description | "LLM generated ideas using a one-shot prompt to enhance originality and usefulness." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "human_review" (p. 6 ✗) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Suggestion-mode LLM (T1)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "participants from the U.K. were recruited via the platform Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United Kingdom"] (p. 5 ✓) |
| n_arm | 95 (p. 12 ✓) |
| arm_description | "LLM generated alternative ideas and provided three elaboration suggestions." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "ai_review" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Question-mode LLM (T1)" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "participants from the U.K. were recruited via the platform Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United Kingdom"] (p. 5 ✓) |
| n_arm | 96 (p. 12 ✓) |
| arm_description | "LLM generated alternative ideas and asked targeted questions to develop the idea further." (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "ai_review" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Initial Idea - Question-mode (T1)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 6 ✓) |
| sample_population | "participants from the U.K. were recruited via the platform Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United Kingdom"] (p. 5 ✓) |
| n_arm | 96 (p. 6 ✓) |
| arm_description | "Generated an initial idea without any LLM assistance." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Initial Idea - Suggestion-mode (T1)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 6 ✓) |
| sample_population | "participants from the U.K. were recruited via the platform Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United Kingdom"] (p. 5 ✓) |
| n_arm | 95 (p. 6 ✓) |
| arm_description | "Generated an initial idea without any LLM assistance." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Initial Idea - Model-led (T1)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 6 ✓) |
| sample_population | "participants from the U.K. were recruited via the platform Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United Kingdom"] (p. 5 ✓) |
| n_arm | 101 (p. 6 ✓) |
| arm_description | "Generated an initial idea without any LLM assistance." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null |
| ai_measure | null |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "product ideation task" |
| task_label | "ideation" (p. 10 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 11 ✓) |
| task_notes | "Initial idea restricted to 15 words across all conditions." |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Control (T2)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "N = 640 participants across six conditions" (p. 11 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Participants worked on the product ideation task without LLM assistance." (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C8**

| field | value |
|---|---|
| arm_id | "C8" |
| arm_label | "Vanilla LLM (T2)" |
| is_baseline | true |
| control_type | "other_ai" (p. 11 ✓) |
| sample_population | "N = 640 participants across six conditions" (p. 11 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Standard GPT-4.1 chat interface." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 13 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

**Arm C9**

| field | value |
|---|---|
| arm_id | "C9" |
| arm_label | "Model-led one-shot (T2)" |
| is_baseline | true |
| control_type | "other_ai" (p. 11 ✓) |
| sample_population | "N = 640 participants across six conditions" (p. 11 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "LLM generated ideas using a one-shot prompt." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "human_review" (p. 13 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

**Arm C10**

| field | value |
|---|---|
| arm_id | "C10" |
| arm_label | "Model-led iterative (T2)" |
| is_baseline | true |
| control_type | "other_ai" (p. 11 ✓) |
| sample_population | "N = 640 participants across six conditions" (p. 11 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Model-led condition mirroring a multi-step structure." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "human_review" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Suggestion-mode LLM (T2)" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "N = 640 participants across six conditions" (p. 11 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "LLM provided alternative ideas and elaboration suggestions." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "ai_review" (p. 13 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Question-mode LLM (T2)" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "N = 640 participants across six conditions" (p. 11 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "LLM asked reflective questions to develop the idea." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "ai_review" (p. 13 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

## The assembled record and its checks

2 task(s), 14 arm(s), 110 result row(s) (23 reference-arm rows, 71 marked main). Quotes found: 376/377.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Idea Quality | full sample |  | reference | ✓ | 99 | 2.68 | 0.85 |  |  |  | Table 3, panel Idea quality, col d, row H1a \| Q Question-mode > C control |
| T1 | T2 | C | Idea Quality | full sample |  | main | ✓ | 96 | 2.96 | 0.78 | 0.36 |  | 0.02 | Table 3, panel Idea quality, col d, row H1a \| Q Question-mode > C control |
| T1 | T2 | C | Idea Quality | full sample |  | robustness |  |  |  |  | 0.16 |  | 0.013 | Table 14, panel Idea quality, col r, row H1a \| Q Question-mode > C Control |
| T1 | T1 | C | Idea Quality | full sample |  | main | ✓ | 95 | 2.78 | 0.63 | 0.13 |  | 0.366 | Table 3, panel Idea quality, col d, row H1b \| S Suggestion-mode > C control |
| T1 | T1 | C | Idea Quality | full sample |  | robustness |  |  |  |  | 0.08 |  | 0.143 | Table 14, panel Idea quality, col r, row H1b \| S Suggestion-mode > C Control |
| T1 | C3 | C | Idea Quality | full sample |  | main | ✓ | 101 | 3.11 | 0.74 | 0.55 |  | < .001∗∗∗ | Table 3, panel Idea quality, col d, row H1c \| M Model-led > C control |
| T1 | C3 | C | Idea Quality | full sample |  | robustness |  |  |  |  | 0.28 |  | < .001∗∗∗ | Table 14, panel Idea quality, col r, row H1c \| M Model-led > C Control |
| T1 | C2 | C | Idea Quality | full sample |  | main | ✓ | 95 | 2.7 | 0.87 | 0.02 |  | 0.449 | Table 3, panel Idea quality, col d, row H1d \| V Vanilla > C control |
| T1 | C2 | C | Idea Quality | full sample |  | robustness |  |  |  |  | 0.02 |  | 0.415 | Table 14, panel Idea quality, col r, row H1d \| V Vanilla > C Control |
| T1 | C3 |  | Idea Diversity | full sample |  | reference | ✓ | 101 | 0.309 | 0.059 |  |  |  | Table 3, panel Idea diversity, col d, row H2a \| Q Question-mode > M Model-led |
| T1 | T2 | C3 | Idea Diversity | full sample |  | main | ✓ | 96 | 0.379 | 0.079 | 0.76 |  | < .001∗∗∗ | Table 3, panel Idea diversity, col d, row H2a \| Q Question-mode > M Model-led |
| T1 | T2 | C3 | Idea Diversity | full sample |  | robustness |  |  |  |  | 0.74 |  | < .001∗∗∗ | Table 15, panel Idea diversity, col Parametric test 𝑑, row H2a \| Q Question-mode > M Model-led |
| T1 | T2 | C3 | Idea Diversity | full sample |  | robustness |  |  |  |  | 0.41 |  | < .001∗∗∗ | Table 15, panel Idea diversity, col Dunn’s test 𝑟, row H2a \| Q Question-mode > M Model-led |
| T1 | C2 |  | Idea Diversity | full sample |  | reference | ✓ | 95 | 0.378 | 0.103 |  |  |  | Table 3, panel Idea diversity, col d, row H2b \| Q Question-mode > V Vanilla |
| T1 | T2 | C2 | Idea Diversity | full sample |  | main | ✓ | 96 | 0.379 | 0.079 | 0.003 |  | 0.984 | Table 3, panel Idea diversity, col d, row H2b \| Q Question-mode > V Vanilla |
| T1 | T2 | C2 | Idea Diversity | full sample |  | robustness |  |  |  |  | 0.04 |  | 0.791 | Table 15, panel Idea diversity, col Parametric test 𝑑, row H2b \| Q Question-mode > V Vanilla |
| T1 | T2 | C2 | Idea Diversity | full sample |  | robustness |  |  |  |  | 0.01 |  | 0.444 | Table 15, panel Idea diversity, col Dunn’s test 𝑟, row H2b \| Q Question-mode > V Vanilla |
| T1 | T1 | C3 | Idea Diversity | full sample |  | main | ✓ | 95 | 0.333 | 0.104 | 0.27 |  | 0.093 | Table 3, panel Idea diversity, col d, row H3a \| S Suggestion-mode > M Model-led |
| T1 | T1 | C3 | Idea Diversity | full sample |  | robustness |  |  |  |  | 0.21 |  | 0.223 | Table 15, panel Idea diversity, col Parametric test 𝑑, row H3a \| S Suggestion-mode > M Model-led |
| T1 | T1 | C3 | Idea Diversity | full sample |  | robustness |  |  |  |  | 0.17 |  | 0.008 | Table 15, panel Idea diversity, col Dunn’s test 𝑟, row H3a \| S Suggestion-mode > M Model-led |
| T1 | T1 | C2 | Idea Diversity | full sample |  | main | ✓ | 95 | 0.333 | 0.104 | −0.49 |  | 0.999 | Table 3, panel Idea diversity, col d, row H3b \| S Suggestion-mode > V Vanilla |
| T1 | T1 | C2 | Idea Diversity | full sample |  | robustness |  |  |  |  | −0.49 |  | 0.999 | Table 15, panel Idea diversity, col Parametric test 𝑑, row H3b \| S Suggestion-mode > V Vanilla |
| T1 | T1 | C2 | Idea Diversity | full sample |  | robustness |  |  |  |  | −0.23 |  | 0.999 | Table 15, panel Idea diversity, col Dunn’s test 𝑟, row H3b \| S Suggestion-mode > V Vanilla |
| T1 | C3 |  | Perceived Idea Ownership | full sample |  | reference | ✓ | 101 | 5.03 | 1.24 |  |  |  | Table 3, panel Perceived idea ownership, col d, row H4a \| Q Question-mode > M Model-led |
| T1 | T2 | C3 | Perceived Idea Ownership | full sample |  | main | ✓ | 96 | 5.71 | 1.08 | 0.57 |  | < .001∗∗∗ | Table 3, panel Perceived idea ownership, col d, row H4a \| Q Question-mode > M Model-led |
| T1 | T2 | C3 | Perceived Idea Ownership | full sample |  | robustness |  |  |  |  | 0.28 |  | < .001∗∗∗ | Table 16, panel Perceived idea ownership, col 𝑟, row H4a \| Q Question-mode > M Model-led |
| T1 | C2 |  | Perceived Idea Ownership | full sample |  | reference | ✓ | 95 | 4.99 | 1.48 |  |  |  | Table 3, panel Perceived idea ownership, col d, row H4b \| Q Question-mode > V Vanilla |
| T1 | T2 | C2 | Perceived Idea Ownership | full sample |  | main | ✓ | 96 | 5.71 | 1.08 | 0.60 |  | < .001∗∗∗ | Table 3, panel Perceived idea ownership, col d, row H4b \| Q Question-mode > V Vanilla |
| T1 | T2 | C2 | Perceived Idea Ownership | full sample |  | robustness |  |  |  |  | 0.25 |  | < .001∗∗∗ | Table 16, panel Perceived idea ownership, col 𝑟, row H4b \| Q Question-mode > V Vanilla |
| T1 | T1 | C3 | Perceived Idea Ownership | full sample |  | main | ✓ | 95 | 5.24 | 1.14 | 0.18 |  | 0.151 | Table 3, panel Perceived idea ownership, col d, row H5a \| S Suggestion-mode > M Model-led |
| T1 | T1 | C3 | Perceived Idea Ownership | full sample |  | robustness |  |  |  |  | 0.07 |  | 0.177 | Table 16, panel Perceived idea ownership, col 𝑟, row H5a \| S Suggestion-mode > M Model-led |
| T1 | T1 | C2 | Perceived Idea Ownership | full sample |  | main | ✓ | 95 | 5.24 | 1.14 | 0.21 |  | 0.151 | Table 3, panel Perceived idea ownership, col d, row H5b \| S Suggestion-mode > V Vanilla |
| T1 | T1 | C2 | Perceived Idea Ownership | full sample |  | robustness |  |  |  |  | 0.04 |  | 0.301 | Table 16, panel Perceived idea ownership, col 𝑟, row H5b \| S Suggestion-mode > V Vanilla |
| T1 | C3 |  | Perceived Cognitive Workload | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 10, col Estimate, row M Model-led vs. Q Question-mode |
| T1 | T2 | C3 | Perceived Cognitive Workload | full sample |  | main | ✓ |  |  |  | 19.06 | 3.16 | <.0001*** | Table 10, col Estimate, row M Model-led vs. Q Question-mode |
| T1 | C2 |  | Perceived Cognitive Workload | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 10, col Estimate, row M Model-led vs. V Vanilla |
| T1 | C3 | C2 | Perceived Cognitive Workload | full sample |  | main | ✓ |  |  |  | 10.03 | 3.21 | 0.0037** | Table 10, col Estimate, row M Model-led vs. V Vanilla |
| T1 | T2 |  | Perceived Cognitive Workload | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 10, col Estimate, row S Suggestion-mode vs. Q Question-mode |
| T1 | T1 | T2 | Perceived Cognitive Workload | full sample |  | main | ✓ |  |  |  | 17.32 | 3.17 | <.0001*** | Table 10, col Estimate, row S Suggestion-mode vs. Q Question-mode |
| T1 | T1 | C2 | Perceived Cognitive Workload | full sample |  | main | ✓ |  |  |  | 8.29 | 3.21 | 0.0102* | Table 10, col Estimate, row S Suggestion-mode vs. V Vanilla |
| T1 | C4 |  | Idea Diversity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 13, col Change, row Question-mode |
| T1 | T2 | C4 | Idea Diversity | full sample |  | main | ✓ |  |  |  | 0.067 | 0.009 | <.001*** | Table 13, col Change, row Question-mode |
| T1 | C6 |  | Idea Diversity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 13, col Change, row Model-Led |
| T1 | C3 | C6 | Idea Diversity | full sample |  | main | ✓ |  |  |  | −0.089 | 0.009 | <.001*** | Table 13, col Change, row Model-Led |
| T1 | C5 |  | Idea Diversity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 13, col Change, row Suggestion-mode |
| T1 | T1 | C5 | Idea Diversity | full sample |  | main | ✓ |  |  |  | −0.026 | 0.009 | .006** | Table 13, col Change, row Suggestion-mode |
| T1 | T2 |  | Idea Diversity | pre vs post |  | reference | ✓ |  |  |  |  |  |  | Table 12, panel Fixed Effects, col Estimate, row Model-Led × Time |
| T1 | C3 | T2 | Idea Diversity | pre vs post |  | main | ✓ |  |  |  | -0.157 | 0.013 | <.001 | Table 12, panel Fixed Effects, col Estimate, row Model-Led × Time |
| T1 | T1 | T2 | Idea Diversity | pre vs post |  | main | ✓ |  |  |  | -0.093 | 0.013 | <.001 | Table 12, panel Fixed Effects, col Estimate, row Suggestion-Mode × Time |
| T2 | C7 |  | Idea Quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Idea quality, col 𝑑, row H1a \| Q Question-mode > C Control |
| T2 | T4 | C7 | Idea Quality | full sample |  | main | ✓ |  |  |  | 0.49 |  | < .001∗∗∗ | Table 4, panel Idea quality, col 𝑑, row H1a \| Q Question-mode > C Control |
| T2 | T4 | C7 | Idea Quality | full sample |  | robustness |  |  |  |  | 0.86 | 0.16 | < .001∗∗∗ | Table 17, panel Idea quality, col Estimate, row H1a \| Q Question-mode > C Control |
| T2 | T3 | C7 | Idea Quality | full sample |  | main | ✓ |  |  |  | 0.04 |  | 0.684 | Table 4, panel Idea quality, col 𝑑, row H1b \| S Suggestion-mode > C Control |
| T2 | T3 | C7 | Idea Quality | full sample |  | robustness |  |  |  |  | 0.02 | 0.15 | 0.899 | Table 17, panel Idea quality, col Estimate, row H1b \| S Suggestion-mode > C Control |
| T2 | C9 | C7 | Idea Quality | full sample |  | main | ✓ |  |  |  | 0.50 |  | < .001∗∗∗ | Table 4, panel Idea quality, col 𝑑, row H1c \| M M-led (1-shot) > C Control |
| T2 | C9 | C7 | Idea Quality | full sample |  | robustness |  |  |  |  | 0.87 | 0.14 | < .001∗∗∗ | Table 17, panel Idea quality, col Estimate, row H1c \| M M-led (1-shot) > C Control |
| T2 | C10 | C7 | Idea Quality | full sample |  | main | ✓ |  |  |  | 0.39 |  | < .001∗∗∗ | Table 4, panel Idea quality, col 𝑑, row H1d \| M-I M-led (iter.) > C Control |
| T2 | C10 | C7 | Idea Quality | full sample |  | robustness |  |  |  |  | 0.68 | 0.15 | < .001∗∗∗ | Table 17, panel Idea quality, col Estimate, row H1d \| M-I M-led (iter.) > C Control |
| T2 | C8 | C7 | Idea Quality | full sample |  | main | ✓ |  |  |  | −0.08 |  | 0.826 | Table 4, panel Idea quality, col 𝑑, row H1e \| V Vanilla > C Control |
| T2 | C8 | C7 | Idea Quality | full sample |  | robustness |  |  |  |  | −0.17 | 0.16 | 0.899 | Table 17, panel Idea quality, col Estimate, row H1e \| V Vanilla > C Control |
| T2 | C9 |  | Idea Diversity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Idea diversity, col 𝑑, row H2a \| Q Question-mode > M M-led (1-shot) |
| T2 | T4 | C9 | Idea Diversity | full sample |  | main | ✓ |  |  |  | 0.39 |  | 0.006 | Table 4, panel Idea diversity, col 𝑑, row H2a \| Q Question-mode > M M-led (1-shot) |
| T2 | T4 | C9 | Idea Diversity | full sample |  | robustness |  |  |  |  | 0.44 |  | 0.002 | Table 18, panel Idea diversity, col Parametric test 𝑑, row H2a \| Q Question-mode > M M-led (1-shot) |
| T2 | T4 | C9 | Idea Diversity | full sample |  | robustness |  |  |  |  | 0.21 |  | 0.001 | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H2a \| Q Question-mode > M M-led (1-shot) |
| T2 | C10 |  | Idea Diversity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Idea diversity, col 𝑑, row H2b \| Q Question-mode > M-I M-led (iter.) |
| T2 | T4 | C10 | Idea Diversity | full sample |  | main | ✓ |  |  |  | 0.14 |  | 0.4 | Table 4, panel Idea diversity, col 𝑑, row H2b \| Q Question-mode > M-I M-led (iter.) |
| T2 | T4 | C10 | Idea Diversity | full sample |  | robustness |  |  |  |  | 0.16 |  | 0.396 | Table 18, panel Idea diversity, col Parametric test 𝑑, row H2b \| Q Question-mode > M-I M-led (iter.) |
| T2 | T4 | C10 | Idea Diversity | full sample |  | robustness |  |  |  |  | 0.07 |  | 0.171 | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H2b \| Q Question-mode > M-I M-led (iter.) |
| T2 | C8 |  | Idea Diversity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Idea diversity, col 𝑑, row H2c \| Q Question-mode > V Vanilla |
| T2 | T4 | C8 | Idea Diversity | full sample |  | main | ✓ |  |  |  | −0.48 |  | 0.999 | Table 4, panel Idea diversity, col 𝑑, row H2c \| Q Question-mode > V Vanilla |
| T2 | T4 | C8 | Idea Diversity | full sample |  | robustness |  |  |  |  | −0.47 |  | 0.999 | Table 18, panel Idea diversity, col Parametric test 𝑑, row H2c \| Q Question-mode > V Vanilla |
| T2 | T4 | C8 | Idea Diversity | full sample |  | robustness |  |  |  |  | −0.18 |  | 0.994 | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H2c \| Q Question-mode > V Vanilla |
| T2 | T3 | C9 | Idea Diversity | full sample |  | main | ✓ |  |  |  | 1.04 |  | < .001∗∗∗ | Table 4, panel Idea diversity, col 𝑑, row H3a \| S Suggestion-mode > M M-led (1-shot) |
| T2 | T3 | C9 | Idea Diversity | full sample |  | robustness |  |  |  |  | 1.06 |  | < .001∗∗∗ | Table 18, panel Idea diversity, col Parametric test 𝑑, row H3a \| S Suggestion-mode > M M-led (1-shot) |
| T2 | T3 | C9 | Idea Diversity | full sample |  | robustness |  |  |  |  | 0.49 |  | < .001∗∗∗ | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H3a \| S Suggestion-mode > M M-led (1-shot) |
| T2 | T3 | C10 | Idea Diversity | full sample |  | main | ✓ |  |  |  | 0.79 |  | < .001∗∗∗ | Table 4, panel Idea diversity, col 𝑑, row H3b \| S Suggestion-mode > M-I M-led (iter.) |
| T2 | T3 | C10 | Idea Diversity | full sample |  | robustness |  |  |  |  | 0.78 |  | < .001∗∗∗ | Table 18, panel Idea diversity, col Parametric test 𝑑, row H3b \| S Suggestion-mode > M-I M-led (iter.) |
| T2 | T3 | C10 | Idea Diversity | full sample |  | robustness |  |  |  |  | 0.35 |  | < .001∗∗∗ | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H3b \| S Suggestion-mode > M-I M-led (iter.) |
| T2 | T3 | C8 | Idea Diversity | full sample |  | main | ✓ |  |  |  | 0.16 |  | 0.4 | Table 4, panel Idea diversity, col 𝑑, row H3c \| S Suggestion-mode > V Vanilla |
| T2 | T3 | C8 | Idea Diversity | full sample |  | robustness |  |  |  |  | 0.16 |  | 0.396 | Table 18, panel Idea diversity, col Parametric test 𝑑, row H3c \| S Suggestion-mode > V Vanilla |
| T2 | T3 | C8 | Idea Diversity | full sample |  | robustness |  |  |  |  | 0.10 |  | 0.073 | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H3c \| S Suggestion-mode > V Vanilla |
| T2 | C9 |  | Perceived Idea Ownership | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Perceived idea ownership, col 𝑑, row H4a \| Q Question-mode > M M-led (1-shot) |
| T2 | T4 | C9 | Perceived Idea Ownership | full sample |  | main | ✓ |  |  |  | 0.49 |  | < .001∗∗∗ | Table 4, panel Perceived idea ownership, col 𝑑, row H4a \| Q Question-mode > M M-led (1-shot) |
| T2 | T4 | C9 | Perceived Idea Ownership | full sample |  | robustness |  |  |  |  | 0.56 |  | < .001∗∗∗ | Table 19, panel Perceived idea ownership, col 𝑟, row H3a \| Q Question-mode > M M-led (1-shot) |
| T2 | C10 |  | Perceived Idea Ownership | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Perceived idea ownership, col 𝑑, row H4b \| Q Question-mode > M-I M-led (iter.) |
| T2 | T4 | C10 | Perceived Idea Ownership | full sample |  | main | ✓ |  |  |  | 1.33 |  | < .001∗∗∗ | Table 4, panel Perceived idea ownership, col 𝑑, row H4b \| Q Question-mode > M-I M-led (iter.) |
| T2 | T4 | C10 | Perceived Idea Ownership | full sample |  | robustness |  |  |  |  | 0.22 |  | < .001∗∗∗ | Table 19, panel Perceived idea ownership, col 𝑟, row H3b \| Q Question-mode > M-I M-led (iter.) |
| T2 | C8 |  | Perceived Idea Ownership | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Perceived idea ownership, col 𝑑, row H4c \| Q Question-mode > V Vanilla |
| T2 | T4 | C8 | Perceived Idea Ownership | full sample |  | main | ✓ |  |  |  | 1.00 |  | < .001∗∗∗ | Table 4, panel Perceived idea ownership, col 𝑑, row H4c \| Q Question-mode > V Vanilla |
| T2 | T4 | C8 | Perceived Idea Ownership | full sample |  | robustness |  |  |  |  | 0.40 |  | < .001∗∗∗ | Table 19, panel Perceived idea ownership, col 𝑟, row H3c \| Q Question-mode > V Vanilla |
| T2 | T3 | C9 | Perceived Idea Ownership | full sample |  | main | ✓ |  |  |  | 0.20 |  | 0.058 | Table 4, panel Perceived idea ownership, col 𝑑, row H5a \| S Suggestion-mode > M M-led (1-shot) |
| T2 | T3 | C9 | Perceived Idea Ownership | full sample |  | robustness |  |  |  |  | 0.42 |  | < .001∗∗∗ | Table 19, panel Perceived idea ownership, col 𝑟, row H4a \| S Suggestion-mode > M M-led (1-shot) |
| T2 | T3 | C10 | Perceived Idea Ownership | full sample |  | main | ✓ |  |  |  | 1.05 |  | < .001∗∗∗ | Table 4, panel Perceived idea ownership, col 𝑑, row H5b \| S Suggestion-mode > M-I M-led (iter.) |
| T2 | T3 | C10 | Perceived Idea Ownership | full sample |  | robustness |  |  |  |  | 0.09 |  | 0.076 | Table 19, panel Perceived idea ownership, col 𝑟, row H4b \| S Suggestion-mode > M-I M-led (iter.) |
| T2 | T3 | C8 | Perceived Idea Ownership | full sample |  | main | ✓ |  |  |  | 0.71 |  | < .001∗∗∗ | Table 4, panel Perceived idea ownership, col 𝑑, row H5c \| S Suggestion-mode > V Vanilla |
| T2 | T3 | C8 | Perceived Idea Ownership | full sample |  | robustness |  |  |  |  | 0.27 |  | < .001∗∗∗ | Table 19, panel Perceived idea ownership, col 𝑟, row H4c \| S Suggestion-mode > V Vanilla |
| T2 | C7 |  | Purchase Intent | full sample |  | reference | ✓ |  | 2.34 | 0.62 |  |  |  | text |
| T2 | T4 | C7 | Purchase Intent | full sample |  | main | ✓ |  | 2.51 | 0.58 |  |  |  | text |
| T2 | T3 | C7 | Purchase Intent | full sample |  | main | ✓ |  | 2.2 | 0.53 |  |  |  | text |
| T2 | C9 | C7 | Purchase Intent | full sample |  | main | ✓ |  | 2.24 | 0.49 |  |  |  | text |
| T2 | C10 | C7 | Purchase Intent | full sample |  | main | ✓ |  | 2.5 | 0.56 |  |  |  | text |
| T2 | C8 | C7 | Purchase Intent | full sample |  | main | ✓ |  | 2.3 | 0.55 |  |  |  | text |
| T2 | C9 |  | Perceived Cognitive Workload | full sample |  | reference | ✓ |  | 44.04 | 22.46 |  |  |  | text |
| T2 | T4 | C9 | Perceived Cognitive Workload | full sample |  | main | ✓ |  | 57.14 | 17.91 |  |  |  | text |
| T2 | T3 | C9 | Perceived Cognitive Workload | full sample |  | main | ✓ |  | 52.42 | 21.87 |  |  |  | text |
| T2 | C9 |  | Attribution of Creative Thinking | full sample |  | reference | ✓ |  | 39.98 | 25.72 |  |  |  | text |
| T2 | T3 | C9 | Attribution of Creative Thinking | full sample |  | main | ✓ |  | 40.34 | 27.12 |  |  |  | text |
| T2 | C10 |  | Perceived Cognitive Workload | full sample |  | reference | ✓ |  | 46.01 | 23.03 |  |  |  | text |
| T2 | T4 | C10 | Perceived Cognitive Workload | full sample |  | main | ✓ |  | 57.14 | 17.91 |  |  |  | text |
| T2 | T3 | C10 | Perceived Cognitive Workload | full sample |  | main | ✓ |  | 52.42 | 21.87 |  |  |  | text |

### Checks: 48 failing, 237 warnings

- **fail** `tasks[0].arms[2].ai_role` quote_not_found: quote not found in the PDF text (p. 6): "LLM generated ideas using a one-shot prompt... after which participants could refine the model’s output"
- **fail** `tasks[0].arms[5].n_arm` number_not_in_quote: n_arm = 96 does not appear in its quote
- **fail** `tasks[0].arms[6].n_arm` number_not_in_quote: n_arm = 95 does not appear in its quote
- **fail** `tasks[0].arms[7].n_arm` number_not_in_quote: n_arm = 101 does not appear in its quote
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 2.68 does not appear in its quote
- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 0.85 does not appear in its quote
- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 2.96 does not appear in its quote
- **fail** `tasks[0].results[1].stats:sd` number_not_in_quote: sd = 0.78 does not appear in its quote
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 2.78 does not appear in its quote
- **fail** `tasks[0].results[3].stats:sd` number_not_in_quote: sd = 0.63 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = 3.11 does not appear in its quote
- **fail** `tasks[0].results[5].stats:sd` number_not_in_quote: sd = 0.74 does not appear in its quote
- **fail** `tasks[0].results[7].stats:mean` number_not_in_quote: mean = 2.7 does not appear in its quote
- **fail** `tasks[0].results[7].stats:sd` number_not_in_quote: sd = 0.87 does not appear in its quote
- **fail** `tasks[0].results[9].stats:mean` number_not_in_quote: mean = 0.309 does not appear in its quote
- **fail** `tasks[0].results[9].stats:sd` number_not_in_quote: sd = 0.059 does not appear in its quote
- **fail** `tasks[0].results[10].stats:mean` number_not_in_quote: mean = 0.379 does not appear in its quote
- **fail** `tasks[0].results[10].stats:sd` number_not_in_quote: sd = 0.079 does not appear in its quote
- **fail** `tasks[0].results[12].effect:effect_value` number_not_in_quote: effect_value = 0.41 does not appear in its quote
- **fail** `tasks[0].results[13].stats:mean` number_not_in_quote: mean = 0.378 does not appear in its quote
- **fail** `tasks[0].results[13].stats:sd` number_not_in_quote: sd = 0.103 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 0.379 does not appear in its quote
- **fail** `tasks[0].results[14].stats:sd` number_not_in_quote: sd = 0.079 does not appear in its quote
- **fail** `tasks[0].results[16].effect:effect_value` number_not_in_quote: effect_value = 0.01 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 0.333 does not appear in its quote
- **fail** `tasks[0].results[17].stats:sd` number_not_in_quote: sd = 0.104 does not appear in its quote
- **fail** `tasks[0].results[19].effect:effect_value` number_not_in_quote: effect_value = 0.17 does not appear in its quote
- **fail** `tasks[0].results[20].stats:mean` number_not_in_quote: mean = 0.333 does not appear in its quote
- **fail** `tasks[0].results[20].stats:sd` number_not_in_quote: sd = 0.104 does not appear in its quote
- **fail** `tasks[0].results[22].effect:effect_value` number_not_in_quote: effect_value = -0.23 does not appear in its quote
- **fail** `tasks[0].results[23].stats:mean` number_not_in_quote: mean = 5.03 does not appear in its quote
- **fail** `tasks[0].results[23].stats:sd` number_not_in_quote: sd = 1.24 does not appear in its quote
- **fail** `tasks[0].results[24].stats:mean` number_not_in_quote: mean = 5.71 does not appear in its quote
- **fail** `tasks[0].results[24].stats:sd` number_not_in_quote: sd = 1.08 does not appear in its quote
- **fail** `tasks[0].results[26].stats:mean` number_not_in_quote: mean = 4.99 does not appear in its quote
- **fail** `tasks[0].results[26].stats:sd` number_not_in_quote: sd = 1.48 does not appear in its quote
- **fail** `tasks[0].results[27].stats:mean` number_not_in_quote: mean = 5.71 does not appear in its quote
- **fail** `tasks[0].results[27].stats:sd` number_not_in_quote: sd = 1.08 does not appear in its quote
- **fail** `tasks[0].results[29].stats:mean` number_not_in_quote: mean = 5.24 does not appear in its quote
- **fail** `tasks[0].results[29].stats:sd` number_not_in_quote: sd = 1.14 does not appear in its quote
- **fail** `tasks[0].results[31].stats:mean` number_not_in_quote: mean = 5.24 does not appear in its quote
- **fail** `tasks[0].results[31].stats:sd` number_not_in_quote: sd = 1.14 does not appear in its quote
- **fail** `tasks[1].results[18].effect:effect_value` number_not_in_quote: effect_value = 0.07 does not appear in its quote
- **fail** `tasks[1].results[22].effect:effect_value` number_not_in_quote: effect_value = -0.18 does not appear in its quote
- **fail** `tasks[1].results[25].effect:effect_value` number_not_in_quote: effect_value = 0.49 does not appear in its quote
- **fail** `tasks[1].results[28].effect:effect_value` number_not_in_quote: effect_value = 0.35 does not appear in its quote
- **fail** `tasks[1].results[31].effect:effect_value` number_not_in_quote: effect_value = 0.1 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 778 exceeds sample_size 640
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 99 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` n_not_in_quote: n = 96 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` number_on_page_not_in_quote: n = 101 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].stats:n` number_on_page_not_in_quote: n = 101 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].stats:n` n_not_in_quote: n = 96 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[13].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].stats:n` n_not_in_quote: n = 96 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[16].effect:p_value` number_on_page_not_in_quote: p_value = 0.444 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:p_value` number_on_page_not_in_quote: p_value = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].stats:n` number_on_page_not_in_quote: n = 101 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].stats:n` n_not_in_quote: n = 96 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[26].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].stats:n` number_on_page_not_in_quote: n = 96 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[1].results[18].effect:p_value` number_on_page_not_in_quote: p_value = 0.171 is on the cited page but not in the quote
- **warn** `tasks[1].results[22].effect:p_value` number_on_page_not_in_quote: p_value = 0.994 is on the cited page but not in the quote
- **warn** `tasks[1].results[31].effect:p_value` number_on_page_not_in_quote: p_value = 0.073 is on the cited page but not in the quote
- **warn** `tasks[0].arms` several_baselines: 6 reference arms and rows compared with a non-reference arm: ['T2']
- **warn** `estimates[est_E1_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 3', 'panel': 'Idea quality', 'column': 'd', 'row': 'H1a | Q Question-mode > C control', 'page': 12}
- **warn** `estimates[est_E1_main]` number_not_in_source_row: mean_ref = 2.68 is not in the cited row “H1a” nor its SE row
- **warn** `estimates[est_E1_main]` number_not_in_source_row: mean_treat = 2.96 is not in the cited row “H1a” nor its SE row
- **warn** `estimates[est_E1_main]` number_not_in_source_row: sd_ref = 0.85 is not in the cited row “H1a” nor its SE row
- **warn** `estimates[est_E1_main]` number_not_in_source_row: sd_treat = 0.78 is not in the cited row “H1a” nor its SE row
- **warn** `estimates[est_E1_rob]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 14', 'panel': 'Idea quality', 'column': 'r', 'row': 'H1a | Q Question-mode > C Control', 'page': 25}
- **warn** `estimates[est_E2_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 3', 'panel': 'Idea quality', 'column': 'd', 'row': 'H1b | S Suggestion-mode > C control', 'page': 12}
- **warn** `estimates[est_E2_main]` number_not_in_source_row: mean_ref = 2.68 is not in the cited row “H1b” nor its SE row
- **warn** `estimates[est_E2_main]` number_not_in_source_row: mean_treat = 2.78 is not in the cited row “H1b” nor its SE row
- **warn** `estimates[est_E2_main]` number_not_in_source_row: sd_ref = 0.85 is not in the cited row “H1b” nor its SE row
- **warn** `estimates[est_E2_main]` number_not_in_source_row: sd_treat = 0.63 is not in the cited row “H1b” nor its SE row
- **warn** `estimates[est_E2_rob]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 14', 'panel': 'Idea quality', 'column': 'r', 'row': 'H1b | S Suggestion-mode > C Control', 'page': 25}
- **warn** `estimates[est_E3_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 3', 'panel': 'Idea quality', 'column': 'd', 'row': 'H1c | M Model-led > C control', 'page': 12}
- **warn** `estimates[est_E3_main]` number_not_in_source_row: mean_ref = 2.68 is not in the cited row “H1c” nor its SE row
- **warn** `estimates[est_E3_main]` number_not_in_source_row: mean_treat = 3.11 is not in the cited row “H1c” nor its SE row
- **warn** `estimates[est_E3_main]` number_not_in_source_row: sd_ref = 0.85 is not in the cited row “H1c” nor its SE row
- **warn** `estimates[est_E3_main]` number_not_in_source_row: sd_treat = 0.74 is not in the cited row “H1c” nor its SE row
- **warn** `estimates[est_E3_rob]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 14', 'panel': 'Idea quality', 'column': 'r', 'row': 'H1c | M Model-led > C Control', 'page': 25}
- **warn** `estimates[est_E4_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 3', 'panel': 'Idea quality', 'column': 'd', 'row': 'H1d | V Vanilla > C control', 'page': 12}
- **warn** `estimates[est_E4_main]` number_not_in_source_row: mean_ref = 2.68 is not in the cited row “H1d” nor its SE row
- **warn** `estimates[est_E4_main]` number_not_in_source_row: mean_treat = 2.7 is not in the cited row “H1d” nor its SE row
- **warn** `estimates[est_E4_main]` number_not_in_source_row: sd_ref = 0.85 is not in the cited row “H1d” nor its SE row
- **warn** `estimates[est_E4_main]` number_not_in_source_row: sd_treat = 0.87 is not in the cited row “H1d” nor its SE row
- **warn** `estimates[est_E4_rob]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 14', 'panel': 'Idea quality', 'column': 'r', 'row': 'H1d | V Vanilla > C Control', 'page': 25}
- **warn** `estimates[est_E5_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 3', 'panel': 'Idea diversity', 'column': 'd', 'row': 'H2a | Q Question-mode > M Model-led', 'page': 12}
- **warn** `estimates[est_E5_main]` number_not_in_source_row: mean_ref = 0.309 is not in the cited row “H2a” nor its SE row
- **warn** `estimates[est_E5_main]` number_not_in_source_row: mean_treat = 0.379 is not in the cited row “H2a” nor its SE row
- **warn** `estimates[est_E5_main]` number_not_in_source_row: sd_ref = 0.059 is not in the cited row “H2a” nor its SE row
- **warn** `estimates[est_E5_main]` number_not_in_source_row: sd_treat = 0.079 is not in the cited row “H2a” nor its SE row
- **warn** `estimates[est_E6_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 3', 'panel': 'Idea diversity', 'column': 'd', 'row': 'H2b | Q Question-mode > V Vanilla', 'page': 12}
- **warn** `estimates[est_E6_main]` number_not_in_source_row: mean_ref = 0.378 is not in the cited row “H2b” nor its SE row
- **warn** `estimates[est_E6_main]` number_not_in_source_row: mean_treat = 0.379 is not in the cited row “H2b” nor its SE row
- **warn** `estimates[est_E6_main]` number_not_in_source_row: sd_ref = 0.103 is not in the cited row “H2b” nor its SE row
- **warn** `estimates[est_E6_main]` number_not_in_source_row: sd_treat = 0.079 is not in the cited row “H2b” nor its SE row
- **warn** `estimates[est_E7_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 3', 'panel': 'Idea diversity', 'column': 'd', 'row': 'H3a | S Suggestion-mode > M Model-led', 'page': 12}
- **warn** `estimates[est_E7_main]` number_not_in_source_row: mean_ref = 0.309 is not in the cited row “H3a” nor its SE row
- **warn** `estimates[est_E7_main]` number_not_in_source_row: mean_treat = 0.333 is not in the cited row “H3a” nor its SE row
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 14 of 14; outcomes 7 of 11
- estimands: 43 in both runs, 19 only here, 2 only in r2
- estimates: 11 stable, 21 with a differing field, 55 without a counterpart in r2, 2 extra in r2 (2 matched by their cell under another estimand)
- design cells equal: study 14/14, tasks 8/8, arms 94/112
- design cells over 0 runs and the primary: 119 agree, 10 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[1]`: estimate est_E1_main: run r2 gives n_ref=None, mean_ref=None, sd_ref=None, n_treat=None, mean_treat=None, sd_treat=None
- `tasks[0].results[3]`: estimate est_E2_main: run r2 gives n_ref=None, mean_ref=None, sd_ref=None, n_treat=None, mean_treat=None, sd_treat=None
- `tasks[0].results[5]`: estimate est_E3_main: run r2 gives n_ref=None, mean_ref=None, sd_ref=None, n_treat=None, mean_treat=None, sd_treat=None, p_value=0.001
- `tasks[0].results[6]`: estimate est_E3_rob: run r2 gives p_value=0.001
- `tasks[0].results[7]`: estimate est_E4_main: run r2 gives n_ref=None, mean_ref=None, sd_ref=None, n_treat=None, mean_treat=None, sd_treat=None
- `tasks[0].results[10]`: estimate est_E5_main: run r2 gives n_ref=None, mean_ref=None, sd_ref=None, n_treat=None, mean_treat=None, sd_treat=None, p_value=0.001
- `tasks[0].results[11]`: estimate est_E5_rob1: run r2 gives p_value=0.001
- `tasks[0].results[12]`: estimate est_E5_rob2: run r2 gives p_value=0.001
- `tasks[0].results[14]`: estimate est_E6_main: run r2 gives n_ref=None, mean_ref=None, sd_ref=None, n_treat=None, mean_treat=None, sd_treat=None
- `tasks[0].results[17]`: estimate est_E7_main: run r2 gives n_ref=None, mean_ref=None, sd_ref=None, n_treat=None, mean_treat=None, sd_treat=None
- `tasks[0].results[20]`: estimate est_E8_main: run r2 gives n_ref=None, mean_ref=None, sd_ref=None, n_treat=None, mean_treat=None, sd_treat=None
- `tasks[0].results[24]`: estimate est_E9_main: run r2 gives n_ref=None, mean_ref=None, sd_ref=None, n_treat=None, mean_treat=None, sd_treat=None, p_value=0.001
- `tasks[0].results[27]`: estimate est_E10_main: run r2 gives n_ref=None, mean_ref=None, sd_ref=None, n_treat=None, mean_treat=None, sd_treat=None, p_value=0.001
- `tasks[0].results[29]`: estimate est_E11_main: run r2 gives n_ref=None, mean_ref=None, sd_ref=None, n_treat=None, mean_treat=None, sd_treat=None
- `tasks[0].results[31]`: estimate est_E12_main: run r2 gives n_ref=None, mean_ref=None, sd_ref=None, n_treat=None, mean_treat=None, sd_treat=None
- `tasks[0].results[34]`: estimate est_E13: run r2 gives p_value=0.0001
- `tasks[0].results[38]`: estimate est_E15: run r2 gives p_value=0.0001
- `tasks[0].results[41]`: estimate est_E17: run r2 gives p_value=0.001
- `tasks[0].results[43]`: estimate est_E18: run r2 gives p_value=0.001
- `tasks[1].results[1]`: estimate est_E33_main: run r2 gives p_value=0.001
- `tasks[1].results[2]`: estimate est_E33_rob: run r2 gives p_value=0.001
- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `tasks[0].arms[1].control_type`: 'other_ai' by 2 of 3 readings; also None (1)
- `tasks[0].arms[2].control_type`: 'other_ai' by 2 of 3 readings; also None (1)
- `tasks[0].arms[3].ai_role`: 'ai_review' by 2 of 3 readings; also other (1)
- `tasks[0].arms[4].ai_role`: 'ai_review' by 2 of 3 readings; also other (1)
- `tasks[1].arms[1].control_type`: 'other_ai' by 2 of 3 readings; also None (1)
- `tasks[1].arms[2].control_type`: 'other_ai' by 2 of 3 readings; also None (1)
- `tasks[1].arms[3].control_type`: 'other_ai' by 2 of 3 readings; also None (1)
- `tasks[1].arms[4].ai_role`: 'ai_review' by 2 of 3 readings; also other (1)
- `tasks[1].arms[5].ai_role`: 'ai_review' by 2 of 3 readings; also other (1)
