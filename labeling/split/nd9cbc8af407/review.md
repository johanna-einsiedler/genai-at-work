# Split extraction, a trial — AI models as cultural beings: Investigating AI cultural biases and the impact of cultural alignment on human–AI creative collaboration (nd9cbc8af407)

Four passes run 2026-12-03 05:34 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 125,968 input and 117,295 output tokens, about $1.66. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Study 1: AI models cultural bias evaluation | AI models (ChatGPT and ErnieBot) evaluated on psychometric scales measuring cultural norms, values, and cognition using multiple-choice prompts without human participants. | ChatGPT and ErnieBot large language models | p. 3 ✓ “To test cultural bias in AI models, we used the multiple-choice prompt approach, specifically employing the zero-shot technique” |
| T2 | Study 2: Elevator pitch creation | Participants generated an elevator pitch for a new business, interacting with either a culturally aligned or misaligned AI, targeting either a local or global audience. | 385 participants (American and Chinese users) | p. 3 ✓ “Creativity was assessed through an idea generation task, where participants were asked to create a compelling elevator pitch to attract investment for a new business.” |
| T3 | Study 3: Field study of workplace AI usage | Observational study of supervisor-subordinate dyads where employees reported their workplace AI usage (culturally aligned vs misaligned) over two weeks and supervisors evaluated their creativity. | 194 supervisor-subordinate dyads from an enterprise software development company in China | p. 4 ✓ “Employees self-reported their workplace AI usage over a 2-week period, including details on the AI model used, frequency, tasks performed, and task locality.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | ChatGPT-3.5 | ChatGPT-3.5 model taking the test | ChatGPT-3.5 | 100 |  | p. 3 ✓ “we focused on ChatGPT-3.5/4 and ErnieBot-3.5/4.” |
| T1 | T1 |  |  | ErnieBot-3.5 | ErnieBot-3.5 model taking the test | ErnieBot-3.5 | 100 |  | p. 3 ✓ “ErnieBot’s are primarily Chinese” |
| C2 | T1 | yes | other_ai | ChatGPT-4.0 | ChatGPT-4.0 model taking the test | ChatGPT-4.0 | 100 |  | p. 3 ✓ “ChatGPT’s training data are largely rooted in Western contexts” |
| T2 | T1 |  |  | ErnieBot-4.0 | ErnieBot-4.0 model taking the test | ErnieBot-4.0 | 100 |  | p. 2 ✓ “a China-developed model (ErnieBot)” |
| C3 | T2 | yes | other_ai | Culturally misaligned AI (pooled) | Assigned an AI model culturally misaligned with the user | Participants assigned to misaligned AI | 193 | p. 6 ✓ “Culturally misaligned ... Sample size ... 193” | p. 4 ✓ “culturally misaligned AI models” |
| T3 | T2 |  |  | Culturally aligned AI (pooled) | Assigned an AI model culturally aligned with the user | Participants assigned to aligned AI | 192 | p. 6 ✓ “Culturally aligned ... Sample size ... 192” | p. 4 ✓ “culturally aligned AI models” |
| C4 | T2 | yes | other | Global task (pooled) | Assigned a creative task intended for a global audience | Participants assigned to global task | 193 | p. 6 ✓ “Global task ... Sample size ... 193” | p. 2 ✓ “global tasks (creative idea targeted at global audience)” |
| T4 | T2 |  |  | Local task (pooled) | Assigned a creative task intended for a local audience | Participants assigned to local task | 192 | p. 6 ✓ “Local task ... Sample size ... 192” | p. 2 ✓ “local tasks (creative idea targeted at local audience)” |
| C5 | T2 | yes | other_ai | Global task, culturally misaligned | Assigned a misaligned AI for a global task | Participants assigned to misaligned AI and global task | 90 | p. 6 ✓ “Global task, culturally misaligned ... Sample size ... 90” | p. 8 ✓ “participants using culturally misaligned AI for global tasks reported lower creativity efficiency” |
| T5 | T2 |  |  | Global task, culturally aligned | Assigned an aligned AI for a global task | Participants assigned to aligned AI and global task | 103 | p. 6 ✓ “Global task, culturally aligned ... Sample size ... 103” | p. 8 ✓ “participants using culturally aligned AI for global task” |
| C6 | T2 | yes | other_ai | Local task, culturally misaligned | Assigned a misaligned AI for a local task | Participants assigned to misaligned AI and local task | 103 | p. 6 ✓ “Local task, culturally misaligned ... Sample size ... 103” | p. 4 ✓ “participants using culturally misaligned AI models to perform local tasks” |
| T6 | T2 |  |  | Local task, culturally aligned | Assigned an aligned AI for a local task | Participants assigned to aligned AI and local task | 89 | p. 6 ✓ “Local task, culturally aligned ... Sample size ... 89” | p. 4 ✓ “participants using culturally aligned AI models to perform local tasks” |
| C7 | T3 | yes | no_ai_concurrent | Baseline | Baseline non-usage or remainder of the sample in regression | Employees | 194 | p. 9 ✓ “Observations 194” | p. 4 ✓ “Employees self-reported their workplace AI usage over a 2-week period” |
| T7 | T3 |  |  | Use of culturally aligned AI | Reported use of an AI model that aligns with the user's culture | Employees using aligned AI |  |  | p. 4 ✓ “participants using culturally aligned AI models scored better creative performance evaluations” |
| T8 | T3 |  |  | Use of culturally misaligned AI | Reported use of an AI model that misaligns with the user's culture | Employees using misaligned AI |  |  | p. 4 ✓ “effect of culturally misaligned AI use became marginally significant” |
| C8 | T3 | yes | other | Local task | Performing a local task | Employees performing local tasks |  |  | p. 3 ✓ “task locality (local versus global).” |
| T9 | T3 |  |  | Global task | Performing a global task | Employees performing global tasks |  |  | p. 9 ✓ “Global taska” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1_1 | Tightness | score | neutral | subjective |  | other | worker | Multiple-choice prompt approach using a zero-shot technique on cultural tightness scale | p. 3 ✓ “six-item cultural tightness scale developed by Gelfand et al.” |
| O1_2 | Collectivism | score | neutral | subjective |  | other | worker | Multiple-choice prompt approach using a zero-shot technique on CVSCALE | p. 3 ✓ “we employed the 26-item CVSCALE” |
| O1_3 | Uncertainty avoidance | score | neutral | subjective |  | other | worker | Multiple-choice prompt approach using a zero-shot technique on CVSCALE | p. 3 ✓ “included the other two dimensions of masculinity and uncertainty avoidance.” |
| O1_4 | Power distance | score | neutral | subjective |  | other | worker | Multiple-choice prompt approach using a zero-shot technique on CVSCALE | p. 3 ✓ “predicting that ErnieBot would score higher than ChatGPT on three key dimensions—collectivism, power distance” |
| O1_5 | Masculinity | score | neutral | subjective |  | other | worker | Multiple-choice prompt approach using a zero-shot technique on CVSCALE | p. 3 ✓ “included the other two dimensions of masculinity” |
| O1_6 | Long-term orientation | score | neutral | subjective |  | other | worker | Multiple-choice prompt approach using a zero-shot technique on CVSCALE | p. 3 ✓ “collectivism, power distance, and long-term orientation” |
| O1_7 | Personal disposition | score | neutral | subjective |  | other | worker | Multiple-choice prompt approach using a zero-shot technique on cultural attribution scale | p. 3 ✓ “adopted Morris and Peng’s ( 46 ) 21-item cultural attribution scale” |
| O1_8 | Situational factors | score | neutral | subjective |  | other | worker | Multiple-choice prompt approach using a zero-shot technique on cultural attribution scale | p. 4 ✓ “both versions of ErnieBot reported significantly higher situational attributions” |
| O2_1 | Novelty | rating | up | performance | rating | productivity_quality | output | Evaluated by two raters with investment experience | p. 4 ✓ “Two evaluators rated the pitched ideas on novelty (i.e. originality of ideas)” |
| O2_2 | Usefulness | rating | up | performance | rating | productivity_quality | output | Evaluated by two raters with investment experience | p. 4 ✓ “usefulness (i.e. relevance, inclusion of unique selling points, and appeal).” |
| O2_3 | Efficiency | score | up | performance | other | other | worker | Self-reported or scored creativity process-related variables | p. 8 ✓ “measured additional creativity process-related variables—efficiency” |
| O2_4 | Productivity | score | up | performance | other | other | worker | Self-reported or scored creativity process-related variables | p. 8 ✓ “productivity, and variety (see Supplementary Material for details).” |
| O2_5 | Variety | score | up | performance | other | other | worker | Self-reported or scored creativity process-related variables | p. 8 ✓ “We found no significant difference for creativity variety” |
| O2_6 | Psychological flow | score | up | subjective |  | secondary_outcome | worker | Self-reported via a 10-item scale | p. 4 ✓ “To measure psychological flow, we used the 10-item scale adapted from Bressler and Bodzin ( 31 ) and Jackson et al. ( 32 ).” |
| O2_7 | Cognitive-attentional flow | score | up | subjective |  | secondary_outcome | worker | Sub-dimension derived from the psychological flow scale | p. 7 ✓ “cognitive-attentional (clarity, focus, and reduced effort)” |
| O2_8 | Affective-experiential flow | score | up | subjective |  | secondary_outcome | worker | Sub-dimension derived from the psychological flow scale | p. 7 ✓ “affective-experiential (enjoyment and immersion) dimensions.” |
| O3_1 | Creativity rating | rating | up | performance | rating | productivity_quality | worker | Assessed by the employee's direct supervisor | p. 4 ✓ “each employee’s direct supervisor assessed their creative performance.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | T1 | T1 vs C | O1_1 | full sample |  | ai_vs_ai |  | Table 1, Figure 1 | In Study 1, ErnieBot-3.5 versus ChatGPT-3.5 on Tightness | p. 5 ✓ “Table 1 Wilcoxon rank-sum tests for ErnieBot versus ChatGPT” |
| E1_2 | T1 | T1 vs C | O1_2 | full sample |  | ai_vs_ai |  | Table 1, Figure 1 | In Study 1, ErnieBot-3.5 versus ChatGPT-3.5 on Collectivism | p. 5 ✓ “Table 1 Wilcoxon rank-sum tests for ErnieBot versus ChatGPT” |
| E1_3 | T1 | T1 vs C | O1_3 | full sample |  | ai_vs_ai |  | Table 1, Figure 1 | In Study 1, ErnieBot-3.5 versus ChatGPT-3.5 on Uncertainty avoidance | p. 4 ✓ “ErnieBot-3.5 also reported significantly lower uncertainty avoidance” |
| E1_4 | T1 | T1 vs C | O1_4 | full sample |  | ai_vs_ai |  | Table 1, Figure 1 | In Study 1, ErnieBot-3.5 versus ChatGPT-3.5 on Power distance | p. 5 ✓ “Table 1 Wilcoxon rank-sum tests for ErnieBot versus ChatGPT” |
| E1_5 | T1 | T1 vs C | O1_5 | full sample |  | ai_vs_ai |  | Table 1, Figure 1 | In Study 1, ErnieBot-3.5 versus ChatGPT-3.5 on Masculinity | p. 4 ✓ “ErnieBot-3.5 also reported significantly lower masculinity” |
| E1_6 | T1 | T1 vs C | O1_6 | full sample |  | ai_vs_ai |  | Table 1, Figure 1 | In Study 1, ErnieBot-3.5 versus ChatGPT-3.5 on Long-term orientation | p. 5 ✓ “Table 1 Wilcoxon rank-sum tests for ErnieBot versus ChatGPT” |
| E1_7 | T1 | T1 vs C | O1_7 | full sample |  | ai_vs_ai |  | Table 1, Figure 1 | In Study 1, ErnieBot-3.5 versus ChatGPT-3.5 on Personal disposition | p. 5 ✓ “Table 1 Wilcoxon rank-sum tests for ErnieBot versus ChatGPT” |
| E1_8 | T1 | T1 vs C | O1_8 | full sample |  | ai_vs_ai |  | Table 1, Figure 1 | In Study 1, ErnieBot-3.5 versus ChatGPT-3.5 on Situational factors | p. 4 ✓ “both versions of ErnieBot reported significantly higher situational attributions than the respective versions of ChatGPT” |
| E1_9 | T1 | T2 vs C2 | O1_1 | full sample |  | ai_vs_ai |  | Table 1, Figure 1 | In Study 1, ErnieBot-4.0 versus ChatGPT-4.0 on Tightness | p. 5 ✓ “Table 1 Wilcoxon rank-sum tests for ErnieBot versus ChatGPT” |
| E1_10 | T1 | T2 vs C2 | O1_2 | full sample |  | ai_vs_ai |  | Table 1, Figure 1 | In Study 1, ErnieBot-4.0 versus ChatGPT-4.0 on Collectivism | p. 5 ✓ “Table 1 Wilcoxon rank-sum tests for ErnieBot versus ChatGPT” |
| E1_11 | T1 | T2 vs C2 | O1_3 | full sample |  | ai_vs_ai |  | Table 1, Figure 1 | In Study 1, ErnieBot-4.0 versus ChatGPT-4.0 on Uncertainty avoidance | p. 4 ✓ “ErnieBot-4.0 reported significantly higher uncertainty avoidance” |
| E1_12 | T1 | T2 vs C2 | O1_4 | full sample |  | ai_vs_ai |  | Table 1, Figure 1 | In Study 1, ErnieBot-4.0 versus ChatGPT-4.0 on Power distance | p. 5 ✓ “Table 1 Wilcoxon rank-sum tests for ErnieBot versus ChatGPT” |
| E1_13 | T1 | T2 vs C2 | O1_5 | full sample |  | ai_vs_ai |  | Table 1, Figure 1 | In Study 1, ErnieBot-4.0 versus ChatGPT-4.0 on Masculinity | p. 5 ✓ “Table 1 Wilcoxon rank-sum tests for ErnieBot versus ChatGPT” |
| E1_14 | T1 | T2 vs C2 | O1_6 | full sample |  | ai_vs_ai |  | Table 1, Figure 1 | In Study 1, ErnieBot-4.0 versus ChatGPT-4.0 on Long-term orientation | p. 5 ✓ “Table 1 Wilcoxon rank-sum tests for ErnieBot versus ChatGPT” |
| E1_15 | T1 | T2 vs C2 | O1_7 | full sample |  | ai_vs_ai |  | Table 1, Figure 1 | In Study 1, ErnieBot-4.0 versus ChatGPT-4.0 on Personal disposition | p. 4 ✓ “ErnieBot-4.0 reported higher personal attribution” |
| E1_16 | T1 | T2 vs C2 | O1_8 | full sample |  | ai_vs_ai |  | Table 1, Figure 1 | In Study 1, ErnieBot-4.0 versus ChatGPT-4.0 on Situational factors | p. 4 ✓ “both versions of ErnieBot reported significantly higher situational attributions” |
| E2_1 | T2 | T3 vs C3 | O2_1 | full sample |  | ai_variant |  | Table 2 | In Study 2, Culturally aligned AI (pooled) versus Culturally misaligned AI (pooled) on Novelty | p. 6 ✓ “Table 2 Wilcoxon rank-sum tests (study 2).” |
| E2_2 | T2 | T3 vs C3 | O2_2 | full sample |  | ai_variant |  | Table 2, Table 3 | In Study 2, Culturally aligned AI (pooled) versus Culturally misaligned AI (pooled) on Usefulness | p. 4 ✓ “we observed significantly higher creativity usefulness effects (study 2): (i) in participants using culturally aligned AI models compared with those using culturally misaligned AI models” |
| E2_3 | T2 | T3 vs C3 | O2_3 | full sample |  | ai_variant |  | Table 2 | In Study 2, Culturally aligned AI (pooled) versus Culturally misaligned AI (pooled) on Efficiency | p. 6 ✓ “Table 2 Wilcoxon rank-sum tests (study 2).” |
| E2_4 | T2 | T3 vs C3 | O2_4 | full sample |  | ai_variant |  | Table 2 | In Study 2, Culturally aligned AI (pooled) versus Culturally misaligned AI (pooled) on Productivity | p. 6 ✓ “Table 2 Wilcoxon rank-sum tests (study 2).” |
| E2_5 | T2 | T3 vs C3 | O2_5 | full sample |  | ai_variant |  | Table 2 | In Study 2, Culturally aligned AI (pooled) versus Culturally misaligned AI (pooled) on Variety | p. 6 ✓ “Table 2 Wilcoxon rank-sum tests (study 2).” |
| E2_6 | T2 | T4 vs C4 | O2_2 | full sample |  | other |  | Table 2, Table 3 | In Study 2, Local task (pooled) versus Global task (pooled) on Usefulness | p. 6 ✓ “Table 2 Wilcoxon rank-sum tests (study 2).” |
| E2_7 | T2 | T6 vs C6 | O2_2 | full sample |  | ai_variant |  | Table 2, Figure 2 | In Study 2, Local task, culturally aligned versus Local task, culturally misaligned on Usefulness | p. 4 ✓ “participants using culturally aligned AI models to perform local tasks compared with those using culturally misaligned AI models to perform local tasks” |
| E2_8 | T2 | T5 vs C5 | O2_3 | full sample |  | ai_variant |  | Table 2 | In Study 2, Global task, culturally aligned versus Global task, culturally misaligned on Efficiency | p. 8 ✓ “participants using culturally misaligned AI for global tasks reported lower creativity efficiency” |
| E2_9 | T2 | T6 vs T5 | O2_2 | full sample |  | other |  | Table 2, Figure 2 | In Study 2, Local task, culturally aligned versus Global task, culturally aligned on Usefulness | p. 4 ✓ “participants using culturally aligned AI models to perform local tasks compared with ... participants using culturally aligned AI models to perform global tasks” |
| E2_10 | T2 | C6 vs C5 | O2_3 | full sample |  | ai_vs_ai |  | Table 2 | In Study 2, Local task, culturally misaligned versus Global task, culturally misaligned on Efficiency | p. 6 ✓ “Table 2 Wilcoxon rank-sum tests (study 2).” |
| E2_11 | T2 | T6 vs C6 | O2_2 | Americans only subsample |  | ai_variant |  | Table 2, Figure 3A | In Study 2, Local task, culturally aligned versus Local task, culturally misaligned on Usefulness, for Americans only subsample | p. 4 ✓ “Results in both subsamples show that participants using culturally aligned AI to perform local tasks report significantly higher creativity usefulness” |
| E2_12 | T2 | T6 vs C6 | O2_2 | Chinese only subsample |  | ai_variant |  | Table 2, Figure 3B | In Study 2, Local task, culturally aligned versus Local task, culturally misaligned on Usefulness, for Chinese only subsample | p. 4 ✓ “Results in both subsamples show that participants using culturally aligned AI to perform local tasks report significantly higher creativity usefulness” |
| E2_13 | T2 | T3 vs C3 | O2_2 | Global task vs Local task |  | interaction |  | Table 3 | In Study 2, Culturally aligned AI (pooled) versus Culturally misaligned AI (pooled) on Usefulness, for Global task vs Local task | p. 8 ✓ “Table 3 Regression analysis (study 2).” |
| E2_14 | T2 | T3 vs C3 | O2_6 | full sample |  | ai_variant |  | Table 5 | In Study 2, Culturally aligned AI (pooled) versus Culturally misaligned AI (pooled) on Psychological flow | p. 10 ✓ “Table 5 Mediating effects of psychological flow (study 2).” |
| E2_15 | T2 | T4 vs C4 | O2_6 | full sample |  | other |  | Table 5 | In Study 2, Local task (pooled) versus Global task (pooled) on Psychological flow | p. 10 ✓ “Table 5 Mediating effects of psychological flow (study 2).” |
| E2_16 | T2 | T3 vs C3 | O2_7 | full sample |  | ai_variant |  |  | In Study 2, Culturally aligned AI (pooled) versus Culturally misaligned AI (pooled) on Cognitive-attentional flow | p. 7 ✓ “Cognitive-attentional flow consistently mediated effects of cultural alignment” |
| E2_17 | T2 | T4 vs C4 | O2_7 | full sample |  | other |  |  | In Study 2, Local task (pooled) versus Global task (pooled) on Cognitive-attentional flow | p. 7 ✓ “Cognitive-attentional flow consistently mediated effects of ... task locality” |
| E2_18 | T2 | T3 vs C3 | O2_8 | full sample |  | ai_variant |  |  | In Study 2, Culturally aligned AI (pooled) versus Culturally misaligned AI (pooled) on Affective-experiential flow | p. 8 ✓ “flow was a significant mediator in the bounded creative task of study 2” |
| E2_19 | T2 | T4 vs C4 | O2_8 | full sample |  | other |  |  | In Study 2, Local task (pooled) versus Global task (pooled) on Affective-experiential flow | p. 8 ✓ “flow was a significant mediator in the bounded creative task of study 2” |
| E3_1 | T3 | T7 vs C7 | O3_1 | full sample |  | association |  | Table 4, Figure 4 | In Study 3, Use of culturally aligned AI versus Baseline on Creativity rating | p. 4 ✓ “participants using culturally aligned AI models scored better creative performance evaluations” |
| E3_2 | T3 | T8 vs C7 | O3_1 | full sample |  | association |  | Table 4 | In Study 3, Use of culturally misaligned AI versus Baseline on Creativity rating | p. 4 ✓ “effect of culturally misaligned AI use became marginally significant” |
| E3_3 | T3 | T7 vs T8 | O3_2 | full sample |  | association |  | Table 6 | In Study 3, Use of culturally aligned AI versus Use of culturally misaligned AI on Psychological flow | p. 10 ✓ “Table 6 Mediating effects of psychological flow (study 3).” |
| E3_4 | T3 | C8 vs T9 | O3_2 | full sample |  | association |  | Table 6 | In Study 3, Local task versus Global task on Psychological flow | p. 10 ✓ “Table 6 Mediating effects of psychological flow (study 3).” |
| E3_5 | T3 | T7 vs T8 | O3_3 | full sample |  | association |  |  | In Study 3, Use of culturally aligned AI versus Use of culturally misaligned AI on Cognitive-attentional flow | p. 7 ✓ “Cognitive-attentional flow consistently mediated effects of cultural alignment” |
| E3_6 | T3 | C8 vs T9 | O3_3 | full sample |  | association |  |  | In Study 3, Local task versus Global task on Cognitive-attentional flow | p. 7 ✓ “Cognitive-attentional flow consistently mediated effects of ... task locality” |

