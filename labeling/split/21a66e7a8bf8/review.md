# Split extraction, a trial — Partnering with Generative AI: Experimental Evaluation of Model-Led and Human-Led Interaction in Human-AI Co-Creation (21a66e7a8bf8)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 222,651 input and 149,179 output tokens, about $2.24. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Alternative Uses Test (AUT) | Participants generate a creative way to repurpose existing features of cars for entirely new uses beyond their original purpose in vehicles. | N = 486 participants from the U.K. recruited via Prolific | p. 3 ✓ “Participants were asked to generate creative ideas using an established task, namely, the Alternative Uses Test (AUT) [31], which involves repurposing existing objects (i.e., finding new applications for car sensors).” |
| T2 | Product ideation | Participants generate a product idea for a physical good targeted for university students in the United Kingdom with a retail price of less than GBP 40. | N = 640 participants recruited via Prolific | p. 10 ✓ “Specifically, we adapted the product ideation task from Girotra et al. [28], asking participants to generate a product idea for a physical good that is targeted for university students in the United Kingdom, with a retail price of less than GBP 40.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Generated and refined idea without any LLM support | Participants | 99 | p. 12 ✓ “C Control 99 2.68” | p. 7 ✓ “Control (C): Participants generated and refined their idea without any LLM support.” |
| C2 | T1 | yes | other_ai | Model-led LLM | Model generated ideas via a one-shot prompt to enhance originality and usefulness | Participants | 101 | p. 12 ✓ “M Model-Led 101 3.11” | p. 6 ✓ “Model-led LLM (M): Participants provided an initial idea (max. 10 words). ... A one-shot prompt was used to enhance originality and usefulness, after which participants could refine the model’s output before submitting.” |
| C3 | T1 | yes | other_ai | Question-mode | LLM generated three alternative ideas using analogical reasoning, then asked targeted questions to develop the selected idea | Participants | 96 | p. 12 ✓ “Q Question Mode 96 2.96” | p. 7 ✓ “Question-mode (Q): The LLM generated three alternative ideas in the first phase ... After participants selected one idea, the model asked targeted questions in the second phase to develop the idea further.” |
| C4 | T1 | yes | other_ai | Suggestion-mode | LLM generated three alternative ideas and three elaboration suggestions | Participants | 95 | p. 12 ✓ “S Suggestion Mode 95 2.78” | p. 6 ✓ “Suggestion-mode (S): The LLM generated three alternative ideas in the first phase and three elaboration suggestions in the second phase. Participants refined the idea independently.” |
| C5 | T1 | yes | other_ai | Vanilla LLM | LLM provided with no specific system prompt or intervention logic | Participants | 95 | p. 12 ✓ “V Vanilla 95 2.70” | p. 7 ✓ “Vanilla LLM (V): Same chat interface as in the question-mode, but without additional system prompts or intervention logic.” |
| C6 | T1 | yes | no_ai_prior | Initial ideas | Initial idea generation without LLM assistance | Participants assigned to AI conditions |  |  | p. 6 ✓ “Participants in both the model-led and human-led conditions first generated an initial idea without any LLM assistance.” |
| C7 | T2 | yes | no_ai_concurrent | Control (Study 2) | No AI assistance provided | Participants |  |  | p. 19 ✓ “Control No AI assistance provided. Participants work independently on the creativity task without any chatbot interaction.” |
| C8 | T2 | yes | other_ai | Model-led one-shot | Model rewrites initial idea via a one-shot prompt | Participants |  |  | p. 20 ✓ “Model-led (one-shot) System Prompt: “<Your task> Your task is to take the user’s input and write an idea by the following criteria” |
| C9 | T2 | yes | other_ai | Model-led iterative | Model provided suggestions in the exploration stage and elaboration stage automatically | Participants |  |  | p. 11 ✓ “We also implemented an additional model-led iterative condition. This condition mirrored the multi-step structure used in the suggestion-mode and question-mode” |
| C10 | T2 | yes | other_ai | Question-mode (Study 2) | LLM acts as a creative thought partner and asks reflective questions | Participants |  |  | p. 20 ✓ “Feedback (Question-mode) Exploration Phase: “<Your task:> You act as a creative thought partner. The user has shared an idea and your goal is to help the user explore unexpected and novel ideas” |
| C11 | T2 | yes | other_ai | Suggestion-mode (Study 2) | LLM provides specific suggestions for alternative creative ideas | Participants |  |  | p. 20 ✓ “Suggestion-mode Exploration Phase: “You are an expert in facilitating creative idea development through suggestions. The user has shared an idea for the task” |
| C12 | T2 | yes | other_ai | Vanilla LLM (Study 2) | Vanilla LLM mode | Participants |  |  | p. 13 ✓ “participants interacting with both human-led modes showed significantly higher perceived ownership compared to those interacting with model-led and vanilla modes.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_quality | Idea quality | 1-7 scale | up | performance | rating | productivity_quality | output | Four domain experts rated all ideas independently on an originality and usefulness scale | p. 7 ✓ “For each idea, we averaged the originality and usefulness ratings across all raters to obtain a single idea quality score.” |
| out_diversity | Idea diversity | cosine distance | up | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Cosine distance to the leave-one-out centroid of all other embeddings within the same experimental condition | p. 7 ✓ “We generated embeddings with OpenAI’s text-embedding-3-large model and ... measured per-idea diversity as the cosine distance to the leave-one-out centroid” |
| out_ownership | Perceived idea ownership | 1-7 scale | up | subjective |  | secondary_outcome | worker | Self-reported on a 7-point Likert scale based on five items | p. 7 ✓ “We measured perceived idea ownership with five items adapted from Qin et al. [66]. Participants indicate their ratings on a 7-point Likert scale” |
| out_workload | Perceived cognitive workload | 0-100 scale | down | subjective |  | secondary_outcome | worker | Self-reported on a 0-100 slider scale based on two items from NASA-TLX | p. 7 ✓ “To measure perceived cognitive workload, we adapted two items from the NASA-TLX [32], namely, perceived mental demand and effort.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_q_vs_c_qual | T1 | C3 vs C | out_quality | full sample |  | ai_vs_no_ai |  | Table 3, Table 14, Figure 3 | In Alternative Uses Test (AUT), Question-mode versus Control on idea quality | p. 8 ✓ “Participants interacting with the question-mode (H1a: ... ) and the model-led mode (H1c: ...) produced significantly higher quality ideas compared to the control condition without support.” |
| est_s_vs_c_qual | T1 | C4 vs C | out_quality | full sample |  | ai_vs_no_ai |  | Table 3, Table 14, Figure 3 | In Alternative Uses Test (AUT), Suggestion-mode versus Control on idea quality | p. 8 ✓ “In contrast, participants interacting with the suggestion-mode LLM (H1b: ...) and the vanilla LLM (H1d: ...) did not produce significantly higher quality ideas compared to the control condition without support.” |
| est_m_vs_c_qual | T1 | C2 vs C | out_quality | full sample |  | ai_vs_no_ai |  | Table 3, Table 14, Figure 3 | In Alternative Uses Test (AUT), Model-led LLM versus Control on idea quality | p. 8 ✓ “Participants interacting with the question-mode (H1a: ... ) and the model-led mode (H1c: ...) produced significantly higher quality ideas compared to the control condition without support.” |
| est_v_vs_c_qual | T1 | C5 vs C | out_quality | full sample |  | ai_vs_no_ai |  | Table 3, Table 14, Figure 3 | In Alternative Uses Test (AUT), Vanilla LLM versus Control on idea quality | p. 8 ✓ “In contrast, participants interacting with the suggestion-mode LLM (H1b: ...) and the vanilla LLM (H1d: ...) did not produce significantly higher quality ideas compared to the control condition without support.” |
| est_q_vs_m_div | T1 | C3 vs C2 | out_diversity | full sample |  | ai_vs_ai |  | Table 3, Table 15, Figure 3 | In Alternative Uses Test (AUT), Question-mode versus Model-led LLM on idea diversity | p. 8 ✓ “As expected, participants using the question-mode LLM showed significantly higher diversity compared to the model-led LLM (H2a: ...).” |
| est_q_vs_v_div | T1 | C3 vs C5 | out_diversity | full sample |  | ai_vs_ai |  | Table 3, Table 15, Figure 3 | In Alternative Uses Test (AUT), Question-mode versus Vanilla LLM on idea diversity | p. 8 ✓ “However, no significant differences in diversity were found between participants using the question-mode LLM and the vanilla LLM (H2b: ...).” |
| est_s_vs_m_div | T1 | C4 vs C2 | out_diversity | full sample |  | ai_vs_ai |  | Table 3, Table 15, Figure 3 | In Alternative Uses Test (AUT), Suggestion-mode versus Model-led LLM on idea diversity | p. 8 ✓ “Contrary to expectations, the suggestion-mode did not enhance idea diversity, as it showed no significant advantage over either the model-led (H3a: ...) or the vanilla LLM” |
| est_s_vs_v_div | T1 | C4 vs C5 | out_diversity | full sample |  | ai_vs_ai |  | Table 3, Table 15, Figure 3 | In Alternative Uses Test (AUT), Suggestion-mode versus Vanilla LLM on idea diversity | p. 8 ✓ “Contrary to expectations, the suggestion-mode did not enhance idea diversity, as it showed no significant advantage over either the model-led (H3a: ...) or the vanilla LLM (H3b: ...).” |
| est_q_vs_m_own | T1 | C3 vs C2 | out_ownership | full sample |  | ai_vs_ai |  | Table 3, Table 16, Figure 3 | In Alternative Uses Test (AUT), Question-mode versus Model-led LLM on perceived idea ownership | p. 8 ✓ “Participants using the question-mode LLM showed significantly higher perceived idea ownership than those interacting with a model-led LLM (H4a: ...)” |
| est_q_vs_v_own | T1 | C3 vs C5 | out_ownership | full sample |  | ai_vs_ai |  | Table 3, Table 16, Figure 3 | In Alternative Uses Test (AUT), Question-mode versus Vanilla LLM on perceived idea ownership | p. 8 ✓ “Participants using the question-mode LLM showed significantly higher perceived idea ownership than those interacting with a model-led LLM (H4a: ...) and than those using a vanilla LLM (H4b: ...).” |
| est_s_vs_m_own | T1 | C4 vs C2 | out_ownership | full sample |  | ai_vs_ai |  | Table 3, Table 16, Figure 3 | In Alternative Uses Test (AUT), Suggestion-mode versus Model-led LLM on perceived idea ownership | p. 8 ✓ “Participants using the suggestion-mode LLM did not differ significantly from the model-led LLM (H5a: ...)” |
| est_s_vs_v_own | T1 | C4 vs C5 | out_ownership | full sample |  | ai_vs_ai |  | Table 3, Table 16, Figure 3 | In Alternative Uses Test (AUT), Suggestion-mode versus Vanilla LLM on perceived idea ownership | p. 8 ✓ “Participants using the suggestion-mode LLM did not differ significantly from the model-led LLM (H5a: ...) or from the vanilla LLM (H5b: ...).” |
| est_m_vs_q_wl | T1 | C2 vs C3 | out_workload | full sample |  | ai_vs_ai |  | Table 10, Figure 4, Figure 7 | In Alternative Uses Test (AUT), Model-led LLM versus Question-mode on perceived cognitive workload | p. 8 ✓ “Results showed that participants using the question-mode perceived significantly higher cognitive workload than participants using the model-led LLM (... ) or the vanilla LLM” |
| est_m_vs_v_wl | T1 | C2 vs C5 | out_workload | full sample |  | ai_vs_ai |  | Table 10, Figure 4, Figure 7 | In Alternative Uses Test (AUT), Model-led LLM versus Vanilla LLM on perceived cognitive workload | p. 8 ✓ “Results showed that participants using the question-mode perceived significantly higher cognitive workload than participants using the model-led LLM (... ) or the vanilla LLM (... ).” |
| est_s_vs_q_wl | T1 | C4 vs C3 | out_workload | full sample |  | ai_vs_ai |  | Table 10, Figure 4, Figure 7 | In Alternative Uses Test (AUT), Suggestion-mode versus Question-mode on perceived cognitive workload | p. 8 ✓ “A similar pattern emerged for the suggestion-mode condition, which also yielded significantly higher workload compared to both model-led” |
| est_s_vs_v_wl | T1 | C4 vs C5 | out_workload | full sample |  | ai_vs_ai |  | Table 10, Figure 4, Figure 7 | In Alternative Uses Test (AUT), Suggestion-mode versus Vanilla LLM on perceived cognitive workload | p. 8 ✓ “A similar pattern emerged for the suggestion-mode condition, which also yielded significantly higher workload compared to both model-led (... ) and vanilla LLM” |
| est_q_pre_post | T1 | C3 vs C6 | out_diversity | full sample |  | pre_vs_post |  | Table 12, Table 13, Figure 5, Figure 6 | In Alternative Uses Test (AUT), Question-mode versus Initial ideas on idea diversity | p. 9 ✓ “Whereas for the model-led (Δ = −0.09... ) and suggestion-mode condition (Δ = −0.03... ), diversity decreased significantly, diversity significantly increased for the question-mode (Δ = 0.07... ).” |
| est_m_pre_post | T1 | C2 vs C6 | out_diversity | full sample |  | pre_vs_post |  | Table 12, Table 13, Figure 5, Figure 6 | In Alternative Uses Test (AUT), Model-led LLM versus Initial ideas on idea diversity | p. 9 ✓ “Whereas for the model-led (Δ = −0.09, 95% CI [−0.11, −0.07], 𝑡(295) = −9.80, 𝑝 < .001)” |
| est_s_pre_post | T1 | C4 vs C6 | out_diversity | full sample |  | pre_vs_post |  | Table 12, Table 13, Figure 5, Figure 6 | In Alternative Uses Test (AUT), Suggestion-mode versus Initial ideas on idea diversity | p. 9 ✓ “and suggestion-mode condition (Δ = −0.03, 95% CI [−0.04, −0.01], 𝑡(295) = −2.67, 𝑝 = .006), diversity decreased significantly” |
| est_q_vs_c_qual_t2 | T2 | C10 vs C7 | out_quality | full sample |  | ai_vs_no_ai |  | Table 4, Table 17 | In Product ideation, Question-mode (Study 2) versus Control (Study 2) on idea quality | p. 13 ✓ “As in the initial study, participants interacting with a question-mode (H1a: ... ) and model-led (one-shot) interaction mode (H1c: ... ) produced an idea with higher rated idea quality compared to participants without LLM support.” |
| est_s_vs_c_qual_t2 | T2 | C11 vs C7 | out_quality | full sample |  | ai_vs_no_ai |  | Table 4, Table 17 | In Product ideation, Suggestion-mode (Study 2) versus Control (Study 2) on idea quality | p. 12 ✓ “Table 4: Summary of hypothesis tests (Study 2). ... Idea quality; H1a; H1b; H1c; H1d; H1e” |
| est_m1_vs_c_qual_t2 | T2 | C8 vs C7 | out_quality | full sample |  | ai_vs_no_ai |  | Table 4, Table 17 | In Product ideation, Model-led one-shot versus Control (Study 2) on idea quality | p. 13 ✓ “and model-led (one-shot) interaction mode (H1c: ... ) produced an idea with higher rated idea quality compared to participants without LLM support.” |
| est_mi_vs_c_qual_t2 | T2 | C9 vs C7 | out_quality | full sample |  | ai_vs_no_ai |  | Table 4, Table 17 | In Product ideation, Model-led iterative versus Control (Study 2) on idea quality | p. 13 ✓ “Participants in the added model-led condition with an iterative approach also produced ideas with higher quality compared to participants in the control condition (H1d: ... )” |
| est_v_vs_c_qual_t2 | T2 | C12 vs C7 | out_quality | full sample |  | ai_vs_no_ai |  | Table 4, Table 17 | In Product ideation, Vanilla LLM (Study 2) versus Control (Study 2) on idea quality | p. 12 ✓ “Summary of hypothesis tests (Study 2). ... Idea quality; H1a; H1b; H1c; H1d; H1e” |
| est_q_vs_m1_div_t2 | T2 | C10 vs C8 | out_diversity | full sample |  | ai_vs_ai |  | Table 4, Table 18 | In Product ideation, Question-mode (Study 2) versus Model-led one-shot on idea diversity | p. 13 ✓ “For idea diversity, participants in the question-mode condition again produced ideas with higher diversity compared to participants in the model-led (one-shot) condition (H2a: ...).” |
| est_q_vs_mi_div_t2 | T2 | C10 vs C9 | out_diversity | full sample |  | ai_vs_ai |  | Table 4, Table 18 | In Product ideation, Question-mode (Study 2) versus Model-led iterative on idea diversity | p. 13 ✓ “Contrary to our expectations, participants interacting with the question-mode did not produce ideas with higher diversity compared to participants in the iterative model-led condition (H2b: ...).” |
| est_q_vs_v_div_t2 | T2 | C10 vs C12 | out_diversity | full sample |  | ai_vs_ai |  | Table 4, Table 18 | In Product ideation, Question-mode (Study 2) versus Vanilla LLM (Study 2) on idea diversity | p. 12 ✓ “Table 4: Summary of hypothesis tests (Study 2). ... Idea diversity; H2a; H2b; H2c; H3a; H3b; H3c” |
| est_s_vs_m1_div_t2 | T2 | C11 vs C8 | out_diversity | full sample |  | ai_vs_ai |  | Table 4, Table 18 | In Product ideation, Suggestion-mode (Study 2) versus Model-led one-shot on idea diversity | p. 13 ✓ “In contrast to the initial experiment, participants in the suggestion-mode also produced ideas with higher diversity compared to participants in both model-led conditions” |
| est_s_vs_mi_div_t2 | T2 | C11 vs C9 | out_diversity | full sample |  | ai_vs_ai |  | Table 4, Table 18 | In Product ideation, Suggestion-mode (Study 2) versus Model-led iterative on idea diversity | p. 13 ✓ “participants in the suggestion-mode also produced ideas with higher diversity compared to participants in both model-led conditions” |
| est_s_vs_v_div_t2 | T2 | C11 vs C12 | out_diversity | full sample |  | ai_vs_ai |  | Table 4, Table 18 | In Product ideation, Suggestion-mode (Study 2) versus Vanilla LLM (Study 2) on idea diversity | p. 12 ✓ “Summary of hypothesis tests (Study 2). ... Idea diversity; H2a; H2b; H2c; H3a; H3b; H3c” |
| est_q_vs_m1_own_t2 | T2 | C10 vs C8 | out_ownership | full sample |  | ai_vs_ai |  | Table 4, Table 19 | In Product ideation, Question-mode (Study 2) versus Model-led one-shot on perceived idea ownership | p. 13 ✓ “Participants interacting with the question-mode LLM perceived higher ownership than those using both model-led one-shot (H4a: ...) and iterative (H4b: ...) approaches.” |
| est_q_vs_mi_own_t2 | T2 | C10 vs C9 | out_ownership | full sample |  | ai_vs_ai |  | Table 4, Table 19 | In Product ideation, Question-mode (Study 2) versus Model-led iterative on perceived idea ownership | p. 13 ✓ “Participants interacting with the question-mode LLM perceived higher ownership than those using both model-led one-shot (H4a: ...) and iterative (H4b: ...) approaches.” |
| est_q_vs_v_own_t2 | T2 | C10 vs C12 | out_ownership | full sample |  | ai_vs_ai |  | Table 4, Table 19 | In Product ideation, Question-mode (Study 2) versus Vanilla LLM (Study 2) on perceived idea ownership | p. 12 ✓ “Table 4: Summary of hypothesis tests (Study 2). ... Perceived idea ownership; H4a; H4b; H4c; H5a; H5b; H5c” |
| est_s_vs_m1_own_t2 | T2 | C11 vs C8 | out_ownership | full sample |  | ai_vs_ai |  | Table 4, Table 19 | In Product ideation, Suggestion-mode (Study 2) versus Model-led one-shot on perceived idea ownership | p. 13 ✓ “Similarly, participants interacting with the suggestion-mode LLM showed higher ownership than those using the model-led iterative approach (H5b: ...), though the difference with the model-led one-shot approach was marginally non-significant (H5a: ...).” |
| est_s_vs_mi_own_t2 | T2 | C11 vs C9 | out_ownership | full sample |  | ai_vs_ai |  | Table 4, Table 19 | In Product ideation, Suggestion-mode (Study 2) versus Model-led iterative on perceived idea ownership | p. 13 ✓ “Similarly, participants interacting with the suggestion-mode LLM showed higher ownership than those using the model-led iterative approach (H5b: ...)” |
| est_s_vs_v_own_t2 | T2 | C11 vs C12 | out_ownership | full sample |  | ai_vs_ai |  | Table 4, Table 19 | In Product ideation, Suggestion-mode (Study 2) versus Vanilla LLM (Study 2) on perceived idea ownership | p. 12 ✓ “Summary of hypothesis tests (Study 2). ... Perceived idea ownership; H4a; H4b; H4c; H5a; H5b; H5c” |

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

