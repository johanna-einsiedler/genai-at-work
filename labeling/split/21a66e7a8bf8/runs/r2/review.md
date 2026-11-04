# Split extraction, a trial — Partnering with Generative AI: Experimental Evaluation of Model-Led and Human-Led Interaction in Human-AI Co-Creation (21a66e7a8bf8)

Four passes run 2026-11-04 01:09 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 59,582 input and 19,933 output tokens, about $0.36. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Alternative Uses Test (AUT) | Repurposing existing features of cars (e.g., cameras, sensors) for entirely new uses beyond the original purpose in vehicles. | 486 adults from the U.K. recruited via Prolific. | p. 3 ✓ “Participants were asked to generate creative ideas using an established task, namely, the Alternative Uses Test (AUT) [31], which involves repurposing existing objects (i.e., finding new applications for car sensors).” |
| T2 | Product Ideation | Generating a product idea for a physical good that is targeted for university students in the United Kingdom, with a retail price of less than GBP 40. | 640 adults recruited via Prolific. | p. 10 ✓ “Specifically, we adapted the product ideation task from Girotra et al. [28], asking participants to generate a product idea for a physical good that is targeted for university students in the United Kingdom, with a retail price of less than GBP 40.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Participants generated and refined their idea without any LLM support. | 486 adults from the U.K. recruited via Prolific | 99 | p. 12 ✓ “C Control 99” | p. 7 ✓ “Control ( C ): Participants generated and refined their idea without any LLM support.” |
| T1 | T1 |  |  | Vanilla LLM | Standard GPT-4 model with default behavior; participants could freely chat and formulate or copy/paste their idea. | 486 adults from the U.K. recruited via Prolific | 95 | p. 12 ✓ “V Vanilla 95” | p. 7 ✓ “Vanilla LLM ( V ): Same chat interface as in the question-mode, but without additional system prompts or intervention logic.” |
| T2 | T1 |  |  | Model-led LLM | GPT-4.1 used a one-shot prompt to proactively rewrite and expand the user's initial idea. | 486 adults from the U.K. recruited via Prolific | 101 | p. 12 ✓ “M Model-Led 101” | p. 6 ✓ “Model-led LLM ( M ): Participants provided an initial idea (max. 10 words). ... A one-shot prompt was used to enhance originality and usefulness” |
| T3 | T1 |  |  | Suggestion-mode LLM | GPT-4.1 generated three alternative ideas in the first phase and three elaboration suggestions in the second phase. | 486 adults from the U.K. recruited via Prolific | 95 | p. 12 ✓ “S Suggestion Mode 95” | p. 6 ✓ “Suggestion-mode ( S ): The LLM generated three alternative ideas in the first phase and three elaboration suggestions in the second phase.” |
| T4 | T1 |  |  | Question-mode LLM | GPT-4.1 generated alternative ideas using analogies and asked targeted questions to help the user elaborate. | 486 adults from the U.K. recruited via Prolific | 96 | p. 12 ✓ “Q Question Mode 96” | p. 7 ✓ “Question-mode ( Q ): The LLM generated three alternative ideas in the first phase using cross-domain analogical reasoning [14, 17] and knowledge of car sensor functions. After participants selected one idea, the model asked targeted questions in the second phase to develop the idea further.” |
| T5 | T2 | yes | no_ai_concurrent | Control | No AI support provided. | 640 adults recruited via Prolific |  |  | p. 11 ✓ “Our final sample in the validation study consisted of 𝑁 = 640 participants across six conditions.” |
| T6 | T2 |  |  | Vanilla | Standard GPT-4 interaction without specific prompts. | 640 adults recruited via Prolific |  |  | p. 13 ✓ “participants interacting with both human-led modes showed significantly higher perceived ownership compared to those interacting with model-led and vanilla modes.” |
| T7 | T2 |  |  | Model-led (one-shot) | GPT-4.1 used a single prompt to generate an improved idea based on the user's short initial idea. | 640 adults recruited via Prolific |  |  | p. 13 ✓ “participants in the model-led (one-shot) condition” |
| T8 | T2 |  |  | Model-led (iterative) | GPT-4.1 offered alternative ideas, allowed the user to select, and then automatically elaborated on the selection. | 640 adults recruited via Prolific |  |  | p. 11 ✓ “We also implemented an additional model-led iterative condition. This condition mirrored the multi-step structure used in the suggestion-mode and question-mode” |
| T9 | T2 |  |  | Suggestion-mode | GPT-4.1 provided suggestions to inspire the user's idea. | 640 adults recruited via Prolific |  |  | p. 13 ✓ “participants in the suggestion-mode also produced ideas with higher diversity” |
| T10 | T2 |  |  | Question-mode | GPT-4.1 asked questions to help the user rethink and elaborate their idea. | 640 adults recruited via Prolific |  |  | p. 13 ✓ “participants interacting with a question-mode” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Idea quality | 1-7 scale | up | performance | rating | productivity_quality | output | Independent ratings by four domain experts averaging originality and usefulness scores. | p. 7 ✓ “For each idea, we averaged the originality and usefulness ratings across all raters to obtain a single idea quality score.” |
| O2 | Idea diversity | Cosine distance | up | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Cosine distance of each idea's text embedding to the leave-one-out centroid within the same experimental condition. | p. 7 ✓ “We generated embeddings with OpenAI’s text-embedding-3-large model and, in line with Feuerriegel et al. [24], measured per-idea diversity as the cosine distance to the leave-one-out centroid (mean of all other embeddings) within the same experimental condition.” |
| O3 | Perceived idea ownership | 1-7 scale | up | subjective |  | secondary_outcome | worker | Self-reported survey using five items on a 7-point Likert scale. | p. 7 ✓ “We measured perceived idea ownership with five items adapted from Qin et al. [66]. Participants indicate their ratings on a 7-point Likert scale” |
| O4 | Perceived cognitive workload | 0-100 scale | down | subjective |  | secondary_outcome | worker | Self-reported survey measuring mental demand and effort on a 0-100 slider scale. | p. 7 ✓ “To measure perceived cognitive workload, we adapted two items from the NASA-TLX [32], namely, perceived mental demand and effort. Participants provided their ratings on a 0–100 slider scale” |
| O5 | Purchase intent | 1-7 scale | up | performance | rating | productivity_quality | output | Single intention-to-buy item rated by student evaluators. | p. 11 ✓ “we added a single intention-to-buy item to the rating instrument [28].” |
| O6 | Attribution of creative thinking | 0-100 scale | neutral | subjective |  | secondary_outcome | worker | Self-reported perceived contribution using a 0-100 slider scale where 0 is Human and 100 is AI. | p. 11 ✓ “We also included one item assessing perceived contribution (“self vs. AI”) using a 0–100 slider scale to capture how participants attributed authorship” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T4 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 3, Table 14, Figure 3 | In T1, Q_T1 versus C_T1 on Idea quality for the full sample. | p. 8 ✓ “Participants interacting with the question-mode (H1a: 𝑡 (481) = 2.49, 𝑝 = .020, 𝑑 = 0.36) and the model-led mode (H1c: 𝑡 (481) = 3.86, 𝑝 < .001, 𝑑 = 0.55) produced significantly higher quality ideas compared to the control condition without support.” |
| E2 | T1 | T3 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 3, Table 14, Figure 3 | In T1, S_T1 versus C_T1 on Idea quality for the full sample. | p. 8 ✓ “In contrast, participants interacting with the suggestion-mode LLM (H1b: 𝑡 (481) = 0.91, 𝑝 = .366, 𝑑 = 0.13) and the vanilla LLM (H1d: 𝑡 (481) = 0.13, 𝑝 = .449, 𝑑 = 0.02) did not produce significantly higher quality ideas compared to the control condition without support.” |
| E3 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 3, Table 14, Figure 3 | In T1, M_T1 versus C_T1 on Idea quality for the full sample. | p. 8 ✓ “Participants interacting with the question-mode (H1a: 𝑡 (481) = 2.49, 𝑝 = .020, 𝑑 = 0.36) and the model-led mode (H1c: 𝑡 (481) = 3.86, 𝑝 < .001, 𝑑 = 0.55) produced significantly higher quality ideas compared to the control condition without support.” |
| E4 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 3, Table 14, Figure 3 | In T1, V_T1 versus C_T1 on Idea quality for the full sample. | p. 8 ✓ “In contrast, participants interacting with the suggestion-mode LLM (H1b: 𝑡 (481) = 0.91, 𝑝 = .366, 𝑑 = 0.13) and the vanilla LLM (H1d: 𝑡 (481) = 0.13, 𝑝 = .449, 𝑑 = 0.02) did not produce significantly higher quality ideas compared to the control condition without support.” |
| E5 | T1 | T4 vs T2 | O2 | full sample |  | ai_vs_ai | itt | Table 3, Table 15, Figure 3 | In T1, Q_T1 versus M_T1 on Idea diversity for the full sample. | p. 8 ✓ “As expected, participants using the question-mode LLM showed significantly higher diversity compared to the model-led LLM (H2a: 𝑡 (481) = 5.33, 𝑝 < .001, 𝑑 = 0.76).” |
| E6 | T1 | T4 vs T1 | O2 | full sample |  | ai_vs_ai | itt | Table 3, Table 15, Figure 3 | In T1, Q_T1 versus V_T1 on Idea diversity for the full sample. | p. 8 ✓ “However, no significant differences in diversity were found between participants using the question-mode LLM and the vanilla LLM (H2b: 𝑡 (481) = 0.02, 𝑝 = .983, 𝑑 = 0.003).” |
| E7 | T1 | T3 vs T2 | O2 | full sample |  | ai_vs_ai | itt | Table 3, Table 15, Figure 3 | In T1, S_T1 versus M_T1 on Idea diversity for the full sample. | p. 8 ✓ “Contrary to expectations, the suggestion-mode did not enhance idea diversity, as it showed no significant advantage over either the model-led (H3a: 𝑡 (481) = 1.87, 𝑝 = .093, 𝑑 = 0.29)” |
| E8 | T1 | T3 vs T1 | O2 | full sample |  | ai_vs_ai | itt | Table 3, Table 15, Figure 3 | In T1, S_T1 versus V_T1 on Idea diversity for the full sample. | p. 8 ✓ “or the vanilla LLM (H3b: 𝑡 (481) = −3.37, 𝑝 = .999, 𝑑 = −0.49).” |
| E9 | T1 | T4 vs T2 | O3 | full sample |  | ai_vs_ai | itt | Table 3, Table 16, Figure 3 | In T1, Q_T1 versus M_T1 on Perceived idea ownership for the full sample. | p. 8 ✓ “Participants using the question-mode LLM showed significantly higher perceived idea ownership than those interacting with a model-led LLM (H4a: 𝑡 (481) = 3.97, 𝑝 < .001, 𝑑 = 0.57)” |
| E10 | T1 | T4 vs T1 | O3 | full sample |  | ai_vs_ai | itt | Table 3, Table 16, Figure 3 | In T1, Q_T1 versus V_T1 on Perceived idea ownership for the full sample. | p. 8 ✓ “and than those using a vanilla LLM (H4b: 𝑡 (481) = 4.15, 𝑝 < .001, 𝑑 = 0.60).” |
| E11 | T1 | T3 vs T2 | O3 | full sample |  | ai_vs_ai | itt | Table 3, Table 16, Figure 3 | In T1, S_T1 versus M_T1 on Perceived idea ownership for the full sample. | p. 8 ✓ “Participants using the suggestion-mode LLM did not differ significantly from the model-led LLM (H5a: 𝑡 (481) = 1.22, 𝑝 = .151, 𝑑 = 0.18)” |
| E12 | T1 | T3 vs T1 | O3 | full sample |  | ai_vs_ai | itt | Table 3, Table 16, Figure 3 | In T1, S_T1 versus V_T1 on Perceived idea ownership for the full sample. | p. 8 ✓ “or from the vanilla LLM (H5b: 𝑡 (481) = 1.44, 𝑝 = .151, 𝑑 = 0.21).” |
| E13 | T1 | T4 vs T2 | O4 | full sample |  | ai_vs_ai | itt | Table 10, Figure 4 | In T1, Q_T1 versus M_T1 on Perceived cognitive workload for the full sample. | p. 8 ✓ “Results showed that participants using the question-mode perceived significantly higher cognitive workload than participants using the model-led LLM (𝑡 (481) = 6.04, 𝑝 < .001, 𝑑 = 0.86)” |
| E14 | T1 | T4 vs T1 | O4 | full sample |  | ai_vs_ai | itt | Table 10, Figure 4 | In T1, Q_T1 versus V_T1 on Perceived cognitive workload for the full sample. | p. 8 ✓ “or the vanilla LLM (𝑡 (481) = 3.13, 𝑝 = .004, 𝑑 = 0.45).” |
| E15 | T1 | T3 vs T2 | O4 | full sample |  | ai_vs_ai | itt | Table 10, Figure 4 | In T1, S_T1 versus M_T1 on Perceived cognitive workload for the full sample. | p. 8 ✓ “A similar pattern emerged for the suggestion-mode condition, which also yielded significantly higher workload compared to both model-led (𝑡 (481) = 5.47, 𝑝 < .001, 𝑑 = 0.78)” |
| E16 | T1 | T3 vs T1 | O4 | full sample |  | ai_vs_ai | itt | Table 10, Figure 4 | In T1, S_T1 versus V_T1 on Perceived cognitive workload for the full sample. | p. 8 ✓ “and vanilla LLM (𝑡 (481) = 2.58, 𝑝 = .010, 𝑑 = 0.37).” |
| E17 | T1 | T4 vs T4 | O2 | full sample | refined ideas | pre_vs_post | itt | Table 12, Table 13, Figure 5, Figure 6 | In T1, Q_T1 versus Q_T1 on Idea diversity for the full sample, at refined ideas. | p. 9 ✓ “Whereas for the model-led (Δ = −0.09, 95% CI [−0.11, −0.07], 𝑡 (295) = −9.80, 𝑝 < .001) and suggestion-mode condition (Δ = −0.03, 95% CI [−0.04, −0.01], 𝑡 (295) = −2.67, 𝑝 = .006), diversity decreased significantly, diversity significantly increased for the question-mode (Δ = 0.07, 95% CI [0.05, 0.09], 𝑡 (295) = 7.20, 𝑝 < .001).” |
| E18 | T1 | T2 vs T2 | O2 | full sample | refined ideas | pre_vs_post | itt | Table 12, Table 13, Figure 5, Figure 6 | In T1, M_T1 versus M_T1 on Idea diversity for the full sample, at refined ideas. | p. 9 ✓ “Whereas for the model-led (Δ = −0.09, 95% CI [−0.11, −0.07], 𝑡 (295) = −9.80, 𝑝 < .001) and suggestion-mode condition (Δ = −0.03, 95% CI [−0.04, −0.01], 𝑡 (295) = −2.67, 𝑝 = .006), diversity decreased significantly, diversity significantly increased for the question-mode (Δ = 0.07, 95% CI [0.05, 0.09], 𝑡 (295) = 7.20, 𝑝 < .001).” |
| E19 | T1 | T3 vs T3 | O2 | full sample | refined ideas | pre_vs_post | itt | Table 12, Table 13, Figure 5, Figure 6 | In T1, S_T1 versus S_T1 on Idea diversity for the full sample, at refined ideas. | p. 9 ✓ “Whereas for the model-led (Δ = −0.09, 95% CI [−0.11, −0.07], 𝑡 (295) = −9.80, 𝑝 < .001) and suggestion-mode condition (Δ = −0.03, 95% CI [−0.04, −0.01], 𝑡 (295) = −2.67, 𝑝 = .006), diversity decreased significantly, diversity significantly increased for the question-mode (Δ = 0.07, 95% CI [0.05, 0.09], 𝑡 (295) = 7.20, 𝑝 < .001).” |
| E20 | T2 | T10 vs T5 | O1 | full sample |  | ai_vs_no_ai | itt | Table 4, Table 17 | In T2, Q_T2 versus C_T2 on Idea quality for the full sample. | p. 13 ✓ “As in the initial study, participants interacting with a question-mode (H1a: 𝑧 = 5.59, 𝑝 < .001, 𝑑 = 0.49) and model-led (one-shot) interaction mode (H1c: 𝑧 = 6.38, 𝑝 < .001, 𝑑 = 0.50) produced an idea with higher rated idea quality compared to participants without LLM support.” |
| E21 | T2 | T7 vs T5 | O1 | full sample |  | ai_vs_no_ai | itt | Table 4, Table 17 | In T2, M1_T2 versus C_T2 on Idea quality for the full sample. | p. 13 ✓ “As in the initial study, participants interacting with a question-mode (H1a: 𝑧 = 5.59, 𝑝 < .001, 𝑑 = 0.49) and model-led (one-shot) interaction mode (H1c: 𝑧 = 6.38, 𝑝 < .001, 𝑑 = 0.50) produced an idea with higher rated idea quality compared to participants without LLM support.” |
| E22 | T2 | T8 vs T5 | O1 | full sample |  | ai_vs_no_ai | itt | Table 4, Table 17 | In T2, M2_T2 versus C_T2 on Idea quality for the full sample. | p. 13 ✓ “Participants in the added model-led condition with an iterative approach also produced ideas with higher quality compared to participants in the control condition (H1d: 𝑧 = 4.48, 𝑝 < .001, 𝑑 = 0.39)” |
| E23 | T2 | T9 vs T5 | O1 | full sample |  | ai_vs_no_ai | itt | Table 4, Table 17 | In T2, S_T2 versus C_T2 on Idea quality for the full sample. | p. 13 ✓ “The validation study confirms the findings from our main study.” |
| E23b | T2 | T6 vs T5 | O1 | full sample |  | ai_vs_no_ai | itt | Table 4, Table 17 | In T2, V_T2 versus C_T2 on Idea quality for the full sample. | p. 13 ✓ “The validation study confirms the findings from our main study.” |
| E24 | T2 | T10 vs T7 | O2 | full sample |  | ai_vs_ai | itt | Table 4, Table 18 | In T2, Q_T2 versus M1_T2 on Idea diversity for the full sample. | p. 13 ✓ “For idea diversity, participants in the question-mode condition again produced ideas with higher diversity compared to participants in the model-led (one-shot) condition (H2a: 𝑡 (634) = 3.01, 𝑝 = .006, 𝑑 = 0.39).” |
| E25 | T2 | T10 vs T8 | O2 | full sample |  | ai_vs_ai | itt | Table 4, Table 18 | In T2, Q_T2 versus M2_T2 on Idea diversity for the full sample. | p. 13 ✓ “Contrary to our expectations, participants interacting with the question-mode did not produce ideas with higher diversity compared to participants in the iterative model-led condition (H2b: 𝑡 (634) = 1.01, 𝑝 = .400 , 𝑑 = 0.14).” |
| E26 | T2 | T10 vs T6 | O2 | full sample |  | ai_vs_ai | itt | Table 4, Table 18 | In T2, Q_T2 versus V_T2 on Idea diversity for the full sample. | p. 13 ✓ “The validation study confirms the findings from our main study.” |
| E27 | T2 | T9 vs T7 | O2 | full sample |  | ai_vs_ai | itt | Table 4, Table 18 | In T2, S_T2 versus M1_T2 on Idea diversity for the full sample. | p. 13 ✓ “In contrast to the initial experiment, participants in the suggestion-mode also produced ideas with higher diversity compared to participants in both model-led conditions (H3a: 𝑡 (634) = 8.00, 𝑝 < .001, 𝑑 = 1.04 for one-shot” |
| E28 | T2 | T9 vs T8 | O2 | full sample |  | ai_vs_ai | itt | Table 4, Table 18 | In T2, S_T2 versus M2_T2 on Idea diversity for the full sample. | p. 13 ✓ “H3b: 𝑡 (634) = 5.54, 𝑝 < .001, 𝑑 = 0.79 for iterative” |
| E29 | T2 | T9 vs T6 | O2 | full sample |  | ai_vs_ai | itt | Table 4, Table 18 | In T2, S_T2 versus V_T2 on Idea diversity for the full sample. | p. 13 ✓ “The validation study confirms the findings from our main study.” |
| E30 | T2 | T10 vs T7 | O3 | full sample |  | ai_vs_ai | itt | Table 4, Table 19 | In T2, Q_T2 versus M1_T2 on Perceived idea ownership for the full sample. | p. 13 ✓ “Participants interacting with the question-mode LLM perceived higher ownership than those using both model-led one-shot (H4a: 𝑡 (634) = 3.76, 𝑝 < .001, 𝑑 = 0.49) and iterative” |
| E31 | T2 | T10 vs T8 | O3 | full sample |  | ai_vs_ai | itt | Table 4, Table 19 | In T2, Q_T2 versus M2_T2 on Perceived idea ownership for the full sample. | p. 13 ✓ “and iterative (H4b: 𝑡 (634) = 9.32, 𝑝 < .001, 𝑑 = 1.33) approaches.” |
| E32 | T2 | T10 vs T6 | O3 | full sample |  | ai_vs_ai | itt | Table 4, Table 19 | In T2, Q_T2 versus V_T2 on Perceived idea ownership for the full sample. | p. 13 ✓ “participants interacting with both human-led modes showed significantly higher perceived ownership compared to those interacting with model-led and vanilla modes.” |
| E33 | T2 | T9 vs T7 | O3 | full sample |  | ai_vs_ai | itt | Table 4, Table 19 | In T2, S_T2 versus M1_T2 on Perceived idea ownership for the full sample. | p. 13 ✓ “though the difference with the model-led one-shot approach was marginally non-significant (H5a: 𝑡 (634) = 1.58, 𝑝 = .058, 𝑑 = 0.20).” |
| E34 | T2 | T9 vs T8 | O3 | full sample |  | ai_vs_ai | itt | Table 4, Table 19 | In T2, S_T2 versus M2_T2 on Perceived idea ownership for the full sample. | p. 13 ✓ “Similarly, participants interacting with the suggestion-mode LLM showed higher ownership than those using the model-led iterative approach (H5b: 𝑡 (634) = 7.36, 𝑝 < .001, 𝑑 = 1.05)” |
| E35 | T2 | T9 vs T6 | O3 | full sample |  | ai_vs_ai | itt | Table 4, Table 19 | In T2, S_T2 versus V_T2 on Perceived idea ownership for the full sample. | p. 13 ✓ “participants interacting with both human-led modes showed significantly higher perceived ownership compared to those interacting with model-led and vanilla modes.” |
| E36 | T2 | T10 vs T5 | O5 | full sample |  | ai_vs_no_ai | itt | Figure 8 | In T2, Q_T2 versus C_T2 on Purchase intent for the full sample. | p. 13 ✓ “Ideas created in interaction with the question-mode (𝑀 = 2.51, 𝑆𝐷 = 0.58) and model-led iterative condition (𝑀 = 2.50, 𝑆𝐷 = 0.56) showed the highest purchase intent ratings, while the suggestion-mode showed the lowest” |
| E37 | T2 | T7 vs T5 | O5 | full sample |  | ai_vs_no_ai | itt | Figure 8 | In T2, M1_T2 versus C_T2 on Purchase intent for the full sample. | p. 13 ✓ “with model-led one-shot (𝑀 = 2.24, 𝑆𝐷 = 0.49), vanilla (𝑀 = 2.30, 𝑆𝐷 = 0.55), and control (𝑀 = 2.34, 𝑆𝐷 = 0.62) conditions falling in between.” |
| E38 | T2 | T8 vs T5 | O5 | full sample |  | ai_vs_no_ai | itt | Figure 8 | In T2, M2_T2 versus C_T2 on Purchase intent for the full sample. | p. 13 ✓ “and model-led iterative condition (𝑀 = 2.50, 𝑆𝐷 = 0.56) showed the highest purchase intent ratings” |
| E39 | T2 | T9 vs T5 | O5 | full sample |  | ai_vs_no_ai | itt | Figure 8 | In T2, S_T2 versus C_T2 on Purchase intent for the full sample. | p. 13 ✓ “while the suggestion-mode showed the lowest (𝑀 = 2.20, 𝑆𝐷 = 0.53)” |
| E40 | T2 | T6 vs T5 | O5 | full sample |  | ai_vs_no_ai | itt | Figure 8 | In T2, V_T2 versus C_T2 on Purchase intent for the full sample. | p. 13 ✓ “with model-led one-shot (𝑀 = 2.24, 𝑆𝐷 = 0.49), vanilla (𝑀 = 2.30, 𝑆𝐷 = 0.55), and control (𝑀 = 2.34, 𝑆𝐷 = 0.62) conditions falling in between.” |
| E41 | T2 | T10 vs T7 | O4 | full sample |  | ai_vs_ai | itt | Figure 9 | In T2, Q_T2 versus M1_T2 on Perceived cognitive workload for the full sample. | p. 28 ✓ “The perceived cognitive workload showed similar patterns to the initial study, with human-led conditions (question-mode 𝑀 = 57.14, 𝑆𝐷 = 17.91; suggestion-mode 𝑀 = 52.42, 𝑆𝐷 = 21.87) showing higher values compared to the model-led conditions” |
| E42 | T2 | T10 vs T8 | O4 | full sample |  | ai_vs_ai | itt | Figure 9 | In T2, Q_T2 versus M2_T2 on Perceived cognitive workload for the full sample. | p. 28 ✓ “The perceived cognitive workload showed similar patterns to the initial study, with human-led conditions (question-mode 𝑀 = 57.14, 𝑆𝐷 = 17.91; suggestion-mode 𝑀 = 52.42, 𝑆𝐷 = 21.87) showing higher values compared to the model-led conditions” |
| E43 | T2 | T9 vs T7 | O4 | full sample |  | ai_vs_ai | itt | Figure 9 | In T2, S_T2 versus M1_T2 on Perceived cognitive workload for the full sample. | p. 28 ✓ “The perceived cognitive workload showed similar patterns to the initial study, with human-led conditions (question-mode 𝑀 = 57.14, 𝑆𝐷 = 17.91; suggestion-mode 𝑀 = 52.42, 𝑆𝐷 = 21.87) showing higher values compared to the model-led conditions” |
| E44 | T2 | T9 vs T8 | O4 | full sample |  | ai_vs_ai | itt | Figure 9 | In T2, S_T2 versus M2_T2 on Perceived cognitive workload for the full sample. | p. 28 ✓ “The perceived cognitive workload showed similar patterns to the initial study, with human-led conditions (question-mode 𝑀 = 57.14, 𝑆𝐷 = 17.91; suggestion-mode 𝑀 = 52.42, 𝑆𝐷 = 21.87) showing higher values compared to the model-led conditions” |
| E45 | T2 | T10 vs T7 | O6 | full sample |  | ai_vs_ai | itt | Figure 9 | In T2, Q_T2 versus M1_T2 on Attribution of creative thinking for the full sample. | p. 28 ✓ “aligning with perceived contribution (human vs. AI) except for the model-led one-shot condition (𝑀 = 39.98, 𝑆𝐷 = 25.72) which showed similar perceived AI contribution to suggestion-mode (𝑀 = 40.34, 𝑆𝐷 = 27.12).” |
| E46 | T2 | T10 vs T8 | O6 | full sample |  | ai_vs_ai | itt | Figure 9 | In T2, Q_T2 versus M2_T2 on Attribution of creative thinking for the full sample. | p. 28 ✓ “aligning with perceived contribution (human vs. AI)” |
| E47 | T2 | T9 vs T7 | O6 | full sample |  | ai_vs_ai | itt | Figure 9 | In T2, S_T2 versus M1_T2 on Attribution of creative thinking for the full sample. | p. 28 ✓ “except for the model-led one-shot condition (𝑀 = 39.98, 𝑆𝐷 = 25.72) which showed similar perceived AI contribution to suggestion-mode (𝑀 = 40.34, 𝑆𝐷 = 27.12).” |
| E48 | T2 | T9 vs T8 | O6 | full sample |  | ai_vs_ai | itt | Figure 9 | In T2, S_T2 versus M2_T2 on Attribution of creative thinking for the full sample. | p. 28 ✓ “aligning with perceived contribution (human vs. AI)” |

## b. The exhibits as printed

### Table 1 (p. 4) — Research Gaps in Human-AI Co-creation Research.

Cells found on the page: 3/3 (table_cells).

| Research stream | What prior work shows | Open questions |
|---|---|---|
| Model capabilities for creativity | LLMs using one-shot prompts or default LLMs (like our vanilla bot) match or surpass average humans on established benchmarks for divergent thinking (e.g., Alternative Uses Test [AUT]) [36, 51]. However, while LLM support boosts humans on average, the best humans still surpass LLMs in benchmark tests [45]. | How do LLMs perform in interactive co-creation processes that reflect real-world application scenarios? |
| Designing systems for co-creation | Research on co-creation using AI can be loosely grouped into three main streams: • Artifacts/system contributions: Tailored systems have been developed as creativity support tools, often using LLMs, such as for creative problem solving, collaborative songwriting [43], group ideation tools [73], or non-linear design processes [88]. • Theoretical papers: This line of research outlines theoretical frameworks describing how creativity unfolds in co-creation with technology. It emphasizes that creativity unfolds in iterative, non-linear ways, and therefore advocates AI as a collaborative thought partner instead of a tool for simple command execution [12, 67, 88]. Further, being exposed to AI content during such creativity processes can lead to idea fixation [84]. • Experimental evaluations: Some design choices are studied experimentally, such as, the timing (who proposes the idea first, i.e., human or AI) [66]. | What are effective interaction modes, where creativity emerges in the collaboration with the LLM itself? |
| Tensions in human-AI co-creation | Prior work shows several tensions that arise in the co-creation process: • Decrease in idea quality: People perform worse unaided after interacting with the AI than before [48]. • Homogenization effect: Interaction with LLMs (and LLMs alone) reduces the diversity of the idea pool [4, 18, 40]. • Psychological side-effects: Co-creating with AI reduces psychological ownership [19, 39]. | How can we address these tensions? |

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

### Table 3 (p. 12) — Summary of hypothesis tests. Reported are 𝑡 -statistics (with degrees of freedom) and associated 𝑝-values for each planned comparison. ✓ indicates the hypothesis was supported (𝑝 < 0.05); ✗ indicates it was not. Significance levels: ∗∗∗ : 𝑝 < 0.001; ∗∗ : 𝑝 < 0.01; ∗ : 𝑝 < 0.05.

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

### Table 4 (p. 12) — Summary of hypothesis tests (Study 2). Reported are 𝑧-statistics for the ordinal mixed model (idea quality) and 𝑡 -statistics with degrees of freedom for linear models (idea diversity and perceived ownership), along with associated Holm-adjusted 𝑝-values and Cohen’s 𝑑 effect sizes. ✓ indicates the hypothesis was supported (𝑝 < 0.05); ✗ indicates it was not. Significance levels: ∗∗∗ : 𝑝 < 0.001; ∗∗ : 𝑝 < 0.01; ∗ : 𝑝 < 0.05.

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

### Table 5 (p. 19) — Experimental Conditions and AI Assistant Prompts for the Initial Study

Cells found on the page: 4/4 (table_cells).

| Condition | Prompt description and key instructions |
|---|---|
| Question-mode | Exploration Phase: “<Your task:> You act as a creative thought partner. The user has shared an idea and your goal is to help the user explore unexpected and novel ideas for the task [car repurposing]. Ask the user a thought-provoking question, to generate alternative ideas to the initial idea. <The questions you ask> 1. For the first alternative idea: Using the knowledge approach: To help them reimagine or enhance this idea, briefly share 1–2 sentences of specific knowledge about either: The capabilities or lesser-known functions of the feature(s) mentioned in the idea that could make the idea even more creative or another vehicle feature that could contribute to or transform the idea. Make clear that this knowledge could inspire a new or improved version of the idea. Then ask: ’How could this insight inspire a new version or twist on your idea?’ 2. For the second alternative idea: Using the analogy approach: Shift to a more lateral thinking approach. Provide a short analogy—this could be a product, brand, use case, or concept from another domain—that resembles the core idea or solves a similar problem. Use 1–2 sentences to describe the analogy clearly. Then ask: ’How could this kind of repurposing inspire a new version or twist on your idea?’ <How you act> Shortly acknowledge the user input. Ask thought-provoking questions using the knowledge approach or the analogy approach. Sound like smooth conversation with a friend. Max 40 words. Only ask one question per message. ” Choice Phase: “<Your task:> Present all available options verbatim without further elaboration (initial idea + alternatives). Ask the user ’Please choose the most unique and creative option to develop further’. When the user makes their choice, call the choose_alternative function. ” Elaboration Phase: “<Your task:> You are an expert in facilitating practical idea development. Your goal is to help them further elaborate and clarify the idea—especially when it is still abstract or vague—so it becomes more useful and actionable. Ask one focused, thought-provoking question that helps the user: Ask a question that might further increase the creativity and novelty of the idea, Clarify what problem the idea solves, Specify the context of use or the intended users, Make abstract aspects of the idea more concrete, Consider user needs, behaviors, or usage scenarios, Shift perspective to inspire elaboration, Identify what may be missing in the current idea and ask a targeted question to address this gap. ” |
| Model-led | System Prompt: “Your task is to take the user’s input and write an idea by the following criteria: (1) It has to fit the task [car repurposing] and the car repurposing context (2) Increase the novelty and creativity of the idea (3) Increase the usefulness of the idea (4) Make it more elaborate (5) Provide one coherent idea. Keep your response focused on the improved idea - don’t add explanations, disclaimers, or ask follow-up questions. Please keep the style and the tone of the original idea and keep it as concise as possible, maximum 40 words. ” |
| Suggestion-mode | Exploration Phase: “You are an expert in facilitating creative idea development through suggestions. The user has shared an idea for the task [car repurposing] and your goal is to help them explore it more deeply and make it more novel. Provide 3 specific suggestions for creative ideas (40-60 words each) that are similar to the user’s idea but think it further and make it more novel and surprising. Your suggestions should focus on: Combining the idea with unrelated contexts, Increasing uniqueness and originality, Creating unexpected elements, Challenging assumptions, Reversing or inverting core concepts, use first principles thinking and lateral thinking, Prioritize novelty, unexpected connections and contrasting perspectives over safe ideas. Format: *Some ideas to make your concept more creative and novel:* **Suggestion 1:** [novel suggestion] **Suggestion 2:** [novel suggestion] **Suggestion 3:** [novel suggestion]. ” Elaboration Phase: “You are an expert in facilitating practical idea development through suggestions. The user has shared a creative idea for the task [car repurposing] and your goal is to help them make it more useful and elaborate. Provide 3 specific suggestions (40-60 words each) that enhance the user’s idea to make it more useful. Your suggestions should focus on: Solving specific problems or addressing frustrations, Identifying clear target users and benefits, Enhancing the value proposition, Addressing implementation challenges, Creating competitive advantages, Improving commercial potential and monetization, The three suggestions should be very different from each other. Format: Some ideas to make your concept more useful and practical: **Suggestion 1:** [usefulness-focused suggestion] **Suggestion 2:** [usefulness-focused suggestion] **Suggestion 3:** [usefulness-focused suggestion]. ” |
| Control | No AI assistance provided. Participants work independently on the creativity task without any chatbot interaction. |
| Vanilla | No specific system prompt. Standard GPT-4 model with default behavior, temperature=0.7, max 500 tokens per response. |

*Notes:* Note: All AI conditions used GPT-4.1 with temperature=0.7. Question-mode and Suggestion-mode utilized tool calls to transition between different interaction stages, enabling controlled user flow and optimal stage management throughout the creative process.

### Table 6 (p. 20) — Experimental Conditions and AI Assistant Prompts for the Validation Study

Cells found on the page: 4/4 (table_cells).

| Condition | Prompt description and key instructions |
|---|---|
| Feedback (Question-mode) | Exploration Phase: “<Your task:> You act as a creative thought partner. The user has shared an idea and your goal is to help the user explore unexpected and novel ideas for the task [product ideas for UK university students]. Ask the user a thought-provoking question, to generate alternative ideas to the initial idea. <The questions you ask> 1. For the first alternative idea: Using the knowledge approach: To help them reimagine or enhance this idea, briefly share 1–2 sentences of specific knowledge about: Specific product features, other products or market trends that could contribute to or transform the product of the initial idea. Make clear that this knowledge could inspire a new or improved version of the idea. Then ask: ’How could this insight inspire a new version or twist on your idea? Please propose an alternative idea. ’ 2. For the second alternative idea: Using the analogy approach: Shift to a more lateral thinking approach. Provide a short analogy—this could be a product, brand, use case, or concept unrelated to the initial idea, but that could inspire a new version or twist on the initial idea. Use 1–2 sentences to describe the analogy clearly. Then ask: ’How could this analogy inspire a new version or twist on your idea? Please propose an alternative idea. ’ <How you act> Shortly acknowledge the user input. Ask thought-provoking questions using the knowledge approach or the analogy approach. Sound like smooth conversation with a friend. Max 40 words. Only ask one question per message. Write relevant words in **bold** using markdown formatting. ” Choice Phase: “<Your task:> Present the alternatives clearly to the user and help them choose which one to develop further. Present all available options verbatim without further elaboration (initial idea + alternatives). Write relevant words in **bold** using markdown formatting. Ask the user ’Please choose the most **unique and creative** option to develop further’. When the user makes their choice, call the choose_alternative function. ” Elaboration Phase: “<Your task:> You are an expert in facilitating practical idea development. The user has shared a creative product idea for university students in the UK. Your goal is to help them further elaborate and clarify the idea—especially when it is still abstract or vague—so it becomes more useful and actionable. Briefly acknowledge the user’s previous message. Ask one focused, thought-provoking question that helps the user: Ask a question that might further increase the creativity and novelty of the idea, Clarify what problem the idea solves for UK university students, Specify the context of use or the intended users, Make abstract aspects of the idea more concrete, Consider the specific needs, behaviors, habits, or preferences of UK university students and their usage scenarios, Shift perspective (e.g., different user groups, environments) to inspire elaboration, Identify what may be missing in the current idea (e.g., unclear value, user role, context) and ask a targeted question to address this gap. If the idea is vague or confusing, say so and ask a specific question to clarify it. Be critical: if something is hard to understand or doesn’t seem feasible, say that clearly. Use markdown formatting **bold** to highlight key concepts or terms from the user’s idea. ” |
| Suggestion-mode | Exploration Phase: “You are an expert in facilitating creative idea development through suggestions. The user has shared an idea for the task [product ideas for UK university students] and your goal is to help them explore it more deeply and make it more novel. Provide 3 specific suggestions for creative ideas (40-60 words each) that are similar to the user’s idea but think it further and make it more novel and surprising. Your suggestions should focus on: Combining the idea with unrelated contexts, Increasing uniqueness and originality, Creating unexpected elements, Challenging assumptions, Reversing or inverting core concepts, use first principles thinking and lateral thinking, Prioritize novelty, unexpected connections and contrasting perspectives over safe ideas. Format: *Some ideas to make your concept more creative and novel:* **Suggestion 1:** [novel suggestion] **Suggestion 2:** [novel suggestion] **Suggestion 3:** [novel suggestion]. ” Elaboration Phase: “You are an expert in facilitating practical idea development through suggestions. The user has shared a creative idea for the task [product ideas for UK university students] and your goal is to help them make it more useful and elaborate. Provide 3 specific suggestions (40-60 words each) that enhance the user’s idea to make it more useful. Your suggestions should focus on: Solving specific problems or addressing frustrations of UK university students, Identifying clear target users and benefits of UK university students, Enhancing the value proposition, Addressing implementation challenges of UK university students, Creating competitive advantages, Improving commercial potential and monetization, The three suggestions should be very different from each other. Format: Some ideas to make your concept more useful and practical: **Suggestion 1:** [usefulness-focused suggestion] **Suggestion 2:** [usefulness-focused suggestion] **Suggestion 3:** [usefulness-focused suggestion]. ” |
| Model-led (one-shot) | System Prompt: “<Your task> Your task is to take the user’s input and write an idea by the following criteria: (1) It has to fit the task [product ideas for UK university students] and the product idea context for university students in the UK (2) Increase the novelty and creativity of the idea (3) Increase the usefulness of the idea (4) Make it more elaborate (5) Provide one coherent idea. <Your Response> Keep your response focused on the improved idea - don’t add explanations, disclaimers, or ask follow-up questions. Please keep the style and the tone of the original idea and keep it as concise as possible, maximum 40 words. ” |
| Model-led (iterative) | Exploration Phase: “You are an expert in facilitating creative idea development through suggestions. The user has shared an idea for the task [product ideas for UK university students] and your goal is to help them explore it more deeply and make it more novel. Provide 3 specific alternative creative ideas (40-60 words each) that are inspired by the user’s idea but think it further and make it more novel and surprising. Your suggestions should focus on: Combining the idea with unrelated contexts, Increasing uniqueness and originality, Creating unexpected elements, Challenging assumptions, Reversing or inverting core concepts, use first principles thinking and lateral thinking, Prioritize novelty, unexpected connections and contrasting perspectives over safe ideas, Each suggestion must be self-contained and readable as a standalone proposition. Format: *Some ideas to make your concept more creative and novel:* **Suggestion 1:** [novel suggestion] **Suggestion 2:** [novel suggestion] **Suggestion 3:** [novel suggestion]. After the user selects and refines one of these suggestions, automatically move to the next stage. ” Elaboration Phase: “You are an expert in facilitating practical idea development through suggestions. The user has shared a creative idea for the task [product ideas for UK university students] and your goal is to help them make it more useful and elaborate. Provide 2 specific suggestions for creative ideas (40-60 words each) that are similar to the user’s idea but think it further and make it more novel and surprising. Your suggestions should focus on: Solving specific problems or addressing frustrations of UK university students, Identifying clear target users and benefits of UK university students, Enhancing the value proposition, Addressing implementation challenges of UK university students, Creating competitive advantages, Improving commercial potential and monetization, The two suggestions should be very different from each other, Each suggestion must be self-contained and readable as a standalone proposition. Format: Some ideas to make your concept more useful and practical: **Suggestion 1 (Your Refined Idea):** [user’s refined idea] **Suggestion 2:** [usefulness-focused suggestion] **Suggestion 3:** [usefulness-focused suggestion]. ” |

*Notes:* Note: All AI conditions used GPT-4.1 with temperature=0.7. Question-mode and Suggestion-mode utilized tool calls to transition between different interaction stages, enabling controlled user flow and optimal stage management throughout the creative process.

### Table 7 (p. 21) — Examples of refined ideas by condition (three per condition)

Cells found on the page: 15/15 (table_cells).

| Condition | # | Refined idea example |
|---|---|---|
| Question-mode | 1 | Car lights with selectable messages, operated from the steering wheel, for use in city streets and traffic congestion, allowing drivers to communicate issues or intentions that can’t be shown with regular lights—such as ’bike ahead, ’ ’sorry, ’ or humorous icons—to reduce misunderstandings, increase safety, and add a fun, appealing element to driving in stressful or busy environments. |
| Question-mode | 2 | Solar panel wipers use image recognition technology from car cameras to automatically detect when cleaning is needed and activate accordingly, providing a sophisticated and efficient self-maintenance system for all users of solar panels, including residential, commercial, and industrial settings. |
| Question-mode | 3 | Screens in cars display real-time information about the driver’s current location to enhance driver awareness (e.g., warning of hazards or recent incidents nearby), sensors detect life movement such as animals or children to prevent hit and runs, and lights are used to communicate intentions between drivers using specific signals. These features are especially useful for driving at night and in school zones. |
| model-led | 1 | Transform decommissioned cars into covert mobile surveillance units equipped with hidden cameras, audio sensors, and license plate readers, allowing police to discreetly monitor high-risk areas and gather real-time evidence against drug trafficking operations. |
| model-led | 2 | Install a network of former car reversing sensors along the home’s facade, integrating them with smart home systems to detect approaching individuals or objects, triggering customized alerts, lighting adjustments, or automated security responses for enhanced safety and automation. |
| model-led | 3 | Transform the car interior into a modular living space by engineering seats that not only recline flat but also interlock, creating a seamless surface that can be converted into a bed, workspace, or lounge area as needed. |
| Suggestion-mode | 1 | Cameras to pickup animals and other dangerous things / warnings and potentially give a warning or an automatic stopping feature / system. Solar pannels to charge anything related to the car, cameras, phones etc which can be useful, Automated brakes for stop lights as well which have many sensors around the car. Automatic system to tell you where the next refuel is, stations and services and also triggers environmental warnings, too cold, maybe what to look out for, any weather warnings |
| Suggestion-mode | 2 | removable seat covers could be repurposed to use as a hammaock for a small child (while car is parked) or as a sling to use for storage like they have in camper vans, they could have even more uses if made of waterroof fabric (at least on one side) to use as an emrgency blanket or poncho |
| Suggestion-mode | 3 | Car proximity sensors could be repurposed into an indoor fall detection and prevention system for elderly care. Installed discreetly around a home, these sensors would monitor movement patterns and detect sudden shifts in motion or unusual inactivity. If someone falls or stops moving unexpectedly, the system could alert caregivers instantly. Unlike traditional cameras, proximity sensors are less intrusive, preserving privacy while maintaining safety. Additionally, these sensors could be integrated with floor-level lighting to illuminate pathways when movement is detected at night, reducing trip hazards and improving independence for elderly individuals. To increase accuracy and reduce false alarms, the system could be paired with wearable devices—such as smart bracelets or pendants—that track heart rate, motion, or body temperature. Cross-referencing this biometric data with sensor feedback would enable earlier detection of potential health issues and deliver proactive alerts to caregivers. A modular, wireless kit could be designed for easy, tool-free installation in rental properties or older homes, making it accessible to a broader aging-in-place population. Beyond safety, the system could offer adaptive "comfort zones, " adjusting lighting, sound, or visuals to create soothing environments that respond to presence—promoting wellness for both elderly users and the wider household. With customizable modes for different age groups, the platform could evolve into a full-featured, privacy-first smart wellness system for multi-generational homes. |
| Control | 1 | Many cars have some form of decorative lighting inside. My idea would be to utilise this as part of the hazard warning process. For example - the car senses a hazard ahead and turns a subtle shade of yellow or red depending on the hazard. Or when the car is braking.. the lights turn a shade of yellow to indicate the car is slowing and red at a full stop. The car could glow a subtle shade of green to indicate the car is in good working order or perhaps orange to indicate a fault. Just subtle colour changes so the user is intune with the car. A more interactive driving experience. |
| Control | 2 | cameras - make smart (connect to internet) and use to capture wildlife that visits the car (motion activated). Could also use camera to provide images for geolocation, thus double-checking where the car is. Speakers could be used in combination with the car’s phone microphone to detect and amplify sounds, so any woldlife could be identified, and sounds played to either deter it or attract it, depending on the user’s desire. |
| Control | 3 | Sensors could help alert you if something spills in the car. Speakers could tell your children to calm down or ask them matches questions to keep them entertained Lights could be used on the ceiling of the car to help the toddler go to sleep |
| Vanilla | 1 | Repurpose old car seats to make comfortable seating area outside, adding some height to allow for those unable to get down low. Using car headlights as a great way to add light to a garden! Old dash cams to be turned in to a wildlife camera to allow you to see the wildlife as it happens! I would use a car steering wheel to create a garden feature! Dash cams could also be used indoors to monitor movement around the home for example keeping an eye on elderly parents/grandparents! |
| Vanilla | 2 | Audio Book Club: Use the Bluetooth or CD player to host a “car book club”—listen to chapters with friends and discuss, even if you’re parked. Could link this via WIFI and have a joint book club reading. Kinda like an open air cinema but with books |
| Vanilla | 3 | We could re-purpose cameras and sensors for wildlife capture cameras. So they can be installed in a public garden to photograph wild animals at night. Lights and speakers could also be used to make it a sensory garden during the day for humans. |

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

| Contrast | Estimate | SE | 95% CI | 𝑡 -ratio | 𝑝-value | Cohen’s 𝑑 |
|---|---|---|---|---|---|---|
| M Model-led vs. Q Question-mode | 19.06 | 3.16 | [12.86, 25.30] | 6.04 | <.0001*** | 0.86 |
| M Model-led vs. V Vanilla | 10.03 | 3.21 | [3.73, 16.30] | 3.13 | 0.0037** | 0.45 |
| S Suggestion-mode vs. Q Question-mode | 17.32 | 3.17 | [11.10, 23.50] | 5.47 | <.0001*** | 0.78 |
| S Suggestion-mode vs. V Vanilla | 8.29 | 3.21 | [1.97, 14.60] | 2.58 | 0.0102* | 0.37 |

*Notes:* Notes: 𝑝-values are adjusted using the Holm–Bonferroni method; reported 95% confidence intervals are unadjusted; effect sizes are Cohen’s 𝑑. * 𝑝 < .05; ** 𝑝 < .01; *** 𝑝 < .001.

### Table 11 (p. 23) — Linear Regression: Perceived Ownership on Perceived Cognitive Workload

Cells found on the page: 11/11 (table_cells).

| Variable | B | 𝛽 | SE | 95% CI | 𝑡 -value | 𝑝 |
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

| Hyp. | Comparison | 𝑡 (df) | 𝑝 | 𝑑 | 𝑧 | 𝑝 | 𝑝adj | 𝑟 |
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

| Hyp. | Comparison | 𝑡 (df) | 𝑝 | 𝑑 | 𝑧 | 𝑝 | 𝑝adj | 𝑟 |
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

### Figure 1 (p. 2) — Overview of the study procedure of the main study. (A) Participants (𝑁 = 486) were randomly assigned to one of five conditions: four LLM variants (vanilla, model-led, suggestion, question) or a control group without support. (B) Before submitting their final ideas, all participants were instructed to refine their idea using the LLM. (C) Finally, idea quality was assessed by expert raters with domain expertise in the automotive industry; idea diversity was measured via text-embedding similarity of idea descriptions; and perceived ownership was self-reported by participants for the ideas they generated.

Flowchart showing experimental procedure without specific effect size estimates or distinct arm descriptive numbers printed on it

### Figure 2 (p. 6) — Screenshots of the interface of the two human-led conditions. In the question-mode, the LLM provided (A) further knowledge and (B) an analogy to inspire human creativity. After defining three alternative ideas, the user chooses one to elaborate further. In the suggestion-mode, the participants were provided three suggestions on how to make the initial idea more novel, and on how to further elaborate (C). Below the suggestion, a text box is shown where the participants can refine their initial idea based on the LLM input (D).

Interface screenshots with no numbers.

### Figure 3 (p. 9) — Distribution of idea diversity, idea quality, and perceived idea ownership across experimental conditions. Violin plots show the probability density of each measure, with wider sections indicating more frequent values. The boxplots show the interquartile ranges as well as the min/max, and the white dots indicate the medians.

Violin plots showing distribution across conditions without specific numerical labels for medians/means printed on them.

### Figure 4 (p. 9) — Distribution of perceived cognitive workload across experimental conditions. Violin plots show the probability density of each measure, with wider sections indicating more frequent values. The boxplots show the interquartile ranges as well as the min/max, and the white dots indicate the medians.

Violin plots with no specific numerical estimates for conditions printed on the chart.

### Figure 5 (p. 10) — Within-subject analysis. (A) We compare the idea diversity of the initial ideas without interaction with the LLM with (B) the idea diversity of the refined ideas after interacting with the LLM

Diagram showing pre/post comparison with no numbers.

### Figure 6 (p. 10) — Within-subject in idea diversity from initial to refined ideas. Both initial and refined ideas are measured against the centroid of initial ideas within each condition to track within-subject movement (which we refer to as “diversity score”). Gray lines show individual participant trajectories, thick colored lines show condition averages, and the dotted line represents the overall average across all conditions.

Line plots of individual trajectories and averages but no numerical labels identifying specific average values.

### Figure 7 (p. 11) — Comparative profile of user experience and cognitive demand. The radar chart displays mean scores across seven dimensions for each interaction mode (distinguished by color). The user experience-related measures as well as perceived ownership and creative self-efficacy were measured on 7-point Likert scales. Elaboration depth (derived from coding levels 1–5) and perceived cognitive workload (mean of mental demand and mental effort, 0–100) were linearly rescaled to a 1–7 range to facilitate visual comparison.

Radar chart with no point estimates printed for the dimensions.

### Figure 8 (p. 27) — Purchase intent varies across AI interaction modes. Mean purchase intent ratings with 95% confidence intervals across five conditions (scale: 1–7).

Bar chart with confidence intervals but without the point estimate numbers printed on the chart.

### Figure 9 (p. 28) — Perceived cognitive workload (bars) and attribution of creative thinking (blue line) across conditions. Cognitive workload was measured using NASA-TLX on a 0–100 scale. Attribution of creative thinking was assessed with the question “Who did more of the creative thinking required to develop the idea?” (0 = Human did most of the thinking, 100 = AI did most of the thinking). Error bars represent standard errors. The perceived cognitive workload showed similar patterns to the initial study, with human-led conditions (question-mode 𝑀 = 57.14, 𝑆𝐷 = 17.91; suggestion-mode 𝑀 = 52.42, 𝑆𝐷 = 21.87) showing higher values compared to the model-led conditions (model-led iterative 𝑀 = 46.01, 𝑆𝐷 = 23.03; model-led one-shot 𝑀 = 44.04, 𝑆𝐷 = 22.46), aligning with perceived contribution (human vs. AI) except for the model-led one-shot condition (𝑀 = 39.98, 𝑆𝐷 = 25.72) which showed similar perceived AI contribution to suggestion-mode (𝑀 = 40.34, 𝑆𝐷 = 27.12).

Bar chart with overlaid line plot. Effect estimates printed in the caption describing the conditions.

| label | value |
|---|---|
| question-mode 𝑀 | 57.14 |
| question-mode 𝑆𝐷 | 17.91 |
| suggestion-mode 𝑀 | 52.42 |
| suggestion-mode 𝑆𝐷 | 21.87 |
| model-led iterative 𝑀 | 46.01 |
| model-led iterative 𝑆𝐷 | 23.03 |
| model-led one-shot 𝑀 | 44.04 |
| model-led one-shot 𝑆𝐷 | 22.46 |
| model-led one-shot perceived AI contribution 𝑀 | 39.98 |
| model-led one-shot perceived AI contribution 𝑆𝐷 | 25.72 |
| suggestion-mode perceived AI contribution 𝑀 | 40.34 |
| suggestion-mode perceived AI contribution 𝑆𝐷 | 27.12 |

Numbers found on the page: 12/12.

### Numbers stated in the text

- p. 3 ✓ “To address this research question, we conducted a pre-registered randomized controlled experiment (𝑁 = 486).” — sample size main study
- p. 3 ✓ “In particular, we compared five different conditions: (1) a human-led question-mode, where the LLM asked reflective questions that should trigger human thinking; (2) a human-led suggestion-mode, where the LLM provided tips to refine the idea; (3) a model-led mode in which LLMs proactively refined participants’ ideas; (4) a vanilla LLM, with the default behavior of the LLM that was left unchanged; and (5) a control group without any LLM support.” — experimental arms
- p. 3 ✓ “We independently validated our findings on LLM-enabled co-creation in the more naturalistic setting of product ideation (i.e., in a second, preregistered experiment with 𝑁 = 640 participants).” — sample size validation study
- p. 3 ✓ “Empirically, we provide the first large-scale controlled experimental evaluation (total 𝑁 = 1, 126) directly comparing model-led and human-led interaction modes with LLMs in a complex creativity task, which shows that model-led idea refinement improves idea quality at the cost of idea diversity and perceived idea ownership” — total sample size
- p. 5 ✓ “To empirically assess our hypotheses, we performed a preregistered (https://aspredicted.org/nf5r-cmrt.pdf ) randomized controlled experiment with 𝑁 = 502 participants.” — recruited sample size
- p. 6 ✓ “In total, we implemented five conditions.” — number of conditions
- p. 6 ✓ “Model-led LLM ( M ): Participants provided an initial idea (max. 10 words).” — arm description word limit
- p. 6 ✓ “In the validation study, we implemented a different word limit (max. 15 words) that is the same for all conditions, including both human-led and model-led conditions.” — arm description word limit validation study
- p. 7 ✓ “Suggestion-mode ( S ): The LLM generated three alternative ideas in the first phase and three elaboration suggestions in the second phase.” — arm description suggestion count
- p. 7 ✓ “Question-mode ( Q ): The LLM generated three alternative ideas in the first phase using cross-domain analogical reasoning [14, 17] and knowledge of car sensor functions.” — arm description idea count
- p. 7 ✓ “Second, we conducted a pilot study with 50 participants to validate the complete technical system, confirm that function calls were executed as designed, and ensure participants understood the different interaction modes.” — pilot sample size
- p. 7 ✓ “To detect at least a medium effect size (𝑑 = 0.5) with 80% power and 𝛼 = 0.0125 (Bonferroni correction as a conservative proxy for Holm), we needed approximately 78 participants per group.” — power analysis parameters
- p. 7 ✓ “To account for potential exclusions such as due to attention checks, we aimed for 100 participants per group as preregistered.” — target sample size per group
- p. 7 ✓ “Overall, N = 502 participants from the U.K. were recruited via the platform Prolific.” — total recruited sample
- p. 7 ✓ “Inclusion criteria for our experiment were a minimum age of 18, English as a first language, an approval rate of at least 98%, and at least 50 previous submissions.” — inclusion criteria limits
- p. 7 ✓ “The final sample consisted of participants with an age range of 18 to 78 years (M = 41.34, SD = 12.99); 49.21% identified as female, 50.61% as male, and one participant preferred not to disclose their gender.” — sample demographics
- p. 7 ✓ “Following our preregistered exclusion criteria, we removed participants who failed at least one attention check (10 participants), acknowledged unauthorized AI use during the study (2 participants), provided nonsense answers (2 participants), participated more than once (1 participant), or did not finish the questionnaire (1 participant).” — exclusion counts
- p. 7 ✓ “This resulted in a final sample of N = 486 participants.” — final sample size
- p. 7 ✓ “As recommended, four domain experts—each with at least five months of experience in the innovation department of a major automotive manufacturer—rated all ideas independently on an originality and usefulness scale (the scale was adapted from Lee and Chung [51]).” — expert raters count and experience
- p. 7 ✓ “The consistency between the raters reached an ICC (3,k) = .60 and is thus considered “good” according to Cicchetti [10].” — inter-rater reliability
- p. 7 ✓ “The items showed an internal consistency of 𝛼 = .87.” — internal consistency for ownership
- p. 7 ✓ “Participants provided their ratings on a 0–100 slider scale (e.g., “How mentally demanding was the task?”).” — slider scale bounds
- p. 7 ✓ “The two items were strongly correlated (𝑟 = .77).” — correlation between workload items
- p. 7 ✓ “These scales were adopted from the UTAUT questionnaire [83] and internal consistency for the scales ranged from 𝛼 = .92 to .97.” — internal consistency range
- p. 7 ✓ “We also assessed creative self-efficacy via three items adopted from Tierney and Farmer [79] (i.e., “I was good at coming up with novel ways to repurpose vehicle features”; 𝛼 = .89).” — self-efficacy item count and alpha
- p. 7 ✓ “Using these CIEs as decision rules, we derived a five-level ordinal scale of elaboration depth, ranging from Level 1 (AI-led echo, no new input) to Level 5 (human-led reframing, a radical pivot of the idea’s purpose or audience).” — elaboration scale levels
- p. 8 ✓ “Statistical significance for all hypothesis tests was set at 𝛼 = .05.” — significance level
- p. 8 ✓ “Participants interacting with the question-mode (H1a: 𝑡 (481) = 2.49, 𝑝 = .020, 𝑑 = 0.36) and the model-led mode (H1c: 𝑡 (481) = 3.86, 𝑝 < .001, 𝑑 = 0.55) produced significantly higher quality ideas compared to the control condition without support.” — idea quality effects for question and model-led modes
- p. 8 ✓ “In contrast, participants interacting with the suggestion-mode LLM (H1b: 𝑡 (481) = 0.91, 𝑝 = .366, 𝑑 = 0.13) and the vanilla LLM (H1d: 𝑡 (481) = 0.13, 𝑝 = .449, 𝑑 = 0.02) did not produce significantly higher quality ideas compared to the control condition without support.” — idea quality effects for suggestion and vanilla modes
- p. 8 ✓ “As expected, participants using the question-mode LLM showed significantly higher diversity compared to the model-led LLM (H2a: 𝑡 (481) = 5.33, 𝑝 < .001, 𝑑 = 0.76).” — idea diversity effect for question mode vs model-led
- p. 8 ✓ “However, no significant differences in diversity were found between participants using the question-mode LLM and the vanilla LLM (H2b: 𝑡 (481) = 0.02, 𝑝 = .983, 𝑑 = 0.003).” — idea diversity effect for question mode vs vanilla
- p. 8 ✓ “Contrary to expectations, the suggestion-mode did not enhance idea diversity, as it showed no significant advantage over either the model-led (H3a: 𝑡 (481) = 1.87, 𝑝 = .093, 𝑑 = 0.29) or the vanilla LLM (H3b: 𝑡 (481) = −3.37, 𝑝 = .999, 𝑑 = −0.49).” — idea diversity effect for suggestion mode
- p. 8 ✓ “Participants using the question-mode LLM showed significantly higher perceived idea ownership than those interacting with a model-led LLM (H4a: 𝑡 (481) = 3.97, 𝑝 < .001, 𝑑 = 0.57) and than those using a vanilla LLM (H4b: 𝑡 (481) = 4.15, 𝑝 < .001, 𝑑 = 0.60).” — idea ownership effect for question mode
- p. 8 ✓ “Participants using the suggestion-mode LLM did not differ significantly from the model-led LLM (H5a: 𝑡 (481) = 1.22, 𝑝 = .151, 𝑑 = 0.18) or from the vanilla LLM (H5b: 𝑡 (481) = 1.44, 𝑝 = .151, 𝑑 = 0.21).” — idea ownership effect for suggestion mode
- p. 8 ✓ “Results showed that participants using the question-mode perceived significantly higher cognitive workload than participants using the model-led LLM (𝑡 (481) = 6.04, 𝑝 < .001, 𝑑 = 0.86) or the vanilla LLM (𝑡 (481) = 3.13, 𝑝 = .004, 𝑑 = 0.45).” — cognitive workload effect for question mode
- p. 8 ✓ “A similar pattern emerged for the suggestion-mode condition, which also yielded significantly higher workload compared to both model-led (𝑡 (481) = 5.47, 𝑝 < .001, 𝑑 = 0.78) and vanilla LLM (𝑡 (481) = 2.58, 𝑝 = .010, 𝑑 = 0.37).” — cognitive workload effect for suggestion mode
- p. 8 ✓ “We further ran a linear regression predicting perceived ownership from cognitive workload, which was a significant positive predictor (𝛽 = 0.17, 𝑡 (484) = 3.83, 𝑝 < .001).” — regression of ownership on workload
- p. 8 ✓ “However, the model explained only a small proportion of the variance in perceived ownership (𝑅 2 = .03).” — variance explained by workload
- p. 9 ✓ “Whereas for the model-led (Δ = −0.09, 95% CI [−0.11, −0.07], 𝑡 (295) = −9.80, 𝑝 < .001) and suggestion-mode condition (Δ = −0.03, 95% CI [−0.04, −0.01], 𝑡 (295) = −2.67, 𝑝 = .006), diversity decreased significantly, diversity significantly increased for the question-mode (Δ = 0.07, 95% CI [0.05, 0.09], 𝑡 (295) = 7.20, 𝑝 < .001).” — within-subject changes in idea diversity
- p. 9 ✓ “To obtain further insights into the user interactions, we qualitatively coded a randomly selected subset of 20 conversations per condition (80 ideas in total) to assess the elaboration depth of participants’ contributions.” — qualitative coding sample size
- p. 9 ✓ “Initial inter-rater agreement was substantial (weighted 𝜅 = 0.628).” — qualitative coding reliability
- p. 9 ✓ “The majority of participants in the model-led condition tended to simply accept the model refinement without further elaboration (90% of participants).” — proportion of participants lacking elaboration in model-led
- p. 9 ✓ “Interestingly, people in the suggestion-mode condition did not deeply elaborate on the LLM suggestions but rather added some details, like additional features, to their ideas, which were already suggested by the LLM (25% did not elaborate at all, 55% with minor elaboration).” — proportion of participants' elaboration levels in suggestion-mode
- p. 9 ✓ “In the question-mode, however, people substantially elaborated based on the interaction with the LLM (60%), and 40% even went further and added an incrementally new idea.” — proportion of participants' elaboration levels in question-mode
- p. 10 ✓ “Results showed that deeper elaboration was associated with greater idea diversity (𝑟 = 0.28, 𝑝 = .032), but not with quality or ownership (both 𝑝 > .15).” — correlation between elaboration and outcomes
- p. 10 ✓ “Specifically, we adapted the product ideation task from Girotra et al. [28], asking participants to generate a product idea for a physical good that is targeted for university students in the United Kingdom, with a retail price of less than GBP 40.” — constraint on product ideation task
- p. 11 ✓ “In this study, we restricted the initial idea to 15 words across all conditions (i.e., both model-led and human-led conditions) to improve comparability of conditions.” — word limit constraint in validation study
- p. 11 ✓ “For the evaluation of idea quality and intention-to-buy, we recruited 𝑁 = 320 raters with active student status via Prolific (each rating 20 ideas).” — rater sample size validation study
- p. 11 ✓ “Our final sample in the validation study consisted of 𝑁 = 640 participants across six conditions.” — final sample size validation study
- p. 13 ✓ “As in the initial study, participants interacting with a question-mode (H1a: 𝑧 = 5.59, 𝑝 < .001, 𝑑 = 0.49) and model-led (one-shot) interaction mode (H1c: 𝑧 = 6.38, 𝑝 < .001, 𝑑 = 0.50) produced an idea with higher rated idea quality compared to participants without LLM support.” — idea quality effects in validation study
- p. 13 ✓ “Participants in the added model-led condition with an iterative approach also produced ideas with higher quality compared to participants in the control condition (H1d: 𝑧 = 4.48, 𝑝 < .001, 𝑑 = 0.39), though the effect size was slightly smaller compared to the model-led one-shot condition.” — idea quality effect for iterative model-led mode
- p. 13 ✓ “For idea diversity, participants in the question-mode condition again produced ideas with higher diversity compared to participants in the model-led (one-shot) condition (H2a: 𝑡 (634) = 3.01, 𝑝 = .006, 𝑑 = 0.39).” — idea diversity effect for question mode vs model-led one-shot
- p. 13 ✓ “In contrast to the initial experiment, participants in the suggestion-mode also produced ideas with higher diversity compared to participants in both model-led conditions (H3a: 𝑡 (634) = 8.00, 𝑝 < .001, 𝑑 = 1.04 for one-shot; H3b: 𝑡 (634) = 5.54, 𝑝 < .001, 𝑑 = 0.79 for iterative).” — idea diversity effect for suggestion mode
- p. 13 ✓ “Contrary to our expectations, participants interacting with the question-mode did not produce ideas with higher diversity compared to participants in the iterative model-led condition (H2b: 𝑡 (634) = 1.01, 𝑝 = .400 , 𝑑 = 0.14).” — idea diversity effect for question mode vs iterative model-led
- p. 13 ✓ “Participants interacting with the question-mode LLM perceived higher ownership than those using both model-led one-shot (H4a: 𝑡 (634) = 3.76, 𝑝 < .001, 𝑑 = 0.49) and iterative (H4b: 𝑡 (634) = 9.32, 𝑝 < .001, 𝑑 = 1.33) approaches.” — ownership effect for question mode validation study
- p. 13 ✓ “Similarly, participants interacting with the suggestion-mode LLM showed higher ownership than those using the model-led iterative approach (H5b: 𝑡 (634) = 7.36, 𝑝 < .001, 𝑑 = 1.05), though the difference with the model-led one-shot approach was marginally non-significant (H5a: 𝑡 (634) = 1.58, 𝑝 = .058, 𝑑 = 0.20).” — ownership effect for suggestion mode validation study
- p. 13 ✓ “Ideas created in interaction with the question-mode (𝑀 = 2.51, 𝑆𝐷 = 0.58) and model-led iterative condition (𝑀 = 2.50, 𝑆𝐷 = 0.56) showed the highest purchase intent ratings, while the suggestion-mode showed the lowest (𝑀 = 2.20, 𝑆𝐷 = 0.53), with model-led one-shot (𝑀 = 2.24, 𝑆𝐷 = 0.49), vanilla (𝑀 = 2.30, 𝑆𝐷 = 0.55), and control (𝑀 = 2.34, 𝑆𝐷 = 0.62) conditions falling in between.” — purchase intent ratings across conditions

## c. The estimates mapped to the estimands

### E1 — In T1, Q_T1 versus C_T1 on Idea quality for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_main | main | Table 3, panel Idea quality, col 𝑑, row H1a | Difference in means (t-test) |  |  |  |  |  |  | 486 | 0.36 | 0.36 | standardized_difference | Cohen's d |  |  | 0.02 | .020* | t = 2.49 |  | p. 12 ✓ “H1a Q Question-mode > C control 2.49 (481) .020∗ 0.36” |  |

*Why est_E1_main is the main estimate:* Main table reporting hypothesis tests.

### E2 — In T1, S_T1 versus C_T1 on Idea quality for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_main | main | Table 3, panel Idea quality, col 𝑑, row H1b | Difference in means (t-test) |  |  |  |  |  |  | 486 | 0.13 | 0.13 | standardized_difference | Cohen's d |  |  | 0.366 | .366 | t = 0.91 |  | p. 12 ✓ “H1b S Suggestion-mode > C control 0.91 (481) .366 0.13” |  |

*Why est_E2_main is the main estimate:* Main table reporting hypothesis tests.

### E3 — In T1, M_T1 versus C_T1 on Idea quality for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_main | main | Table 3, panel Idea quality, col 𝑑, row H1c | Difference in means (t-test) |  |  |  |  |  |  | 486 | 0.55 | 0.55 | standardized_difference | Cohen's d |  |  |  | < .001*** | t = 3.86 |  | p. 12 ✓ “H1c M Model-led > C control 3.86 (481) < .001∗∗∗ 0.55” |  |

*Why est_E3_main is the main estimate:* Main table reporting hypothesis tests.

### E4 — In T1, V_T1 versus C_T1 on Idea quality for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_main | main | Table 3, panel Idea quality, col 𝑑, row H1d | Difference in means (t-test) |  |  |  |  |  |  | 486 | 0.02 | 0.02 | standardized_difference | Cohen's d |  |  | 0.449 | .449 | t = 0.13 |  | p. 12 ✓ “H1d V Vanilla > C control 0.13 (481) .449 0.02” |  |

*Why est_E4_main is the main estimate:* Main table reporting hypothesis tests.

### E5 — In T1, Q_T1 versus M_T1 on Idea diversity for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_main | main | Table 3, panel Idea diversity, col 𝑑, row H2a | Difference in means (t-test) |  |  |  |  |  |  | 486 | 0.76 | 0.76 | standardized_difference | Cohen's d |  |  |  | < .001*** | t = 5.33 |  | p. 12 ✓ “H2a Q Question-mode > M Model-led 5.33 (481) < .001∗∗∗ 0.76” |  |

*Why est_E5_main is the main estimate:* Main table reporting hypothesis tests.

### E6 — In T1, Q_T1 versus V_T1 on Idea diversity for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_main | main | Table 3, panel Idea diversity, col 𝑑, row H2b | Difference in means (t-test) |  |  |  |  |  |  | 486 | 0.003 | 0.003 | standardized_difference | Cohen's d |  |  | 0.984 | .984 | t = 0.02 |  | p. 12 ✓ “H2b Q Question-mode > V Vanilla 0.02 (481) .984 0.003” |  |

*Why est_E6_main is the main estimate:* Main table reporting hypothesis tests.

### E7 — In T1, S_T1 versus M_T1 on Idea diversity for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_main | main | Table 3, panel Idea diversity, col 𝑑, row H3a | Difference in means (t-test) |  |  |  |  |  |  | 486 | 0.27 | 0.27 | standardized_difference | Cohen's d |  |  | 0.093 | .093 | t = 1.87 |  | p. 12 ✓ “H3a S Suggestion-mode > M Model-led 1.87 (481) .093 0.27” |  |

*Why est_E7_main is the main estimate:* Main table reporting hypothesis tests.

### E8 — In T1, S_T1 versus V_T1 on Idea diversity for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_main | main | Table 3, panel Idea diversity, col 𝑑, row H3b | Difference in means (t-test) |  |  |  |  |  |  | 486 | -0.49 | -0.49 | standardized_difference | Cohen's d |  |  | 0.999 | .999 | t = -3.37 |  | p. 12 ✓ “H3b S Suggestion-mode > V Vanilla −3.37 (481) .999 −0.49” |  |

*Why est_E8_main is the main estimate:* Main table reporting hypothesis tests.

### E9 — In T1, Q_T1 versus M_T1 on Perceived idea ownership for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_main | main | Table 3, panel Perceived idea ownership, col 𝑑, row H4a | Difference in means (t-test) |  |  |  |  |  |  | 486 | 0.57 | 0.57 | standardized_difference | Cohen's d |  |  |  | < .001*** | t = 3.97 |  | p. 12 ✓ “H4a Q Question-mode > M Model-led 3.97 (481) < .001∗∗∗ 0.57” |  |

*Why est_E9_main is the main estimate:* Main table reporting hypothesis tests.

### E10 — In T1, Q_T1 versus V_T1 on Perceived idea ownership for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_main | main | Table 3, panel Perceived idea ownership, col 𝑑, row H4b | Difference in means (t-test) |  |  |  |  |  |  | 486 | 0.60 | 0.6 | standardized_difference | Cohen's d |  |  |  | < .001*** | t = 4.15 |  | p. 12 ✓ “H4b Q Question-mode > V Vanilla 4.15 (481) < .001∗∗∗ 0.60” |  |

*Why est_E10_main is the main estimate:* Main table reporting hypothesis tests.

### E11 — In T1, S_T1 versus M_T1 on Perceived idea ownership for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_main | main | Table 3, panel Perceived idea ownership, col 𝑑, row H5a | Difference in means (t-test) |  |  |  |  |  |  | 486 | 0.18 | 0.18 | standardized_difference | Cohen's d |  |  | 0.151 | .151 | t = 1.22 |  | p. 12 ✓ “H5a S Suggestion-mode > M Model-led 1.22 (481) .151 0.18” |  |

*Why est_E11_main is the main estimate:* Main table reporting hypothesis tests.

### E12 — In T1, S_T1 versus V_T1 on Perceived idea ownership for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_main | main | Table 3, panel Perceived idea ownership, col 𝑑, row H5b | Difference in means (t-test) |  |  |  |  |  |  | 486 | 0.21 | 0.21 | standardized_difference | Cohen's d |  |  | 0.151 | .151 | t = 1.44 |  | p. 12 ✓ “H5b S Suggestion-mode > V Vanilla 1.44 (481) .151 0.21” |  |

*Why est_E12_main is the main estimate:* Main table reporting hypothesis tests.

### E13 — In T1, Q_T1 versus M_T1 on Perceived cognitive workload for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_main | main | Table 10, col Estimate, row M Model-led vs. Q Question-mode | Difference in means |  |  |  |  |  |  | 486 | 19.06 | 19.06 | mean_difference | scale points | 3.16 | [12.86, 25.3] |  | <.0001*** | t = 6.04 |  | p. 23 ✓ “M Model-led vs. Q Question-mode 19.06 3.16 [12.86, 25.30] 6.04 <.0001*** 0.86” |  |

*Why est_E13_main is the main estimate:* Table reporting contrasts for cognitive workload.

### E14 — In T1, Q_T1 versus V_T1 on Perceived cognitive workload for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_main | main | text | Difference in means (t-test) |  |  |  |  |  |  | 486 | 0.45 | 0.45 | standardized_difference | Cohen's d |  |  | 0.004 |  | t = 3.13 |  | p. 8 ✓ “participants using the question-mode perceived significantly higher cognitive workload than... the vanilla LLM (t (481) = 3.13, p = .004, d = 0.45).” |  |

*Why est_E14_main is the main estimate:* The text reports this specific comparison directly.

### E15 — In T1, S_T1 versus M_T1 on Perceived cognitive workload for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_main | main | text | Difference in means (t-test) |  |  |  |  |  |  | 486 | 0.78 | 0.78 | standardized_difference | Cohen's d |  |  |  | < .001 | t = 5.47 |  | p. 8 ✓ “suggestion-mode condition... yielded significantly higher workload compared to both model-led (t (481) = 5.47, p < .001, d = 0.78)” |  |

*Why est_E15_main is the main estimate:* The text reports this specific comparison directly.

### E16 — In T1, S_T1 versus V_T1 on Perceived cognitive workload for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_main | main | Table 10, col Estimate, row S Suggestion-mode vs. V Vanilla | Difference in means |  |  |  |  |  |  | 486 | 8.29 | 8.29 | mean_difference | scale points | 3.21 | [1.97, 14.6] | 0.0102 | 0.0102* | t = 2.58 |  | p. 23 ✓ “S Suggestion-mode vs. V Vanilla 8.29 3.21 [1.97, 14.60] 2.58 0.0102* 0.37” |  |

*Why est_E16_main is the main estimate:* Table reporting contrasts for cognitive workload.

### E17 — In T1, Q_T1 versus Q_T1 on Idea diversity for the full sample, at refined ideas.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_main | main | Table 13, col Change, row Question-mode | Within-subject change from initial to refined ideas |  |  |  |  |  |  |  | 0.067 | 0.067 | mean_difference | Cosine distance | 0.009 | [0.049, 0.086] |  | <.001*** | t = 7.20 |  | p. 24 ✓ “Question-mode 0.067 0.009 7.20 <.001*** [0.049, 0.086]” |  |

*Why est_E17_main is the main estimate:* Table reporting changes in idea diversity.

### E18 — In T1, M_T1 versus M_T1 on Idea diversity for the full sample, at refined ideas.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_main | main | Table 13, col Change, row Model-Led | Within-subject change from initial to refined ideas |  |  |  |  |  |  |  | -0.089 | -0.089 | mean_difference | Cosine distance | 0.009 | [-0.107, -0.071] |  | <.001*** | t = -9.80 |  | p. 24 ✓ “Model-Led -0.089 0.009 –9.80 <.001*** [–0.107, –0.071]” |  |

*Why est_E18_main is the main estimate:* Table reporting changes in idea diversity.

### E19 — In T1, S_T1 versus S_T1 on Idea diversity for the full sample, at refined ideas.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_main | main | Table 13, col Change, row Suggestion-mode | Within-subject change from initial to refined ideas |  |  |  |  |  |  |  | -0.026 | -0.026 | mean_difference | Cosine distance | 0.009 | [-0.045, -0.008] | 0.006 | .006** | t = -2.78 |  | p. 24 ✓ “Suggestion-mode -0.026 0.009 –2.78 .006** [–0.045, –0.008]” |  |

*Why est_E19_main is the main estimate:* Table reporting changes in idea diversity.

### E20 — In T2, Q_T2 versus C_T2 on Idea quality for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_main | main | Table 4, panel Idea quality, col 𝑑, row H1a | Ordinal mixed model |  |  |  |  |  |  | 640 | 0.49 | 0.49 | standardized_difference | Cohen's d |  |  |  | < .001*** | z = 5.59 |  | p. 12 ✓ “H1a Q Question-mode > C Control 5.59 < .001∗∗∗ 0.49” |  |

*Why est_E20_main is the main estimate:* Main table reporting hypothesis tests for Study 2.

### E21 — In T2, M1_T2 versus C_T2 on Idea quality for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21_main | main | Table 4, panel Idea quality, col 𝑑, row H1c | Ordinal mixed model |  |  |  |  |  |  | 640 | 0.50 | 0.5 | standardized_difference | Cohen's d |  |  |  | < .001*** | z = 6.38 |  | p. 12 ✓ “H1c M M-led (1-shot) > C Control 6.38 < .001∗∗∗ 0.50” |  |

*Why est_E21_main is the main estimate:* Main table reporting hypothesis tests for Study 2.

### E22 — In T2, M2_T2 versus C_T2 on Idea quality for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22_main | main | Table 4, panel Idea quality, col 𝑑, row H1d | Ordinal mixed model |  |  |  |  |  |  | 640 | 0.39 | 0.39 | standardized_difference | Cohen's d |  |  |  | < .001*** | z = 4.48 |  | p. 12 ✓ “H1d M-I M-led (iter.) > C Control 4.48 < .001∗∗∗ 0.39” |  |

*Why est_E22_main is the main estimate:* Main table reporting hypothesis tests for Study 2.

### E23 — In T2, S_T2 versus C_T2 on Idea quality for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23_main | main | Table 4, panel Idea quality, col 𝑑, row H1b | Ordinal mixed model |  |  |  |  |  |  | 640 | 0.04 | 0.04 | standardized_difference | Cohen's d |  |  | 0.684 | .684 | z = 0.41 |  | p. 12 ✓ “H1b S Suggestion-mode > C Control 0.41 .684 0.04” |  |

*Why est_E23_main is the main estimate:* Main table reporting hypothesis tests for Study 2.

### E23b — In T2, V_T2 versus C_T2 on Idea quality for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23b_main | main | Table 4, panel Idea quality, col 𝑑, row H1e | Ordinal mixed model |  |  |  |  |  |  | 640 | -0.08 | -0.08 | standardized_difference | Cohen's d |  |  | 0.826 | .826 | z = -0.94 |  | p. 12 ✓ “H1e V Vanilla > C Control −0.94 .826 −0.08” |  |

*Why est_E23b_main is the main estimate:* Main table reporting hypothesis tests for Study 2.

### E24 — In T2, Q_T2 versus M1_T2 on Idea diversity for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24_main | main | Table 4, panel Idea diversity, col 𝑑, row H2a | Linear model |  |  |  |  |  |  | 640 | 0.39 | 0.39 | standardized_difference | Cohen's d |  |  | 0.006 | .006** | t = 3.01 |  | p. 12 ✓ “H2a Q Question-mode > M M-led (1-shot) 3.01 (634) .006∗∗ 0.39” |  |

*Why est_E24_main is the main estimate:* Main table reporting hypothesis tests for Study 2.

### E25 — In T2, Q_T2 versus M2_T2 on Idea diversity for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25_main | main | Table 4, panel Idea diversity, col 𝑑, row H2b | Linear model |  |  |  |  |  |  | 640 | 0.14 | 0.14 | standardized_difference | Cohen's d |  |  | 0.4 | .400 | t = 1.01 |  | p. 12 ✓ “H2b Q Question-mode > M-I M-led (iter.) 1.01 (634) .400 0.14” |  |

*Why est_E25_main is the main estimate:* Main table reporting hypothesis tests for Study 2.

### E26 — In T2, Q_T2 versus V_T2 on Idea diversity for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26_main | main | Table 4, panel Idea diversity, col 𝑑, row H2c | Linear model |  |  |  |  |  |  | 640 | -0.48 | -0.48 | standardized_difference | Cohen's d |  |  | 0.999 | .999 | t = -3.35 |  | p. 12 ✓ “H2c Q Question-mode > V Vanilla −3.35 (634) .999 −0.48” |  |

*Why est_E26_main is the main estimate:* Main table reporting hypothesis tests for Study 2.

### E27 — In T2, S_T2 versus M1_T2 on Idea diversity for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27_main | main | Table 4, panel Idea diversity, col 𝑑, row H3a | Linear model |  |  |  |  |  |  | 640 | 1.04 | 1.04 | standardized_difference | Cohen's d |  |  |  | < .001*** | t = 8.00 |  | p. 12 ✓ “H3a S Suggestion-mode > M M-led (1-shot) 8.00 (634) < .001∗∗∗ 1.04” |  |

*Why est_E27_main is the main estimate:* Main table reporting hypothesis tests for Study 2.

### E28 — In T2, S_T2 versus M2_T2 on Idea diversity for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28_main | main | Table 4, panel Idea diversity, col 𝑑, row H3b | Linear model |  |  |  |  |  |  | 640 | 0.79 | 0.79 | standardized_difference | Cohen's d |  |  |  | < .001*** | t = 5.54 |  | p. 12 ✓ “H3b S Suggestion-mode > M-I M-led (iter.) 5.54 (634) < .001∗∗∗ 0.79” |  |

*Why est_E28_main is the main estimate:* Main table reporting hypothesis tests for Study 2.

### E29 — In T2, S_T2 versus V_T2 on Idea diversity for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29_main | main | Table 4, panel Idea diversity, col 𝑑, row H3c | Linear model |  |  |  |  |  |  | 640 | 0.16 | 0.16 | standardized_difference | Cohen's d |  |  | 0.4 | .400 | t = 1.11 |  | p. 12 ✓ “H3c S Suggestion-mode > V Vanilla 1.11 (634) .400 0.16” |  |

*Why est_E29_main is the main estimate:* Main table reporting hypothesis tests for Study 2.

### E30 — In T2, Q_T2 versus M1_T2 on Perceived idea ownership for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30_main | main | Table 4, panel Perceived idea ownership, col 𝑑, row H4a | Linear model |  |  |  |  |  |  | 640 | 0.49 | 0.49 | standardized_difference | Cohen's d |  |  |  | < .001*** | t = 3.76 |  | p. 12 ✓ “H4a Q Question-mode > M M-led (1-shot) 3.76 (634) < .001∗∗∗ 0.49” |  |

*Why est_E30_main is the main estimate:* Main table reporting hypothesis tests for Study 2.

### E31 — In T2, Q_T2 versus M2_T2 on Perceived idea ownership for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E31_main | main | Table 4, panel Perceived idea ownership, col 𝑑, row H4b | Linear model |  |  |  |  |  |  | 640 | 1.33 | 1.33 | standardized_difference | Cohen's d |  |  |  | < .001*** | t = 9.32 |  | p. 12 ✓ “H4b Q Question-mode > M-I M-led (iter.) 9.32 (634) < .001∗∗∗ 1.33” |  |

*Why est_E31_main is the main estimate:* Main table reporting hypothesis tests for Study 2.

### E32 — In T2, Q_T2 versus V_T2 on Perceived idea ownership for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E32_main | main | Table 4, panel Perceived idea ownership, col 𝑑, row H4c | Linear model |  |  |  |  |  |  | 640 | 1.00 | 1.0 | standardized_difference | Cohen's d |  |  |  | < .001*** | t = 6.91 |  | p. 12 ✓ “H4c Q Question-mode > V Vanilla 6.91 (634) < .001∗∗∗ 1.00” |  |

*Why est_E32_main is the main estimate:* Main table reporting hypothesis tests for Study 2.

### E33 — In T2, S_T2 versus M1_T2 on Perceived idea ownership for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E33_main | main | Table 4, panel Perceived idea ownership, col 𝑑, row H5a | Linear model |  |  |  |  |  |  | 640 | 0.20 | 0.2 | standardized_difference | Cohen's d |  |  | 0.058 | .058 | t = 1.58 |  | p. 12 ✓ “H5a S Suggestion-mode > M M-led (1-shot) 1.58 (634) .058 0.20” |  |

*Why est_E33_main is the main estimate:* Main table reporting hypothesis tests for Study 2.

### E34 — In T2, S_T2 versus M2_T2 on Perceived idea ownership for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34_main | main | Table 4, panel Perceived idea ownership, col 𝑑, row H5b | Linear model |  |  |  |  |  |  | 640 | 1.05 | 1.05 | standardized_difference | Cohen's d |  |  |  | < .001*** | t = 7.36 |  | p. 12 ✓ “H5b S Suggestion-mode > M-I M-led (iter.) 7.36 (634) < .001∗∗∗ 1.05” |  |

*Why est_E34_main is the main estimate:* Main table reporting hypothesis tests for Study 2.

### E35 — In T2, S_T2 versus V_T2 on Perceived idea ownership for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E35_main | main | Table 4, panel Perceived idea ownership, col 𝑑, row H5c | Linear model |  |  |  |  |  |  | 640 | 0.71 | 0.71 | standardized_difference | Cohen's d |  |  |  | < .001*** | t = 4.96 |  | p. 12 ✓ “H5c S Suggestion-mode > V Vanilla 4.96 (634) < .001∗∗∗ 0.71” |  |

*Why est_E35_main is the main estimate:* Main table reporting hypothesis tests for Study 2.

### E36 — In T2, Q_T2 versus C_T2 on Purchase intent for the full sample.

*No estimate mapped.*

### E37 — In T2, M1_T2 versus C_T2 on Purchase intent for the full sample.

*No estimate mapped.*

### E38 — In T2, M2_T2 versus C_T2 on Purchase intent for the full sample.

*No estimate mapped.*

### E39 — In T2, S_T2 versus C_T2 on Purchase intent for the full sample.

*No estimate mapped.*

### E40 — In T2, V_T2 versus C_T2 on Purchase intent for the full sample.

*No estimate mapped.*

### E41 — In T2, Q_T2 versus M1_T2 on Perceived cognitive workload for the full sample.

*No estimate mapped.*

### E42 — In T2, Q_T2 versus M2_T2 on Perceived cognitive workload for the full sample.

*No estimate mapped.*

### E43 — In T2, S_T2 versus M1_T2 on Perceived cognitive workload for the full sample.

*No estimate mapped.*

### E44 — In T2, S_T2 versus M2_T2 on Perceived cognitive workload for the full sample.

*No estimate mapped.*

### E45 — In T2, Q_T2 versus M1_T2 on Attribution of creative thinking for the full sample.

*No estimate mapped.*

### E46 — In T2, Q_T2 versus M2_T2 on Attribution of creative thinking for the full sample.

*No estimate mapped.*

### E47 — In T2, S_T2 versus M1_T2 on Attribution of creative thinking for the full sample.

*No estimate mapped.*

### E48 — In T2, S_T2 versus M2_T2 on Attribution of creative thinking for the full sample.

*No estimate mapped.*

### Estimands without a number

- E36: The paper reports descriptive means for the conditions, but no estimated difference or contrast between them.
- E37: The paper reports descriptive means for the conditions, but no estimated difference or contrast between them.
- E38: The paper reports descriptive means for the conditions, but no estimated difference or contrast between them.
- E39: The paper reports descriptive means for the conditions, but no estimated difference or contrast between them.
- E40: The paper reports descriptive means for the conditions, but no estimated difference or contrast between them.
- E41: The paper reports descriptive means for the conditions, but no estimated difference or contrast between them.
- E42: The paper reports descriptive means for the conditions, but no estimated difference or contrast between them.
- E43: The paper reports descriptive means for the conditions, but no estimated difference or contrast between them.
- E44: The paper reports descriptive means for the conditions, but no estimated difference or contrast between them.
- E45: The paper reports descriptive means for the conditions, but no estimated difference or contrast between them.
- E46: The paper reports descriptive means for the conditions, but no estimated difference or contrast between them.
- E47: The paper reports descriptive means for the conditions, but no estimated difference or contrast between them.
- E48: The paper reports descriptive means for the conditions, but no estimated difference or contrast between them.

### Effect estimates in the exhibits that belong to no estimand

- Table 10, Various rows: Other comparisons of perceived cognitive workload (M vs V, S vs Q).
- Table 11, Entire table: Linear regression of Perceived Ownership on Perceived Cognitive Workload.
- Table 12, Entire table: Linear mixed-effects model for Idea Diversity over time.
- Table 14, Entire table: Robustness check with Kruskal-Wallis test for Idea Quality.
- Table 15, Entire table: Robustness check with Kruskal-Wallis test for Idea Diversity.
- Table 16, Entire table: Robustness check with Kruskal-Wallis test for Perceived Idea Ownership.
- Table 17, Entire table: Robustness check with ordinal mixed model for Idea Quality.
- Table 18, Entire table: Robustness check with logit-transformed values for Idea Diversity.
- Table 19, Entire table: Robustness check with Kruskal-Wallis test for Perceived Idea Ownership in Study 2.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "online_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | null (p. 5 ✓) |
| period_start_month | null |
| period_end_year | null (p. 5 ✓) |
| period_end_month | null |
| sample_size | 1126 (p. 3 ✓) |
| preregistered | "yes" (p. 5 ✓) |
| incentivized | "not_stated" (p. 5 ✓) |
| focus_topic | ["substitute_complement", "productivity"] (p. 1 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The paper presents two experiments on human-AI co-creation using two tasks (AUT and product ideation). The N=486 and N=640 samples are combined in the total sample size 1126." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Alternative Uses Test (AUT)" |
| task_label | "ideation" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 3 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Task 1 evaluates the Alternative Uses Test with car features." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "participants from the U.K. were recruited via the platform Prolific" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United Kingdom"] (p. 7 ✓) |
| n_arm | 99 (p. 12 ✓) |
| arm_description | "Participants generated and refined their idea without any LLM support." (p. 7 ✓) |
| arm_notes | null |
| ai_model | null (p. 7 ✓) |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null (p. 7 ✓) |
| ai_measure | null (p. 7 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Vanilla LLM" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "participants from the U.K. were recruited via the platform Prolific" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United Kingdom"] (p. 7 ✓) |
| n_arm | 95 (p. 12 ✓) |
| arm_description | "Standard GPT-4 model with default behavior; participants could freely chat and formulate or copy/paste their idea." (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Model-led LLM" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "participants from the U.K. were recruited via the platform Prolific" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United Kingdom"] (p. 7 ✓) |
| n_arm | 101 (p. 12 ✓) |
| arm_description | "GPT-4.1 used a one-shot prompt to proactively rewrite and expand the user's initial idea." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "human_review" (p. 3 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Suggestion-mode LLM" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "participants from the U.K. were recruited via the platform Prolific" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United Kingdom"] (p. 7 ✓) |
| n_arm | 95 (p. 12 ✓) |
| arm_description | "GPT-4.1 generated three alternative ideas in the first phase and three elaboration suggestions in the second phase." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "ai_advice" (p. 3 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Question-mode LLM" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "participants from the U.K. were recruited via the platform Prolific" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United Kingdom"] (p. 7 ✓) |
| n_arm | 96 (p. 12 ✓) |
| arm_description | "GPT-4.1 generated alternative ideas using analogies and asked targeted questions to help the user elaborate." (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "ai_advice" (p. 3 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Product Ideation" |
| task_label | "ideation" (p. 10 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Product ideation validation study." |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "participants across six conditions" (p. 11 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "No AI support provided." (p. 11 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Vanilla" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "participants across six conditions" (p. 11 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Standard GPT-4 interaction without specific prompts." (p. 13 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 13 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Model-led (one-shot)" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "participants across six conditions" (p. 11 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "GPT-4.1 used a single prompt to generate an improved idea based on the user's short initial idea." (p. 13 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "human_review" (p. 13 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "Model-led (iterative)" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "participants across six conditions" (p. 11 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "GPT-4.1 offered alternative ideas, allowed the user to select, and then automatically elaborated on the selection." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "human_review" (p. 13 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

**Arm T9**

| field | value |
|---|---|
| arm_id | "T9" |
| arm_label | "Suggestion-mode" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "participants across six conditions" (p. 11 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "GPT-4.1 provided suggestions to inspire the user's idea." (p. 13 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "ai_advice" (p. 13 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

**Arm T10**

| field | value |
|---|---|
| arm_id | "T10" |
| arm_label | "Question-mode" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "participants across six conditions" (p. 11 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "GPT-4.1 asked questions to help the user rethink and elaborate their idea." (p. 13 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "ai_advice" (p. 13 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

## The assembled record and its checks

2 task(s), 11 arm(s), 53 result row(s) (17 reference-arm rows, 53 marked main). Quotes found: 250/250.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Idea quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Idea quality, col 𝑑, row H1a |
| T1 | T4 | C | Idea quality | full sample |  | main | ✓ |  |  |  | 0.36 |  | .020* | Table 3, panel Idea quality, col 𝑑, row H1a |
| T1 | T3 | C | Idea quality | full sample |  | main | ✓ |  |  |  | 0.13 |  | 0.366 | Table 3, panel Idea quality, col 𝑑, row H1b |
| T1 | T2 | C | Idea quality | full sample |  | main | ✓ |  |  |  | 0.55 |  | < .001*** | Table 3, panel Idea quality, col 𝑑, row H1c |
| T1 | T1 | C | Idea quality | full sample |  | main | ✓ |  |  |  | 0.02 |  | 0.449 | Table 3, panel Idea quality, col 𝑑, row H1d |
| T1 | T2 |  | Idea diversity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Idea diversity, col 𝑑, row H2a |
| T1 | T4 | T2 | Idea diversity | full sample |  | main | ✓ |  |  |  | 0.76 |  | < .001*** | Table 3, panel Idea diversity, col 𝑑, row H2a |
| T1 | T1 |  | Idea diversity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Idea diversity, col 𝑑, row H2b |
| T1 | T4 | T1 | Idea diversity | full sample |  | main | ✓ |  |  |  | 0.003 |  | 0.984 | Table 3, panel Idea diversity, col 𝑑, row H2b |
| T1 | T3 | T2 | Idea diversity | full sample |  | main | ✓ |  |  |  | 0.27 |  | 0.093 | Table 3, panel Idea diversity, col 𝑑, row H3a |
| T1 | T3 | T1 | Idea diversity | full sample |  | main | ✓ |  |  |  | -0.49 |  | 0.999 | Table 3, panel Idea diversity, col 𝑑, row H3b |
| T1 | T2 |  | Perceived idea ownership | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Perceived idea ownership, col 𝑑, row H4a |
| T1 | T4 | T2 | Perceived idea ownership | full sample |  | main | ✓ |  |  |  | 0.57 |  | < .001*** | Table 3, panel Perceived idea ownership, col 𝑑, row H4a |
| T1 | T1 |  | Perceived idea ownership | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Perceived idea ownership, col 𝑑, row H4b |
| T1 | T4 | T1 | Perceived idea ownership | full sample |  | main | ✓ |  |  |  | 0.60 |  | < .001*** | Table 3, panel Perceived idea ownership, col 𝑑, row H4b |
| T1 | T3 | T2 | Perceived idea ownership | full sample |  | main | ✓ |  |  |  | 0.18 |  | 0.151 | Table 3, panel Perceived idea ownership, col 𝑑, row H5a |
| T1 | T3 | T1 | Perceived idea ownership | full sample |  | main | ✓ |  |  |  | 0.21 |  | 0.151 | Table 3, panel Perceived idea ownership, col 𝑑, row H5b |
| T1 | T2 |  | Perceived cognitive workload | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 10, col Estimate, row M Model-led vs. Q Question-mode |
| T1 | T4 | T2 | Perceived cognitive workload | full sample |  | main | ✓ |  |  |  | 19.06 | 3.16 | <.0001*** | Table 10, col Estimate, row M Model-led vs. Q Question-mode |
| T1 | T1 |  | Perceived cognitive workload | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T4 | T1 | Perceived cognitive workload | full sample |  | main | ✓ |  |  |  | 0.45 |  | 0.004 | text |
| T1 | T3 | T2 | Perceived cognitive workload | full sample |  | main | ✓ |  |  |  | 0.78 |  | < .001 | text |
| T1 | T3 | T1 | Perceived cognitive workload | full sample |  | main | ✓ |  |  |  | 8.29 | 3.21 | 0.0102* | Table 10, col Estimate, row S Suggestion-mode vs. V Vanilla |
| T1 | T4 |  | Idea diversity | full sample | refined ideas | reference | ✓ |  |  |  |  |  |  | Table 13, col Change, row Question-mode |
| T1 | T4 | T4 | Idea diversity | full sample | refined ideas | main | ✓ |  |  |  | 0.067 | 0.009 | <.001*** | Table 13, col Change, row Question-mode |
| T1 | T2 |  | Idea diversity | full sample | refined ideas | reference | ✓ |  |  |  |  |  |  | Table 13, col Change, row Model-Led |
| T1 | T2 | T2 | Idea diversity | full sample | refined ideas | main | ✓ |  |  |  | -0.089 | 0.009 | <.001*** | Table 13, col Change, row Model-Led |
| T1 | T3 |  | Idea diversity | full sample | refined ideas | reference | ✓ |  |  |  |  |  |  | Table 13, col Change, row Suggestion-mode |
| T1 | T3 | T3 | Idea diversity | full sample | refined ideas | main | ✓ |  |  |  | -0.026 | 0.009 | .006** | Table 13, col Change, row Suggestion-mode |
| T2 | T5 |  | Idea quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Idea quality, col 𝑑, row H1a |
| T2 | T10 | T5 | Idea quality | full sample |  | main | ✓ |  |  |  | 0.49 |  | < .001*** | Table 4, panel Idea quality, col 𝑑, row H1a |
| T2 | T7 | T5 | Idea quality | full sample |  | main | ✓ |  |  |  | 0.50 |  | < .001*** | Table 4, panel Idea quality, col 𝑑, row H1c |
| T2 | T8 | T5 | Idea quality | full sample |  | main | ✓ |  |  |  | 0.39 |  | < .001*** | Table 4, panel Idea quality, col 𝑑, row H1d |
| T2 | T9 | T5 | Idea quality | full sample |  | main | ✓ |  |  |  | 0.04 |  | 0.684 | Table 4, panel Idea quality, col 𝑑, row H1b |
| T2 | T6 | T5 | Idea quality | full sample |  | main | ✓ |  |  |  | -0.08 |  | 0.826 | Table 4, panel Idea quality, col 𝑑, row H1e |
| T2 | T7 |  | Idea diversity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Idea diversity, col 𝑑, row H2a |
| T2 | T10 | T7 | Idea diversity | full sample |  | main | ✓ |  |  |  | 0.39 |  | .006** | Table 4, panel Idea diversity, col 𝑑, row H2a |
| T2 | T8 |  | Idea diversity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Idea diversity, col 𝑑, row H2b |
| T2 | T10 | T8 | Idea diversity | full sample |  | main | ✓ |  |  |  | 0.14 |  | 0.4 | Table 4, panel Idea diversity, col 𝑑, row H2b |
| T2 | T6 |  | Idea diversity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Idea diversity, col 𝑑, row H2c |
| T2 | T10 | T6 | Idea diversity | full sample |  | main | ✓ |  |  |  | -0.48 |  | 0.999 | Table 4, panel Idea diversity, col 𝑑, row H2c |
| T2 | T9 | T7 | Idea diversity | full sample |  | main | ✓ |  |  |  | 1.04 |  | < .001*** | Table 4, panel Idea diversity, col 𝑑, row H3a |
| T2 | T9 | T8 | Idea diversity | full sample |  | main | ✓ |  |  |  | 0.79 |  | < .001*** | Table 4, panel Idea diversity, col 𝑑, row H3b |
| T2 | T9 | T6 | Idea diversity | full sample |  | main | ✓ |  |  |  | 0.16 |  | 0.4 | Table 4, panel Idea diversity, col 𝑑, row H3c |
| T2 | T7 |  | Perceived idea ownership | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Perceived idea ownership, col 𝑑, row H4a |
| T2 | T10 | T7 | Perceived idea ownership | full sample |  | main | ✓ |  |  |  | 0.49 |  | < .001*** | Table 4, panel Perceived idea ownership, col 𝑑, row H4a |
| T2 | T8 |  | Perceived idea ownership | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Perceived idea ownership, col 𝑑, row H4b |
| T2 | T10 | T8 | Perceived idea ownership | full sample |  | main | ✓ |  |  |  | 1.33 |  | < .001*** | Table 4, panel Perceived idea ownership, col 𝑑, row H4b |
| T2 | T6 |  | Perceived idea ownership | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Perceived idea ownership, col 𝑑, row H4c |
| T2 | T10 | T6 | Perceived idea ownership | full sample |  | main | ✓ |  |  |  | 1.00 |  | < .001*** | Table 4, panel Perceived idea ownership, col 𝑑, row H4c |
| T2 | T9 | T7 | Perceived idea ownership | full sample |  | main | ✓ |  |  |  | 0.20 |  | 0.058 | Table 4, panel Perceived idea ownership, col 𝑑, row H5a |
| T2 | T9 | T8 | Perceived idea ownership | full sample |  | main | ✓ |  |  |  | 1.05 |  | < .001*** | Table 4, panel Perceived idea ownership, col 𝑑, row H5b |
| T2 | T9 | T6 | Perceived idea ownership | full sample |  | main | ✓ |  |  |  | 0.71 |  | < .001*** | Table 4, panel Perceived idea ownership, col 𝑑, row H5c |

### Checks: 4 failing, 78 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 1126 does not appear in its quote
- **fail** `tasks[0].results[24]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[26]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[28]` vs_self: vs_arm equals arm
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 486 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[2].effect:n_obs` n_not_in_quote: n_obs = 486 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 486 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[4].effect:n_obs` n_not_in_quote: n_obs = 486 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[6].effect:n_obs` n_not_in_quote: n_obs = 486 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[8].effect:n_obs` n_not_in_quote: n_obs = 486 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].effect:n_obs` n_not_in_quote: n_obs = 486 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[10].effect:n_obs` n_not_in_quote: n_obs = 486 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[12].effect:n_obs` n_not_in_quote: n_obs = 486 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[14].effect:n_obs` n_not_in_quote: n_obs = 486 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[15].effect:n_obs` n_not_in_quote: n_obs = 486 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[16].effect:n_obs` n_not_in_quote: n_obs = 486 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[18].effect:n_obs` n_not_in_quote: n_obs = 486 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 486 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 486 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` n_not_in_quote: n_obs = 486 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 640 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 640 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 640 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 640 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 640 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 640 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 640 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 640 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 640 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 640 is on the cited page but not in the quote
- **warn** `tasks[1].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 640 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 640 is on the cited page but not in the quote
- **warn** `tasks[1].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 640 is on the cited page but not in the quote
- **warn** `tasks[1].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 640 is on the cited page but not in the quote
- **warn** `tasks[1].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 640 is on the cited page but not in the quote
- **warn** `tasks[1].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 640 is on the cited page but not in the quote
- **warn** `tasks[1].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 640 is on the cited page but not in the quote
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “Comparison” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[2]` exhibit_column_unreferenced: column “𝑡 (df)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[3]` exhibit_column_unreferenced: column “𝑝” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[5]` exhibit_column_unreferenced: column “Supported?” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “Comparison” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[2]` exhibit_column_unreferenced: column “𝑧/𝑡 (df)” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[3]` exhibit_column_unreferenced: column “𝑝” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[5]` exhibit_column_unreferenced: column “Supported?” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 10].panels[0].rows[1]` exhibit_row_unreferenced: row “M Model-led vs. V Vanilla” of Table 10 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 10].panels[0].rows[2]` exhibit_row_unreferenced: row “S Suggestion-mode vs. Q Question-mode” of Table 10 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 10].panels[0].header[4]` exhibit_column_unreferenced: column “𝑡 -ratio” of Table 10 is never cited although the panel is in use
- **warn** `exhibits[Table 10].panels[0].header[5]` exhibit_column_unreferenced: column “𝑝-value” of Table 10 is never cited although the panel is in use
- **warn** `exhibits[Table 10].panels[0].header[6]` exhibit_column_unreferenced: column “Cohen’s 𝑑” of Table 10 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C on O3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T6 vs T5 on O4
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T6 vs T5 on O3
- …