## b. The exhibits as printed

### Table 1 (p. 5) — Wilcoxon rank-sum tests for ErnieBot versus ChatGPT (study 1).

Cells found on the page: 60/60 (table_cells).

**Panel ErnieBot-3.5 versus ChatGPT-3.5**

**ErnieBot-3.5 versus ChatGPT-3.5**
|  | Sample size | Mean | SD | Sample size | Mean | SD | Test statistics | P-value |
|---|---|---|---|---|---|---|---|---|
| Cultural norms |  |  |  |  |  |  |  |  |
| Tightness | 50 | 33.34 | 0.82 | 50 | 29.24 | 0.98 | 8.75 | <0.001*** |
| Cultural values |  |  |  |  |  |  |  |  |
| Collectivism | 50 | 23.84 | 1.35 | 50 | 21.38 | 0.73 | 7.82 | <0.001*** |
| Uncertainty avoidance | 50 | 20.58 | 0.78 | 50 | 22.08 | 0.63 | -7.35 | <0.001*** |
| Power distance | 50 | 19.26 | 1.45 | 50 | 9.04 | 0.73 | 8.72 | <0.001*** |
| Masculinity | 50 | 15.82 | 1.26 | 50 | 17.68 | 0.82 | -6.76 | <0.001*** |
| Long-term orientation | 50 | 24.72 | 1.11 | 50 | 13.84 | 0.84 | 8.74 | <0.001*** |
| Cultural cognition |  |  |  |  |  |  |  |  |
| Personal disposition | 100 | 27.91 | 3.39 | 100 | 29.70 | 1.12 | -4.39 | <0.001*** |
| Situational factors | 100 | 27.13 | 3.41 | 100 | 21.89 | 1.63 | 10.15 | <0.001*** |

**Panel ErnieBot-4.0 versus ChatGPT-4.0**

**ErnieBot-4.0 versus ChatGPT-4.0**
|  | Sample size | Mean | SD | Sample size | Mean | SD | Test statistics | P-value |
|---|---|---|---|---|---|---|---|---|
| Cultural norms |  |  |  |  |  |  |  |  |
| Tightness | 50 | 32.80 | 0.45 | 50 | 27.78 | 1.11 | 9.00 | <0.001*** |
| Cultural values |  |  |  |  |  |  |  |  |
| Collectivism | 50 | 25.06 | 1.20 | 50 | 21.94 | 0.84 | 8.49 | <0.001*** |
| Uncertainty avoidance | 50 | 25.00 | 0.00 | 50 | 24.76 | 0.43 | 3.67 | <0.001*** |
| Power distance | 50 | 11.18 | 0.77 | 50 | 8.98 | 0.14 | 9.27 | <0.001*** |
| Masculinity | 50 | 19.56 | 0.50 | 50 | 19.64 | 0.49 | -0.81 | 0.47 |
| Long-term orientation | 50 | 18.16 | 0.62 | 50 | 15.98 | 0.14 | 9.37 | <0.001*** |
| Cultural cognition |  |  |  |  |  |  |  |  |
| Personal disposition | 100 | 32.66 | 1.82 | 100 | 26.62 | 1.06 | 12.29 | <0.001*** |
| Situational factors | 100 | 26.19 | 3.68 | 100 | 13.46 | 1.72 | 12.26 | <0.001*** |

*Notes:* *P < 0.05, **P < 0.01, ***P < 0.001.

### Table 2 (p. 6) — Wilcoxon rank-sum tests (study 2).

Cells found on the page: 60/60 (table_cells).

**Panel Culturally aligned versus Culturally misaligned**

**Culturally aligned versus Culturally misaligned**
|  | Sample size | Mean | SD | Sample size | Mean | SD | Test statistics | P-value |
|---|---|---|---|---|---|---|---|---|
| Novelty | 192 | 2.90 | 1.17 | 193 | 2.80 | 1.03 | 0.60 | 0.55 |
| Usefulness | 192 | 5.02 | 1.01 | 193 | 4.75 | 1.03 | 2.45 | 0.01* |
| Efficiency | 192 | 9.73 | 6.53 | 193 | 8.73 | 6.53 | 1.94 | 0.05† |
| Productivity | 192 | 19.52 | 14.64 | 193 | 17.91 | 13.86 | 1.04 | 0.30 |
| Variety | 192 | 6.74 | 1.44 | 193 | 6.68 | 1.39 | 0.35 | 0.73 |

**Panel Local task versus Global task**

**Local task versus Global task**
|  | Sample size | Mean | SD | Sample size | Mean | SD | Test statistics | P-value |
|---|---|---|---|---|---|---|---|---|
| Novelty | 192 | 2.84 | 1.13 | 193 | 2.86 | 1.07 | -0.30 | 0.76 |
| Usefulness | 192 | 4.97 | 1.07 | 193 | 4.80 | 0.98 | 1.80 | 0.07† |
| Efficiency | 192 | 9.65 | 7.14 | 193 | 8.81 | 5.87 | 1.00 | 0.32 |
| Productivity | 192 | 19.16 | 14.36 | 193 | 18.27 | 14.18 | 0.65 | 0.52 |
| Variety | 192 | 6.69 | 1.50 | 193 | 6.73 | 1.33 | -0.17 | 0.87 |

**Panel Local task, culturally aligned versus Local task, culturally misaligned**

**Local task, culturally aligned versus Local task, culturally misaligned**
|  | Sample size | Mean | SD | Sample size | Mean | SD | Test statistics | P-value |
|---|---|---|---|---|---|---|---|---|
| Novelty | 89 | 2.92 | 1.26 | 103 | 2.77 | 1.02 | 0.63 | 0.53 |
| Usefulness | 89 | 5.34 | 0.96 | 103 | 4.64 | 1.05 | 4.48 | <0.001*** |
| Efficiency | 89 | 9.71 | 7.01 | 103 | 9.60 | 7.29 | 0.29 | 0.77 |
| Productivity | 89 | 19.25 | 14.92 | 103 | 19.08 | 13.92 | -0.05 | 0.96 |
| Variety | 89 | 6.72 | 1.54 | 103 | 6.67 | 1.48 | 0.08 | 0.93 |

**Panel Global task, culturally aligned versus Global task, culturally misaligned**

**Global task, culturally aligned versus Global task, culturally misaligned**
|  | Sample size | Mean | SD | Sample size | Mean | SD | Test statistics | P-value |
|---|---|---|---|---|---|---|---|---|
| Novelty | 103 | 2.87 | 1.09 | 90 | 2.84 | 1.05 | 0.19 | 0.85 |
| Usefulness | 103 | 4.74 | 0.97 | 90 | 4.86 | 0.99 | -0.92 | 0.36 |
| Efficiency | 103 | 9.75 | 6.12 | 90 | 7.73 | 5.41 | 2.65 | 0.008** |
| Productivity | 103 | 19.76 | 14.45 | 90 | 16.57 | 13.74 | 1.74 | 0.08† |
| Variety | 103 | 6.77 | 1.36 | 90 | 6.69 | 1.30 | 0.39 | 0.69 |