### est_q_vs_c_qual — In Alternative Uses Test (AUT), Question-mode versus Control on idea quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_q_vs_c_qual_desc | supporting | Table 2, col Idea quality Mean, row Q Question Mode | Unadjusted descriptive means | 99 | 2.68 | 0.85 | 96 | 2.96 | 0.78 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “2.96” |  |
| est_q_vs_c_qual_main | main | Table 3, panel Idea quality, col 𝑑, row H1a Q Question-mode > C control | Cohen's d effect size |  | 2.68 |  |  |  |  |  | 0.36 | 0.36 | standardized_difference | SDs |  |  | 0.02 | .020* | 2.49 |  | p. 12 ✓ “0.36” | p. 8 ✓ “Participants interacting with the question-mode (H1a: 𝑡 (481) = 2.49, 𝑝 = .020, 𝑑 = 0.36) and the model-led mode (H1c: 𝑡 (481) = 3.86, 𝑝 < .001, 𝑑 = 0.55) produced significantly higher quality ideas compared to the control condition without support.” |
| est_q_vs_c_qual_rob | robustness | Table 14, panel Idea quality, col 𝑟, row H1a Q Question-mode > C Control | Kruskal-Wallis test with Dunn's post hoc |  | 2.68 |  |  |  |  |  | 0.16 | 0.16 | other | r |  |  | 0.013 | .013* | 2.23 |  | p. 25 ✓ “0.16” |  |

*Why est_q_vs_c_qual_main is the main estimate:* Main hypothesis test reported in results text

### est_s_vs_c_qual — In Alternative Uses Test (AUT), Suggestion-mode versus Control on idea quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s_vs_c_qual_desc | supporting | Table 2, col Idea quality Mean, row S Suggestion Mode | Unadjusted descriptive means | 99 | 2.68 | 0.85 | 95 | 2.78 | 0.63 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “2.78” |  |
| est_s_vs_c_qual_main | main | Table 3, panel Idea quality, col 𝑑, row H1b S Suggestion-mode > C control | Cohen's d effect size |  | 2.68 |  |  |  |  |  | 0.13 | 0.13 | standardized_difference | SDs |  |  | 0.366 | .366 | 0.91 |  | p. 12 ✓ “0.13” | p. 8 ✓ “In contrast, participants interacting with the suggestion-mode LLM (H1b: 𝑡 (481) = 0.91, 𝑝 = .366, 𝑑 = 0.13) and the vanilla LLM (H1d: 𝑡 (481) = 0.13, 𝑝 = .449, 𝑑 = 0.02) did not produce significantly higher quality ideas compared to the control condition without support.” |
| est_s_vs_c_qual_rob | robustness | Table 14, panel Idea quality, col 𝑟, row H1b S Suggestion-mode > C Control | Kruskal-Wallis test with Dunn's post hoc |  | 2.68 |  |  |  |  |  | 0.08 | 0.08 | other | r |  |  | 0.143 | .143 | 1.07 |  | p. 25 ✓ “0.08” |  |

*Why est_s_vs_c_qual_main is the main estimate:* Main hypothesis test reported in text

### est_m_vs_c_qual — In Alternative Uses Test (AUT), Model-led LLM versus Control on idea quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_m_vs_c_qual_desc | supporting | Table 2, col Idea quality Mean, row M Model-Led | Unadjusted descriptive means | 99 | 2.68 | 0.85 | 101 | 3.11 | 0.74 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “3.11” |  |
| est_m_vs_c_qual_main | main | Table 3, panel Idea quality, col 𝑑, row H1c M Model-led > C control | Cohen's d effect size |  | 2.68 |  |  |  |  |  | 0.55 | 0.55 | standardized_difference | SDs |  |  | 0.001 | < .001*** | 3.86 |  | p. 12 ✓ “0.55” | p. 8 ✓ “Participants interacting with the question-mode (H1a: 𝑡 (481) = 2.49, 𝑝 = .020, 𝑑 = 0.36) and the model-led mode (H1c: 𝑡 (481) = 3.86, 𝑝 < .001, 𝑑 = 0.55) produced significantly higher quality ideas compared to the control condition without support.” |
| est_m_vs_c_qual_rob | robustness | Table 14, panel Idea quality, col 𝑟, row H1c M Model-led > C Control | Kruskal-Wallis test with Dunn's post hoc |  | 2.68 |  |  |  |  |  | 0.28 | 0.28 | other | r |  |  | 0.001 | < .001*** | 3.88 |  | p. 25 ✓ “0.28” |  |

*Why est_m_vs_c_qual_main is the main estimate:* Main hypothesis test reported in text

### est_v_vs_c_qual — In Alternative Uses Test (AUT), Vanilla LLM versus Control on idea quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_v_vs_c_qual_desc | supporting | Table 2, col Idea quality Mean, row V Vanilla | Unadjusted descriptive means | 99 | 2.68 | 0.85 | 95 | 2.7 | 0.87 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “2.70” |  |
| est_v_vs_c_qual_main | main | Table 3, panel Idea quality, col 𝑑, row H1d V Vanilla > C control | Cohen's d effect size |  | 2.68 |  |  |  |  |  | 0.02 | 0.02 | standardized_difference | SDs |  |  | 0.449 | .449 | 0.13 |  | p. 12 ✓ “0.02” | p. 8 ✓ “In contrast, participants interacting with the suggestion-mode LLM (H1b: 𝑡 (481) = 0.91, 𝑝 = .366, 𝑑 = 0.13) and the vanilla LLM (H1d: 𝑡 (481) = 0.13, 𝑝 = .449, 𝑑 = 0.02) did not produce significantly higher quality ideas compared to the control condition without support.” |
| est_v_vs_c_qual_rob | robustness | Table 14, panel Idea quality, col 𝑟, row H1d V Vanilla > C Control | Kruskal-Wallis test with Dunn's post hoc |  | 2.68 |  |  |  |  |  | 0.02 | 0.02 | other | r |  |  | 0.415 | .415 | 0.21 |  | p. 25 ✓ “0.02” |  |

*Why est_v_vs_c_qual_main is the main estimate:* Main hypothesis test reported in text

### est_q_vs_m_div — In Alternative Uses Test (AUT), Question-mode versus Model-led LLM on idea diversity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_q_vs_m_div_desc | supporting | Table 2, col Idea diversity Mean, row Q Question Mode | Unadjusted descriptive means | 101 | 0.309 | 0.059 | 96 | 0.379 | 0.079 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “0.379” |  |
| est_q_vs_m_div_main | main | Table 3, panel Idea diversity, col 𝑑, row H2a Q Question-mode > M Model-led | Cohen's d effect size |  | 0.309 |  |  |  |  |  | 0.76 | 0.76 | standardized_difference | SDs |  |  | 0.001 | < .001*** | 5.33 |  | p. 12 ✓ “0.76” | p. 8 ✓ “As expected, participants using the question-mode LLM showed significantly higher diversity compared to the model-led LLM (H2a: 𝑡 (481) = 5.33, 𝑝 < .001, 𝑑 = 0.76).” |
| est_q_vs_m_div_rob_param | robustness | Table 15, panel Idea diversity, col Parametric test 𝑑, row H2a Q Question-mode > M Model-led | Linear mixed model with logit transformed values |  | 0.309 |  |  |  |  |  | 0.74 | 0.74 | standardized_difference | SDs |  |  | 0.001 | < .001*** | 5.20 |  | p. 25 ✓ “0.74” |  |
| est_q_vs_m_div_rob_dunn | robustness | Table 15, panel Idea diversity, col Dunn’s test 𝑟, row H2a Q Question-mode > M Model-led | Kruskal-Wallis test with Dunn's post hoc |  | 0.309 |  |  |  |  |  | 0.41 | 0.41 | other | r |  |  | 0.001 | < .001*** | 5.72 |  | p. 25 ✓ “0.41” |  |