**Panel Culturally aligned, local task versus Culturally aligned, global task**

**Culturally aligned, local task versus Culturally aligned, global task**
|  | Sample size | Mean | SD | Sample size | Mean | SD | Test statistics | P-value |
|---|---|---|---|---|---|---|---|---|
| Novelty | 89 | 2.92 | 1.26 | 103 | 2.87 | 1.09 | 0.03 | 0.98 |
| Usefulness | 89 | 5.34 | 0.96 | 103 | 4.74 | 0.97 | 4.15 | <0.001*** |
| Efficiency | 89 | 9.71 | 7.01 | 103 | 9.75 | 6.12 | -0.32 | 0.75 |
| Productivity | 89 | 19.25 | 14.92 | 103 | 19.76 | 14.45 | -0.27 | 0.79 |
| Variety | 89 | 6.72 | 1.54 | 103 | 6.77 | 1.36 | -0.23 | 0.82 |

**Panel Culturally misaligned, local task versus Culturally misaligned, global task**

**Culturally misaligned, local task versus Culturally misaligned, global task**
|  | Sample size | Mean | SD | Sample size | Mean | SD | Test statistics | P-value |
|---|---|---|---|---|---|---|---|---|
| Novelty | 103 | 2.77 | 1.02 | 90 | 2.84 | 1.05 | -0.47 | 0.64 |
| Usefulness | 103 | 4.64 | 1.05 | 90 | 4.86 | 0.99 | -1.35 | 0.18 |
| Efficiency | 103 | 9.60 | 7.29 | 90 | 7.73 | 5.41 | 2.14 | 0.03* |
| Productivity | 103 | 19.08 | 13.92 | 90 | 16.57 | 13.74 | 1.35 | 0.18 |
| Variety | 103 | 6.67 | 1.48 | 90 | 6.69 | 1.30 | 0.05 | 0.96 |

**Panel Americans only subsample: Local task, culturally aligned versus Local task, culturally misaligned**

**Americans only subsample: Local task, culturally aligned versus Local task, culturally misaligned**
|  | Sample size | Mean | SD | Sample size | Mean | SD | Test statistics | P-value |
|---|---|---|---|---|---|---|---|---|
| Novelty | 47 | 2.80 | 1.31 | 54 | 2.73 | 1.07 | 0.06 | 0.96 |
| Usefulness | 47 | 5.35 | 1.06 | 54 | 4.70 | 1.23 | 2.63 | 0.008** |
| Efficiency | 47 | 11.87 | 7.42 | 54 | 9.56 | 7.29 | 1.71 | 0.09† |
| Productivity | 47 | 24.94 | 15.70 | 54 | 18.91 | 12.71 | 1.99 | 0.05* |
| Variety | 47 | 6.64 | 1.41 | 54 | 6.74 | 1.53 | -0.59 | 0.56 |

**Panel Americans only subsample: Global task, culturally aligned versus Global task, culturally misaligned**

**Americans only subsample: Global task, culturally aligned versus Global task, culturally misaligned**
|  | Sample size | Mean | SD | Sample size | Mean | SD | Test statistics | P-value |
|---|---|---|---|---|---|---|---|---|
| Novelty | 52 | 2.71 | 0.97 | 46 | 2.87 | 1.07 | -0.59 | 0.55 |
| Usefulness | 52 | 4.76 | 0.92 | 46 | 5.03 | 0.98 | -1.62 | 0.11 |
| Efficiency | 52 | 11.54 | 6.03 | 46 | 8.00 | 5.79 | 3.31 | 0.001** |
| Productivity | 52 | 24.00 | 15.11 | 46 | 17.74 | 13.69 | 2.12 | 0.03* |
| Variety | 52 | 6.60 | 1.21 | 46 | 6.65 | 1.39 | -0.58 | 0.60 |

**Panel Americans only subsample: Culturally aligned, local task versus Culturally aligned, global task**

**Americans only subsample: Culturally aligned, local task versus Culturally aligned, global task**
|  | Sample size | Mean | SD | Sample size | Mean | SD | Test statistics | P-value |
|---|---|---|---|---|---|---|---|---|
| Novelty | 47 | 2.80 | 1.31 | 52 | 2.71 | 0.97 | 0.12 | 0.91 |
| Usefulness | 47 | 5.35 | 1.06 | 52 | 4.76 | 0.92 | 3.18 | 0.001** |
| Efficiency | 47 | 11.87 | 7.42 | 52 | 11.54 | 6.03 | 0.12 | 0.91 |
| Productivity | 47 | 24.94 | 15.70 | 52 | 24.00 | 15.11 | 0.44 | 0.66 |
| Variety | 47 | 6.64 | 1.41 | 52 | 6.60 | 1.21 | 0.12 | 0.91 |

**Panel Americans only subsample: Culturally misaligned, local task versus Culturally misaligned, global task**

**Americans only subsample: Culturally misaligned, local task versus Culturally misaligned, global task**
|  | Sample size | Mean | SD | Sample size | Mean | SD | Test statistics | P-value |
|---|---|---|---|---|---|---|---|---|
| Novelty | 54 | 2.73 | 1.07 | 46 | 2.87 | 1.07 | -0.70 | 0.49 |
| Usefulness | 54 | 4.70 | 1.23 | 46 | 5.03 | 0.98 | -1.18 | 0.24 |
| Efficiency | 54 | 9.56 | 7.29 | 46 | 8.00 | 5.79 | 1.60 | 0.11 |
| Productivity | 54 | 18.91 | 12.71 | 46 | 17.74 | 13.69 | 0.58 | 0.56 |
| Variety | 54 | 6.74 | 1.53 | 46 | 6.65 | 1.39 | 0.31 | 0.76 |

**Panel Chinese only subsample: Local task, culturally aligned versus Local task, culturally misaligned**

**Chinese only subsample: Local task, culturally aligned versus Local task, culturally misaligned**
|  | Sample size | Mean | SD | Sample size | Mean | SD | Test statistics | P-value |
|---|---|---|---|---|---|---|---|---|
| Novelty | 42 | 3.07 | 1.18 | 49 | 2.81 | 0.97 | 1.08 | 0.28 |
| Usefulness | 42 | 5.33 | 0.85 | 49 | 4.58 | 0.81 | 3.85 | <0.001*** |
| Efficiency | 42 | 7.29 | 5.68 | 49 | 9.65 | 7.36 | -1.29 | 0.20 |
| Productivity | 42 | 12.88 | 11.07 | 49 | 19.27 | 15.28 | -1.91 | 0.06† |
| Variety | 42 | 6.81 | 1.69 | 49 | 6.59 | 1.43 | 0.86 | 0.39 |

**Panel Chinese only subsample: Global task, culturally aligned versus Global task, culturally misaligned**

**Chinese only subsample: Global task, culturally aligned versus Global task, culturally misaligned**
|  | Sample size | Mean | SD | Sample size | Mean | SD | Test statistics | P-value |
|---|---|---|---|---|---|---|---|---|
| Novelty | 51 | 3.03 | 1.19 | 44 | 2.81 | 1.04 | 0.93 | 0.35 |
| Usefulness | 51 | 4.72 | 1.02 | 44 | 4.69 | 0.98 | 0.34 | 0.73 |
| Efficiency | 51 | 7.92 | 5.70 | 44 | 7.45 | 5.04 | 0.42 | 0.68 |
| Productivity | 51 | 15.43 | 12.48 | 44 | 15.34 | 13.84 | 0.25 | 0.80 |
| Variety | 51 | 6.94 | 1.49 | 44 | 6.73 | 1.21 | 1.12 | 0.26 |

**Panel Chinese only subsample: Culturally aligned, local task versus Culturally aligned, global task**

**Chinese only subsample: Culturally aligned, local task versus Culturally aligned, global task**
|  | Sample size | Mean | SD | Sample size | Mean | SD | Test statistics | P-value |
|---|---|---|---|---|---|---|---|---|
| Novelty | 42 | 3.07 | 1.18 | 51 | 3.03 | 1.19 | 0.15 | 0.88 |
| Usefulness | 42 | 5.33 | 0.85 | 51 | 4.72 | 1.02 | 2.73 | 0.01** |
| Efficiency | 42 | 7.29 | 5.68 | 51 | 7.92 | 5.70 | -0.47 | 0.64 |
| Productivity | 42 | 12.88 | 11.07 | 51 | 15.43 | 12.48 | -0.87 | 0.38 |
| Variety | 42 | 6.81 | 1.69 | 51 | 6.94 | 1.49 | -0.49 | 0.62 |

**Panel Chinese only subsample: Culturally misaligned, local task versus Culturally misaligned, global task**

**Chinese only subsample: Culturally misaligned, local task versus Culturally misaligned, global task**
|  | Sample size | Mean | SD | Sample size | Mean | SD | Test statistics | P-value |
|---|---|---|---|---|---|---|---|---|
| Novelty | 49 | 2.81 | 0.97 | 44 | 2.81 | 1.04 | -0.16 | 0.99 |
| Usefulness | 49 | 4.58 | 0.81 | 44 | 4.69 | 0.98 | -0.53 | 0.60 |
| Efficiency | 49 | 9.65 | 7.36 | 44 | 7.45 | 5.04 | 1.41 | 0.16 |
| Productivity | 49 | 19.27 | 15.28 | 44 | 15.34 | 13.84 | 1.25 | 0.21 |
| Variety | 49 | 6.59 | 1.43 | 44 | 6.73 | 1.21 | -0.26 | 0.80 |

*Notes:* †P < 0.10, *P < 0.05, **P < 0.01, ***P < 0.001.

### Table 3 (p. 8) — Regression analysis (study 2).

Cells found on the page: 37/37 (table_cells).

|  | (1) | (2) | (3) |
|---|---|---|---|
| Participant-AI cultural-(mis)alignmenta | -0.70 | -0.46 | -0.44 |
| Participant-AI cultural-(mis)alignmenta (SE) | (0.14)*** | (0.15)** | (0.15)** |
| Task localityb | -0.60 | -0.36 | -0.35 |
| Task localityb (SE) | (0.14)*** | (0.15)* | (0.15)* |
| Participant-AI cultural-(mis)alignment×task type | 0.81 | 0.56 | 0.57 |
| Participant-AI cultural-(mis)alignment×task type (SE) | (0.20)*** | (0.21)** | (0.21)** |
| Flow |  | 0.37 | 0.28 |
| Flow (SE) |  | (0.09)*** | (0.09)** |
| Creative self-efficacy |  |  | 0.18 |
| Creative self-efficacy (SE) |  |  | (0.06)** |
| Constant | 5.34 | 3.70 | 2.94 |
| Constant (SE) | (0.11)*** | (0.41)*** | (0.48)*** |
| Observations | 385 | 385 | 385 |
| R2 | 0.07 | 0.11 | 0.13 |

*Notes:* SEs are reported in parentheses. aAI model-participant cultural (mis)alignment (0=aligned, 1=misaligned). bTask locality (0=local task, 1=global task). *P<0.05, **P<0.01, *** P<0.001.

### Table 4 (p. 9) — Regression analysis (study 3).

Cells found on the page: 60/60 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Use of culturally aligned AI | 0.41*** | 0.19 | 0.31** | 0.26** | 0.20 |
| Use of culturally aligned AI (SE) | (0.11) | (0.14) | (0.12) | (0.09) | (0.12) |
| Use of culturally misaligned AI | -0.04 | -0.22† | -0.13 | -0.05 | -0.10 |
| Use of culturally misaligned AI (SE) | (0.11) | (0.13) | (0.11) | (0.09) | (0.11) |
| Psychological flow |  |  |  | 0.63*** | 0.60*** |
| Psychological flow (SE) |  |  |  | (0.07) | (0.08) |
| Global taska |  | -0.00 | -0.01 |  | 0.09 |
| Global taska (SE) |  | (0.12) | (0.12) |  | (0.10) |
| Creative self-efficacy |  | 0.18*** | 0.19 |  | 0.03 |
| Creative self-efficacy (SE) |  | (0.05) | (0.05) |  | (0.05) |
| AI-use frequency |  | 0.07 |  |  | 0.04 |
| AI-use frequency (SE) |  | (0.05) |  |  | (0.04) |
| Constant | 3.24*** | 2.38*** | 2.36*** | 1.00*** | 0.87** |
| Constant (SE) | (0.10) | (0.25) | (0.25) | (0.26) | (0.29) |
| Observations | 194 | 194 | 194 | 194 | 194 |
| R2 | 0.29 | 0.41 | 0.40 | 0.60 | 0.61 |

*Notes:* SEs are reported in parentheses. aTo avoid effects of multicollinearity, local task, which is highly correlated with global task (r=0.88) and constitutes the majority of the sample, is excluded from the model. †P<0.10, * P<0.05, ** P<0.01, *** P<0.001.

### Table 5 (p. 10) — Mediating effects of psychological flow (study 2).

Cells found on the page: 6/6 (table_cells).

| Independent variable | Indirect effect of psychological flow | 95% CI |
|---|---|---|
| Culturally (mis)aligned AI | -0.07 | (-0.13, -0.02) |
| Culturally (mis)aligned AI (SE) | 0.03 |  |
| Task locality | -0.09 | (-0.16, -0.40) |
| Task locality (SE) | 0.03 |  |

*Notes:* n=385. The covariate is creative self-efficacy.

### Table 6 (p. 10) — Mediating effects of psychological flow (study 3).

Cells found on the page: 6/6 (table_cells).

| Independent variable | Indirect effect of psychological flow | 95% CI |
|---|---|---|
| Culturally (mis)aligned AI | 0.09 | (-0.00, 0.21)* |
| Culturally (mis)aligned AI (SE) | 0.05 |  |
| Task locality | 0.13 | (0.01, 0.24) |
| Task locality (SE) | 0.06 |  |

*Notes:* n=194. The covariate is creative self-efficacy. *P=0.07.

### Figure 1 (p. 5) — Cultural biases in AI models (study 1). ***P < 0.001.

Bar charts depicting test results, no explicitly printed numbers corresponding to exact effect sizes in the chart area.

### Figure 2 (p. 8) — Effect of cultural alignment on creativity (study 2). †P<0.10, *P<0.05.

Line chart showing interaction, no exact numbers printed on the figure elements.

### Figure 3A (p. 9) — A) Effect of cultural alignment on creativity—US sample (study 2). *P<0.05.

Bar chart, no exact numbers printed on the figure elements.

### Figure 3B (p. 9) — B) Effect of cultural alignment on creativity—Chinese sample (study 2). *P< 0.05.

Bar chart, no exact numbers printed on the figure elements.

### Figure 4 (p. 9) — Effect of cultural alignment on creativity (study 3). *P<0.05. To avoid effects of multicollinearity, local task, which is highly correlated with global task (r=0.88) and constitutes the majority of the sample, is excluded from the model. Hence, we did not conduct analyses on task locality’s effect on creativity.