*Why est_q_vs_m_div_main is the main estimate:* Main hypothesis test reported in text

### est_q_vs_v_div — In Alternative Uses Test (AUT), Question-mode versus Vanilla LLM on idea diversity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_q_vs_v_div_desc | supporting | Table 2, col Idea diversity Mean, row Q Question Mode | Unadjusted descriptive means | 95 | 0.378 | 0.103 | 96 | 0.379 | 0.079 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “0.379” |  |
| est_q_vs_v_div_main | main | Table 3, panel Idea diversity, col 𝑑, row H2b Q Question-mode > V Vanilla | Cohen's d effect size |  | 0.378 |  |  |  |  |  | 0.003 | 0.003 | standardized_difference | SDs |  |  | 0.984 | .984 | 0.02 |  | p. 12 ✓ “0.003” | p. 8 ✓ “However, no significant differences in diversity were found between participants using the question-mode LLM and the vanilla LLM (H2b: 𝑡 (481) = 0.02, 𝑝 = .983, 𝑑 = 0.003).” |
| est_q_vs_v_div_rob_param | robustness | Table 15, panel Idea diversity, col Parametric test 𝑑, row H2b Q Question-mode > V Vanilla | Linear mixed model with logit transformed values |  | 0.378 |  |  |  |  |  | 0.04 | 0.04 | standardized_difference | SDs |  |  | 0.791 | .791 | 0.27 |  | p. 25 ✓ “0.04” |  |
| est_q_vs_v_div_rob_dunn | robustness | Table 15, panel Idea diversity, col Dunn’s test 𝑟, row H2b Q Question-mode > V Vanilla | Kruskal-Wallis test with Dunn's post hoc |  | 0.378 |  |  |  |  |  | 0.01 | 0.01 | other | r |  |  | 0.444 | .444 | 0.14 |  | p. 25 ✓ “0.01” |  |

*Why est_q_vs_v_div_main is the main estimate:* Main hypothesis test reported in text

### est_s_vs_m_div — In Alternative Uses Test (AUT), Suggestion-mode versus Model-led LLM on idea diversity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s_vs_m_div_desc | supporting | Table 2, col Idea diversity Mean, row S Suggestion Mode | Unadjusted descriptive means | 101 | 0.309 | 0.059 | 95 | 0.333 | 0.104 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “0.333” |  |
| est_s_vs_m_div_main | main | Table 3, panel Idea diversity, col 𝑑, row H3a S Suggestion-mode > M Model-led | Cohen's d effect size |  | 0.309 |  |  |  |  |  | 0.27 | 0.27 | standardized_difference | SDs |  |  | 0.093 | .093 | 1.87 |  | p. 12 ✓ “0.27” | p. 8 ✓ “Contrary to expectations, the suggestion-mode did not enhance idea diversity, as it showed no significant advantage over either the model-led (H3a: 𝑡 (481) = 1.87, 𝑝 = .093, 𝑑 = 0.29) or the vanilla LLM (H3b: 𝑡 (481) = −3.37, 𝑝 = .999, 𝑑 = −0.49).” |
| est_s_vs_m_div_rob_param | robustness | Table 15, panel Idea diversity, col Parametric test 𝑑, row H3a S Suggestion-mode > M Model-led | Linear mixed model with logit transformed values |  | 0.309 |  |  |  |  |  | 0.21 | 0.21 | standardized_difference | SDs |  |  | 0.223 | .223 | 1.45 |  | p. 25 ✓ “0.21” |  |
| est_s_vs_m_div_rob_dunn | robustness | Table 15, panel Idea diversity, col Dunn’s test 𝑟, row H3a S Suggestion-mode > M Model-led | Kruskal-Wallis test with Dunn's post hoc |  | 0.309 |  |  |  |  |  | 0.17 | 0.17 | other | r |  |  | 0.008 | .008** | 2.40 |  | p. 25 ✓ “0.17” |  |

*Why est_s_vs_m_div_main is the main estimate:* Main hypothesis test reported in text

### est_s_vs_v_div — In Alternative Uses Test (AUT), Suggestion-mode versus Vanilla LLM on idea diversity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s_vs_v_div_desc | supporting | Table 2, col Idea diversity Mean, row S Suggestion Mode | Unadjusted descriptive means | 95 | 0.378 | 0.103 | 95 | 0.333 | 0.104 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “0.333” |  |
| est_s_vs_v_div_main | main | Table 3, panel Idea diversity, col 𝑑, row H3b S Suggestion-mode > V Vanilla | Cohen's d effect size |  | 0.378 |  |  |  |  |  | −0.49 | -0.49 | standardized_difference | SDs |  |  | 0.999 | .999 | −3.37 |  | p. 12 ✓ “−0.49” | p. 8 ✓ “Contrary to expectations, the suggestion-mode did not enhance idea diversity, as it showed no significant advantage over either the model-led (H3a: 𝑡 (481) = 1.87, 𝑝 = .093, 𝑑 = 0.29) or the vanilla LLM (H3b: 𝑡 (481) = −3.37, 𝑝 = .999, 𝑑 = −0.49).” |
| est_s_vs_v_div_rob_param | robustness | Table 15, panel Idea diversity, col Parametric test 𝑑, row H3b S Suggestion-mode > V Vanilla | Linear mixed model with logit transformed values |  | 0.378 |  |  |  |  |  | −0.49 | -0.49 | standardized_difference | SDs |  |  | 0.999 | .999 | −3.42 |  | p. 25 ✓ “−0.49” |  |
| est_s_vs_v_div_rob_dunn | robustness | Table 15, panel Idea diversity, col Dunn’s test 𝑟, row H3b S Suggestion-mode > V Vanilla | Kruskal-Wallis test with Dunn's post hoc |  | 0.378 |  |  |  |  |  | −0.23 | -0.23 | other | r |  |  | 0.999 | .999 | −3.11 |  | p. 25 ✓ “−0.23” |  |

*Why est_s_vs_v_div_main is the main estimate:* Main hypothesis test reported in text

### est_q_vs_m_own — In Alternative Uses Test (AUT), Question-mode versus Model-led LLM on perceived idea ownership

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_q_vs_m_own_desc | supporting | Table 2, col Perceived Ownership Mean, row Q Question Mode | Unadjusted descriptive means | 101 | 5.03 | 1.24 | 96 | 5.71 | 1.08 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “5.71” |  |
| est_q_vs_m_own_main | main | Table 3, panel Perceived idea ownership, col 𝑑, row H4a Q Question-mode > M Model-led | Cohen's d effect size |  | 5.03 |  |  |  |  |  | 0.57 | 0.57 | standardized_difference | SDs |  |  | 0.001 | < .001*** | 3.97 |  | p. 12 ✓ “0.57” | p. 8 ✓ “Participants using the question-mode LLM showed significantly higher perceived idea ownership than those interacting with a model-led LLM (H4a: 𝑡 (481) = 3.97, 𝑝 < .001, 𝑑 = 0.57) and than those using a vanilla LLM (H4b: 𝑡 (481) = 4.15, 𝑝 < .001, 𝑑 = 0.60).” |
| est_q_vs_m_own_rob | robustness | Table 16, panel Perceived idea ownership, col 𝑟, row H4a Q Question-mode > M Model-led | Kruskal-Wallis test with Dunn's post hoc |  | 5.03 |  |  |  |  |  | 0.28 | 0.28 | other | r |  |  | 0.001 | < .001*** | 3.88 |  | p. 25 ✓ “0.28” |  |

*Why est_q_vs_m_own_main is the main estimate:* Main hypothesis test reported in text

### est_q_vs_v_own — In Alternative Uses Test (AUT), Question-mode versus Vanilla LLM on perceived idea ownership

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_q_vs_v_own_desc | supporting | Table 2, col Perceived Ownership Mean, row Q Question Mode | Unadjusted descriptive means | 95 | 4.99 | 1.48 | 96 | 5.71 | 1.08 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “5.71” |  |
| est_q_vs_v_own_main | main | Table 3, panel Perceived idea ownership, col 𝑑, row H4b Q Question-mode > V Vanilla | Cohen's d effect size |  | 4.99 |  |  |  |  |  | 0.60 | 0.6 | standardized_difference | SDs |  |  | 0.001 | < .001*** | 4.15 |  | p. 12 ✓ “0.60” | p. 8 ✓ “Participants using the question-mode LLM showed significantly higher perceived idea ownership than those interacting with a model-led LLM (H4a: 𝑡 (481) = 3.97, 𝑝 < .001, 𝑑 = 0.57) and than those using a vanilla LLM (H4b: 𝑡 (481) = 4.15, 𝑝 < .001, 𝑑 = 0.60).” |
| est_q_vs_v_own_rob | robustness | Table 16, panel Perceived idea ownership, col 𝑟, row H4b Q Question-mode > V Vanilla | Kruskal-Wallis test with Dunn's post hoc |  | 4.99 |  |  |  |  |  | 0.25 | 0.25 | other | r |  |  | 0.001 | < .001*** | 3.42 |  | p. 25 ✓ “0.25” |  |

*Why est_q_vs_v_own_main is the main estimate:* Main hypothesis test reported in text

### est_s_vs_m_own — In Alternative Uses Test (AUT), Suggestion-mode versus Model-led LLM on perceived idea ownership

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s_vs_m_own_desc | supporting | Table 2, col Perceived Ownership Mean, row S Suggestion Mode | Unadjusted descriptive means | 101 | 5.03 | 1.24 | 95 | 5.24 | 1.14 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “5.24” |  |
| est_s_vs_m_own_main | main | Table 3, panel Perceived idea ownership, col 𝑑, row H5a S Suggestion-mode > M Model-led | Cohen's d effect size |  | 5.03 |  |  |  |  |  | 0.18 | 0.18 | standardized_difference | SDs |  |  | 0.151 | .151 | 1.22 |  | p. 12 ✓ “0.18” | p. 8 ✓ “Participants using the suggestion-mode LLM did not differ significantly from the model-led LLM (H5a: 𝑡 (481) = 1.22, 𝑝 = .151, 𝑑 = 0.18) or from the vanilla LLM (H5b: 𝑡 (481) = 1.44, 𝑝 = .151, 𝑑 = 0.21).” |
| est_s_vs_m_own_rob | robustness | Table 16, panel Perceived idea ownership, col 𝑟, row H5a S Suggestion-mode > M Model-led | Kruskal-Wallis test with Dunn's post hoc |  | 5.03 |  |  |  |  |  | 0.07 | 0.07 | other | r |  |  | 0.177 | .177 | 0.93 |  | p. 25 ✓ “0.07” |  |

*Why est_s_vs_m_own_main is the main estimate:* Main hypothesis test reported in text

### est_s_vs_v_own — In Alternative Uses Test (AUT), Suggestion-mode versus Vanilla LLM on perceived idea ownership

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s_vs_v_own_desc | supporting | Table 2, col Perceived Ownership Mean, row S Suggestion Mode | Unadjusted descriptive means | 95 | 4.99 | 1.48 | 95 | 5.24 | 1.14 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “5.24” |  |
| est_s_vs_v_own_main | main | Table 3, panel Perceived idea ownership, col 𝑑, row H5b S Suggestion-mode > V Vanilla | Cohen's d effect size |  | 4.99 |  |  |  |  |  | 0.21 | 0.21 | standardized_difference | SDs |  |  | 0.151 | .151 | 1.44 |  | p. 12 ✓ “0.21” | p. 8 ✓ “Participants using the suggestion-mode LLM did not differ significantly from the model-led LLM (H5a: 𝑡 (481) = 1.22, 𝑝 = .151, 𝑑 = 0.18) or from the vanilla LLM (H5b: 𝑡 (481) = 1.44, 𝑝 = .151, 𝑑 = 0.21).” |
| est_s_vs_v_own_rob | robustness | Table 16, panel Perceived idea ownership, col 𝑟, row H5b S Suggestion-mode > V Vanilla | Kruskal-Wallis test with Dunn's post hoc |  | 4.99 |  |  |  |  |  | 0.04 | 0.04 | other | r |  |  | 0.301 | .301 | 0.52 |  | p. 25 ✓ “0.04” |  |

*Why est_s_vs_v_own_main is the main estimate:* Main hypothesis test reported in text

### est_m_vs_q_wl — In Alternative Uses Test (AUT), Model-led LLM versus Question-mode on perceived cognitive workload

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_m_vs_q_wl_desc | supporting | Table 2, col Perceived Cognitive load Mean, row M Model-Led | Unadjusted descriptive means | 96 | 60.0 | 22.02 | 101 | 40.94 | 21.89 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “40.94” |  |
| est_m_vs_q_wl_raw | main | Table 10, col Estimate, row M Model-led vs. Q Question-mode | Contrast of estimated marginal means |  | 60.0 |  |  |  |  |  | 19.06 | 19.06 | mean_difference | scale points | 3.16 | [12.86, 25.3] | 0.0001 | <.0001*** | 6.04 |  | p. 23 ✓ “19.06” |  |
| est_m_vs_q_wl_d | supporting | Table 10, col Cohen’s 𝑑, row M Model-led vs. Q Question-mode | Cohen's d effect size from contrast |  | 60.0 |  |  |  |  |  | 0.86 | 0.86 | standardized_difference | SDs |  |  |  |  |  |  | p. 23 ✓ “0.86” | p. 8 ✓ “Results showed that participants using the question-mode perceived significantly higher cognitive workload than participants using the model-led LLM (𝑡 (481) = 6.04, 𝑝 < .001, 𝑑 = 0.86) or the vanilla LLM (𝑡 (481) = 3.13, 𝑝 = .004, 𝑑 = 0.45).” |