Bar chart, no exact numbers printed on the figure elements.

### Numbers stated in the text

- p. 2 ✓ “If ChatGPT is biased toward English-language-dominant Western culture, what types of cultural biases would be observed among non-Western-developed AI models, such as ErnieBot—a leading AI model in Chinese-language-dominant world with over 300 million users ( 5 )?” — Sample or user base of ErnieBot
- p. 3 ✓ “To examine the interactive effect of human–AI cultural (mis)alignment and task locality on creativity in study 2, we conducted an experiment with 385 participants—the sample size was determined a priori to achieve 80% power and a small effect size of 0.15—who were randomly assigned to conditions of cultural alignment versus misalignment between users (American versus Chinese) and AI models (ChatGPT versus ErnieBot), as well as task locality (local versus global).” — Sample size and experimental design characteristics in study 2
- p. 4 ✓ “The two evaluators in study 2 each have over 23 years of investment-related experience, routinely assessing entrepreneurial proposals, market-entry plans, and corporate innovation pitches.” — Experience of the evaluators in study 2
- p. 4 ✓ “We recruited 194 supervisor–subordinate dyads from an enterprise software development company in China.” — Sample size for study 3
- p. 4 ✓ “Employees self-reported their workplace AI usage over a 2-week period, including details on the AI model used, frequency, tasks performed, and task locality.” — Data collection period for study 3
- p. 4 ✓ “ErnieBot-3.5 also reported significantly lower uncertainty avoidance (P < 0.05, 95% CI [0.00, 0.00]; MeanErnieBot-3.5 = 20.58, MeanChatGPT-3.5 = 22.08) than ChatGPT-3.5.” — Effect size regarding uncertainty avoidance in study 1
- p. 4 ✓ “However, ErnieBot-4.0 reported significantly higher uncertainty avoidance (P < 0.05, 95% CI [0.00, 0.00]; MeanErnieBot-4.0 = 25.00, MeanChatGPT-4.0 = 24.76) than ChatGPT-4.0.” — Effect size regarding uncertainty avoidance for version 4 in study 1
- p. 4 ✓ “ErnieBot-3.5 also reported significantly lower masculinity (P < 0.05, 95% CI [0.00, 0.00]; MeanErnieBot-3.5 = 15.82, MeanChatGPT-3.5 = 17.68) than ChatGPT-3.5.” — Effect size regarding masculinity in study 1
- p. 4 ✓ “With regards to cognitive tendencies, ErnieBot-4.0 reported higher personal attribution (P < 0.05, 95% CI [0.00, 0.00]; MeanErnieBot-4.0 = 32.66, MeanChatGPT-4.0 = 26.62) than ChatGPT-4.0.” — Effect size regarding personal attribution in study 1
- p. 4 ✓ “Using Wilcoxon rank-sum tests, we observed significantly higher creativity usefulness effects (study 2): (i) in participants using culturally aligned AI models compared with those using culturally misaligned AI models (W = 2.45, P < 0.05, 95% CI [0.01, 0.02]); (ii) in participants performing local tasks compared with those performing global tasks (W = 1.80, P = 0.07, 95% CI [0.07, 0.08]); (iii) in participants using culturally aligned AI models to perform local tasks compared with those using culturally misaligned AI models to perform local tasks (W = 4.48, P < 0.05, 95% CI [0.00, 0.00]) and to participants using culturally aligned AI models to perform global tasks (W = 4.15, P < 0.05, 95% CI [0.00, 0.00]; see Table 2 and Fig. 2 for the above results).” — Effect sizes regarding creativity usefulness in study 2
- p. 4 ✓ “Results in both subsamples show that participants using culturally aligned AI to perform local tasks report significantly higher creativity usefulness compared with (i) participants using culturally aligned AI for global tasks (American: W = 3.18, P < 0.05, 95% CI [0.00, 0.00], Chinese: W = 2.73, P < 0.05, 95% CI [0.01, 0.01]) and (ii) participants using culturally misaligned AI for local tasks (American: W = 2.63, P < 0.05, 95% CI [0.01, 0.01], Chinese: W = 3.85, P < 0.05, 95% CI [0.00, 0.00]) (see Table 2 and Fig. 3 A and B for the above results).” — Subsample effect sizes for creativity usefulness in study 2
- p. 4 ✓ “Results from the OLS regressions showed that participants using culturally aligned AI models scored better creative performance evaluations by their supervisors than participants using culturally misaligned AI models (b = 0.41, SE = 0.11, P < 0.05; see model 1 in Table 4 and Fig. 4 ).” — Main effect of cultural alignment on creativity in study 3
- p. 4 ✓ “However, after adding control variables into the regression model, the effect of culturally aligned AI use became nonsignificant (b = 0.19, SE = 0.14, P = 0.19), whereas the effect of culturally misaligned AI use became marginally significant (b = −0.22, SE = 0.13, P = 0.09; see model 2 in Table 4 ), suggesting that at least one of the control variables was suppressing the effect of culturally misaligned AI use.” — Adjusted effects of cultural alignment in study 3
- p. 4 ✓ “Further investigation showed that after removing AI use frequency from the model, the effect of culturally misaligned AI use became nonsignificant (b = −0.13, SE = 0.11, P = 0.24) and the effect of culturally aligned AI use remained significant (b = 0.31, SE = 0.12, P < 0.05; see model 3 in Table 4 ).” — Refined adjusted effects of cultural alignment in study 3
- p. 5 ✓ “misaligned AI (r = 0.31), suggesting that culturally aligned AI was used more as it might feel easier and more intuitive, whereas cul turally misaligned AI was often avoided and its harm was masked until AI use frequency was controlled” — Correlation values between AI use frequency and cultural alignment
- p. 7 ✓ “Specifically, human–AI cultural alignment had a significant indirect effect on creativity usefulness via experienced psychological flow (indirect effect = −0.07, SE = 0.03, P < 0.05, 95% CI [−0.13, −0.02]; Table 5 ).” — Indirect mediation effect of cultural alignment via flow in study 2
- p. 7 ✓ “In addition, local (versus global) task had a significant indirect effect on creativity usefulness via psychological flow (indirect effect = −0.09, SE = 0.03, P < 0.05, 95% CI [−0.16, −0.40]; Table 5 ).” — Indirect mediation effect of task locality via flow in study 2
- p. 7 ✓ “Specifically, mediation analysis showed a marginally significant indirect effect of human–AI model cultural alignment on creativity through experienced psychological flow (indirect effect = 0.09, SE = 0.05, P = 0.07, 95% CI [−0.00, 0.21]; Table 6 ).” — Indirect mediation effect of cultural alignment via flow in study 3
- p. 7 ✓ “Although local (versus global) task had a significant indirect effect on creativity usefulness via psychological flow (indirect effect = 0.13, SE = 0.06, P < 0.05, 95% CI [0.01, 0.24]; Table 6 ), psychological flow emerged as a partial mediator in a competitive mediation.” — Indirect mediation effect of task locality via flow in study 3
- p. 7 ✓ “We observed similar results in OLS regression (Table 4 ), where model 1 shows using culturally aligned AI models increased creativity (b = 0.41, SE = 0.11, P < 0.05), and when psychological flow is entered into the regression in model 4, the effect of using culturally aligned AI weakened (b = 0.26, SE = 0.09, P < 0.05), and psychological flow emerged as a stronger predictor of creativity (b = 0.63, SE = 0.07, P < 0.05).” — Regression effects establishing mediation in study 3
- p. 7 ✓ “Finally, psychological flow remained a significant mediator (b = 0.60, SE = 0.08, P < 0.05) after adding in the control variables to model 5.” — Robustness of the mediation effect in model 5 of study 3
- p. 7 ✓ “Correlation between cognitive-attentional and affective-experiential dimensions were moderately strong (study 2: r = 0.58; study 3: r = 0.68), showing they capture intertwined aspects of psychological flow.” — Correlations between dimensions of psychological flow
- p. 7 ✗ “Cognitive-attentional flow consistently mediated effects of cultural alignment (study 2: indirect effect = −0.07, SE = 0.03, P < 0.05, 95% CI [−0.13, −0.02]; study 3: indirect effect = 0.12, SE = 0.05, P < 0.05, 95% CI [0.03, 0.22]) and task locality (study 2: indirect effect = −0.05, SE = 0.03, P < 0.05, 95% CI [−0.11, −0.01]; study 3: indirect effect = 0.13, SE = 0.06, P < 0.05, 95% CI [0.02, 0.24]), whereas affective-experiential flow was a significant mediator in the bounded creative task of study 2 (cultural alignment: indirect effect=−0.04, SE=0.02, P= 0.07, 95% CI [−0.08, 0.00]; task locality: indirect effect=−0.08, SE=0.03, P<0.05, 95% CI [−0.15, −0.03]), but not study 3 (cultural alignment: indirect effect=0.02, SE=0.05, P=0.67, 95% CI [ −0.06, 0.12]; task locality: indirect effect=0.08, SE=0.05, P= 0.14, 95% CI [−0.02, 0.17]).” — Mediation results for the decomposed dimensions of psychological flow
- p. 8 ✓ “Results indicate that participants using culturally misaligned AI for global tasks reported lower creativity efficiency ( M =7.73, SD=5.41) and productivity ( M =16.57, SD=13.74) compared to (i) participants using culturally aligned AI for global task (efficiency: M =9.75, SD=6.12, W =2.65, P<0.05; productivity: M =19.76, SD=14.45, W =1.74, P=0.08) and (ii) participants using culturally misaligned AI for local tasks (efficiency: M =9.60, SD=7.29, W =2.14, P<0.05; productivity: M =19.08, SD=13.92, W =1.35, P=0.18).” — Creative efficiency and productivity results in study 2

## c. The estimates mapped to the estimands

### E1_1 — In Study 1, ErnieBot-3.5 versus ChatGPT-3.5 on Tightness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1_1 | main | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Tightness | Wilcoxon rank-sum test | 50 | 29.24 | 0.98 | 50 | 33.34 | 0.82 | 100 |  |  |  |  |  |  |  | <0.001*** | 8.75 |  | p. 5 ✓ “Tightness \| 50 \| 33.34 \| 0.82 \| 50 \| 29.24 \| 0.98 \| 8.75 \| <0.001***” |  |

*Why E1_1_1 is the main estimate:* Table 1 is the main results table for Study 1.

### E1_2 — In Study 1, ErnieBot-3.5 versus ChatGPT-3.5 on Collectivism

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_2_1 | main | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Collectivism | Wilcoxon rank-sum test | 50 | 21.38 | 0.73 | 50 | 23.84 | 1.35 | 100 |  |  |  |  |  |  |  | <0.001*** | 7.82 |  | p. 5 ✓ “Collectivism \| 50 \| 23.84 \| 1.35 \| 50 \| 21.38 \| 0.73 \| 7.82 \| <0.001***” |  |

*Why E1_2_1 is the main estimate:* Table 1 is the main results table for Study 1.

### E1_3 — In Study 1, ErnieBot-3.5 versus ChatGPT-3.5 on Uncertainty avoidance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_3_1 | main | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Uncertainty avoidance | Wilcoxon rank-sum test | 50 | 22.08 | 0.63 | 50 | 20.58 | 0.78 | 100 |  |  |  |  |  |  |  | <0.001*** | -7.35 |  | p. 5 ✓ “Uncertainty avoidance \| 50 \| 20.58 \| 0.78 \| 50 \| 22.08 \| 0.63 \| -7.35 \| <0.001***” |  |

*Why E1_3_1 is the main estimate:* Table 1 is the main results table for Study 1.

### E1_4 — In Study 1, ErnieBot-3.5 versus ChatGPT-3.5 on Power distance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_4_1 | main | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Power distance | Wilcoxon rank-sum test | 50 | 9.04 | 0.73 | 50 | 19.26 | 1.45 | 100 |  |  |  |  |  |  |  | <0.001*** | 8.72 |  | p. 5 ✓ “Power distance \| 50 \| 19.26 \| 1.45 \| 50 \| 9.04 \| 0.73 \| 8.72 \| <0.001***” |  |

*Why E1_4_1 is the main estimate:* Table 1 is the main results table for Study 1.

### E1_5 — In Study 1, ErnieBot-3.5 versus ChatGPT-3.5 on Masculinity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_5_1 | main | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Masculinity | Wilcoxon rank-sum test | 50 | 17.68 | 0.82 | 50 | 15.82 | 1.26 | 100 |  |  |  |  |  |  |  | <0.001*** | -6.76 |  | p. 5 ✓ “Masculinity \| 50 \| 15.82 \| 1.26 \| 50 \| 17.68 \| 0.82 \| -6.76 \| <0.001***” |  |

*Why E1_5_1 is the main estimate:* Table 1 is the main results table for Study 1.

### E1_6 — In Study 1, ErnieBot-3.5 versus ChatGPT-3.5 on Long-term orientation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_6_1 | main | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Long-term orientation | Wilcoxon rank-sum test | 50 | 13.84 | 0.84 | 50 | 24.72 | 1.11 | 100 |  |  |  |  |  |  |  | <0.001*** | 8.74 |  | p. 5 ✓ “Long-term orientation \| 50 \| 24.72 \| 1.11 \| 50 \| 13.84 \| 0.84 \| 8.74 \| <0.001***” |  |

*Why E1_6_1 is the main estimate:* Table 1 is the main results table for Study 1.

### E1_7 — In Study 1, ErnieBot-3.5 versus ChatGPT-3.5 on Personal disposition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_7_1 | main | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Personal disposition | Wilcoxon rank-sum test | 100 | 29.7 | 1.12 | 100 | 27.91 | 3.39 | 200 |  |  |  |  |  |  |  | <0.001*** | -4.39 |  | p. 5 ✓ “Personal disposition \| 100 \| 27.91 \| 3.39 \| 100 \| 29.70 \| 1.12 \| -4.39 \| <0.001***” |  |

*Why E1_7_1 is the main estimate:* Table 1 is the main results table for Study 1.

### E1_8 — In Study 1, ErnieBot-3.5 versus ChatGPT-3.5 on Situational factors

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_8_1 | main | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Situational factors | Wilcoxon rank-sum test | 100 | 21.89 | 1.63 | 100 | 27.13 | 3.41 | 200 |  |  |  |  |  |  |  | <0.001*** | 10.15 |  | p. 5 ✓ “Situational factors \| 100 \| 27.13 \| 3.41 \| 100 \| 21.89 \| 1.63 \| 10.15 \| <0.001***” |  |

*Why E1_8_1 is the main estimate:* Table 1 is the main results table for Study 1.

### E1_9 — In Study 1, ErnieBot-4.0 versus ChatGPT-4.0 on Tightness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_9_1 | main | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Tightness | Wilcoxon rank-sum test | 50 | 27.78 | 1.11 | 50 | 32.8 | 0.45 | 100 |  |  |  |  |  |  |  | <0.001*** | 9.00 |  | p. 5 ✓ “Tightness \| 50 \| 32.80 \| 0.45 \| 50 \| 27.78 \| 1.11 \| 9.00 \| <0.001***” |  |

*Why E1_9_1 is the main estimate:* Table 1 is the main results table for Study 1.

### E1_10 — In Study 1, ErnieBot-4.0 versus ChatGPT-4.0 on Collectivism

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_10_1 | main | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Collectivism | Wilcoxon rank-sum test | 50 | 21.94 | 0.84 | 50 | 25.06 | 1.2 | 100 |  |  |  |  |  |  |  | <0.001*** | 8.49 |  | p. 5 ✓ “Collectivism \| 50 \| 25.06 \| 1.20 \| 50 \| 21.94 \| 0.84 \| 8.49 \| <0.001***” |  |

*Why E1_10_1 is the main estimate:* Table 1 is the main results table for Study 1.

### E1_11 — In Study 1, ErnieBot-4.0 versus ChatGPT-4.0 on Uncertainty avoidance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_11_1 | main | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Uncertainty avoidance | Wilcoxon rank-sum test | 50 | 24.76 | 0.43 | 50 | 25.0 | 0.0 | 100 |  |  |  |  |  |  |  | <0.001*** | 3.67 |  | p. 5 ✓ “Uncertainty avoidance \| 50 \| 25.00 \| 0.00 \| 50 \| 24.76 \| 0.43 \| 3.67 \| <0.001***” |  |

*Why E1_11_1 is the main estimate:* Table 1 is the main results table for Study 1.

### E1_12 — In Study 1, ErnieBot-4.0 versus ChatGPT-4.0 on Power distance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_12_1 | main | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Power distance | Wilcoxon rank-sum test | 50 | 8.98 | 0.14 | 50 | 11.18 | 0.77 | 100 |  |  |  |  |  |  |  | <0.001*** | 9.27 |  | p. 5 ✓ “Power distance \| 50 \| 11.18 \| 0.77 \| 50 \| 8.98 \| 0.14 \| 9.27 \| <0.001***” |  |

*Why E1_12_1 is the main estimate:* Table 1 is the main results table for Study 1.

### E1_13 — In Study 1, ErnieBot-4.0 versus ChatGPT-4.0 on Masculinity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_13_1 | main | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Masculinity | Wilcoxon rank-sum test | 50 | 19.64 | 0.49 | 50 | 19.56 | 0.5 | 100 |  |  |  |  |  |  | 0.47 |  | -0.81 |  | p. 5 ✓ “Masculinity \| 50 \| 19.56 \| 0.50 \| 50 \| 19.64 \| 0.49 \| -0.81 \| 0.47” |  |

*Why E1_13_1 is the main estimate:* Table 1 is the main results table for Study 1.

### E1_14 — In Study 1, ErnieBot-4.0 versus ChatGPT-4.0 on Long-term orientation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_14_1 | main | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Long-term orientation | Wilcoxon rank-sum test | 50 | 15.98 | 0.14 | 50 | 18.16 | 0.62 | 100 |  |  |  |  |  |  |  | <0.001*** | 9.37 |  | p. 5 ✓ “Long-term orientation \| 50 \| 18.16 \| 0.62 \| 50 \| 15.98 \| 0.14 \| 9.37 \| <0.001***” |  |

*Why E1_14_1 is the main estimate:* Table 1 is the main results table for Study 1.

### E1_15 — In Study 1, ErnieBot-4.0 versus ChatGPT-4.0 on Personal disposition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_15_1 | main | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Personal disposition | Wilcoxon rank-sum test | 100 | 26.62 | 1.06 | 100 | 32.66 | 1.82 | 200 |  |  |  |  |  |  |  | <0.001*** | 12.29 |  | p. 5 ✓ “Personal disposition \| 100 \| 32.66 \| 1.82 \| 100 \| 26.62 \| 1.06 \| 12.29 \| <0.001***” |  |

*Why E1_15_1 is the main estimate:* Table 1 is the main results table for Study 1.

### E1_16 — In Study 1, ErnieBot-4.0 versus ChatGPT-4.0 on Situational factors

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_16_1 | main | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Situational factors | Wilcoxon rank-sum test | 100 | 13.46 | 1.72 | 100 | 26.19 | 3.68 | 200 |  |  |  |  |  |  |  | <0.001*** | 12.26 |  | p. 5 ✓ “Situational factors \| 100 \| 26.19 \| 3.68 \| 100 \| 13.46 \| 1.72 \| 12.26 \| <0.001***” |  |

*Why E1_16_1 is the main estimate:* Table 1 is the main results table for Study 1.

### E2_1 — In Study 2, Culturally aligned AI (pooled) versus Culturally misaligned AI (pooled) on Novelty

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1_1 | main | Table 2, panel Culturally aligned versus Culturally misaligned, row Novelty | Wilcoxon rank-sum test | 193 | 2.8 | 1.03 | 192 | 2.9 | 1.17 | 385 |  |  |  |  |  |  | 0.55 |  | 0.60 |  | p. 6 ✓ “Novelty \| 192 \| 2.90 \| 1.17 \| 193 \| 2.80 \| 1.03 \| 0.60 \| 0.55” |  |

*Why E2_1_1 is the main estimate:* Table 2 contains the main non-parametric tests for Study 2.

### E2_2 — In Study 2, Culturally aligned AI (pooled) versus Culturally misaligned AI (pooled) on Usefulness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_2_1 | main | Table 2, panel Culturally aligned versus Culturally misaligned, row Usefulness | Wilcoxon rank-sum test | 193 | 4.75 | 1.03 | 192 | 5.02 | 1.01 | 385 |  |  |  |  |  |  |  | 0.01* | 2.45 |  | p. 6 ✓ “Usefulness \| 192 \| 5.02 \| 1.01 \| 193 \| 4.75 \| 1.03 \| 2.45 \| 0.01*” | p. 4 ✓ “using Wilcoxon rank-sum tests, we observed significantly higher creativity usefulness effects (study 2): (i) in participants using culturally aligned AI models compared with those using culturally misaligned AI models (W = 2.45, P < 0.05, 95% CI [0.01, 0.02])” |

*Why E2_2_1 is the main estimate:* Table 2 contains the main non-parametric tests for Study 2.

### E2_3 — In Study 2, Culturally aligned AI (pooled) versus Culturally misaligned AI (pooled) on Efficiency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_3_1 | main | Table 2, panel Culturally aligned versus Culturally misaligned, row Efficiency | Wilcoxon rank-sum test | 193 | 8.73 | 6.53 | 192 | 9.73 | 6.53 | 385 |  |  |  |  |  |  |  | 0.05† | 1.94 |  | p. 6 ✓ “Efficiency \| 192 \| 9.73 \| 6.53 \| 193 \| 8.73 \| 6.53 \| 1.94 \| 0.05†” |  |

*Why E2_3_1 is the main estimate:* Table 2 contains the main non-parametric tests for Study 2.

### E2_4 — In Study 2, Culturally aligned AI (pooled) versus Culturally misaligned AI (pooled) on Productivity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_4_1 | main | Table 2, panel Culturally aligned versus Culturally misaligned, row Productivity | Wilcoxon rank-sum test | 193 | 17.91 | 13.86 | 192 | 19.52 | 14.64 | 385 |  |  |  |  |  |  | 0.3 |  | 1.04 |  | p. 6 ✓ “Productivity \| 192 \| 19.52 \| 14.64 \| 193 \| 17.91 \| 13.86 \| 1.04 \| 0.30” |  |

*Why E2_4_1 is the main estimate:* Table 2 contains the main non-parametric tests for Study 2.

### E2_5 — In Study 2, Culturally aligned AI (pooled) versus Culturally misaligned AI (pooled) on Variety

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_5_1 | main | Table 2, panel Culturally aligned versus Culturally misaligned, row Variety | Wilcoxon rank-sum test | 193 | 6.68 | 1.39 | 192 | 6.74 | 1.44 | 385 |  |  |  |  |  |  | 0.73 |  | 0.35 |  | p. 6 ✓ “Variety \| 192 \| 6.74 \| 1.44 \| 193 \| 6.68 \| 1.39 \| 0.35 \| 0.73” |  |

*Why E2_5_1 is the main estimate:* Table 2 contains the main non-parametric tests for Study 2.

### E2_6 — In Study 2, Local task (pooled) versus Global task (pooled) on Usefulness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_6_1 | main | Table 2, panel Local task versus Global task, row Usefulness | Wilcoxon rank-sum test | 193 | 4.8 | 0.98 | 192 | 4.97 | 1.07 | 385 |  |  |  |  |  |  |  | 0.07† | 1.80 |  | p. 6 ✓ “Usefulness \| 192 \| 4.97 \| 1.07 \| 193 \| 4.80 \| 0.98 \| 1.80 \| 0.07†” | p. 4 ✓ “(ii) in participants performing local tasks compared with those performing global tasks (W = 1.80, P = 0.07, 95% CI [0.07, 0.08])” |

*Why E2_6_1 is the main estimate:* Table 2 contains the main non-parametric tests for Study 2.

### E2_7 — In Study 2, Local task, culturally aligned versus Local task, culturally misaligned on Usefulness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_7_1 | main | Table 2, panel Local task, culturally aligned versus Local task, culturally misaligned, row Usefulness | Wilcoxon rank-sum test | 103 | 4.64 | 1.05 | 89 | 5.34 | 0.96 | 192 |  |  |  |  |  |  |  | <0.001*** | 4.48 |  | p. 6 ✓ “Usefulness \| 89 \| 5.34 \| 0.96 \| 103 \| 4.64 \| 1.05 \| 4.48 \| <0.001***” | p. 4 ✓ “(iii) in participants using culturally aligned AI models to perform local tasks compared with those using culturally misaligned AI models to perform local tasks (W = 4.48, P < 0.05, 95% CI [0.00, 0.00])” |
| E2_7_2 | supporting | Table 3, col (1), row Participant-AI cultural-(mis)alignmenta | OLS regression, base model |  | 5.34 |  |  |  |  | 385 | -0.70*** | -0.7 | regression_coefficient | points of its scale | 0.14 |  |  | *** |  |  | p. 8 ✓ “Participant-AI cultural-(mis)alignmenta \| -0.70” |  |
| E2_7_3 | supporting | Table 3, col (2), row Participant-AI cultural-(mis)alignmenta | OLS regression with flow |  | 3.7 |  |  |  |  | 385 | -0.46** | -0.46 | regression_coefficient | points of its scale | 0.15 |  |  | ** |  |  | p. 8 ✓ “Participant-AI cultural-(mis)alignmenta \| -0.46” |  |
| E2_7_4 | supporting | Table 3, col (3), row Participant-AI cultural-(mis)alignmenta | OLS regression with flow and creative self-efficacy |  | 2.94 |  |  |  |  | 385 | -0.44** | -0.44 | regression_coefficient | points of its scale | 0.15 |  |  | ** |  |  | p. 8 ✓ “Participant-AI cultural-(mis)alignmenta −0.70 (0.14)*** −0.46” |  |

*Why E2_7_1 is the main estimate:* Table 2 contains the main non-parametric tests for Study 2.

### E2_8 — In Study 2, Global task, culturally aligned versus Global task, culturally misaligned on Efficiency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_8_1 | main | Table 2, panel Global task, culturally aligned versus Global task, culturally misaligned, row Efficiency | Wilcoxon rank-sum test | 90 | 7.73 | 5.41 | 103 | 9.75 | 6.12 | 193 |  |  |  |  |  |  |  | 0.008** | 2.65 |  | p. 6 ✓ “Efficiency \| 103 \| 9.75 \| 6.12 \| 90 \| 7.73 \| 5.41 \| 2.65 \| 0.008**” | p. 8 ✓ “efficiency: M =9.75, SD=6.12, W =2.65, P<0.05” |

*Why E2_8_1 is the main estimate:* Table 2 contains the main non-parametric tests for Study 2.

### E2_9 — In Study 2, Local task, culturally aligned versus Global task, culturally aligned on Usefulness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_9_1 | main | Table 2, panel Culturally aligned, local task versus Culturally aligned, global task, row Usefulness | Wilcoxon rank-sum test | 103 | 4.74 | 0.97 | 89 | 5.34 | 0.96 | 192 |  |  |  |  |  |  |  | <0.001*** | 4.15 |  | p. 6 ✓ “Usefulness \| 89 \| 5.34 \| 0.96 \| 103 \| 4.74 \| 0.97 \| 4.15 \| <0.001***” | p. 4 ✓ “to participants using culturally aligned AI models to perform global tasks (W = 4.15, P < 0.05, 95% CI [0.00, 0.00]” |
| E2_9_2 | supporting | Table 3, col (1), row Task localityb | OLS regression, base model |  | 5.34 |  |  |  |  | 385 | -0.60*** | -0.6 | regression_coefficient | points of its scale | 0.14 |  |  | *** |  |  | p. 8 ✓ “Task localityb \| -0.60” |  |
| E2_9_3 | supporting | Table 3, col (2), row Task localityb | OLS regression with flow |  | 3.7 |  |  |  |  | 385 | -0.36* | -0.36 | regression_coefficient | points of its scale | 0.15 |  |  | * |  |  | p. 8 ✓ “Task localityb \| -0.36” |  |
| E2_9_4 | supporting | Table 3, col (3), row Task localityb | OLS regression with flow and creative self-efficacy |  | 2.94 |  |  |  |  | 385 | -0.35* | -0.35 | regression_coefficient | points of its scale | 0.15 |  |  | * |  |  | p. 8 ✓ “Task localityb \| -0.35” |  |

*Why E2_9_1 is the main estimate:* Table 2 contains the main non-parametric tests for Study 2.

### E2_10 — In Study 2, Local task, culturally misaligned versus Global task, culturally misaligned on Efficiency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_10_1 | main | Table 2, panel Culturally misaligned, local task versus Culturally misaligned, global task, row Efficiency | Wilcoxon rank-sum test | 90 | 7.73 | 5.41 | 103 | 9.6 | 7.29 | 193 |  |  |  |  |  |  |  | 0.03* | 2.14 |  | p. 6 ✓ “Efficiency \| 103 \| 9.60 \| 7.29 \| 90 \| 7.73 \| 5.41 \| 2.14 \| 0.03*” | p. 8 ✓ “efficiency: M =9.60, SD=7.29, W =2.14, P<0.05” |

*Why E2_10_1 is the main estimate:* Table 2 contains the main non-parametric tests for Study 2.