*Why est_m_vs_q_wl_raw is the main estimate:* Raw mean difference presented in table

### est_m_vs_v_wl — In Alternative Uses Test (AUT), Model-led LLM versus Vanilla LLM on perceived cognitive workload

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_m_vs_v_wl_desc | supporting | Table 2, col Perceived Cognitive load Mean, row M Model-Led | Unadjusted descriptive means | 95 | 49.97 | 22.88 | 101 | 40.94 | 21.89 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “40.94” |  |
| est_m_vs_v_wl_raw | main | Table 10, col Estimate, row M Model-led vs. V Vanilla | Contrast of estimated marginal means |  | 49.97 |  |  |  |  |  | 10.03 | 10.03 | mean_difference | scale points | 3.21 | [3.73, 16.3] | 0.0037 | 0.0037** | 3.13 |  | p. 23 ✓ “10.03” |  |
| est_m_vs_v_wl_d | supporting | Table 10, col Cohen’s 𝑑, row M Model-led vs. V Vanilla | Cohen's d effect size from contrast |  | 49.97 |  |  |  |  |  | 0.45 | 0.45 | standardized_difference | SDs |  |  |  |  |  |  | p. 23 ✓ “0.45” | p. 8 ✓ “Results showed that participants using the question-mode perceived significantly higher cognitive workload than participants using the model-led LLM (𝑡 (481) = 6.04, 𝑝 < .001, 𝑑 = 0.86) or the vanilla LLM (𝑡 (481) = 3.13, 𝑝 = .004, 𝑑 = 0.45).” |

*Why est_m_vs_v_wl_raw is the main estimate:* Raw mean difference presented in table

### est_s_vs_q_wl — In Alternative Uses Test (AUT), Suggestion-mode versus Question-mode on perceived cognitive workload

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s_vs_q_wl_desc | supporting | Table 2, col Perceived Cognitive load Mean, row S Suggestion Mode | Unadjusted descriptive means | 96 | 60.0 | 22.02 | 95 | 58.26 | 22.18 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “58.26” |  |
| est_s_vs_q_wl_raw | main | Table 10, col Estimate, row S Suggestion-mode vs. Q Question-mode | Contrast of estimated marginal means |  | 60.0 |  |  |  |  |  | 17.32 | 17.32 | mean_difference | scale points | 3.17 | [11.1, 23.5] | 0.0001 | <.0001*** | 5.47 |  | p. 23 ✓ “17.32” |  |
| est_s_vs_q_wl_d | supporting | Table 10, col Cohen’s 𝑑, row S Suggestion-mode vs. Q Question-mode | Cohen's d effect size from contrast |  | 60.0 |  |  |  |  |  | 0.78 | 0.78 | standardized_difference | SDs |  |  |  |  |  |  | p. 23 ✓ “0.78” | p. 8 ✓ “A similar pattern emerged for the suggestion-mode condition, which also yielded significantly higher workload compared to both model-led (𝑡 (481) = 5.47, 𝑝 < .001, 𝑑 = 0.78) and vanilla LLM (𝑡 (481) = 2.58, 𝑝 = .010, 𝑑 = 0.37).” |

*Why est_s_vs_q_wl_raw is the main estimate:* Raw mean difference presented in table

### est_s_vs_v_wl — In Alternative Uses Test (AUT), Suggestion-mode versus Vanilla LLM on perceived cognitive workload

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s_vs_v_wl_desc | supporting | Table 2, col Perceived Cognitive load Mean, row S Suggestion Mode | Unadjusted descriptive means | 95 | 49.97 | 22.88 | 95 | 58.26 | 22.18 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “58.26” |  |
| est_s_vs_v_wl_raw | main | Table 10, col Estimate, row S Suggestion-mode vs. V Vanilla | Contrast of estimated marginal means |  | 49.97 |  |  |  |  |  | 8.29 | 8.29 | mean_difference | scale points | 3.21 | [1.97, 14.6] | 0.0102 | 0.0102* | 2.58 |  | p. 23 ✓ “8.29” |  |
| est_s_vs_v_wl_d | supporting | Table 10, col Cohen’s 𝑑, row S Suggestion-mode vs. V Vanilla | Cohen's d effect size from contrast |  | 49.97 |  |  |  |  |  | 0.37 | 0.37 | standardized_difference | SDs |  |  |  |  |  |  | p. 23 ✓ “0.37” | p. 8 ✓ “A similar pattern emerged for the suggestion-mode condition, which also yielded significantly higher workload compared to both model-led (𝑡 (481) = 5.47, 𝑝 < .001, 𝑑 = 0.78) and vanilla LLM (𝑡 (481) = 2.58, 𝑝 = .010, 𝑑 = 0.37).” |

*Why est_s_vs_v_wl_raw is the main estimate:* Raw mean difference presented in table

### est_q_pre_post — In Alternative Uses Test (AUT), Question-mode versus Initial ideas on idea diversity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_q_pre_post_main | main | Table 13, col Change, row Question-mode | Estimated mean change scores (Refined-Initial) derived from linear mixed-effects model |  |  |  |  |  |  |  | 0.067 | 0.067 | mean_difference | score points | 0.009 | [0.049, 0.086] | 0.001 | <.001*** | 7.20 |  | p. 24 ✓ “0.067” | p. 9 ✓ “diversity significantly increased for the question-mode (Δ = 0.07, 95% CI [0.05, 0.09], 𝑡 (295) = 7.20, 𝑝 < .001).” |

*Why est_q_pre_post_main is the main estimate:* Main table comparing within-subject changes across groups

### est_m_pre_post — In Alternative Uses Test (AUT), Model-led LLM versus Initial ideas on idea diversity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_m_pre_post_main | main | Table 13, col Change, row Model-Led | Estimated mean change scores (Refined-Initial) derived from linear mixed-effects model |  |  |  |  |  |  |  | -0.089 | -0.089 | mean_difference | score points | 0.009 | [-0.107, -0.071] | 0.001 | <.001*** | –9.80 |  | p. 24 ✓ “-0.089” | p. 9 ✓ “Whereas for the model-led (Δ = −0.09, 95% CI [−0.11, −0.07], 𝑡 (295) = −9.80, 𝑝 < .001) and suggestion-mode condition (Δ = −0.03, 95% CI [−0.04, −0.01], 𝑡 (295) = −2.67, 𝑝 = .006), diversity decreased significantly” |

*Why est_m_pre_post_main is the main estimate:* Main table comparing within-subject changes across groups

### est_s_pre_post — In Alternative Uses Test (AUT), Suggestion-mode versus Initial ideas on idea diversity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s_pre_post_main | main | Table 13, col Change, row Suggestion-mode | Within-subject change (Refined - Initial) |  |  |  |  |  |  |  | -0.026 | -0.026 | mean_difference | diversity score | 0.009 | [-0.045, -0.008] | 0.006 | .006** | –2.78 |  | p. 24 ✓ “Suggestion-mode \| -0.026 \| 0.009 \| –2.78 \| .006** \| [–0.045, –0.008]” | p. 9 ✓ “Whereas for the model-led (Δ = −0.09, 95% CI [−0.11, −0.07], 𝑡 (295) = −9.80, 𝑝 < .001) and suggestion-mode condition (Δ = −0.03, 95% CI [−0.04, −0.01], 𝑡 (295) = −2.67, 𝑝 = .006), diversity decreased significantly...” |

*Why est_s_pre_post_main is the main estimate:* Main text table reporting within-subject changes in idea diversity.

### est_q_vs_c_qual_t2 — In Product ideation, Question-mode (Study 2) versus Control (Study 2) on idea quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_q_vs_c_qual_t2_main | main | Table 4, panel Idea quality, col 𝑑, row H1a | Ordinal mixed model (Cohen's d) |  |  |  |  |  |  |  | 0.49 | 0.49 | standardized_difference | SDs |  |  | 0.001 | < .001*** | 5.59 |  | p. 12 ✓ “H1a \| Q Question-mode > C Control \| 5.59 \| < .001*** \| 0.49 \| ✓” | p. 13 ✓ “As in the initial study, participants interacting with a question-mode (H1a: 𝑧 = 5.59, 𝑝 < .001, 𝑑 = 0.49) and model-led (one-shot) interaction mode (H1c: 𝑧 = 6.38, 𝑝 < .001, 𝑑 = 0.50) produced an idea with higher rated idea quality compared to participants without LLM support.” |
| est_q_vs_c_qual_t2_rob | robustness | Table 17, panel Idea quality, col Estimate, row H1a | Ordinal mixed model (log-odds scale) |  |  |  |  |  |  |  | 0.86 | 0.86 | regression_coefficient | log-odds | 0.16 |  | 0.001 | < .001*** | 5.55 |  | p. 26 ✓ “H1a \| Q Question-mode > C Control \| 0.86 \| 0.16 \| 5.55 \| < .001***” |  |

*Why est_q_vs_c_qual_t2_main is the main estimate:* Main text table reporting hypothesis test results for Study 2.

### est_s_vs_c_qual_t2 — In Product ideation, Suggestion-mode (Study 2) versus Control (Study 2) on idea quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s_vs_c_qual_t2_main | main | Table 4, panel Idea quality, col 𝑑, row H1b | Ordinal mixed model (Cohen's d) |  |  |  |  |  |  |  | 0.04 | 0.04 | standardized_difference | SDs |  |  | 0.684 | .684 | 0.41 |  | p. 12 ✓ “H1b \| S Suggestion-mode > C Control \| 0.41 \| .684 \| 0.04 \| ✗” |  |
| est_s_vs_c_qual_t2_rob | robustness | Table 17, panel Idea quality, col Estimate, row H1b | Ordinal mixed model (log-odds scale) |  |  |  |  |  |  |  | 0.02 | 0.02 | regression_coefficient | log-odds | 0.15 |  | 0.899 | .899 | 0.13 |  | p. 26 ✓ “H1b \| S Suggestion-mode > C Control \| 0.02 \| 0.15 \| 0.13 \| .899” |  |

*Why est_s_vs_c_qual_t2_main is the main estimate:* Main text table reporting hypothesis test results for Study 2.

### est_m1_vs_c_qual_t2 — In Product ideation, Model-led one-shot versus Control (Study 2) on idea quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_m1_vs_c_qual_t2_main | main | Table 4, panel Idea quality, col 𝑑, row H1c | Ordinal mixed model (Cohen's d) |  |  |  |  |  |  |  | 0.50 | 0.5 | standardized_difference | SDs |  |  | 0.001 | < .001*** | 6.38 |  | p. 12 ✓ “H1c \| M M-led (1-shot) > C Control \| 6.38 \| < .001*** \| 0.50 \| ✓” | p. 13 ✓ “As in the initial study, participants interacting with a question-mode (H1a: 𝑧 = 5.59, 𝑝 < .001, 𝑑 = 0.49) and model-led (one-shot) interaction mode (H1c: 𝑧 = 6.38, 𝑝 < .001, 𝑑 = 0.50) produced an idea with higher rated idea quality compared to participants without LLM support.” |
| est_m1_vs_c_qual_t2_rob | robustness | Table 17, panel Idea quality, col Estimate, row H1c | Ordinal mixed model (log-odds scale) |  |  |  |  |  |  |  | 0.87 | 0.87 | regression_coefficient | log-odds | 0.14 |  | 0.001 | < .001*** | 6.21 |  | p. 26 ✓ “H1c \| M M-led (1-shot) > C Control \| 0.87 \| 0.14 \| 6.21 \| < .001***” |  |

*Why est_m1_vs_c_qual_t2_main is the main estimate:* Main text table reporting hypothesis test results for Study 2.

### est_mi_vs_c_qual_t2 — In Product ideation, Model-led iterative versus Control (Study 2) on idea quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_mi_vs_c_qual_t2_main | main | Table 4, panel Idea quality, col 𝑑, row H1d | Ordinal mixed model (Cohen's d) |  |  |  |  |  |  |  | 0.39 | 0.39 | standardized_difference | SDs |  |  | 0.001 | < .001*** | 4.48 |  | p. 12 ✓ “H1d \| M-I M-led (iter.) > C Control \| 4.48 \| < .001*** \| 0.39 \| ✓” | p. 13 ✓ “Participants in the added model-led condition with an iterative approach also produced ideas with higher quality compared to participants in the control condition (H1d: 𝑧 = 4.48, 𝑝 < .001, 𝑑 = 0.39), though the effect size was slightly smaller compared to the model-led one-shot condition.” |
| est_mi_vs_c_qual_t2_rob | robustness | Table 17, panel Idea quality, col Estimate, row H1d | Ordinal mixed model (log-odds scale) |  |  |  |  |  |  |  | 0.68 | 0.68 | regression_coefficient | log-odds | 0.15 |  | 0.001 | < .001*** | 4.38 |  | p. 26 ✓ “H1d \| M-I M-led (iter.) > C Control \| 0.68 \| 0.15 \| 4.38 \| < .001***” |  |

*Why est_mi_vs_c_qual_t2_main is the main estimate:* Main text table reporting hypothesis test results for Study 2.

### est_v_vs_c_qual_t2 — In Product ideation, Vanilla LLM (Study 2) versus Control (Study 2) on idea quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_v_vs_c_qual_t2_main | main | Table 4, panel Idea quality, col 𝑑, row H1e | Ordinal mixed model (Cohen's d) |  |  |  |  |  |  |  | −0.08 | -0.08 | standardized_difference | SDs |  |  | 0.826 | .826 | −0.94 |  | p. 12 ✓ “H1e \| V Vanilla > C Control \| −0.94 \| .826 \| −0.08 \| ✗” |  |
| est_v_vs_c_qual_t2_rob | robustness | Table 17, panel Idea quality, col Estimate, row H1e | Ordinal mixed model (log-odds scale) |  |  |  |  |  |  |  | −0.17 | -0.17 | regression_coefficient | log-odds | 0.16 |  | 0.899 | .899 | −1.09 |  | p. 26 ✓ “H1e \| V Vanilla > C Control \| −0.17 \| 0.16 \| −1.09 \| .899” |  |

*Why est_v_vs_c_qual_t2_main is the main estimate:* Main text table reporting hypothesis test results for Study 2.