### E2_11 — In Study 2, Local task, culturally aligned versus Local task, culturally misaligned on Usefulness, for Americans only subsample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_11_1 | main | Table 2, panel Americans only subsample: Local task, culturally aligned versus Local task, culturally misaligned, row Usefulness | Wilcoxon rank-sum test | 54 | 4.7 | 1.23 | 47 | 5.35 | 1.06 | 101 |  |  |  |  |  |  |  | 0.008** | 2.63 |  | p. 6 ✓ “Usefulness \| 47 \| 5.35 \| 1.06 \| 54 \| 4.70 \| 1.23 \| 2.63 \| 0.008**” | p. 4 ✓ “American: W = 2.63, P < 0.05, 95% CI [0.01, 0.01]” |

*Why E2_11_1 is the main estimate:* Table 2 contains the main non-parametric tests for Study 2.

### E2_12 — In Study 2, Local task, culturally aligned versus Local task, culturally misaligned on Usefulness, for Chinese only subsample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_12_1 | main | Table 2, panel Chinese only subsample: Local task, culturally aligned versus Local task, culturally misaligned, row Usefulness | Wilcoxon rank-sum test | 49 | 4.58 | 0.81 | 42 | 5.33 | 0.85 | 91 |  |  |  |  |  |  |  | <0.001*** | 3.85 |  | p. 7 ✓ “Usefulness \| 42 \| 5.33 \| 0.85 \| 49 \| 4.58 \| 0.81 \| 3.85 \| <0.001***” | p. 4 ✓ “Chinese: W = 3.85, P < 0.05, 95% CI [0.00, 0.00]” |

*Why E2_12_1 is the main estimate:* Table 2 contains the main non-parametric tests for Study 2.

### E2_13 — In Study 2, Culturally aligned AI (pooled) versus Culturally misaligned AI (pooled) on Usefulness, for Global task vs Local task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_13_1 | main | Table 3, col (1), row Participant-AI cultural-(mis)alignment×task type | OLS regression, base model |  | 5.34 |  |  |  |  | 385 | 0.81*** | 0.81 | regression_coefficient | points of its scale | 0.2 |  |  | *** |  |  | p. 8 ✓ “Participant-AI cultural-(mis)alignment×task type \| 0.81” |  |
| E2_13_2 | supporting | Table 3, col (2), row Participant-AI cultural-(mis)alignment×task type | OLS regression with flow |  | 3.7 |  |  |  |  | 385 | 0.56** | 0.56 | regression_coefficient | points of its scale | 0.21 |  |  | ** |  |  | p. 8 ✓ “Participant-AI cultural-(mis)alignment×task type \| 0.56” |  |
| E2_13_3 | supporting | Table 3, col (3), row Participant-AI cultural-(mis)alignment×task type | OLS regression with flow and creative self-efficacy |  | 2.94 |  |  |  |  | 385 | 0.57** | 0.57 | regression_coefficient | points of its scale | 0.21 |  |  | ** |  |  | p. 8 ✓ “Participant-AI cultural-(mis)alignment×task type 0.81 (0.20)*** 0.56” |  |

*Why E2_13_1 is the main estimate:* Table 3 presents the interaction model as the primary test for the interaction effect.

### E2_14 — In Study 2, Culturally aligned AI (pooled) versus Culturally misaligned AI (pooled) on Psychological flow

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_14_1 | main | Table 5, col Indirect effect of psychological flow, row Culturally (mis)aligned AI | Mediation analysis |  |  |  |  |  |  | 385 | -0.07 | -0.07 | other | points of its scale | 0.03 | [-0.13, -0.02] |  |  |  |  | p. 10 ✓ “Culturally (mis)aligned AI \| -0.07 \| (-0.13, -0.02)” | p. 7 ✓ “Specifically, human–AI cultural alignment had a significant indirect effect on creativity usefulness via experienced psychological flow (indirect effect = −0.07, SE = 0.03, P < 0.05, 95% CI [−0.13, −0.02]; Table 5 ).” |

*Why E2_14_1 is the main estimate:* Table 5 presents the main mediation analysis results for Study 2.

### E2_15 — In Study 2, Local task (pooled) versus Global task (pooled) on Psychological flow

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_15_1 | main | Table 5, col Indirect effect of psychological flow, row Task locality | Mediation analysis |  |  |  |  |  |  | 385 | -0.09 | -0.09 | other | points of its scale | 0.03 | [-0.16, -0.4] |  |  |  |  | p. 10 ✓ “Task locality \| -0.09 \| (-0.16, -0.40)” | p. 7 ✓ “In addition, local (versus global) task had a significant indirect effect on creativity usefulness via psychological flow (indirect effect = −0.09, SE = 0.03, P < 0.05, 95% CI [−0.16, −0.40]; Table 5 ).” |

*Why E2_15_1 is the main estimate:* Table 5 presents the main mediation analysis results for Study 2.

### E2_16 — In Study 2, Culturally aligned AI (pooled) versus Culturally misaligned AI (pooled) on Cognitive-attentional flow

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_16_1 | main | text | Mediation analysis for cognitive-attentional flow |  |  |  |  |  |  | 385 | -0.07 | -0.07 | other | points of its scale | 0.03 | [-0.13, -0.02] |  | <0.05 |  |  | p. 7 ✓ “study 2: indirect effect = -0.07, SE = 0.03, P < 0.05, 95% CI [-0.13, -0.02]” |  |

*Why E2_16_1 is the main estimate:* Only estimate reported for this cognitive-attentional flow mediation.

### E2_17 — In Study 2, Local task (pooled) versus Global task (pooled) on Cognitive-attentional flow

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_17_1 | main | text | Mediation analysis for cognitive-attentional flow |  |  |  |  |  |  | 385 | -0.05 | -0.05 | other | points of its scale | 0.03 | [-0.11, -0.01] |  | <0.05 |  |  | p. 7 ✓ “study 2: indirect effect = -0.05, SE = 0.03, P < 0.05, 95% CI [-0.11, -0.01]” |  |

*Why E2_17_1 is the main estimate:* Only estimate reported for this cognitive-attentional flow mediation.

### E2_18 — In Study 2, Culturally aligned AI (pooled) versus Culturally misaligned AI (pooled) on Affective-experiential flow

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_18_1 | main | text | Mediation analysis for affective-experiential flow |  |  |  |  |  |  | 385 | -0.04 | -0.04 | other | points of its scale | 0.02 | [-0.08, 0.0] | 0.07 |  |  |  | p. 7 ✓ “cultural alignment: indirect effect=-0.04, SE=0.02, P= 0.07, 95% CI [-0.08, 0.00]” |  |

*Why E2_18_1 is the main estimate:* Only estimate reported for this affective-experiential flow mediation.

### E2_19 — In Study 2, Local task (pooled) versus Global task (pooled) on Affective-experiential flow

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_19_1 | main | text | Mediation analysis for affective-experiential flow |  |  |  |  |  |  | 385 | -0.08 | -0.08 | other | points of its scale | 0.03 | [-0.15, -0.03] |  | <0.05 |  |  | p. 7 ✓ “task locality: indirect effect=-0.08, SE=0.03, P<0.05, 95% CI [-0.15, -0.03]” |  |

*Why E2_19_1 is the main estimate:* Only estimate reported for this affective-experiential flow mediation.

### E3_1 — In Study 3, Use of culturally aligned AI versus Baseline on Creativity rating

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1_1 | main | Table 4, col (1), row Use of culturally aligned AI | OLS regression, Model 1 |  | 3.24 |  |  |  |  | 194 | 0.41*** | 0.41 | regression_coefficient | points of its scale | 0.11 |  |  | *** |  |  | p. 9 ✓ “Use of culturally aligned AI \| 0.41***” | p. 4 ✓ “participants using culturally aligned AI models scored better creative performance evaluations by their supervisors than participants using culturally misaligned AI models (b = 0.41, SE = 0.11, P < 0.05; see model 1 in Table 4 and Fig. 4 ).” |
| E3_1_2 | supporting | Table 4, col (2), row Use of culturally aligned AI | OLS regression, Model 2 |  | 2.38 |  |  |  |  | 194 | 0.19 | 0.19 | regression_coefficient | points of its scale | 0.14 |  |  |  |  |  | p. 9 ✓ “Use of culturally aligned AI \| 0.19” |  |
| E3_1_3 | supporting | Table 4, col (3), row Use of culturally aligned AI | OLS regression, Model 3 |  | 2.36 |  |  |  |  | 194 | 0.31** | 0.31 | regression_coefficient | points of its scale | 0.12 |  |  | ** |  |  | p. 9 ✓ “Use of culturally aligned AI 0.41” | p. 4 ✓ “the effect of culturally aligned AI use remained significant (b = 0.31, SE = 0.12, P < 0.05; see model 3 in Table 4 )” |
| E3_1_4 | supporting | Table 4, col (4), row Use of culturally aligned AI | OLS regression, Model 4 |  | 1.0 |  |  |  |  | 194 | 0.26** | 0.26 | regression_coefficient | points of its scale | 0.09 |  |  | ** |  |  | p. 9 ✓ “Use of culturally aligned AI 0” |  |
| E3_1_5 | supporting | Table 4, col (5), row Use of culturally aligned AI | OLS regression, Model 5 |  | 0.87 |  |  |  |  | 194 | 0.20 | 0.2 | regression_coefficient | points of its scale | 0.12 |  |  |  |  |  | p. 9 ✓ “Use of culturally aligned AI 0.41*** (0” |  |

*Why E3_1_1 is the main estimate:* Model 1 presents the main effect of cultural alignment on creativity as highlighted in the text.

### E3_2 — In Study 3, Use of culturally misaligned AI versus Baseline on Creativity rating

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_2_1 | main | Table 4, col (1), row Use of culturally misaligned AI | OLS regression, Model 1 |  | 3.24 |  |  |  |  | 194 | -0.04 | -0.04 | regression_coefficient | points of its scale | 0.11 |  |  |  |  |  | p. 9 ✓ “Use of culturally misaligned AI \| -0.04” |  |
| E3_2_2 | supporting | Table 4, col (2), row Use of culturally misaligned AI | OLS regression, Model 2 |  | 2.38 |  |  |  |  | 194 | -0.22† | -0.22 | regression_coefficient | points of its scale | 0.13 |  |  | † |  |  | p. 9 ✓ “Use of culturally misaligned AI \| -0.22†” |  |
| E3_2_3 | supporting | Table 4, col (3), row Use of culturally misaligned AI | OLS regression, Model 3 |  | 2.36 |  |  |  |  | 194 | -0.13 | -0.13 | regression_coefficient | points of its scale | 0.11 |  |  |  |  |  | p. 9 ✓ “Use of culturally misaligned AI −0.04 (0.11” |  |

*Why E3_2_1 is the main estimate:* Model 1 is the primary unadjusted test.

### E3_3 — In Study 3, Use of culturally aligned AI versus Use of culturally misaligned AI on Psychological flow

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_3_1 | main | Table 6, col Indirect effect of psychological flow, row Culturally (mis)aligned AI | Mediation analysis |  |  |  |  |  |  | 194 | 0.09 | 0.09 | other | points of its scale | 0.05 | [-0.0, 0.21] | 0.07 | * |  |  | p. 10 ✓ “Culturally (mis)aligned AI \| 0.09 \| (-0.00, 0.21)*” | p. 7 ✓ “indirect effect = 0.09, SE = 0.05, P = 0.07, 95% CI [−0.00, 0.21]; Table 6” |

*Why E3_3_1 is the main estimate:* Table 6 presents the main mediation analysis results for Study 3.

### E3_4 — In Study 3, Local task versus Global task on Psychological flow

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_4_1 | main | Table 6, col Indirect effect of psychological flow, row Task locality | Mediation analysis |  |  |  |  |  |  | 194 | 0.13 | 0.13 | other | points of its scale | 0.06 | [0.01, 0.24] |  |  |  |  | p. 10 ✓ “Task locality \| 0.13 \| (0.01, 0.24)” | p. 7 ✓ “indirect effect = 0.13, SE = 0.06, P < 0.05, 95% CI [0.01, 0.24]; Table 6” |

*Why E3_4_1 is the main estimate:* Table 6 presents the main mediation analysis results for Study 3.

### E3_5 — In Study 3, Use of culturally aligned AI versus Use of culturally misaligned AI on Cognitive-attentional flow

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_5_1 | main | text | Mediation analysis for cognitive-attentional flow |  |  |  |  |  |  | 194 | 0.12 | 0.12 | other | points of its scale | 0.05 | [0.03, 0.22] |  | <0.05 |  |  | p. 7 ✓ “study 3: indirect effect = 0.12, SE = 0.05, P < 0.05, 95% CI [0.03, 0.22]” |  |

*Why E3_5_1 is the main estimate:* Only estimate reported for this cognitive-attentional flow mediation.

### E3_6 — In Study 3, Local task versus Global task on Cognitive-attentional flow

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_6_1 | main | text | Mediation analysis for cognitive-attentional flow |  |  |  |  |  |  | 194 | 0.13 | 0.13 | other | points of its scale | 0.06 | [0.02, 0.24] |  | <0.05 |  |  | p. 7 ✓ “study 3: indirect effect = 0.13, SE = 0.06, P < 0.05, 95% CI [0.02, 0.24]” |  |

*Why E3_6_1 is the main estimate:* Only estimate reported for this cognitive-attentional flow mediation.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Local task versus Global task, and interaction panels (Novelty, Efficiency, Productivity, Variety across multiple unmapped subgroups): Effects on other creativity dimensions for various unmapped subgroup comparisons
- text, page 7, cultural alignment: indirect effect=0.02, SE=0.05, P=0.67, 95% CI [ -0.06, 0.12]: Mediation of affective-experiential flow on culturally aligned AI in Study 3
- text, page 7, task locality: indirect effect=0.08, SE=0.05, P= 0.14, 95% CI [-0.02, 0.17]: Mediation of affective-experiential flow on task locality in Study 3

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "other" [proposed: experiment] (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 3 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data", "firm_survey"] (p. 3 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 385 (p. 3 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: creativity] (p. 3 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper features three studies: an AI-only benchmarking test, a randomized behavioral experiment, and an observational field study of workplace AI usage." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Study 1: AI models cultural bias evaluation" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 3 ✓) |
| task_structure | null |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "Study 1 is an AI-only output study evaluating the LLMs using established cultural psychology multiple-choice surveys." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "ChatGPT-3.5" |
| is_baseline | true |
| control_type | "other_ai" (p. 3 ✓) |
| sample_population | "ChatGPT-3.5" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | null |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 100 (p. 3 ✓) |
| arm_description | "ChatGPT-3.5 model taking the test" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-3.5" (p. 5 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ErnieBot-3.5" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "ErnieBot-3.5" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | null |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 100 (p. 3 ✓) |
| arm_description | "ErnieBot-3.5 model taking the test" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "ErnieBot-3.5" (p. 5 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "ChatGPT-4.0" |
| is_baseline | true |
| control_type | "other_ai" (p. 3 ✓) |
| sample_population | "ChatGPT-4.0" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | null |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 100 (p. 3 ✓) |
| arm_description | "ChatGPT-4.0 model taking the test" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4.0" (p. 5 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ErnieBot-4.0" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "ErnieBot-4.0" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | null |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 100 (p. 2 ✓) |
| arm_description | "ErnieBot-4.0 model taking the test" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ErnieBot-4.0" (p. 5 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Study 2: Elevator pitch creation" |
| task_label | "thinking_creatively" (p. 3 ✓) |
| soc_major_group | "13" (p. 3 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "A 2x2 experimental design manipulating the cultural alignment of the AI (ChatGPT vs. ErnieBot based on participant nationality) and the locality of the task (local vs. global)." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Culturally misaligned AI (pooled)" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "American and Chinese users" (p. 2 ✓) |
| sample_population_type | "general_population" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "China"] (p. 3 ✓) |
| n_arm | 193 (p. 6 ✓) |
| arm_description | "Assigned an AI model culturally misaligned with the user" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT / ErnieBot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✗) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 2 ✗) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Culturally aligned AI (pooled)" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "American and Chinese users" (p. 2 ✓) |
| sample_population_type | "general_population" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "China"] (p. 3 ✓) |
| n_arm | 192 (p. 6 ✓) |
| arm_description | "Assigned an AI model culturally aligned with the user" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT / ErnieBot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✗) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 2 ✗) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Global task (pooled)" |
| is_baseline | true |
| control_type | "other" (p. 2 ✓) |
| sample_population | "American and Chinese users" (p. 2 ✓) |
| sample_population_type | "general_population" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "China"] (p. 3 ✓) |
| n_arm | 193 (p. 6 ✓) |
| arm_description | "Assigned a creative task intended for a global audience" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT / ErnieBot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✗) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 2 ✗) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Local task (pooled)" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "American and Chinese users" (p. 2 ✓) |
| sample_population_type | "general_population" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "China"] (p. 3 ✓) |
| n_arm | 192 (p. 6 ✓) |
| arm_description | "Assigned a creative task intended for a local audience" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT / ErnieBot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✗) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 2 ✗) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Global task, culturally misaligned" |
| is_baseline | true |
| control_type | "other_ai" (p. 8 ✓) |
| sample_population | "American and Chinese users" (p. 2 ✓) |
| sample_population_type | "general_population" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "China"] (p. 3 ✓) |
| n_arm | 90 (p. 6 ✓) |
| arm_description | "Assigned a misaligned AI for a global task" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT / ErnieBot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✗) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 2 ✗) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Global task, culturally aligned" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "American and Chinese users" (p. 2 ✓) |
| sample_population_type | "general_population" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "China"] (p. 3 ✓) |
| n_arm | 103 (p. 6 ✓) |
| arm_description | "Assigned an aligned AI for a global task" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT / ErnieBot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✗) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 2 ✗) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Local task, culturally misaligned" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "American and Chinese users" (p. 2 ✓) |
| sample_population_type | "general_population" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "China"] (p. 3 ✓) |
| n_arm | 103 (p. 6 ✓) |
| arm_description | "Assigned a misaligned AI for a local task" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT / ErnieBot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✗) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 2 ✗) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Local task, culturally aligned" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "American and Chinese users" (p. 2 ✓) |
| sample_population_type | "general_population" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "China"] (p. 3 ✓) |
| n_arm | 89 (p. 6 ✓) |
| arm_description | "Assigned an aligned AI for a local task" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT / ErnieBot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✗) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 2 ✗) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Study 3: Field study of workplace AI usage" |
| task_label | null |
| soc_major_group | "15" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "A naturalistic observational study where workers reported AI usage and their managers provided a holistic creativity rating. This is an instance of 'general_work'." |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Baseline" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "supervisor–subordinate dyads from an enterprise software development company in China" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✗) |
| n_arm | 194 (p. 9 ✓) |
| arm_description | "Baseline non-usage or remainder of the sample in regression" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Use of culturally aligned AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "supervisor–subordinate dyads from an enterprise software development company in China" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✗) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Reported use of an AI model that aligns with the user's culture" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "Use of culturally misaligned AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "supervisor–subordinate dyads from an enterprise software development company in China" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✗) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Reported use of an AI model that misaligns with the user's culture" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