### est_q_vs_m1_div_t2 — In Product ideation, Question-mode (Study 2) versus Model-led one-shot on idea diversity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_q_vs_m1_div_t2_main | main | Table 4, panel Idea diversity, col 𝑑, row H2a | Linear model (Cohen's d) |  |  |  |  |  |  |  | 0.39 | 0.39 | standardized_difference | SDs |  |  | 0.006 | .006** | 3.01 (634) |  | p. 12 ✓ “H2a \| Q Question-mode > M M-led (1-shot) \| 3.01 (634) \| .006** \| 0.39 \| ✓” | p. 13 ✓ “For idea diversity, participants in the question-mode condition again produced ideas with higher diversity compared to participants in the model-led (one-shot) condition (H2a: 𝑡 (634) = 3.01, 𝑝 = .006, 𝑑 = 0.39).” |
| est_q_vs_m1_div_t2_rob1 | robustness | Table 18, panel Idea diversity, col Parametric test 𝑑, row H2a | Parametric linear mixed model (logit-transformed) |  |  |  |  |  |  |  | 0.44 | 0.44 | standardized_difference | SDs |  |  | 0.002 | .002** | 3.34 (634) |  | p. 26 ✓ “H2a \| Q Question-mode > M M-led (1-shot) \| 3.34 (634) \| .002** \| 0.44 \| 3.28 \| .001** \| .004** \| 0.21” |  |
| est_q_vs_m1_div_t2_rob2 | robustness | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H2a | Non-parametric Dunn's test |  |  |  |  |  |  |  | 0.21 | 0.21 | other | r |  |  | 0.001 | .001** | 3.28 |  | p. 26 ✓ “H2a \| Q Question-mode > M M-led (1-shot) \| 3.34 (634) \| .002** \| 0.44 \| 3.28 \| .001** \| .004** \| 0.21” |  |

*Why est_q_vs_m1_div_t2_main is the main estimate:* Main text table reporting hypothesis test results for Study 2.

### est_q_vs_mi_div_t2 — In Product ideation, Question-mode (Study 2) versus Model-led iterative on idea diversity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_q_vs_mi_div_t2_main | main | Table 4, panel Idea diversity, col 𝑑, row H2b | Linear model (Cohen's d) |  |  |  |  |  |  |  | 0.14 | 0.14 | standardized_difference | SDs |  |  | 0.4 | .400 | 1.01 (634) |  | p. 12 ✓ “H2b \| Q Question-mode > M-I M-led (iter.) \| 1.01 (634) \| .400 \| 0.14 \| ✗” | p. 13 ✓ “Contrary to our expectations, participants interacting with the question-mode did not produce ideas with higher diversity compared to participants in the iterative model-led condition (H2b: 𝑡 (634) = 1.01, 𝑝 = .400 , 𝑑 = 0.14).” |
| est_q_vs_mi_div_t2_rob1 | robustness | Table 18, panel Idea diversity, col Parametric test 𝑑, row H2b | Parametric linear mixed model (logit-transformed) |  |  |  |  |  |  |  | 0.16 | 0.16 | standardized_difference | SDs |  |  | 0.396 | .396 | 1.11 (634) |  | p. 26 ✓ “H2b \| Q Question-mode > M-I M-led (iter.) \| 1.11 (634) \| .396 \| 0.16 \| 0.95 \| .171 \| .218 \| 0.07” |  |
| est_q_vs_mi_div_t2_rob2 | robustness | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H2b | Non-parametric Dunn's test |  |  |  |  |  |  |  | 0.07 | 0.07 | other | r |  |  | 0.171 | .171 | 0.95 |  | p. 26 ✓ “H2b \| Q Question-mode > M-I M-led (iter.) \| 1.11 (634) \| .396 \| 0.16 \| 0.95 \| .171 \| .218 \| 0.07” |  |

*Why est_q_vs_mi_div_t2_main is the main estimate:* Main text table reporting hypothesis test results for Study 2.

### est_q_vs_v_div_t2 — In Product ideation, Question-mode (Study 2) versus Vanilla LLM (Study 2) on idea diversity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_q_vs_v_div_t2_main | main | Table 4, panel Idea diversity, col 𝑑, row H2c | Linear model (Cohen's d) |  |  |  |  |  |  |  | −0.48 | -0.48 | standardized_difference | SDs |  |  | 0.999 | .999 | −3.35 (634) |  | p. 12 ✓ “H2c \| Q Question-mode > V Vanilla \| −3.35 (634) \| .999 \| −0.48 \| ✗” |  |
| est_q_vs_v_div_t2_rob1 | robustness | Table 18, panel Idea diversity, col Parametric test 𝑑, row H2c | Parametric linear mixed model (logit-transformed) |  |  |  |  |  |  |  | −0.47 | -0.47 | standardized_difference | SDs |  |  | 0.999 | .999 | −3.22 (634) |  | p. 26 ✓ “H2c \| Q Question-mode > V Vanilla \| −3.22 (634) \| .999 \| −0.47 \| −2.51 \| .994 \| .969 \| −0.18” |  |
| est_q_vs_v_div_t2_rob2 | robustness | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H2c | Non-parametric Dunn's test |  |  |  |  |  |  |  | −0.18 | -0.18 | other | r |  |  | 0.994 | .994 | −2.51 |  | p. 26 ✓ “H2c \| Q Question-mode > V Vanilla \| −3.22 (634) \| .999 \| −0.47 \| −2.51 \| .994 \| .969 \| −0.18” |  |

*Why est_q_vs_v_div_t2_main is the main estimate:* Main text table reporting hypothesis test results for Study 2.

### est_s_vs_m1_div_t2 — In Product ideation, Suggestion-mode (Study 2) versus Model-led one-shot on idea diversity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s_vs_m1_div_t2_main | main | Table 4, panel Idea diversity, col 𝑑, row H3a | Linear model (Cohen's d) |  |  |  |  |  |  |  | 1.04 | 1.04 | standardized_difference | SDs |  |  | 0.001 | < .001*** | 8.00 (634) |  | p. 12 ✓ “H3a \| S Suggestion-mode > M M-led (1-shot) \| 8.00 (634) \| < .001*** \| 1.04 \| ✓” | p. 13 ✓ “In contrast to the initial experiment, participants in the suggestion-mode also produced ideas with higher diversity compared to participants in both model-led conditions (H3a: 𝑡 (634) = 8.00, 𝑝 < .001, 𝑑 = 1.04 for one-shot; H3b: 𝑡 (634) = 5.54, 𝑝 < .001, 𝑑 = 0.79 for iterative).” |
| est_s_vs_m1_div_t2_rob1 | robustness | Table 18, panel Idea diversity, col Parametric test 𝑑, row H3a | Parametric linear mixed model (logit-transformed) |  |  |  |  |  |  |  | 1.06 | 1.06 | standardized_difference | SDs |  |  | 0.001 | < .001*** | 8.20 (634) |  | p. 26 ✓ “H3a \| S Suggestion-mode > M M-led (1-shot) \| 8.20 (634) \| < .001*** \| 1.06 \| 7.72 \| < .001*** \| < .001*** \| 0.49” |  |
| est_s_vs_m1_div_t2_rob2 | robustness | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H3a | Non-parametric Dunn's test |  |  |  |  |  |  |  | 0.49 | 0.49 | other | r |  |  | 0.001 | < .001*** | 7.72 |  | p. 26 ✓ “H3a \| S Suggestion-mode > M M-led (1-shot) \| 8.20 (634) \| < .001*** \| 1.06 \| 7.72 \| < .001*** \| < .001*** \| 0.49” |  |

*Why est_s_vs_m1_div_t2_main is the main estimate:* Main text table reporting hypothesis test results for Study 2.

### est_s_vs_mi_div_t2 — In Product ideation, Suggestion-mode (Study 2) versus Model-led iterative on idea diversity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s_vs_mi_div_t2_main | main | Table 4, panel Idea diversity, col 𝑑, row H3b | Linear model (Cohen's d) |  |  |  |  |  |  |  | 0.79 | 0.79 | standardized_difference | SDs |  |  | 0.001 | < .001*** | 5.54 (634) |  | p. 12 ✓ “H3b \| S Suggestion-mode > M-I M-led (iter.) \| 5.54 (634) \| < .001*** \| 0.79 \| ✓” | p. 13 ✓ “In contrast to the initial experiment, participants in the suggestion-mode also produced ideas with higher diversity compared to participants in both model-led conditions (H3a: 𝑡 (634) = 8.00, 𝑝 < .001, 𝑑 = 1.04 for one-shot; H3b: 𝑡 (634) = 5.54, 𝑝 < .001, 𝑑 = 0.79 for iterative).” |
| est_s_vs_mi_div_t2_rob1 | robustness | Table 18, panel Idea diversity, col Parametric test 𝑑, row H3b | Parametric linear mixed model (logit-transformed) |  |  |  |  |  |  |  | 0.78 | 0.78 | standardized_difference | SDs |  |  | 0.001 | < .001*** | 5.51 (634) |  | p. 26 ✓ “H3b \| S Suggestion-mode > M-I M-led (iter.) \| 5.51 (634) \| < .001*** \| 0.78 \| 4.97 \| < .001*** \| < .001*** \| 0.35” |  |
| est_s_vs_mi_div_t2_rob2 | robustness | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H3b | Non-parametric Dunn's test |  |  |  |  |  |  |  | 0.35 | 0.35 | other | r |  |  | 0.001 | < .001*** | 4.97 |  | p. 26 ✓ “H3b \| S Suggestion-mode > M-I M-led (iter.) \| 5.51 (634) \| < .001*** \| 0.78 \| 4.97 \| < .001*** \| < .001*** \| 0.35” |  |

*Why est_s_vs_mi_div_t2_main is the main estimate:* Main text table reporting hypothesis test results for Study 2.

### est_s_vs_v_div_t2 — In Product ideation, Suggestion-mode (Study 2) versus Vanilla LLM (Study 2) on idea diversity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s_vs_v_div_t2_main | main | Table 4, panel Idea diversity, col 𝑑, row H3c | Linear model (Cohen's d) |  |  |  |  |  |  |  | 0.16 | 0.16 | standardized_difference | SDs |  |  | 0.4 | .400 | 1.11 (634) |  | p. 12 ✓ “H3c \| S Suggestion-mode > V Vanilla \| 1.11 (634) \| .400 \| 0.16 \| ✗” |  |
| est_s_vs_v_div_t2_rob1 | robustness | Table 18, panel Idea diversity, col Parametric test 𝑑, row H3c | Parametric linear mixed model (logit-transformed) |  |  |  |  |  |  |  | 0.16 | 0.16 | standardized_difference | SDs |  |  | 0.396 | .396 | 1.12 (634) |  | p. 26 ✓ “H3c \| S Suggestion-mode > V Vanilla \| 1.12 (634) \| .396 \| 0.16 \| 1.46 \| .073 \| .218 \| 0.10” |  |
| est_s_vs_v_div_t2_rob2 | robustness | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H3c | Non-parametric Dunn's test |  |  |  |  |  |  |  | 0.10 | 0.1 | other | r |  |  | 0.073 | .073 | 1.46 |  | p. 26 ✓ “H3c \| S Suggestion-mode > V Vanilla \| 1.12 (634) \| .396 \| 0.16 \| 1.46 \| .073 \| .218 \| 0.10” |  |

*Why est_s_vs_v_div_t2_main is the main estimate:* Main text table reporting hypothesis test results for Study 2.