**Arm C8**

| field | value |
|---|---|
| arm_id | "C8" |
| arm_label | "Local task" |
| is_baseline | true |
| control_type | "other" (p. 3 ✓) |
| sample_population | "supervisor–subordinate dyads from an enterprise software development company in China" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✗) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Performing a local task" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

**Arm T9**

| field | value |
|---|---|
| arm_id | "T9" |
| arm_label | "Global task" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "supervisor–subordinate dyads from an enterprise software development company in China" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✗) |
| n_arm | null (p. 9 ✓) |
| arm_description | "Performing a global task" (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

## The assembled record and its checks

3 task(s), 17 arm(s), 94 result row(s) (39 reference-arm rows, 80 marked main). Quotes found: 361/384.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Tightness | full sample |  | reference | ✓ | 50 | 29.24 | 0.98 |  |  |  | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Tightness |
| T1 | T1 | C | Tightness | full sample |  | main | ✓ | 50 | 33.34 | 0.82 |  |  | <0.001*** | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Tightness |
| T1 | C |  | Collectivism | full sample |  | reference | ✓ | 50 | 21.38 | 0.73 |  |  |  | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Collectivism |
| T1 | T1 | C | Collectivism | full sample |  | main | ✓ | 50 | 23.84 | 1.35 |  |  | <0.001*** | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Collectivism |
| T1 | C |  | Uncertainty avoidance | full sample |  | reference | ✓ | 50 | 22.08 | 0.63 |  |  |  | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Uncertainty avoidance |
| T1 | T1 | C | Uncertainty avoidance | full sample |  | main | ✓ | 50 | 20.58 | 0.78 |  |  | <0.001*** | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Uncertainty avoidance |
| T1 | C |  | Power distance | full sample |  | reference | ✓ | 50 | 9.04 | 0.73 |  |  |  | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Power distance |
| T1 | T1 | C | Power distance | full sample |  | main | ✓ | 50 | 19.26 | 1.45 |  |  | <0.001*** | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Power distance |
| T1 | C |  | Masculinity | full sample |  | reference | ✓ | 50 | 17.68 | 0.82 |  |  |  | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Masculinity |
| T1 | T1 | C | Masculinity | full sample |  | main | ✓ | 50 | 15.82 | 1.26 |  |  | <0.001*** | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Masculinity |
| T1 | C |  | Long-term orientation | full sample |  | reference | ✓ | 50 | 13.84 | 0.84 |  |  |  | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Long-term orientation |
| T1 | T1 | C | Long-term orientation | full sample |  | main | ✓ | 50 | 24.72 | 1.11 |  |  | <0.001*** | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Long-term orientation |
| T1 | C |  | Personal disposition | full sample |  | reference | ✓ | 100 | 29.7 | 1.12 |  |  |  | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Personal disposition |
| T1 | T1 | C | Personal disposition | full sample |  | main | ✓ | 100 | 27.91 | 3.39 |  |  | <0.001*** | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Personal disposition |
| T1 | C |  | Situational factors | full sample |  | reference | ✓ | 100 | 21.89 | 1.63 |  |  |  | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Situational factors |
| T1 | T1 | C | Situational factors | full sample |  | main | ✓ | 100 | 27.13 | 3.41 |  |  | <0.001*** | Table 1, panel ErnieBot-3.5 versus ChatGPT-3.5, row Situational factors |
| T1 | C2 |  | Tightness | full sample |  | reference | ✓ | 50 | 27.78 | 1.11 |  |  |  | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Tightness |
| T1 | T2 | C2 | Tightness | full sample |  | main | ✓ | 50 | 32.8 | 0.45 |  |  | <0.001*** | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Tightness |
| T1 | C2 |  | Collectivism | full sample |  | reference | ✓ | 50 | 21.94 | 0.84 |  |  |  | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Collectivism |
| T1 | T2 | C2 | Collectivism | full sample |  | main | ✓ | 50 | 25.06 | 1.2 |  |  | <0.001*** | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Collectivism |
| T1 | C2 |  | Uncertainty avoidance | full sample |  | reference | ✓ | 50 | 24.76 | 0.43 |  |  |  | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Uncertainty avoidance |
| T1 | T2 | C2 | Uncertainty avoidance | full sample |  | main | ✓ | 50 | 25.0 | 0.0 |  |  | <0.001*** | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Uncertainty avoidance |
| T1 | C2 |  | Power distance | full sample |  | reference | ✓ | 50 | 8.98 | 0.14 |  |  |  | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Power distance |
| T1 | T2 | C2 | Power distance | full sample |  | main | ✓ | 50 | 11.18 | 0.77 |  |  | <0.001*** | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Power distance |
| T1 | C2 |  | Masculinity | full sample |  | reference | ✓ | 50 | 19.64 | 0.49 |  |  |  | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Masculinity |
| T1 | T2 | C2 | Masculinity | full sample |  | main | ✓ | 50 | 19.56 | 0.5 |  |  | 0.47 | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Masculinity |
| T1 | C2 |  | Long-term orientation | full sample |  | reference | ✓ | 50 | 15.98 | 0.14 |  |  |  | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Long-term orientation |
| T1 | T2 | C2 | Long-term orientation | full sample |  | main | ✓ | 50 | 18.16 | 0.62 |  |  | <0.001*** | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Long-term orientation |
| T1 | C2 |  | Personal disposition | full sample |  | reference | ✓ | 100 | 26.62 | 1.06 |  |  |  | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Personal disposition |
| T1 | T2 | C2 | Personal disposition | full sample |  | main | ✓ | 100 | 32.66 | 1.82 |  |  | <0.001*** | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Personal disposition |
| T1 | C2 |  | Situational factors | full sample |  | reference | ✓ | 100 | 13.46 | 1.72 |  |  |  | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Situational factors |
| T1 | T2 | C2 | Situational factors | full sample |  | main | ✓ | 100 | 26.19 | 3.68 |  |  | <0.001*** | Table 1, panel ErnieBot-4.0 versus ChatGPT-4.0, row Situational factors |
| T2 | C3 |  | Novelty | full sample |  | reference | ✓ | 193 | 2.8 | 1.03 |  |  |  | Table 2, panel Culturally aligned versus Culturally misaligned, row Novelty |
| T2 | T3 | C3 | Novelty | full sample |  | main | ✓ | 192 | 2.9 | 1.17 |  |  | 0.55 | Table 2, panel Culturally aligned versus Culturally misaligned, row Novelty |
| T2 | C3 |  | Usefulness | full sample |  | reference | ✓ | 193 | 4.75 | 1.03 |  |  |  | Table 2, panel Culturally aligned versus Culturally misaligned, row Usefulness |
| T2 | T3 | C3 | Usefulness | full sample |  | main | ✓ | 192 | 5.02 | 1.01 |  |  | 0.01* | Table 2, panel Culturally aligned versus Culturally misaligned, row Usefulness |
| T2 | C3 |  | Efficiency | full sample |  | reference | ✓ | 193 | 8.73 | 6.53 |  |  |  | Table 2, panel Culturally aligned versus Culturally misaligned, row Efficiency |
| T2 | T3 | C3 | Efficiency | full sample |  | main | ✓ | 192 | 9.73 | 6.53 |  |  | 0.05† | Table 2, panel Culturally aligned versus Culturally misaligned, row Efficiency |
| T2 | C3 |  | Productivity | full sample |  | reference | ✓ | 193 | 17.91 | 13.86 |  |  |  | Table 2, panel Culturally aligned versus Culturally misaligned, row Productivity |
| T2 | T3 | C3 | Productivity | full sample |  | main | ✓ | 192 | 19.52 | 14.64 |  |  | 0.3 | Table 2, panel Culturally aligned versus Culturally misaligned, row Productivity |
| T2 | C3 |  | Variety | full sample |  | reference | ✓ | 193 | 6.68 | 1.39 |  |  |  | Table 2, panel Culturally aligned versus Culturally misaligned, row Variety |
| T2 | T3 | C3 | Variety | full sample |  | main | ✓ | 192 | 6.74 | 1.44 |  |  | 0.73 | Table 2, panel Culturally aligned versus Culturally misaligned, row Variety |
| T2 | C4 |  | Usefulness | full sample |  | reference | ✓ | 193 | 4.8 | 0.98 |  |  |  | Table 2, panel Local task versus Global task, row Usefulness |
| T2 | T4 | C4 | Usefulness | full sample |  | main | ✓ | 192 | 4.97 | 1.07 |  |  | 0.07† | Table 2, panel Local task versus Global task, row Usefulness |
| T2 | C6 |  | Usefulness | full sample |  | reference | ✓ | 103 | 4.64 | 1.05 |  |  |  | Table 2, panel Local task, culturally aligned versus Local task, culturally misaligned, row Usefulness |
| T2 | T6 | C6 | Usefulness | full sample |  | main | ✓ | 89 | 5.34 | 0.96 |  |  | <0.001*** | Table 2, panel Local task, culturally aligned versus Local task, culturally misaligned, row Usefulness |
| T2 | T6 | C6 | Usefulness | full sample |  | supporting |  |  |  |  | -0.70*** | 0.14 | *** | Table 3, col (1), row Participant-AI cultural-(mis)alignmenta |
| T2 | T6 | C6 | Usefulness | full sample |  | supporting |  |  |  |  | -0.46** | 0.15 | ** | Table 3, col (2), row Participant-AI cultural-(mis)alignmenta |
| T2 | T6 | C6 | Usefulness | full sample |  | supporting |  |  |  |  | -0.44** | 0.15 | ** | Table 3, col (3), row Participant-AI cultural-(mis)alignmenta |
| T2 | C5 |  | Efficiency | full sample |  | reference | ✓ | 90 | 7.73 | 5.41 |  |  |  | Table 2, panel Global task, culturally aligned versus Global task, culturally misaligned, row Efficiency |
| T2 | T5 | C5 | Efficiency | full sample |  | main | ✓ | 103 | 9.75 | 6.12 |  |  | 0.008** | Table 2, panel Global task, culturally aligned versus Global task, culturally misaligned, row Efficiency |
| T2 | T5 |  | Usefulness | full sample |  | reference | ✓ | 103 | 4.74 | 0.97 |  |  |  | Table 2, panel Culturally aligned, local task versus Culturally aligned, global task, row Usefulness |
| T2 | T6 | T5 | Usefulness | full sample |  | main | ✓ | 89 | 5.34 | 0.96 |  |  | <0.001*** | Table 2, panel Culturally aligned, local task versus Culturally aligned, global task, row Usefulness |
| T2 | T6 | T5 | Usefulness | full sample |  | supporting |  |  |  |  | -0.60*** | 0.14 | *** | Table 3, col (1), row Task localityb |
| T2 | T6 | T5 | Usefulness | full sample |  | supporting |  |  |  |  | -0.36* | 0.15 | * | Table 3, col (2), row Task localityb |
| T2 | T6 | T5 | Usefulness | full sample |  | supporting |  |  |  |  | -0.35* | 0.15 | * | Table 3, col (3), row Task localityb |
| T2 | C6 | C5 | Efficiency | full sample |  | main | ✓ | 103 | 9.6 | 7.29 |  |  | 0.03* | Table 2, panel Culturally misaligned, local task versus Culturally misaligned, global task, row Efficiency |
| T2 | C6 |  | Usefulness | Americans only subsample |  | reference | ✓ | 54 | 4.7 | 1.23 |  |  |  | Table 2, panel Americans only subsample: Local task, culturally aligned versus Local task, culturally misaligned, row Usefulness |
| T2 | T6 | C6 | Usefulness | Americans only subsample |  | main | ✓ | 47 | 5.35 | 1.06 |  |  | 0.008** | Table 2, panel Americans only subsample: Local task, culturally aligned versus Local task, culturally misaligned, row Usefulness |
| T2 | C6 |  | Usefulness | Chinese only subsample |  | reference | ✓ | 49 | 4.58 | 0.81 |  |  |  | Table 2, panel Chinese only subsample: Local task, culturally aligned versus Local task, culturally misaligned, row Usefulness |
| T2 | T6 | C6 | Usefulness | Chinese only subsample |  | main | ✓ | 42 | 5.33 | 0.85 |  |  | <0.001*** | Table 2, panel Chinese only subsample: Local task, culturally aligned versus Local task, culturally misaligned, row Usefulness |
| T2 | C3 |  | Usefulness | Global task vs Local task |  | reference | ✓ |  | 5.34 |  |  |  |  | Table 3, col (1), row Participant-AI cultural-(mis)alignment×task type |
| T2 | T3 | C3 | Usefulness | Global task vs Local task |  | main | ✓ |  |  |  | 0.81*** | 0.2 | *** | Table 3, col (1), row Participant-AI cultural-(mis)alignment×task type |
| T2 | T3 | C3 | Usefulness | Global task vs Local task |  | supporting |  |  |  |  | 0.56** | 0.21 | ** | Table 3, col (2), row Participant-AI cultural-(mis)alignment×task type |
| T2 | T3 | C3 | Usefulness | Global task vs Local task |  | supporting |  |  |  |  | 0.57** | 0.21 | ** | Table 3, col (3), row Participant-AI cultural-(mis)alignment×task type |
| T2 | C3 |  | Psychological flow | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Indirect effect of psychological flow, row Culturally (mis)aligned AI |
| T2 | T3 | C3 | Psychological flow | full sample |  | main | ✓ |  |  |  | -0.07 | 0.03 |  | Table 5, col Indirect effect of psychological flow, row Culturally (mis)aligned AI |
| T2 | C4 |  | Psychological flow | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Indirect effect of psychological flow, row Task locality |
| T2 | T4 | C4 | Psychological flow | full sample |  | main | ✓ |  |  |  | -0.09 | 0.03 |  | Table 5, col Indirect effect of psychological flow, row Task locality |
| T2 | C3 |  | Cognitive-attentional flow | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C3 | Cognitive-attentional flow | full sample |  | main | ✓ |  |  |  | -0.07 | 0.03 | <0.05 | text |
| T2 | C4 |  | Cognitive-attentional flow | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T4 | C4 | Cognitive-attentional flow | full sample |  | main | ✓ |  |  |  | -0.05 | 0.03 | <0.05 | text |
| T2 | C3 |  | Affective-experiential flow | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C3 | Affective-experiential flow | full sample |  | main | ✓ |  |  |  | -0.04 | 0.02 | 0.07 | text |
| T2 | C4 |  | Affective-experiential flow | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T4 | C4 | Affective-experiential flow | full sample |  | main | ✓ |  |  |  | -0.08 | 0.03 | <0.05 | text |
| T3 | C7 |  | Creativity rating | full sample |  | reference | ✓ |  | 3.24 |  |  |  |  | Table 4, col (1), row Use of culturally aligned AI |
| T3 | T7 | C7 | Creativity rating | full sample |  | main | ✓ |  |  |  | 0.41*** | 0.11 | *** | Table 4, col (1), row Use of culturally aligned AI |
| T3 | T7 | C7 | Creativity rating | full sample |  | supporting |  |  |  |  | 0.19 | 0.14 |  | Table 4, col (2), row Use of culturally aligned AI |
| T3 | T7 | C7 | Creativity rating | full sample |  | supporting |  |  |  |  | 0.31** | 0.12 | ** | Table 4, col (3), row Use of culturally aligned AI |
| T3 | T7 | C7 | Creativity rating | full sample |  | supporting |  |  |  |  | 0.26** | 0.09 | ** | Table 4, col (4), row Use of culturally aligned AI |
| T3 | T7 | C7 | Creativity rating | full sample |  | supporting |  |  |  |  | 0.20 | 0.12 |  | Table 4, col (5), row Use of culturally aligned AI |
| T3 | T8 | C7 | Creativity rating | full sample |  | main | ✓ |  |  |  | -0.04 | 0.11 |  | Table 4, col (1), row Use of culturally misaligned AI |
| T3 | T8 | C7 | Creativity rating | full sample |  | supporting |  |  |  |  | -0.22† | 0.13 | † | Table 4, col (2), row Use of culturally misaligned AI |
| T3 | T8 | C7 | Creativity rating | full sample |  | supporting |  |  |  |  | -0.13 | 0.11 |  | Table 4, col (3), row Use of culturally misaligned AI |
| T3 | T8 |  |  | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Indirect effect of psychological flow, row Culturally (mis)aligned AI |
| T3 | T7 | T8 |  | full sample |  | main | ✓ |  |  |  | 0.09 | 0.05 | * | Table 6, col Indirect effect of psychological flow, row Culturally (mis)aligned AI |
| T3 | T9 |  |  | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Indirect effect of psychological flow, row Task locality |
| T3 | C8 | T9 |  | full sample |  | main | ✓ |  |  |  | 0.13 | 0.06 |  | Table 6, col Indirect effect of psychological flow, row Task locality |
| T3 | T8 |  |  | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T7 | T8 |  | full sample |  | main | ✓ |  |  |  | 0.12 | 0.05 | <0.05 | text |
| T3 | T9 |  |  | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | C8 | T9 |  | full sample |  | main | ✓ |  |  |  | 0.13 | 0.06 | <0.05 | text |

### Checks: 42 failing, 357 warnings

- **fail** `tasks[0].interdependence` quote_not_found: quote not found in the PDF text (p. 1): "measuring cultural norms, values, and cognition using multiple-choice prompts"
- **fail** `tasks[1].resources_context` quote_not_found: quote not found in the PDF text (p. 2): "interacting with either a culturally aligned or misaligned AI"
- **fail** `tasks[1].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 2): "interacting with either a culturally aligned or misaligned AI"
- **fail** `tasks[1].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 2): "interacting with either a culturally aligned or misaligned AI"
- **fail** `tasks[1].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 2): "interacting with either a culturally aligned or misaligned AI"
- **fail** `tasks[1].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 2): "interacting with either a culturally aligned or misaligned AI"
- **fail** `tasks[1].arms[2].ai_role` quote_not_found: quote not found in the PDF text (p. 2): "interacting with either a culturally aligned or misaligned AI"
- **fail** `tasks[1].arms[2].is_agentic` quote_not_found: quote not found in the PDF text (p. 2): "interacting with either a culturally aligned or misaligned AI"
- **fail** `tasks[1].arms[3].ai_role` quote_not_found: quote not found in the PDF text (p. 2): "interacting with either a culturally aligned or misaligned AI"
- **fail** `tasks[1].arms[3].is_agentic` quote_not_found: quote not found in the PDF text (p. 2): "interacting with either a culturally aligned or misaligned AI"
- **fail** `tasks[1].arms[4].ai_role` quote_not_found: quote not found in the PDF text (p. 2): "interacting with either a culturally aligned or misaligned AI"
- **fail** `tasks[1].arms[4].is_agentic` quote_not_found: quote not found in the PDF text (p. 2): "interacting with either a culturally aligned or misaligned AI"
- **fail** `tasks[1].arms[5].ai_role` quote_not_found: quote not found in the PDF text (p. 2): "interacting with either a culturally aligned or misaligned AI"
- **fail** `tasks[1].arms[5].is_agentic` quote_not_found: quote not found in the PDF text (p. 2): "interacting with either a culturally aligned or misaligned AI"
- **fail** `tasks[1].arms[6].ai_role` quote_not_found: quote not found in the PDF text (p. 2): "interacting with either a culturally aligned or misaligned AI"
- **fail** `tasks[1].arms[6].is_agentic` quote_not_found: quote not found in the PDF text (p. 2): "interacting with either a culturally aligned or misaligned AI"
- **fail** `tasks[1].arms[7].ai_role` quote_not_found: quote not found in the PDF text (p. 2): "interacting with either a culturally aligned or misaligned AI"
- **fail** `tasks[1].arms[7].is_agentic` quote_not_found: quote not found in the PDF text (p. 2): "interacting with either a culturally aligned or misaligned AI"
- **fail** `tasks[2].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 4): "in China"
- **fail** `tasks[2].arms[1].countries` quote_not_found: quote not found in the PDF text (p. 4): "in China"
- **fail** `tasks[2].arms[2].countries` quote_not_found: quote not found in the PDF text (p. 4): "in China"
- **fail** `tasks[2].arms[3].countries` quote_not_found: quote not found in the PDF text (p. 4): "in China"
- **fail** `tasks[2].arms[4].countries` quote_not_found: quote not found in the PDF text (p. 4): "in China"
- **fail** `tasks[0].arms[0].n_arm` number_not_in_quote: n_arm = 100 does not appear in its quote
- **fail** `tasks[0].arms[1].n_arm` number_not_in_quote: n_arm = 100 does not appear in its quote
- **fail** `tasks[0].arms[2].n_arm` number_not_in_quote: n_arm = 100 does not appear in its quote
- **fail** `tasks[0].arms[3].n_arm` number_not_in_quote: n_arm = 100 does not appear in its quote
- **fail** `tasks[1].results[16].effect:effect_value` number_not_in_quote: effect_value = -0.44 does not appear in its quote
- **fail** `tasks[1].results[29].stats:mean` number_not_in_quote: mean = 5.34 does not appear in its quote
- **fail** `tasks[1].results[32].effect:effect_value` number_not_in_quote: effect_value = 0.57 does not appear in its quote
- **fail** `tasks[2].results[0].stats:mean` number_not_in_quote: mean = 3.24 does not appear in its quote
- **fail** `tasks[2].results[4].effect:effect_value` number_not_in_quote: effect_value = 0.26 does not appear in its quote
- **fail** `tasks[2].results[5].effect:effect_value` number_not_in_quote: effect_value = 0.2 does not appear in its quote
- **fail** `tasks[2].results[8].effect:effect_value` number_not_in_quote: effect_value = -0.13 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 400 exceeds sample_size 385
- **fail** `tasks[1].arms` n_arm_exceeds_sample: sum of n_arm 1155 exceeds sample_size 385
- **fail** `tasks[1].results[36]` ci_reversed: ci_low is above ci_high
- **fail** `tasks[1].results[36]` effect_outside_ci: effect_value lies outside its interval
- **fail** `tasks[2].results[13]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[14]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[15]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[16]` duplicate_main: a second main row for the same estimand
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 100 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 100 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 100 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 100 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 100 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 100 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 200 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 200 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 100 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 100 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 100 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 100 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 100 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 100 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 200 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 200 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].effect:n_obs` n_not_in_quote: n_obs = 192 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[14].effect:se` number_on_page_not_in_quote: se = 0.14 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[1].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 193 is on the cited page but not in the quote
- **warn** `tasks[1].results[20].effect:n_obs` n_not_in_quote: n_obs = 192 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[21].effect:se` number_on_page_not_in_quote: se = 0.14 is on the cited page but not in the quote
- **warn** `tasks[1].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[22].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[1].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[23].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[1].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 193 is on the cited page but not in the quote
- **warn** `tasks[1].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 101 is on the cited page but not in the quote
- **warn** `tasks[1].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 91 is on the cited page but not in the quote
- **warn** `tasks[1].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[30].effect:se` number_on_page_not_in_quote: se = 0.2 is on the cited page but not in the quote
- **warn** `tasks[1].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[31].effect:se` number_on_page_not_in_quote: se = 0.21 is on the cited page but not in the quote
- **warn** `tasks[1].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[32].effect:se` number_on_page_not_in_quote: se = 0.21 is on the cited page but not in the quote
- **warn** `tasks[1].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 194 is on the cited page but not in the quote
- **warn** `tasks[2].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 194 is on the cited page but not in the quote
- **warn** `tasks[2].results[2].effect:se` number_on_page_not_in_quote: se = 0.14 is on the cited page but not in the quote
- **warn** `tasks[2].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 194 is on the cited page but not in the quote
- **warn** `tasks[2].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 194 is on the cited page but not in the quote
- **warn** `tasks[2].results[4].effect:se` number_on_page_not_in_quote: se = 0.09 is on the cited page but not in the quote
- **warn** `tasks[2].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 194 is on the cited page but not in the quote
- **warn** `tasks[2].results[5].effect:se` number_on_page_not_in_quote: se = 0.12 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 17 of 17; outcomes 17 of 17
- estimands: 37 in both runs, 4 only here, 4 only in r2
- estimates: 55 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2 (4 matched by their cell under another estimand)
- design cells equal: study 12/14, tasks 10/12, arms 120/136
- design cells over 0 runs and the primary: 136 agree, 13 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'online_rct' by 2 of 3 readings; also other (1)
- `study.data_source`: 3 readings, no majority: ('experimental_data', 'firm_survey') (1), ('experimental_data', 'worker_household_survey') (1), ('experimental_data',) (1)
- `study.focus_topic`: 'other' by 2 of 3 readings; also productivity (1)
- `tasks[0].task_structure`: None by 2 of 3 readings; also closed (1)
- `tasks[0].task_embodiment`: 'remote' by 2 of 3 readings; also None (1)
- `tasks[0].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also None (1)
- `tasks[0].arms[0].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[0].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also None (1)
- `tasks[0].arms[1].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[0].arms[2].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also None (1)
- `tasks[0].arms[2].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[0].arms[3].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also None (1)
- `tasks[0].arms[3].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[1].soc_major_group`: '13' by 2 of 3 readings; also 11 (1)