### est_q_vs_m1_own_t2 — In Product ideation, Question-mode (Study 2) versus Model-led one-shot on perceived idea ownership

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_q_vs_m1_own_t2_main | main | Table 4, panel Perceived idea ownership, col 𝑑, row H4a | Linear model (Cohen's d) |  |  |  |  |  |  |  | 0.49 | 0.49 | standardized_difference | SDs |  |  | 0.001 | < .001*** | 3.76 (634) |  | p. 12 ✓ “H4a \| Q Question-mode > M M-led (1-shot) \| 3.76 (634) \| < .001*** \| 0.49 \| ✓” | p. 13 ✓ “Participants interacting with the question-mode LLM perceived higher ownership than those using both model-led one-shot (H4a: 𝑡 (634) = 3.76, 𝑝 < .001, 𝑑 = 0.49) and iterative (H4b: 𝑡 (634) = 9.32, 𝑝 < .001, 𝑑 = 1.33) approaches.” |
| est_q_vs_m1_own_t2_rob | robustness | Table 19, panel Perceived idea ownership, col 𝑟, row H3a | Non-parametric Dunn's test |  |  |  |  |  |  |  | 0.56 | 0.56 | other | r |  |  | 0.001 | < .001*** | 7.82 |  | p. 26 ✓ “H3a \| Q Question-mode > M M-led (1-shot) \| 7.82 \| < .001*** \| < .001*** \| 0.56” |  |

*Why est_q_vs_m1_own_t2_main is the main estimate:* Main text table reporting hypothesis test results for Study 2.

### est_q_vs_mi_own_t2 — In Product ideation, Question-mode (Study 2) versus Model-led iterative on perceived idea ownership

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_q_vs_mi_own_t2_main | main | Table 4, panel Perceived idea ownership, col 𝑑, row H4b | Linear model (Cohen's d) |  |  |  |  |  |  |  | 1.33 | 1.33 | standardized_difference | SDs |  |  | 0.001 | < .001*** | 9.32 (634) |  | p. 12 ✓ “H4b \| Q Question-mode > M-I M-led (iter.) \| 9.32 (634) \| < .001*** \| 1.33 \| ✓” | p. 13 ✓ “Participants interacting with the question-mode LLM perceived higher ownership than those using both model-led one-shot (H4a: 𝑡 (634) = 3.76, 𝑝 < .001, 𝑑 = 0.49) and iterative (H4b: 𝑡 (634) = 9.32, 𝑝 < .001, 𝑑 = 1.33) approaches.” |
| est_q_vs_mi_own_t2_rob | robustness | Table 19, panel Perceived idea ownership, col 𝑟, row H3b | Non-parametric Dunn's test |  |  |  |  |  |  |  | 0.22 | 0.22 | other | r |  |  | 0.001 | < .001*** | 3.52 |  | p. 26 ✓ “H3b \| Q Question-mode > M-I M-led (iter.) \| 3.52 \| < .001*** \| .001** \| 0.22” |  |

*Why est_q_vs_mi_own_t2_main is the main estimate:* Main text table reporting hypothesis test results for Study 2.

### est_q_vs_v_own_t2 — In Product ideation, Question-mode (Study 2) versus Vanilla LLM (Study 2) on perceived idea ownership

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_q_vs_v_own_t2_main | main | Table 4, panel Perceived idea ownership, col 𝑑, row H4c | Linear model (Cohen's d) |  |  |  |  |  |  |  | 1.00 | 1.0 | standardized_difference | SDs |  |  | 0.001 | < .001*** | 6.91 (634) |  | p. 12 ✓ “H4c \| Q Question-mode > V Vanilla \| 6.91 (634) \| < .001*** \| 1.00 \| ✓” |  |
| est_q_vs_v_own_t2_rob | robustness | Table 19, panel Perceived idea ownership, col 𝑟, row H3c | Non-parametric Dunn's test |  |  |  |  |  |  |  | 0.40 | 0.4 | other | r |  |  | 0.001 | < .001*** | 5.57 |  | p. 26 ✓ “H3c \| Q Question-mode > V Vanilla \| 5.57 \| < .001*** \| < .001*** \| 0.40” |  |

*Why est_q_vs_v_own_t2_main is the main estimate:* Main text table reporting hypothesis test results for Study 2.

### est_s_vs_m1_own_t2 — In Product ideation, Suggestion-mode (Study 2) versus Model-led one-shot on perceived idea ownership

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s_vs_m1_own_t2_main | main | Table 4, panel Perceived idea ownership, col 𝑑, row H5a | Linear model (Cohen's d) |  |  |  |  |  |  |  | 0.20 | 0.2 | standardized_difference | SDs |  |  | 0.058 | .058 | 1.58 (634) |  | p. 12 ✓ “H5a \| S Suggestion-mode > M M-led (1-shot) \| 1.58 (634) \| .058 \| 0.20 \| ✗” | p. 13 ✓ “Similarly, participants interacting with the suggestion-mode LLM showed higher ownership than those using the model-led iterative approach (H5b: 𝑡 (634) = 7.36, 𝑝 < .001, 𝑑 = 1.05), though the difference with the model-led one-shot approach was marginally non-significant (H5a: 𝑡 (634) = 1.58, 𝑝 = .058, 𝑑 = 0.20).” |
| est_s_vs_m1_own_t2_rob | robustness | Table 19, panel Perceived idea ownership, col 𝑟, row H4a | Non-parametric Dunn's test |  |  |  |  |  |  |  | 0.42 | 0.42 | other | r |  |  | 0.001 | < .001*** | 5.93 |  | p. 26 ✓ “H4a \| S Suggestion-mode > M M-led (1-shot) \| 5.93 \| < .001*** \| < .001*** \| 0.42” |  |

*Why est_s_vs_m1_own_t2_main is the main estimate:* Main text table reporting hypothesis test results for Study 2.

### est_s_vs_mi_own_t2 — In Product ideation, Suggestion-mode (Study 2) versus Model-led iterative on perceived idea ownership

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s_vs_mi_own_t2_main | main | Table 4, panel Perceived idea ownership, col 𝑑, row H5b | Linear model (Cohen's d) |  |  |  |  |  |  |  | 1.05 | 1.05 | standardized_difference | SDs |  |  | 0.001 | < .001*** | 7.36 (634) |  | p. 12 ✓ “H5b \| S Suggestion-mode > M-I M-led (iter.) \| 7.36 (634) \| < .001*** \| 1.05 \| ✓” | p. 13 ✓ “Similarly, participants interacting with the suggestion-mode LLM showed higher ownership than those using the model-led iterative approach (H5b: 𝑡 (634) = 7.36, 𝑝 < .001, 𝑑 = 1.05), though the difference with the model-led one-shot approach was marginally non-significant (H5a: 𝑡 (634) = 1.58, 𝑝 = .058, 𝑑 = 0.20).” |
| est_s_vs_mi_own_t2_rob | robustness | Table 19, panel Perceived idea ownership, col 𝑟, row H4b | Non-parametric Dunn's test |  |  |  |  |  |  |  | 0.09 | 0.09 | other | r |  |  | 0.076 | .076 | 1.43 |  | p. 26 ✓ “H4b \| S Suggestion-mode > M-I M-led (iter.) \| 1.43 \| .076 \| .076 \| 0.09” |  |

*Why est_s_vs_mi_own_t2_main is the main estimate:* Main text table reporting hypothesis test results for Study 2.

### est_s_vs_v_own_t2 — In Product ideation, Suggestion-mode (Study 2) versus Vanilla LLM (Study 2) on perceived idea ownership

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s_vs_v_own_t2_main | main | Table 4, panel Perceived idea ownership, col 𝑑, row H5c | Linear model (Cohen's d) |  |  |  |  |  |  |  | 0.71 | 0.71 | standardized_difference | SDs |  |  | 0.001 | < .001*** | 4.96 (634) |  | p. 12 ✓ “H5c \| S Suggestion-mode > V Vanilla \| 4.96 (634) \| < .001*** \| 0.71 \| ✓” |  |
| est_s_vs_v_own_t2_rob | robustness | Table 19, panel Perceived idea ownership, col 𝑟, row H4c | Non-parametric Dunn's test |  |  |  |  |  |  |  | 0.27 | 0.27 | other | r |  |  | 0.001 | < .001*** | 3.70 |  | p. 26 ✓ “H4c \| S Suggestion-mode > V Vanilla \| 3.70 \| < .001*** \| .001** \| 0.27” |  |

*Why est_s_vs_v_own_t2_main is the main estimate:* Main text table reporting hypothesis test results for Study 2.

### Effect estimates in the exhibits that belong to no estimand

- Table 12, row Model-Led × Time, column Estimate: Difference-in-differences of idea diversity between Model-Led and Question-Mode over time
- Table 12, row Suggestion-Mode × Time, column Estimate: Difference-in-differences of idea diversity between Suggestion-Mode and Question-Mode over time

*Pass c was asked in 2 request(s) of 18, 18 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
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
| preregistration_id | "https://aspredicted.org/nf5r-cmrt.pdf" (p. 5 ✓) |
| also_reported_in | null |
| incentivized | "not_stated" (p. 5 ✓) |
| focus_topic | "other" [proposed: creativity] (p. 3 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The paper includes two studies with similar tasks and slightly different AI configurations. The sample size reported reflects the largest single qualifying study (Study 2, N=640)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Alternative Uses Test (AUT)" |
| task_label | "thinking_creatively" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Participants engaged in an Alternative Uses Test (AUT) tailored to the automotive context." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "participants from the U.K. were recruited via the platform Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United Kingdom"] (p. 5 ✓) |
| n_arm | 99 (p. 12 ✓) |
| arm_description | "Generated and refined idea without any LLM support" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Model-led LLM" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "participants from the U.K. were recruited via the platform Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United Kingdom"] (p. 5 ✓) |
| n_arm | 101 (p. 12 ✓) |
| arm_description | "Model generated ideas via a one-shot prompt to enhance originality and usefulness" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "human_review" (p. 6 ✓) |
| ai_use_required | "required" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Question-mode" |
| is_baseline | true |
| control_type | "other_ai" (p. 7 ✓) |
| sample_population | "participants from the U.K. were recruited via the platform Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United Kingdom"] (p. 5 ✓) |
| n_arm | 96 (p. 12 ✓) |
| arm_description | "LLM generated three alternative ideas using analogical reasoning, then asked targeted questions to develop the selected idea" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "ai_review" (p. 7 ✓) |
| ai_use_required | "required" (p. 6 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Suggestion-mode" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "participants from the U.K. were recruited via the platform Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United Kingdom"] (p. 5 ✓) |
| n_arm | 95 (p. 12 ✓) |
| arm_description | "LLM generated three alternative ideas and three elaboration suggestions" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "ai_review" (p. 6 ✓) |
| ai_use_required | "required" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Vanilla LLM" |
| is_baseline | true |
| control_type | "other_ai" (p. 7 ✓) |
| sample_population | "participants from the U.K. were recruited via the platform Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United Kingdom"] (p. 5 ✓) |
| n_arm | 95 (p. 12 ✓) |
| arm_description | "LLM provided with no specific system prompt or intervention logic" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1 via the OpenAI API" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 6 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Initial ideas" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 6 ✓) |
| sample_population | "participants from the U.K. were recruited via the platform Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United Kingdom"] (p. 5 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Initial idea generation without LLM assistance" (p. 6 ✓) |
| arm_notes | "Represents the initial idea generation phase before LLM interaction." |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Product ideation" |
| task_label | "thinking_creatively" (p. 10 ✓) |
| soc_major_group | "13" (p. 10 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 11 ✗) |
| task_notes | "Replication study adapting the product ideation task from Girotra et al. (2023)." |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Control (Study 2)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 19 ✓) |
| sample_population | "participants recruited via Prolific" (p. 11 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | null (p. 19 ✓) |
| arm_description | "No AI assistance provided" (p. 19 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 13 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C8**

| field | value |
|---|---|
| arm_id | "C8" |
| arm_label | "Model-led one-shot" |
| is_baseline | true |
| control_type | "other_ai" (p. 20 ✓) |
| sample_population | "participants recruited via Prolific" (p. 11 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | null (p. 20 ✓) |
| arm_description | "Model rewrites initial idea via a one-shot prompt" (p. 20 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1" (p. 13 ✓) |
| ai_role | "human_review" (p. 13 ✓) |
| ai_use_required | "required" (p. 11 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

**Arm C9**

| field | value |
|---|---|
| arm_id | "C9" |
| arm_label | "Model-led iterative" |
| is_baseline | true |
| control_type | "other_ai" (p. 11 ✓) |
| sample_population | "participants recruited via Prolific" (p. 11 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Model provided suggestions in the exploration stage and elaboration stage automatically" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1" (p. 11 ✓) |
| ai_role | "ai_review" (p. 11 ✓) |
| ai_use_required | "required" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

**Arm C10**

| field | value |
|---|---|
| arm_id | "C10" |
| arm_label | "Question-mode (Study 2)" |
| is_baseline | true |
| control_type | "other_ai" (p. 20 ✓) |
| sample_population | "participants recruited via Prolific" (p. 11 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | null (p. 20 ✓) |
| arm_description | "LLM acts as a creative thought partner and asks reflective questions" (p. 20 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1" (p. 13 ✓) |
| ai_role | "ai_review" (p. 13 ✓) |
| ai_use_required | "required" (p. 11 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

**Arm C11**

| field | value |
|---|---|
| arm_id | "C11" |
| arm_label | "Suggestion-mode (Study 2)" |
| is_baseline | true |
| control_type | "other_ai" (p. 20 ✓) |
| sample_population | "participants recruited via Prolific" (p. 11 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | null (p. 20 ✓) |
| arm_description | "LLM provides specific suggestions for alternative creative ideas" (p. 20 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1" (p. 13 ✓) |
| ai_role | "ai_review" (p. 13 ✓) |
| ai_use_required | "required" (p. 11 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

**Arm C12**

| field | value |
|---|---|
| arm_id | "C12" |
| arm_label | "Vanilla LLM (Study 2)" |
| is_baseline | true |
| control_type | "other_ai" (p. 13 ✓) |
| sample_population | "participants recruited via Prolific" (p. 11 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Vanilla LLM mode" (p. 13 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1" (p. 13 ✓) |
| ai_role | "open_ended_assistance" (p. 13 ✓) |
| ai_use_required | "required" (p. 11 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

## The assembled record and its checks

2 task(s), 12 arm(s), 110 result row(s) (15 reference-arm rows, 44 marked main). Quotes found: 374/377.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Idea quality | full sample |  | reference |  | 99 | 2.68 | 0.85 |  |  |  | Table 2, col Idea quality Mean, row Q Question Mode |
| T1 | C3 | C | Idea quality | full sample |  | supporting |  | 96 | 2.96 | 0.78 |  |  |  | Table 2, col Idea quality Mean, row Q Question Mode |
| T1 | C3 | C | Idea quality | full sample |  | main | ✓ |  |  |  | 0.36 |  | .020* | Table 3, panel Idea quality, col 𝑑, row H1a Q Question-mode > C control |
| T1 | C3 | C | Idea quality | full sample |  | robustness |  |  |  |  | 0.16 |  | .013* | Table 14, panel Idea quality, col 𝑟, row H1a Q Question-mode > C Control |
| T1 | C4 | C | Idea quality | full sample |  | supporting |  | 95 | 2.78 | 0.63 |  |  |  | Table 2, col Idea quality Mean, row S Suggestion Mode |
| T1 | C4 | C | Idea quality | full sample |  | main | ✓ |  |  |  | 0.13 |  | 0.366 | Table 3, panel Idea quality, col 𝑑, row H1b S Suggestion-mode > C control |
| T1 | C4 | C | Idea quality | full sample |  | robustness |  |  |  |  | 0.08 |  | 0.143 | Table 14, panel Idea quality, col 𝑟, row H1b S Suggestion-mode > C Control |
| T1 | C2 | C | Idea quality | full sample |  | supporting |  | 101 | 3.11 | 0.74 |  |  |  | Table 2, col Idea quality Mean, row M Model-Led |
| T1 | C2 | C | Idea quality | full sample |  | main | ✓ |  |  |  | 0.55 |  | < .001*** | Table 3, panel Idea quality, col 𝑑, row H1c M Model-led > C control |
| T1 | C2 | C | Idea quality | full sample |  | robustness |  |  |  |  | 0.28 |  | < .001*** | Table 14, panel Idea quality, col 𝑟, row H1c M Model-led > C Control |
| T1 | C5 | C | Idea quality | full sample |  | supporting |  | 95 | 2.7 | 0.87 |  |  |  | Table 2, col Idea quality Mean, row V Vanilla |
| T1 | C5 | C | Idea quality | full sample |  | main | ✓ |  |  |  | 0.02 |  | 0.449 | Table 3, panel Idea quality, col 𝑑, row H1d V Vanilla > C control |
| T1 | C5 | C | Idea quality | full sample |  | robustness |  |  |  |  | 0.02 |  | 0.415 | Table 14, panel Idea quality, col 𝑟, row H1d V Vanilla > C Control |
| T1 | C2 |  | Idea diversity | full sample |  | reference |  | 101 | 0.309 | 0.059 |  |  |  | Table 2, col Idea diversity Mean, row Q Question Mode |
| T1 | C3 | C2 | Idea diversity | full sample |  | supporting |  | 96 | 0.379 | 0.079 |  |  |  | Table 2, col Idea diversity Mean, row Q Question Mode |
| T1 | C3 | C2 | Idea diversity | full sample |  | main | ✓ |  |  |  | 0.76 |  | < .001*** | Table 3, panel Idea diversity, col 𝑑, row H2a Q Question-mode > M Model-led |
| T1 | C3 | C2 | Idea diversity | full sample |  | robustness |  |  |  |  | 0.74 |  | < .001*** | Table 15, panel Idea diversity, col Parametric test 𝑑, row H2a Q Question-mode > M Model-led |
| T1 | C3 | C2 | Idea diversity | full sample |  | robustness |  |  |  |  | 0.41 |  | < .001*** | Table 15, panel Idea diversity, col Dunn’s test 𝑟, row H2a Q Question-mode > M Model-led |
| T1 | C5 |  | Idea diversity | full sample |  | reference |  | 95 | 0.378 | 0.103 |  |  |  | Table 2, col Idea diversity Mean, row Q Question Mode |
| T1 | C3 | C5 | Idea diversity | full sample |  | supporting |  | 96 | 0.379 | 0.079 |  |  |  | Table 2, col Idea diversity Mean, row Q Question Mode |
| T1 | C3 | C5 | Idea diversity | full sample |  | main | ✓ |  |  |  | 0.003 |  | 0.984 | Table 3, panel Idea diversity, col 𝑑, row H2b Q Question-mode > V Vanilla |
| T1 | C3 | C5 | Idea diversity | full sample |  | robustness |  |  |  |  | 0.04 |  | 0.791 | Table 15, panel Idea diversity, col Parametric test 𝑑, row H2b Q Question-mode > V Vanilla |
| T1 | C3 | C5 | Idea diversity | full sample |  | robustness |  |  |  |  | 0.01 |  | 0.444 | Table 15, panel Idea diversity, col Dunn’s test 𝑟, row H2b Q Question-mode > V Vanilla |
| T1 | C4 | C2 | Idea diversity | full sample |  | supporting |  | 95 | 0.333 | 0.104 |  |  |  | Table 2, col Idea diversity Mean, row S Suggestion Mode |
| T1 | C4 | C2 | Idea diversity | full sample |  | main | ✓ |  |  |  | 0.27 |  | 0.093 | Table 3, panel Idea diversity, col 𝑑, row H3a S Suggestion-mode > M Model-led |
| T1 | C4 | C2 | Idea diversity | full sample |  | robustness |  |  |  |  | 0.21 |  | 0.223 | Table 15, panel Idea diversity, col Parametric test 𝑑, row H3a S Suggestion-mode > M Model-led |
| T1 | C4 | C2 | Idea diversity | full sample |  | robustness |  |  |  |  | 0.17 |  | .008** | Table 15, panel Idea diversity, col Dunn’s test 𝑟, row H3a S Suggestion-mode > M Model-led |
| T1 | C4 | C5 | Idea diversity | full sample |  | supporting |  | 95 | 0.333 | 0.104 |  |  |  | Table 2, col Idea diversity Mean, row S Suggestion Mode |
| T1 | C4 | C5 | Idea diversity | full sample |  | main | ✓ |  |  |  | −0.49 |  | 0.999 | Table 3, panel Idea diversity, col 𝑑, row H3b S Suggestion-mode > V Vanilla |
| T1 | C4 | C5 | Idea diversity | full sample |  | robustness |  |  |  |  | −0.49 |  | 0.999 | Table 15, panel Idea diversity, col Parametric test 𝑑, row H3b S Suggestion-mode > V Vanilla |
| T1 | C4 | C5 | Idea diversity | full sample |  | robustness |  |  |  |  | −0.23 |  | 0.999 | Table 15, panel Idea diversity, col Dunn’s test 𝑟, row H3b S Suggestion-mode > V Vanilla |
| T1 | C2 |  | Perceived idea ownership | full sample |  | reference |  | 101 | 5.03 | 1.24 |  |  |  | Table 2, col Perceived Ownership Mean, row Q Question Mode |
| T1 | C3 | C2 | Perceived idea ownership | full sample |  | supporting |  | 96 | 5.71 | 1.08 |  |  |  | Table 2, col Perceived Ownership Mean, row Q Question Mode |
| T1 | C3 | C2 | Perceived idea ownership | full sample |  | main | ✓ |  |  |  | 0.57 |  | < .001*** | Table 3, panel Perceived idea ownership, col 𝑑, row H4a Q Question-mode > M Model-led |
| T1 | C3 | C2 | Perceived idea ownership | full sample |  | robustness |  |  |  |  | 0.28 |  | < .001*** | Table 16, panel Perceived idea ownership, col 𝑟, row H4a Q Question-mode > M Model-led |
| T1 | C5 |  | Perceived idea ownership | full sample |  | reference |  | 95 | 4.99 | 1.48 |  |  |  | Table 2, col Perceived Ownership Mean, row Q Question Mode |
| T1 | C3 | C5 | Perceived idea ownership | full sample |  | supporting |  | 96 | 5.71 | 1.08 |  |  |  | Table 2, col Perceived Ownership Mean, row Q Question Mode |
| T1 | C3 | C5 | Perceived idea ownership | full sample |  | main | ✓ |  |  |  | 0.60 |  | < .001*** | Table 3, panel Perceived idea ownership, col 𝑑, row H4b Q Question-mode > V Vanilla |
| T1 | C3 | C5 | Perceived idea ownership | full sample |  | robustness |  |  |  |  | 0.25 |  | < .001*** | Table 16, panel Perceived idea ownership, col 𝑟, row H4b Q Question-mode > V Vanilla |
| T1 | C4 | C2 | Perceived idea ownership | full sample |  | supporting |  | 95 | 5.24 | 1.14 |  |  |  | Table 2, col Perceived Ownership Mean, row S Suggestion Mode |
| T1 | C4 | C2 | Perceived idea ownership | full sample |  | main | ✓ |  |  |  | 0.18 |  | 0.151 | Table 3, panel Perceived idea ownership, col 𝑑, row H5a S Suggestion-mode > M Model-led |
| T1 | C4 | C2 | Perceived idea ownership | full sample |  | robustness |  |  |  |  | 0.07 |  | 0.177 | Table 16, panel Perceived idea ownership, col 𝑟, row H5a S Suggestion-mode > M Model-led |
| T1 | C4 | C5 | Perceived idea ownership | full sample |  | supporting |  | 95 | 5.24 | 1.14 |  |  |  | Table 2, col Perceived Ownership Mean, row S Suggestion Mode |
| T1 | C4 | C5 | Perceived idea ownership | full sample |  | main | ✓ |  |  |  | 0.21 |  | 0.151 | Table 3, panel Perceived idea ownership, col 𝑑, row H5b S Suggestion-mode > V Vanilla |
| T1 | C4 | C5 | Perceived idea ownership | full sample |  | robustness |  |  |  |  | 0.04 |  | 0.301 | Table 16, panel Perceived idea ownership, col 𝑟, row H5b S Suggestion-mode > V Vanilla |
| T1 | C3 |  | Perceived cognitive workload | full sample |  | reference |  | 96 | 60.0 | 22.02 |  |  |  | Table 2, col Perceived Cognitive load Mean, row M Model-Led |
| T1 | C2 | C3 | Perceived cognitive workload | full sample |  | supporting |  | 101 | 40.94 | 21.89 |  |  |  | Table 2, col Perceived Cognitive load Mean, row M Model-Led |
| T1 | C2 | C3 | Perceived cognitive workload | full sample |  | main | ✓ |  |  |  | 19.06 | 3.16 | <.0001*** | Table 10, col Estimate, row M Model-led vs. Q Question-mode |
| T1 | C2 | C3 | Perceived cognitive workload | full sample |  | supporting |  |  |  |  | 0.86 |  |  | Table 10, col Cohen’s 𝑑, row M Model-led vs. Q Question-mode |
| T1 | C5 |  | Perceived cognitive workload | full sample |  | reference |  | 95 | 49.97 | 22.88 |  |  |  | Table 2, col Perceived Cognitive load Mean, row M Model-Led |
| T1 | C2 | C5 | Perceived cognitive workload | full sample |  | supporting |  | 101 | 40.94 | 21.89 |  |  |  | Table 2, col Perceived Cognitive load Mean, row M Model-Led |
| T1 | C2 | C5 | Perceived cognitive workload | full sample |  | main | ✓ |  |  |  | 10.03 | 3.21 | 0.0037** | Table 10, col Estimate, row M Model-led vs. V Vanilla |
| T1 | C2 | C5 | Perceived cognitive workload | full sample |  | supporting |  |  |  |  | 0.45 |  |  | Table 10, col Cohen’s 𝑑, row M Model-led vs. V Vanilla |
| T1 | C4 | C3 | Perceived cognitive workload | full sample |  | supporting |  | 95 | 58.26 | 22.18 |  |  |  | Table 2, col Perceived Cognitive load Mean, row S Suggestion Mode |
| T1 | C4 | C3 | Perceived cognitive workload | full sample |  | main | ✓ |  |  |  | 17.32 | 3.17 | <.0001*** | Table 10, col Estimate, row S Suggestion-mode vs. Q Question-mode |
| T1 | C4 | C3 | Perceived cognitive workload | full sample |  | supporting |  |  |  |  | 0.78 |  |  | Table 10, col Cohen’s 𝑑, row S Suggestion-mode vs. Q Question-mode |
| T1 | C4 | C5 | Perceived cognitive workload | full sample |  | supporting |  | 95 | 58.26 | 22.18 |  |  |  | Table 2, col Perceived Cognitive load Mean, row S Suggestion Mode |
| T1 | C4 | C5 | Perceived cognitive workload | full sample |  | main | ✓ |  |  |  | 8.29 | 3.21 | 0.0102* | Table 10, col Estimate, row S Suggestion-mode vs. V Vanilla |
| T1 | C4 | C5 | Perceived cognitive workload | full sample |  | supporting |  |  |  |  | 0.37 |  |  | Table 10, col Cohen’s 𝑑, row S Suggestion-mode vs. V Vanilla |
| T1 | C6 |  | Idea diversity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 13, col Change, row Question-mode |
| T1 | C3 | C6 | Idea diversity | full sample |  | main | ✓ |  |  |  | 0.067 | 0.009 | <.001*** | Table 13, col Change, row Question-mode |
| T1 | C2 | C6 | Idea diversity | full sample |  | main | ✓ |  |  |  | -0.089 | 0.009 | <.001*** | Table 13, col Change, row Model-Led |
| T1 | C4 | C6 | Idea diversity | full sample |  | main | ✓ |  |  |  | -0.026 | 0.009 | .006** | Table 13, col Change, row Suggestion-mode |
| T2 | C7 |  | Idea quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Idea quality, col 𝑑, row H1a |
| T2 | C10 | C7 | Idea quality | full sample |  | main | ✓ |  |  |  | 0.49 |  | < .001*** | Table 4, panel Idea quality, col 𝑑, row H1a |
| T2 | C10 | C7 | Idea quality | full sample |  | robustness |  |  |  |  | 0.86 | 0.16 | < .001*** | Table 17, panel Idea quality, col Estimate, row H1a |
| T2 | C11 | C7 | Idea quality | full sample |  | main | ✓ |  |  |  | 0.04 |  | 0.684 | Table 4, panel Idea quality, col 𝑑, row H1b |
| T2 | C11 | C7 | Idea quality | full sample |  | robustness |  |  |  |  | 0.02 | 0.15 | 0.899 | Table 17, panel Idea quality, col Estimate, row H1b |
| T2 | C8 | C7 | Idea quality | full sample |  | main | ✓ |  |  |  | 0.50 |  | < .001*** | Table 4, panel Idea quality, col 𝑑, row H1c |
| T2 | C8 | C7 | Idea quality | full sample |  | robustness |  |  |  |  | 0.87 | 0.14 | < .001*** | Table 17, panel Idea quality, col Estimate, row H1c |
| T2 | C9 | C7 | Idea quality | full sample |  | main | ✓ |  |  |  | 0.39 |  | < .001*** | Table 4, panel Idea quality, col 𝑑, row H1d |
| T2 | C9 | C7 | Idea quality | full sample |  | robustness |  |  |  |  | 0.68 | 0.15 | < .001*** | Table 17, panel Idea quality, col Estimate, row H1d |
| T2 | C12 | C7 | Idea quality | full sample |  | main | ✓ |  |  |  | −0.08 |  | 0.826 | Table 4, panel Idea quality, col 𝑑, row H1e |
| T2 | C12 | C7 | Idea quality | full sample |  | robustness |  |  |  |  | −0.17 | 0.16 | 0.899 | Table 17, panel Idea quality, col Estimate, row H1e |
| T2 | C8 |  | Idea diversity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Idea diversity, col 𝑑, row H2a |
| T2 | C10 | C8 | Idea diversity | full sample |  | main | ✓ |  |  |  | 0.39 |  | .006** | Table 4, panel Idea diversity, col 𝑑, row H2a |
| T2 | C10 | C8 | Idea diversity | full sample |  | robustness |  |  |  |  | 0.44 |  | .002** | Table 18, panel Idea diversity, col Parametric test 𝑑, row H2a |
| T2 | C10 | C8 | Idea diversity | full sample |  | robustness |  |  |  |  | 0.21 |  | .001** | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H2a |
| T2 | C9 |  | Idea diversity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Idea diversity, col 𝑑, row H2b |
| T2 | C10 | C9 | Idea diversity | full sample |  | main | ✓ |  |  |  | 0.14 |  | 0.4 | Table 4, panel Idea diversity, col 𝑑, row H2b |
| T2 | C10 | C9 | Idea diversity | full sample |  | robustness |  |  |  |  | 0.16 |  | 0.396 | Table 18, panel Idea diversity, col Parametric test 𝑑, row H2b |
| T2 | C10 | C9 | Idea diversity | full sample |  | robustness |  |  |  |  | 0.07 |  | 0.171 | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H2b |
| T2 | C12 |  | Idea diversity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Idea diversity, col 𝑑, row H2c |
| T2 | C10 | C12 | Idea diversity | full sample |  | main | ✓ |  |  |  | −0.48 |  | 0.999 | Table 4, panel Idea diversity, col 𝑑, row H2c |
| T2 | C10 | C12 | Idea diversity | full sample |  | robustness |  |  |  |  | −0.47 |  | 0.999 | Table 18, panel Idea diversity, col Parametric test 𝑑, row H2c |
| T2 | C10 | C12 | Idea diversity | full sample |  | robustness |  |  |  |  | −0.18 |  | 0.994 | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H2c |
| T2 | C11 | C8 | Idea diversity | full sample |  | main | ✓ |  |  |  | 1.04 |  | < .001*** | Table 4, panel Idea diversity, col 𝑑, row H3a |
| T2 | C11 | C8 | Idea diversity | full sample |  | robustness |  |  |  |  | 1.06 |  | < .001*** | Table 18, panel Idea diversity, col Parametric test 𝑑, row H3a |
| T2 | C11 | C8 | Idea diversity | full sample |  | robustness |  |  |  |  | 0.49 |  | < .001*** | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H3a |
| T2 | C11 | C9 | Idea diversity | full sample |  | main | ✓ |  |  |  | 0.79 |  | < .001*** | Table 4, panel Idea diversity, col 𝑑, row H3b |
| T2 | C11 | C9 | Idea diversity | full sample |  | robustness |  |  |  |  | 0.78 |  | < .001*** | Table 18, panel Idea diversity, col Parametric test 𝑑, row H3b |
| T2 | C11 | C9 | Idea diversity | full sample |  | robustness |  |  |  |  | 0.35 |  | < .001*** | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H3b |
| T2 | C11 | C12 | Idea diversity | full sample |  | main | ✓ |  |  |  | 0.16 |  | 0.4 | Table 4, panel Idea diversity, col 𝑑, row H3c |
| T2 | C11 | C12 | Idea diversity | full sample |  | robustness |  |  |  |  | 0.16 |  | 0.396 | Table 18, panel Idea diversity, col Parametric test 𝑑, row H3c |
| T2 | C11 | C12 | Idea diversity | full sample |  | robustness |  |  |  |  | 0.10 |  | 0.073 | Table 18, panel Idea diversity, col Dunn’s test 𝑟, row H3c |
| T2 | C8 |  | Perceived idea ownership | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Perceived idea ownership, col 𝑑, row H4a |
| T2 | C10 | C8 | Perceived idea ownership | full sample |  | main | ✓ |  |  |  | 0.49 |  | < .001*** | Table 4, panel Perceived idea ownership, col 𝑑, row H4a |
| T2 | C10 | C8 | Perceived idea ownership | full sample |  | robustness |  |  |  |  | 0.56 |  | < .001*** | Table 19, panel Perceived idea ownership, col 𝑟, row H3a |
| T2 | C9 |  | Perceived idea ownership | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Perceived idea ownership, col 𝑑, row H4b |
| T2 | C10 | C9 | Perceived idea ownership | full sample |  | main | ✓ |  |  |  | 1.33 |  | < .001*** | Table 4, panel Perceived idea ownership, col 𝑑, row H4b |
| T2 | C10 | C9 | Perceived idea ownership | full sample |  | robustness |  |  |  |  | 0.22 |  | < .001*** | Table 19, panel Perceived idea ownership, col 𝑟, row H3b |
| T2 | C12 |  | Perceived idea ownership | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Perceived idea ownership, col 𝑑, row H4c |
| T2 | C10 | C12 | Perceived idea ownership | full sample |  | main | ✓ |  |  |  | 1.00 |  | < .001*** | Table 4, panel Perceived idea ownership, col 𝑑, row H4c |
| T2 | C10 | C12 | Perceived idea ownership | full sample |  | robustness |  |  |  |  | 0.40 |  | < .001*** | Table 19, panel Perceived idea ownership, col 𝑟, row H3c |
| T2 | C11 | C8 | Perceived idea ownership | full sample |  | main | ✓ |  |  |  | 0.20 |  | 0.058 | Table 4, panel Perceived idea ownership, col 𝑑, row H5a |
| T2 | C11 | C8 | Perceived idea ownership | full sample |  | robustness |  |  |  |  | 0.42 |  | < .001*** | Table 19, panel Perceived idea ownership, col 𝑟, row H4a |
| T2 | C11 | C9 | Perceived idea ownership | full sample |  | main | ✓ |  |  |  | 1.05 |  | < .001*** | Table 4, panel Perceived idea ownership, col 𝑑, row H5b |
| T2 | C11 | C9 | Perceived idea ownership | full sample |  | robustness |  |  |  |  | 0.09 |  | 0.076 | Table 19, panel Perceived idea ownership, col 𝑟, row H4b |
| T2 | C11 | C12 | Perceived idea ownership | full sample |  | main | ✓ |  |  |  | 0.71 |  | < .001*** | Table 4, panel Perceived idea ownership, col 𝑑, row H5c |
| T2 | C11 | C12 | Perceived idea ownership | full sample |  | robustness |  |  |  |  | 0.27 |  | < .001*** | Table 19, panel Perceived idea ownership, col 𝑟, row H4c |

### Checks: 39 failing, 169 warnings

- **fail** `tasks[1].task_embodiment` quote_not_found: quote not found in the PDF text (p. 11): "participants recruited via Prolific"
- **fail** `tasks[1].knowledge_education` quote_not_found: quote not found in the PDF text (p. 11): "participants recruited via Prolific"
- **fail** `tasks[1].resources_context` quote_not_found: quote not found in the PDF text (p. 11): "participants recruited via Prolific"
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 2.68 does not appear in its quote
- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 0.85 does not appear in its quote
- **fail** `tasks[0].results[1].stats:sd` number_not_in_quote: sd = 0.78 does not appear in its quote
- **fail** `tasks[0].results[4].stats:sd` number_not_in_quote: sd = 0.63 does not appear in its quote
- **fail** `tasks[0].results[7].stats:sd` number_not_in_quote: sd = 0.74 does not appear in its quote
- **fail** `tasks[0].results[10].stats:sd` number_not_in_quote: sd = 0.87 does not appear in its quote
- **fail** `tasks[0].results[13].stats:mean` number_not_in_quote: mean = 0.309 does not appear in its quote
- **fail** `tasks[0].results[13].stats:sd` number_not_in_quote: sd = 0.059 does not appear in its quote
- **fail** `tasks[0].results[14].stats:sd` number_not_in_quote: sd = 0.079 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = 0.378 does not appear in its quote
- **fail** `tasks[0].results[18].stats:sd` number_not_in_quote: sd = 0.103 does not appear in its quote
- **fail** `tasks[0].results[19].stats:sd` number_not_in_quote: sd = 0.079 does not appear in its quote
- **fail** `tasks[0].results[23].stats:sd` number_not_in_quote: sd = 0.104 does not appear in its quote
- **fail** `tasks[0].results[27].stats:sd` number_not_in_quote: sd = 0.104 does not appear in its quote
- **fail** `tasks[0].results[31].stats:mean` number_not_in_quote: mean = 5.03 does not appear in its quote
- **fail** `tasks[0].results[31].stats:sd` number_not_in_quote: sd = 1.24 does not appear in its quote
- **fail** `tasks[0].results[32].stats:sd` number_not_in_quote: sd = 1.08 does not appear in its quote
- **fail** `tasks[0].results[35].stats:mean` number_not_in_quote: mean = 4.99 does not appear in its quote
- **fail** `tasks[0].results[35].stats:sd` number_not_in_quote: sd = 1.48 does not appear in its quote
- **fail** `tasks[0].results[36].stats:sd` number_not_in_quote: sd = 1.08 does not appear in its quote
- **fail** `tasks[0].results[39].stats:sd` number_not_in_quote: sd = 1.14 does not appear in its quote
- **fail** `tasks[0].results[42].stats:sd` number_not_in_quote: sd = 1.14 does not appear in its quote
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = 60.0 does not appear in its quote
- **fail** `tasks[0].results[45].stats:sd` number_not_in_quote: sd = 22.02 does not appear in its quote
- **fail** `tasks[0].results[46].stats:sd` number_not_in_quote: sd = 21.89 does not appear in its quote
- **fail** `tasks[0].results[49].stats:mean` number_not_in_quote: mean = 49.97 does not appear in its quote
- **fail** `tasks[0].results[49].stats:sd` number_not_in_quote: sd = 22.88 does not appear in its quote
- **fail** `tasks[0].results[50].stats:sd` number_not_in_quote: sd = 21.89 does not appear in its quote
- **fail** `tasks[0].results[53].stats:sd` number_not_in_quote: sd = 22.18 does not appear in its quote
- **fail** `tasks[0].results[56].stats:sd` number_not_in_quote: sd = 22.18 does not appear in its quote
- **fail** `estimates[est_q_vs_m_div_desc]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 0, column 4): est_q_vs_m_div_desc, est_q_vs_v_div_desc
- **fail** `estimates[est_s_vs_m_div_desc]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 1, column 4): est_s_vs_m_div_desc, est_s_vs_v_div_desc
- **fail** `estimates[est_q_vs_m_own_desc]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 0, column 6): est_q_vs_m_own_desc, est_q_vs_v_own_desc
- **fail** `estimates[est_s_vs_m_own_desc]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 1, column 6): est_s_vs_m_own_desc, est_s_vs_v_own_desc
- **fail** `estimates[est_m_vs_q_wl_desc]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 2, column 8): est_m_vs_q_wl_desc, est_m_vs_v_wl_desc
- **fail** `estimates[est_s_vs_q_wl_desc]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 1, column 8): est_s_vs_q_wl_desc, est_s_vs_v_wl_desc
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 99 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 96 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:p_value` number_on_page_not_in_quote: p_value = 0.143 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].stats:n` number_on_page_not_in_quote: n = 101 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:p_value` number_on_page_not_in_quote: p_value = 0.415 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].stats:n` number_on_page_not_in_quote: n = 101 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].stats:n` number_on_page_not_in_quote: n = 96 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].stats:n` number_on_page_not_in_quote: n = 96 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:p_value` number_on_page_not_in_quote: p_value = 0.984 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:p_value` number_on_page_not_in_quote: p_value = 0.791 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:p_value` number_on_page_not_in_quote: p_value = 0.444 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:p_value` number_on_page_not_in_quote: p_value = 0.223 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:p_value` number_on_page_not_in_quote: p_value = 0.999 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:p_value` number_on_page_not_in_quote: p_value = 0.999 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].stats:n` number_on_page_not_in_quote: n = 101 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].stats:n` number_on_page_not_in_quote: n = 96 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].stats:n` number_on_page_not_in_quote: n = 96 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:p_value` number_on_page_not_in_quote: p_value = 0.177 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:p_value` number_on_page_not_in_quote: p_value = 0.301 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].stats:n` number_on_page_not_in_quote: n = 96 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].stats:n` number_on_page_not_in_quote: n = 101 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 3.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:ci_low` number_on_page_not_in_quote: ci_low = 12.86 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:ci_high` number_on_page_not_in_quote: ci_high = 25.3 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].stats:n` number_on_page_not_in_quote: n = 101 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 3.21 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:ci_low` number_on_page_not_in_quote: ci_low = 3.73 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:ci_high` number_on_page_not_in_quote: ci_high = 16.3 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:se` number_on_page_not_in_quote: se = 3.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:ci_low` number_on_page_not_in_quote: ci_low = 11.1 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:ci_high` number_on_page_not_in_quote: ci_high = 23.5 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 3.21 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:ci_low` number_on_page_not_in_quote: ci_low = 1.97 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:ci_high` number_on_page_not_in_quote: ci_high = 14.6 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].effect:se` number_on_page_not_in_quote: se = 0.009 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.049 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.086 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:se` number_on_page_not_in_quote: se = 0.009 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.107 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.071 is on the cited page but not in the quote
- **warn** `estimates[est_q_vs_c_qual_desc]` number_not_in_source_row: mean_ref = 2.68 is not in the cited row “Q Question Mode” nor its SE row
- **warn** `estimates[est_q_vs_c_qual_desc]` number_not_in_source_row: sd_ref = 0.85 is not in the cited row “Q Question Mode” nor its SE row
- **warn** `estimates[est_q_vs_c_qual_main]` number_not_in_source_row: mean_ref = 2.68 is not in the cited row “H1a” nor its SE row
- **warn** `estimates[est_q_vs_c_qual_rob]` number_not_in_source_row: mean_ref = 2.68 is not in the cited row “H1a” nor its SE row
- **warn** `estimates[est_s_vs_c_qual_desc]` number_not_in_source_row: mean_ref = 2.68 is not in the cited row “S Suggestion Mode” nor its SE row
- **warn** `estimates[est_s_vs_c_qual_desc]` number_not_in_source_row: sd_ref = 0.85 is not in the cited row “S Suggestion Mode” nor its SE row
- **warn** `estimates[est_s_vs_c_qual_main]` number_not_in_source_row: mean_ref = 2.68 is not in the cited row “H1b” nor its SE row
- **warn** `estimates[est_s_vs_c_qual_rob]` number_not_in_source_row: mean_ref = 2.68 is not in the cited row “H1b” nor its SE row
- **warn** `estimates[est_m_vs_c_qual_desc]` number_not_in_source_row: mean_ref = 2.68 is not in the cited row “M Model-Led” nor its SE row
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 12 of 12; outcomes 4 of 4
- estimands: 36 in both runs, 0 only here, 0 only in r2
- estimates: 95 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 7/8, arms 92/96
- design cells over 0 runs and the primary: 114 agree, 3 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.sample_size`: 640 by 2 of 3 readings; also 1126 (1)
- `study.focus_topic`: 3 readings, no majority: other (1), productivity (1), substitute_complement (1)
- `tasks[1].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 13 (1)
- `tasks[1].arms[2].ai_role`: 'ai_review' by 2 of 3 readings; also ai_advice (1)
