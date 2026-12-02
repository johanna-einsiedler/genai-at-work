# Split extraction, a trial — The value of generative AI in creative teams depends on when it enters collective search (b63d14fecce9)

Four passes run 2026-11-30 23:34 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 72,428 input and 21,942 output tokens, about $0.41. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | 40-minute product-design task | A 40-minute online product-design task completed by three-person teams, consisting of divergent search, convergent selection, and final proposal review. | 148 three-person analytic teams | p. 3 ✓ “Teams completed a 40-minute online product-design task with three fixed stages: 15 minutes of divergent search, 15 minutes of convergent selection and 10 minutes of final proposal review” |
| T2 | pooled over C1, C2, C3, C4, C5 for sample-wide associations | pooled over C1, C2, C3, C4, C5 to estimate the association between proposal quantity, creativity, and AI leniency across the entire sample. | 148 three-person analytic teams | p. 5 ✓ “After residualizing both proposal count and human-rated creativity for condition and task, proposal count strongly predicted lower creativity” |
| T3 | pooled over C1, C2, C3, C5 for AI-use team associations | pooled over C1, C2, C3, C5 to estimate the association between semantic provenance measures and creativity among teams that had AI access. | 118 AI-use teams | p. 5 ✓ “Across AI-use teams, semantic proximity between final proposals and AI outputs predicted higher human-rated creativity” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | No AI | No AI access throughout the experiment. | Three-person analytic teams | 29 | p. 27 ✓ “29” | p. 3 ✓ “C4 was the no-AI control” |
| T1 | T1 |  |  | Divergent AI | Generative AI access during the 15-minute divergent search phase only. | Three-person analytic teams | 30 | p. 27 ✓ “30” | p. 3 ✓ “C1 provided AI access only during Stage 1” |
| T2 | T1 |  |  | Convergent AI | Generative AI access during the 15-minute convergent selection phase only. | Three-person analytic teams | 30 | p. 27 ✓ “30” | p. 3 ✓ “C2 provided AI access only during Stage 2 and is the corrected convergent-stage AI condition” |
| T3 | T1 |  |  | Full-process AI | Generative AI access throughout all three phases of the task. | Three-person analytic teams | 30 | p. 27 ✓ “30” | p. 3 ✓ “C3 provided AI access throughout the task” |
| T4 | T1 |  |  | Divergent AI + warning | Generative AI access during the divergent search phase, accompanied by a mandatory warning to treat AI outputs critically. | Three-person analytic teams | 29 | p. 27 ✓ “29” | p. 3 ✓ “C5 provided Stage-1 AI access plus a warning that AI suggestions should be treated as possible input requiring critical discussion.” |
| C2 | T2 | yes | none | Baseline for all teams | Baseline for sample-wide associations. | 148 three-person analytic teams | 148 |  | p. 6 ✓ “AI-human divergence was systematically related to proposal quantity.” |
| T5 | T2 |  |  | All teams | Continuous measures across all conditions. | 148 three-person analytic teams | 148 |  | p. 5 ✓ “After residualizing both proposal count and human-rated creativity for condition and task, proposal count strongly predicted lower creativity” |
| C3 | T3 | yes | none | Baseline for AI-use teams | Baseline for AI-use team associations. | 118 AI-use teams | 118 | p. 5 ✓ “118” | p. 5 ✓ “In a joint model controlling for raw AI volume... semantic proximity remained a significant positive predictor” |
| T6 | T3 |  |  | AI-use teams | Continuous measures across AI-using conditions. | 118 AI-use teams | 118 | p. 5 ✓ “118” | p. 5 ✓ “Across AI-use teams, semantic proximity between final proposals and AI outputs predicted higher human-rated creativity” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_creativity_score | Human-rated team creativity score | scale (composite) | up | performance | rating | productivity_quality | output | Calibrated team-level composite score judged by four independent human raters on specific rubrics. | p. 3 ✓ “The primary outcome was a calibrated team-level creativity score from four human raters” |
| O_quality | Quality | 1-7 scale | up | performance | rating | productivity_quality | output | Judged by human raters capturing how novel and non-obvious the concept was. | p. 8 ✓ “an originality-quality rating (1–7) capturing how novel and non-obvious the concept was” |
| O_appropriateness | Appropriateness | 1-7 scale | up | performance | rating | productivity_quality | output | Judged by human raters assessing usefulness, feasibility, and market potential. | p. 8 ✓ “Appropriateness (1–7): The degree to which the product is useful, feasible, and addresses a plausible user need.” |
| O_elaboration | Elaboration | 1-7 scale | up | performance | rating | productivity_quality | output | Judged by human raters assessing how detailed and well-developed the proposal is. | p. 8 ✓ “Elaboration (1–7): The degree to which the proposal is detailed, well-developed, and includes specific product features or implementation details.” |
| O_text_quality | Text quality | 1-7 scale | up | performance | rating | productivity_quality | output | Judged by human raters evaluating readability and coherence of the text. | p. 8 ✓ “Text Quality (Supplementary Indicator, 1–7): Evaluate whether the text is clearly categorized, readable, and logically coherent.” |
| O_originality | Originality | scale (composite) | up | performance | rating | productivity_quality | output | Composite score weighting originality-quality rating, originality-quantity score, and a naming-novelty bonus. | p. 8 ✓ “Originality combined these with a small naming-novelty bonus as Originality = 0.9 Quality+ 0.1 Quantity+ Naming” |
| O_alpha_diversity | Alpha diversity | index | up | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Mean pairwise TF-IDF distance among paragraph-level idea units within the final proposal. | p. 4 ✓ “Alpha diversity, measured as the mean pairwise TF-IDF distance among paragraph-level idea units within a team’s final document” |
| O_stage1_chat | Stage-1 chat characters | characters | up | behaviour |  | other | worker | Count of total characters in the real-time text chat generated during Stage 1. | p. 9 ✓ “Stage-1 chat substance was measured as Stage-1 chat text in characters.” |
| O_proposal_count | Rated proposal count | count | neutral | performance | output_count | productivity_time | output | Count of distinct proposal concepts submitted in the final proposal document. | p. 9 ✓ “Rated proposal count was the number of final proposal units appearing in the human-rater workbooks for each team.” |
| O_semantic_proximity | Semantic proximity to AI outputs | index | neutral | performance | other | other | output | Embedding-based semantic similarity between final human proposals and AI outputs. | p. 9 ✓ “The primary proximity measure used embedding-based similarity between final proposals and AI outputs for AI-use teams.” |
| O_ai_human_divergence | AI-human z-score divergence | z-score difference | neutral | performance | other | other | output | Difference between z-scored AI team means and z-scored human team means. | p. 6 ✓ “AI-human divergence was systematically related to proposal quantity.” |
| O_ai_rated_creativity | AI-rated creativity | z-score | up | performance | rating | productivity_quality | output | Creativity score determined algorithmically by automated AI raters based on the rubrics. | p. 10 ✓ “AI ratings were summarized for scale use, proposal-level agreement with human ratings, internal reliability, model-family robustness” |
| O_semantic_share_embed | Embedding AI share | share | neutral | performance | other | other | output | Share of final proposal sentences matching AI content based on embedding thresholds. | p. 5 ✓ “The construct was robust to representation checks: embedding-based and TF-IDF provenance measures agreed closely at the team level” |
| O_semantic_share_tfidf | TF-IDF AI share | share | neutral | performance | other | other | output | Share of final proposal sentences matching AI content using TF-IDF representation. | p. 5 ✓ “and both embedding and TF-IDF proximity predicted human-rated creativity in adjusted models” |
| O_semantic_prox_tfidf | TF-IDF AI proximity | index | neutral | performance | other | other | output | Semantic similarity between final proposals and AI outputs using TF-IDF. | p. 9 ✓ “Robustness checks used TF-IDF measures, threshold sweeps and alternative sentence-level checks” |
| O_semantic_uptake_max | Semantic uptake max | index | neutral | performance | other | other | output | Maximum semantic similarity scores captured at the sentence level. | p. 5 ✓ “This pattern held across threshold sweeps and alternative sentence-level checks” |
| O_total_messages | Total chat messages | count | neutral | behaviour |  | other | worker | Count of total chat messages sent by the team. | p. 5 ✓ “total messages, total chat characters, Stage-1 message count, LLM calls, LLM output volume, prompt sophistication... did not account for the creativity pattern” |
| O_total_chars | Total chat characters | characters | neutral | behaviour |  | other | worker | Count of total characters in the real-time chat across all stages. | p. 5 ✓ “total messages, total chat characters, Stage-1 message count, LLM calls, LLM output volume, prompt sophistication... did not account for the creativity pattern” |
| O_llm_calls | LLM calls | count | up | behaviour |  | adoption_usage | worker | Total number of queries submitted to the integrated AI assistant. | p. 5 ✓ “total messages, total chat characters, Stage-1 message count, LLM calls, LLM output volume, prompt sophistication... did not account for the creativity pattern” |
| O_ai_similar_sentences | AI-similar sentence count | count | neutral | performance | output_count | productivity_time (from the kind; the model said other) | output | Count of sentences in the final proposal evaluated as similar to the AI's output. | p. 5 ✓ “controlling for raw AI volume—operationalized as AI-similar sentence count, AI prompt count, and AI output characters” |
| O_ai_prompt_count | AI prompt count | count | up | behaviour |  | adoption_usage | worker | Number of prompts evaluated specifically to determine AI volume. | p. 5 ✓ “controlling for raw AI volume—operationalized as AI-similar sentence count, AI prompt count, and AI output characters” |
| O_ai_output_chars | AI output characters | characters | neutral | behaviour |  | adoption_usage | worker | Total volume of characters outputted by the AI assistant. | p. 5 ✓ “controlling for raw AI volume—operationalized as AI-similar sentence count, AI prompt count, and AI output characters” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_creativity_score | full sample |  | ai_vs_no_ai |  | Figure 1, Figure 2, Supplementary Table 5, Supplementary Table 8, Supplementary Table 13, Supplementary Table 27, Supplementary Table 29, Supplementary Figure 5, Supplementary Figure 6 | In 40-minute product-design task, C1 versus C4 on Human-rated team creativity score | p. 3 ✓ “Compared with no AI, Stage-1 divergent AI increased human-rated creativity” |
| E2 | T1 | T2 vs C | O_creativity_score | full sample |  | ai_vs_no_ai |  | Figure 1, Figure 2, Supplementary Table 5, Supplementary Table 8, Supplementary Table 27, Supplementary Figure 5, Supplementary Figure 6 | In 40-minute product-design task, C2 versus C4 on Human-rated team creativity score | p. 3 ✓ “Convergent-stage AI did not significantly improve creativity” |
| E3 | T1 | T3 vs C | O_creativity_score | full sample |  | ai_vs_no_ai |  | Figure 1, Figure 2, Supplementary Table 5, Supplementary Table 13, Supplementary Table 29, Supplementary Figure 5, Supplementary Figure 6 | In 40-minute product-design task, C3 versus C4 on Human-rated team creativity score | p. 3 ✓ “as did full-process access” |
| E4 | T1 | T4 vs C | O_creativity_score | full sample |  | ai_vs_no_ai |  | Figure 1, Supplementary Table 5, Supplementary Figure 5, Supplementary Figure 6 | In 40-minute product-design task, C5 versus C4 on Human-rated team creativity score | p. 3 ✓ “and warning-framed divergent AI also did not reach significance” |
| E5 | T1 | T1 vs T2 | O_creativity_score | full sample |  | ai_vs_ai |  | Supplementary Table 5 | In 40-minute product-design task, C1 versus C2 on Human-rated team creativity score | p. 13 ✓ “Creativity score C1-C2 C1 C2” |
| E6 | T1 | T3 vs T1 | O_creativity_score | full sample |  | ai_vs_ai |  | Supplementary Table 5 | In 40-minute product-design task, C3 versus C1 on Human-rated team creativity score | p. 13 ✓ “Creativity score C3-C1 C3 C1” |
| E7 | T1 | T4 vs T1 | O_creativity_score | full sample |  | ai_variant |  | Supplementary Table 5, Supplementary Table 8, Supplementary Table 10, Supplementary Table 16, Supplementary Table 22, Supplementary Table 27, Supplementary Table 30 | In 40-minute product-design task, C5 versus C1 on Human-rated team creativity score | p. 13 ✓ “Creativity score C5-C1 C5 C1” |
| E8 | T1 | T3 vs T4 | O_creativity_score | full sample |  | ai_vs_ai |  | Supplementary Table 5 | In 40-minute product-design task, C3 versus C5 on Human-rated team creativity score | p. 13 ✓ “Creativity score C3-C5 C3 C5” |
| E9 | T1 | T3 vs C | O_creativity_score | full sample |  | ai_vs_no_ai |  | Supplementary Table 8, Supplementary Table 10, Supplementary Table 16, Supplementary Table 22, Supplementary Table 27, Supplementary Table 30 | In 40-minute product-design task, C3 versus C4 on Human-rated team creativity score | p. 4 ✓ “The full-process increment was not positive after the stage components were included” |
| E10 | T1 | T1 vs C | O_quality | full sample |  | ai_vs_no_ai |  | Supplementary Table 6, Supplementary Table 9, Supplementary Table 27, Figure 2, Supplementary Figure 5 | In 40-minute product-design task, C1 versus C4 on Quality | p. 14 ✓ “Quality C1-C4 C1 C4” |
| E11 | T1 | T3 vs C | O_quality | full sample |  | ai_vs_no_ai |  | Supplementary Table 6, Supplementary Figure 5 | In 40-minute product-design task, C3 versus C4 on Quality | p. 14 ✓ “Quality C3-C4 C3 C4” |
| E12 | T1 | T1 vs C | O_appropriateness | full sample |  | ai_vs_no_ai |  | Supplementary Table 6, Supplementary Table 9, Supplementary Table 27, Figure 2, Supplementary Figure 5 | In 40-minute product-design task, C1 versus C4 on Appropriateness | p. 14 ✓ “Appropriateness C1-C4 C1 C4” |
| E13 | T1 | T3 vs C | O_appropriateness | full sample |  | ai_vs_no_ai |  | Supplementary Table 6, Supplementary Figure 5 | In 40-minute product-design task, C3 versus C4 on Appropriateness | p. 14 ✓ “Appropriateness C3-C4 C3 C4” |
| E14 | T1 | T1 vs C | O_elaboration | full sample |  | ai_vs_no_ai |  | Supplementary Table 6, Supplementary Table 9, Supplementary Table 27, Figure 2, Supplementary Figure 5 | In 40-minute product-design task, C1 versus C4 on Elaboration | p. 14 ✓ “Elaboration C1-C4 C1 C4” |
| E15 | T1 | T3 vs C | O_elaboration | full sample |  | ai_vs_no_ai |  | Supplementary Table 6, Supplementary Figure 5 | In 40-minute product-design task, C3 versus C4 on Elaboration | p. 14 ✓ “Elaboration C3-C4 C3 C4” |
| E16 | T1 | T1 vs C | O_text_quality | full sample |  | ai_vs_no_ai |  | Supplementary Table 6, Supplementary Table 9, Supplementary Table 27, Figure 2, Supplementary Figure 5 | In 40-minute product-design task, C1 versus C4 on Text quality | p. 14 ✓ “Text quality C1-C4 C1 C4” |
| E17 | T1 | T3 vs C | O_text_quality | full sample |  | ai_vs_no_ai |  | Supplementary Table 6, Supplementary Figure 5 | In 40-minute product-design task, C3 versus C4 on Text quality | p. 14 ✓ “Text quality C3-C4 C3 C4” |
| E18 | T1 | T1 vs C | O_originality | full sample |  | ai_vs_no_ai |  | Supplementary Table 6, Supplementary Table 9, Supplementary Table 27, Figure 2, Supplementary Figure 5 | In 40-minute product-design task, C1 versus C4 on Originality | p. 14 ✓ “Originality C1-C4 C1 C4” |
| E19 | T1 | T3 vs C | O_originality | full sample |  | ai_vs_no_ai |  | Supplementary Table 6, Supplementary Figure 5 | In 40-minute product-design task, C3 versus C4 on Originality | p. 14 ✓ “Originality C3-C4 C3 C4” |
| E20 | T1 | T2 vs C | O_quality | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Supplementary Table 9, Supplementary Table 27, Figure 2, Supplementary Figure 5 | In 40-minute product-design task, C2 versus C4 on Quality | p. 15 ✓ “Quality C2-C4 C2 C4” |
| E21 | T1 | T4 vs C | O_quality | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Supplementary Figure 5 | In 40-minute product-design task, C5 versus C4 on Quality | p. 15 ✓ “Quality C5-C4 C5 C4” |
| E22 | T1 | T2 vs C | O_appropriateness | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Supplementary Table 9, Supplementary Table 27, Figure 2, Supplementary Figure 5 | In 40-minute product-design task, C2 versus C4 on Appropriateness | p. 15 ✓ “Appropriateness C2-C4 C2 C4” |
| E23 | T1 | T4 vs C | O_appropriateness | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Supplementary Figure 5 | In 40-minute product-design task, C5 versus C4 on Appropriateness | p. 15 ✓ “Appropriateness C5-C4 C5 C4” |
| E24 | T1 | T2 vs C | O_elaboration | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Supplementary Table 9, Supplementary Table 27, Figure 2, Supplementary Figure 5 | In 40-minute product-design task, C2 versus C4 on Elaboration | p. 15 ✓ “Elaboration C2-C4 C2 C4” |
| E25 | T1 | T4 vs C | O_elaboration | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Supplementary Figure 5 | In 40-minute product-design task, C5 versus C4 on Elaboration | p. 15 ✓ “Elaboration C5-C4 C5 C4” |
| E26 | T1 | T2 vs C | O_text_quality | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Supplementary Table 9, Supplementary Table 27, Figure 2, Supplementary Figure 5 | In 40-minute product-design task, C2 versus C4 on Text quality | p. 15 ✓ “Text quality C2-C4 C2 C4” |
| E27 | T1 | T4 vs C | O_text_quality | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Supplementary Figure 5 | In 40-minute product-design task, C5 versus C4 on Text quality | p. 15 ✓ “Text quality C5-C4 C5 C4” |
| E28 | T1 | T2 vs C | O_originality | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Supplementary Table 9, Supplementary Table 27, Figure 2, Supplementary Figure 5 | In 40-minute product-design task, C2 versus C4 on Originality | p. 15 ✓ “Originality C2-C4 C2 C4” |
| E29 | T1 | T4 vs C | O_originality | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Supplementary Figure 5 | In 40-minute product-design task, C5 versus C4 on Originality | p. 15 ✓ “Originality C5-C4 C5 C4” |
| E30 | T1 | T1 vs C | O_alpha_diversity | full sample |  | ai_vs_no_ai |  | Supplementary Table 16, Supplementary Table 30, Figure 3, Supplementary Figure 8 | In 40-minute product-design task, C1 versus C4 on Alpha diversity | p. 24 ✓ “Alpha diversity alpha_diversity Stage-1 AI available” |
| E31 | T1 | T2 vs C | O_alpha_diversity | full sample |  | ai_vs_no_ai |  | Supplementary Table 16, Supplementary Table 30, Figure 3, Supplementary Figure 8 | In 40-minute product-design task, C2 versus C4 on Alpha diversity | p. 24 ✓ “Alpha diversity alpha_diversity Stage-2 AI available” |
| E32 | T1 | T1 vs C | O_stage1_chat | full sample |  | ai_vs_no_ai |  | Supplementary Table 16, Supplementary Table 30, Figure 3, Supplementary Figure 8 | In 40-minute product-design task, C1 versus C4 on Stage-1 chat characters | p. 24 ✓ “Stage-1 chat characters chat_raw_chars_s1 Stage-1 AI available” |
| E33 | T1 | T2 vs C | O_stage1_chat | full sample |  | ai_vs_no_ai |  | Supplementary Table 16, Supplementary Table 30, Figure 3 | In 40-minute product-design task, C2 versus C4 on Stage-1 chat characters | p. 24 ✓ “Stage-1 chat characters chat_raw_chars_s1 Stage-2 AI available” |
| E34 | T1 | T1 vs C | O_proposal_count | full sample |  | ai_vs_no_ai |  | Supplementary Table 16, Supplementary Table 30, Figure 3 | In 40-minute product-design task, C1 versus C4 on Rated proposal count | p. 24 ✓ “Proposal count n_proposals Stage-1 AI available” |
| E35 | T1 | T2 vs C | O_proposal_count | full sample |  | ai_vs_no_ai |  | Supplementary Table 16, Supplementary Table 30, Figure 3, Supplementary Figure 8 | In 40-minute product-design task, C2 versus C4 on Rated proposal count | p. 24 ✓ “Proposal count n_proposals Stage-2 AI available” |
| E36 | T1 | T1 vs C | O_ai_rated_creativity | full sample |  | ai_vs_no_ai |  | Supplementary Table 22 | In 40-minute product-design task, C1 versus C4 on AI-rated creativity | p. 30 ✓ “AI-rated creativity ai_pool_z_all10 Stage-1 AI available” |
| E37 | T1 | T2 vs C | O_ai_rated_creativity | full sample |  | ai_vs_no_ai |  | Supplementary Table 22 | In 40-minute product-design task, C2 versus C4 on AI-rated creativity | p. 30 ✓ “AI-rated creativity ai_pool_z_all10 Stage-2 AI available” |
| E38 | T1 | T3 vs C | O_ai_rated_creativity | full sample |  | ai_vs_no_ai |  | Supplementary Table 22 | In 40-minute product-design task, C3 versus C4 on AI-rated creativity | p. 30 ✓ “AI-rated creativity ai_pool_z_all10 Full-process increment” |
| E39 | T1 | T4 vs T1 | O_ai_rated_creativity | full sample |  | ai_variant |  | Supplementary Table 22 | In 40-minute product-design task, C5 versus C1 on AI-rated creativity | p. 30 ✓ “AI-rated creativity ai_pool_z_all10 Warning increment” |
| E40 | T1 | T4 vs T1 | O_semantic_proximity | full sample |  | ai_variant |  | Supplementary Table 22, Supplementary Table 31, Figure 4 | In 40-minute product-design task, C5 versus C1 on Semantic proximity to AI outputs | p. 30 ✓ “Semantic proximity to AI mean_max_ai Warning increment” |
| E41 | T1 | T1 vs C | O_ai_human_divergence | full sample |  | ai_vs_no_ai |  | Supplementary Table 26, Supplementary Table 34, Supplementary Figure 10 | In 40-minute product-design task, C1 versus C4 on AI-human z-score divergence | p. 34 ✓ “AI-human divergence model C1 minus C4” |
| E42 | T1 | T2 vs C | O_ai_human_divergence | full sample |  | ai_vs_no_ai |  | Supplementary Table 26, Supplementary Table 34, Supplementary Figure 10 | In 40-minute product-design task, C2 versus C4 on AI-human z-score divergence | p. 34 ✓ “AI-human divergence model C2 minus C4” |
| E43 | T1 | T3 vs C | O_ai_human_divergence | full sample |  | ai_vs_no_ai |  | Supplementary Table 26, Supplementary Table 34, Supplementary Figure 10 | In 40-minute product-design task, C3 versus C4 on AI-human z-score divergence | p. 34 ✓ “AI-human divergence model C3 minus C4” |
| E44 | T1 | T4 vs C | O_ai_human_divergence | full sample |  | ai_vs_no_ai |  | Supplementary Table 26, Supplementary Table 34, Supplementary Figure 10 | In 40-minute product-design task, C5 versus C4 on AI-human z-score divergence | p. 34 ✓ “AI-human divergence model C5 minus C4” |
| E45 | T1 | T1 vs C | O_creativity_score | Task 1: Backpack + pet |  | ai_vs_no_ai |  | Supplementary Table 14, Supplementary Table 28, Supplementary Figure 6 | In 40-minute product-design task, C1 versus C4 on Human-rated team creativity score, for Task 1: Backpack + pet | p. 22 ✓ “Task-specific contrasts Backpack + pet C1-C4” |
| E46 | T1 | T3 vs C | O_creativity_score | Task 1: Backpack + pet |  | ai_vs_no_ai |  | Supplementary Table 14, Supplementary Table 28, Supplementary Figure 6 | In 40-minute product-design task, C3 versus C4 on Human-rated team creativity score, for Task 1: Backpack + pet | p. 22 ✓ “Task-specific contrasts Backpack + pet C3-C4” |
| E47 | T1 | T1 vs C | O_creativity_score | Task 2: Fridge + calendar |  | ai_vs_no_ai |  | Supplementary Table 14, Supplementary Table 28, Supplementary Figure 6 | In 40-minute product-design task, C1 versus C4 on Human-rated team creativity score, for Task 2: Fridge + calendar | p. 22 ✓ “Task-specific contrasts Fridge + calendar C1-C4” |
| E48 | T1 | T3 vs C | O_creativity_score | Task 2: Fridge + calendar |  | ai_vs_no_ai |  | Supplementary Table 14, Supplementary Table 28, Supplementary Figure 6 | In 40-minute product-design task, C3 versus C4 on Human-rated team creativity score, for Task 2: Fridge + calendar | p. 22 ✓ “Task-specific contrasts Fridge + calendar C3-C4” |
| E49 | T1 | T1 vs C | O_creativity_score | Task 3: Shoes + map |  | ai_vs_no_ai |  | Supplementary Table 14, Supplementary Table 28, Supplementary Figure 6 | In 40-minute product-design task, C1 versus C4 on Human-rated team creativity score, for Task 3: Shoes + map | p. 22 ✓ “Task-specific contrasts Shoes + map C1-C4” |
| E50 | T1 | T3 vs C | O_creativity_score | Task 3: Shoes + map |  | ai_vs_no_ai |  | Supplementary Table 14, Supplementary Table 28, Supplementary Figure 6 | In 40-minute product-design task, C3 versus C4 on Human-rated team creativity score, for Task 3: Shoes + map | p. 22 ✓ “Task-specific contrasts Shoes + map C3-C4” |
| E51 | T1 | T1 vs C | O_creativity_score | full sample |  | ai_vs_no_ai |  | Supplementary Table 17, Supplementary Table 33, Supplementary Figure 8 | In 40-minute product-design task, C1 versus C4 on Human-rated team creativity score | p. 25 ✓ “candidate_mechanism_paths stage1_alpha stage1_ai alpha_diversity” |
| E52 | T1 | T1 vs C | O_creativity_score | full sample |  | ai_vs_no_ai |  | Supplementary Table 17, Supplementary Table 33, Supplementary Figure 8 | In 40-minute product-design task, C1 versus C4 on Human-rated team creativity score | p. 25 ✓ “candidate_mechanism_paths stage1_chat stage1_ai chat_raw_chars_s1” |
| E53 | T1 | T2 vs C | O_creativity_score | full sample |  | ai_vs_no_ai |  | Supplementary Table 17, Supplementary Table 33, Supplementary Figure 8 | In 40-minute product-design task, C2 versus C4 on Human-rated team creativity score | p. 25 ✓ “candidate_mechanism_paths stage2_quantity stage2_ai n_proposals” |
| E54 | T1 | T1 vs C | O_creativity_score | full sample |  | ai_vs_no_ai |  | Supplementary Table 18, Supplementary Table 33, Supplementary Figure 9 | In 40-minute product-design task, C1 versus C4 on Human-rated team creativity score | p. 26 ✓ “null_total_interaction_paths stage1_total_messages stage1_ai total_messages” |
| E55 | T1 | T2 vs C | O_creativity_score | full sample |  | ai_vs_no_ai |  | Supplementary Table 18, Supplementary Table 33, Supplementary Figure 9 | In 40-minute product-design task, C2 versus C4 on Human-rated team creativity score | p. 26 ✓ “null_total_interaction_paths stage2_total_messages stage2_ai total_messages” |
| E56 | T1 | T1 vs C | O_creativity_score | full sample |  | ai_vs_no_ai |  | Supplementary Table 18, Supplementary Table 33, Supplementary Figure 9 | In 40-minute product-design task, C1 versus C4 on Human-rated team creativity score | p. 26 ✓ “null_total_interaction_paths stage1_total_chars stage1_ai total_chars” |
| E57 | T1 | T2 vs C | O_creativity_score | full sample |  | ai_vs_no_ai |  | Supplementary Table 18, Supplementary Table 33, Supplementary Figure 9 | In 40-minute product-design task, C2 versus C4 on Human-rated team creativity score | p. 26 ✓ “null_total_interaction_paths stage2_total_chars stage2_ai total_chars” |
| E58 | T1 | T1 vs C | O_creativity_score | full sample |  | ai_vs_no_ai |  | Supplementary Table 18, Supplementary Table 33, Supplementary Figure 9 | In 40-minute product-design task, C1 versus C4 on Human-rated team creativity score | p. 26 ✓ “null_total_interaction_paths stage1_llm_calls stage1_ai llm_n” |
| E59 | T1 | T2 vs C | O_creativity_score | full sample |  | ai_vs_no_ai |  | Supplementary Table 18, Supplementary Table 33, Supplementary Figure 9 | In 40-minute product-design task, C2 versus C4 on Human-rated team creativity score | p. 26 ✓ “null_total_interaction_paths stage2_llm_calls stage2_ai llm_n” |
| E60 | T2 | T5 vs C2 | O_creativity_score | full sample |  | association |  | Figure 3, Supplementary Table 30 | In pooled over C1, C2, C3, C4, C5 for sample-wide associations, C_pool_all versus C_pool_all_ref on Human-rated team creativity score | p. 38 ✓ “Quantity trap Creativity residuals on proposal-count residuals Human creativity Rated proposal count” |
| E61 | T2 | T5 vs C2 | O_ai_human_divergence | full sample |  | association |  | Figure 4, Supplementary Table 26, Supplementary Table 31, Supplementary Table 34 | In pooled over C1, C2, C3, C4, C5 for sample-wide associations, C_pool_all versus C_pool_all_ref on AI-human z-score divergence | p. 34 ✓ “AI-human divergence model Rated proposal count quantity_leniency” |
| E62 | T3 | T6 vs C3 | O_creativity_score | full sample |  | association |  | Figure 4, Supplementary Table 21, Supplementary Table 31, Supplementary Table 32, Supplementary Figure 7 | In pooled over C1, C2, C3, C5 for AI-use team associations, C_pool_ai versus C_pool_ai_ref on Human-rated team creativity score | p. 29 ✓ “Provenance-creativity model Embedding AI proximity” |
| E63 | T3 | T6 vs C3 | O_creativity_score | full sample |  | association |  | Supplementary Table 21, Supplementary Table 32, Supplementary Figure 7 | In pooled over C1, C2, C3, C5 for AI-use team associations, C_pool_ai versus C_pool_ai_ref on Human-rated team creativity score | p. 29 ✓ “Provenance-creativity model Embedding AI share” |
| E64 | T3 | T6 vs C3 | O_creativity_score | full sample |  | association |  | Supplementary Table 21, Supplementary Table 32, Supplementary Figure 7 | In pooled over C1, C2, C3, C5 for AI-use team associations, C_pool_ai versus C_pool_ai_ref on Human-rated team creativity score | p. 29 ✓ “Provenance-creativity model TF-IDF AI share” |
| E65 | T3 | T6 vs C3 | O_creativity_score | full sample |  | association |  | Supplementary Table 21, Supplementary Table 32, Supplementary Figure 7 | In pooled over C1, C2, C3, C5 for AI-use team associations, C_pool_ai versus C_pool_ai_ref on Human-rated team creativity score | p. 29 ✓ “Provenance-creativity model TF-IDF AI proximity” |
| E66 | T3 | T6 vs C3 | O_creativity_score | full sample |  | association |  | Supplementary Table 21, Supplementary Table 32, Supplementary Figure 7 | In pooled over C1, C2, C3, C5 for AI-use team associations, C_pool_ai versus C_pool_ai_ref on Human-rated team creativity score | p. 29 ✓ “Provenance-creativity model Semantic uptake max” |
| E67 | T3 | T6 vs C3 | O_creativity_score | full sample |  | association |  | Figure 4, Supplementary Table 31 | In pooled over C1, C2, C3, C5 for AI-use team associations, C_pool_ai versus C_pool_ai_ref on Human-rated team creativity score | p. 39 ✓ “Integration quality and evaluator bias OLS coefficient model: proximity_plus_volume Human creativity or AI-human leniency AI-similar sentences” |
| E68 | T3 | T6 vs C3 | O_creativity_score | full sample |  | association |  | Figure 4, Supplementary Table 31 | In pooled over C1, C2, C3, C5 for AI-use team associations, C_pool_ai versus C_pool_ai_ref on Human-rated team creativity score | p. 39 ✓ “Integration quality and evaluator bias OLS coefficient model: proximity_plus_volume Human creativity or AI-human leniency AI prompt count” |
| E69 | T3 | T6 vs C3 | O_creativity_score | full sample |  | association |  | Figure 4, Supplementary Table 31 | In pooled over C1, C2, C3, C5 for AI-use team associations, C_pool_ai versus C_pool_ai_ref on Human-rated team creativity score | p. 39 ✓ “Integration quality and evaluator bias OLS coefficient model: proximity_plus_volume Human creativity or AI-human leniency AI output characters” |

## b. The exhibits as printed

### Supplementary Table 1 (p. 28) — Experimental conditions and logged AI exposure

Cells found on the page: 40/40 (table_cells).

| Cond. | Label | N teams | N participants | LLM records, Stage 1/2/3 | Creativity, mean (SD) | Mean proposal count | Mean messages | Mean LLM calls |
|---|---|---|---|---|---|---|---|---|
| C4 | No AI | 29 | 87 | 0/0/0 | 4.35 (0.67) | 2.10 | 103.59 | 0.00 |
| C1 | Divergent AI | 30 | 90 | 448/0/0 | 4.86 (0.57) | 2.87 | 87.27 | 14.93 |
| C2 | Convergent AI | 30 | 90 | 0/413/0 | 4.51 (0.61) | 3.63 | 90.13 | 13.77 |
| C3 | Full-process AI | 30 | 90 | 438/319/144 | 4.81 (0.52) | 2.50 | 73.30 | 30.00 |
| C5 | Divergent AI + warning | 29 | 87 | 362/0/0 | 4.64 (0.70) | 2.24 | 96.52 | 12.48 |

*Notes:* Supplementary Table 1 deﬁnes the ﬁve experimental arms, links each condition to the number of analytic teams and participants, and reports the stage-speciﬁc LLM record counts. The table is the compact reference for the corrected condition map: C1 is divergent-stage AI, C2 is convergent-stage AI, C3 is full-process AI, C4 is no AI, and C5 is divergent-stage AI with a warning. Rows are experimental conditions. Team and participant counts refer to the analytic sample. Stage-speciﬁc LLM records are shown as Stage 1/Stage 2/Stage 3 counts after the audited group-name correction. Creativity values are human-rated team-level means with standard deviations. Proposal count, message count, and LLM-call count are team-level descriptive means.

### Supplementary Table 2 (p. 29) — Sample ﬂow, protocol status, and reproducibility inventory

Cells found on the page: 12/12 (table_cells).

| Item | Status | Included N | Excluded N | Detail |
|---|---|---|---|---|
| Survey respondents | included | 444 | 0 | 444 participants included; 0 excluded after this step. |
| Randomized three-person teams | included | 148 | 0 | 148 teams included; 0 excluded after this step. |
| Submitted ﬁnal proposal documents | included | 148 | 0 | 148 teams included; 0 excluded after this step. |
| Rated analytic teams | included | 148 | 0 | 148 teams included; 0 excluded after this step. |

*Notes:* Supplementary Table 2 records the status of the sample, protocol, and reproducibility assets used in the submission package.

### Supplementary Table 3 (p. 30) — Baseline balance in AI attitudes and related scales

Cells found on the page: 16/16 (table_cells).

| Section | Item | Subgroup | Estimate label | Estimate | P value | Note | N | Statistic 1 label | Statistic 1 |
|---|---|---|---|---|---|---|---|---|---|
| Baseline balance | AI acceptance | continuous | Balance metric | 0.110 | 0.793 | ai_acceptance | - | - | - |
| Baseline balance | AI better at work | continuous | Balance metric | 0.184 | 0.328 | ai_better_work | - | - | - |
| Baseline balance | AI unease | continuous | Balance metric | 0.146 | 0.353 | ai_future_uneasy | - | - | - |
| Baseline balance | AI optimism | continuous | Balance metric | 0.184 | 0.383 | ai_optimism | - | - | - |
| Baseline balance | Prefer AI interaction | continuous | Balance metric | 0.142 | 0.364 | ai_pref_interact | - | - | - |
| Baseline balance | AI trust | continuous | Balance metric | 0.140 | 0.543 | ai_trust | - | - | - |
| Baseline balance | AI use frequency | continuous | Balance metric | 0.070 | 0.915 | ai_use_freq | - | - | - |
| Baseline balance | Willing to use AI | continuous | Balance metric | 0.173 | 0.247 | ai_work_willing | - | - | - |

*Notes:* Supplementary Table 3 evaluates whether AI-related baseline attitudes were balanced across randomized conditions. These variables matter because enthusiasm, familiarity, or skepticism toward AI could otherwise be mistaken for a treatment effect. Rows are baseline AI-attitude variables. The table reports condition means or associations and omnibus balance tests. These checks are descriptive randomization diagnostics, not treatment-effect models.

### Supplementary Table 4 (p. 31) — Baseline balance in personality and demographic covariates

Cells found on the page: 23/23 (table_cells).

| Section | Item | Subgroup | Estimate label | Estimate | P value | Note | N | Statistic 1 label | Statistic 1 |
|---|---|---|---|---|---|---|---|---|---|
| Baseline balance | Age | continuous | Balance metric | 0.144 | 0.649 | age | - | - | - |
| Baseline balance | Agreeableness | continuous | Balance metric | 0.162 | 0.336 | agreeableness | - | - | - |
| Baseline balance | Big Five total | continuous | Balance metric | 0.160 | 0.511 | big5_total | - | - | - |
| Baseline balance | Conscientiousness | continuous | Balance metric | 0.133 | 0.585 | conscientiousness | - | - | - |
| Baseline balance | Emotional stability | continuous | Balance metric | 0.170 | 0.171 | emotional_stability | - | - | - |
| Baseline balance | Extraversion | continuous | Balance metric | 0.176 | 0.320 | extraversion | - | - | - |
| Baseline balance | Need for cognition | continuous | Balance metric | 0.121 | 0.658 | need_for_cognition | - | - | - |
| Baseline balance | Openness | continuous | Balance metric | 0.139 | 0.306 | openness | - | - | - |
| Baseline balance | Gender | categorical | Balance metric | 0.102 | 0.330 | gender | - | - | - |
| Baseline balance | Grade | categorical | Balance metric | 0.176 | 0.361 | grade | - | - | - |
| Baseline balance | Discipline | categorical | Balance metric | 0.133 | 0.050 | discipline | - | - | - |

*Notes:* Supplementary Table 4 extends the balance audit to personality and demographic variables. The purpose is to show whether observed creativity differences are plausibly attributable to the phase-contingent AI manipulation rather than pre-existing composition differences across teams. Rows are pretreatment covariates. Continuous variables are summarized by condition; categorical variables are summarized with association measures. P values are omnibus balance checks and should be interpreted as diagnostics rather than as evidence of treatment effects.

### Supplementary Table 5 (p. 32) — Primary planned contrasts for human-rated creativity

Cells found on the page: 60/60 (table_cells).

| Outcome label | Contrast | Condition a | Condition b | N a | N b | Mean A | Mean B | Mean difference | 95ci | Hedges g | 95ci | P value |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Creativity score | C1-C4 | C1 | C4 | 30 | 29 | 4.86 | 4.35 | 0.509 | [0.192, 0.826] | g=0.81 | [0.28, 1.34]; p=0.00265 | 0.003 |
| Creativity score | C2-C4 | C2 | C4 | 30 | 29 | 4.51 | 4.35 | 0.164 | [-0.162, 0.489] | g=0.25 | [-0.26, 0.77]; p=0.328 | 0.328 |
| Creativity score | C3-C4 | C3 | C4 | 30 | 29 | 4.81 | 4.35 | 0.465 | [0.160, 0.770] | g=0.77 | [0.24, 1.30]; p=0.00424 | 0.004 |
| Creativity score | C5-C4 | C5 | C4 | 29 | 29 | 4.64 | 4.35 | 0.296 | [-0.055, 0.648] | g=0.43 | [-0.09, 0.95]; p=0.104 | 0.104 |
| Creativity score | C1-C2 | C1 | C2 | 30 | 30 | 4.86 | 4.51 | 0.345 | [0.048, 0.643] | g=0.58 | [0.06, 1.10]; p=0.0265 | 0.027 |
| Creativity score | C3-C1 | C3 | C1 | 30 | 30 | 4.81 | 4.86 | -0.044 | [-0.319, 0.231] | g=-0.08 | [-0.59, 0.43]; p=0.756 | 0.756 |
| Creativity score | C5-C1 | C5 | C1 | 29 | 30 | 4.64 | 4.86 | -0.213 | [-0.538, 0.113] | g=-0.33 | [-0.84, 0.18]; p=0.206 | 0.206 |
| Creativity score | C3-C5 | C3 | C5 | 30 | 29 | 4.81 | 4.64 | 0.169 | [-0.145, 0.483] | g=0.27 | [-0.24, 0.78]; p=0.297 | 0.297 |

*Notes:* Supplementary Table 5 reports the planned condition contrasts for the primary human-rated creativity outcome. It separates the headline gains of divergent-stage and full-process AI from the weaker effects of convergent-stage AI and warning-framed divergent AI. Contrasts are Welch-style condition comparisons on the human-rated creativity score. Effect sizes are Hedges g with conﬁdence intervals where available. The table should be read together with the distributional display in Main Fig. 1.

### Supplementary Table 6 (p. 33) — Creativity dimensions for divergent-stage and full-process AI

Cells found on the page: 60/60 (table_cells).

| Outcome label | Contrast | Condition a | Condition b | N a | N b | Mean A | Mean B | Mean difference | 95ci | Hedges g | 95ci | P value |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Quality | C1-C4 | C1 | C4 | 30 | 29 | 4.59 | 4.06 | 0.522 | [0.182, 0.863] | g=0.77 | [0.24, 1.30]; p=0.00398 | 0.004 |
| Quality | C3-C4 | C3 | C4 | 30 | 29 | 4.56 | 4.06 | 0.496 | [0.187, 0.804] | g=0.81 | [0.28, 1.35]; p=0.00279 | 0.003 |
| Appropriateness | C1-C4 | C1 | C4 | 30 | 29 | 5.02 | 4.47 | 0.555 | [0.286, 0.825] | g=1.04 | [0.50, 1.58]; p=0.000168 | <0.001 |
| Appropriateness | C3-C4 | C3 | C4 | 30 | 29 | 4.94 | 4.47 | 0.476 | [0.203, 0.749] | g=0.88 | [0.34, 1.41]; p=0.00121 | 0.001 |
| Elaboration | C1-C4 | C1 | C4 | 30 | 29 | 4.56 | 3.69 | 0.871 | [0.549, 1.194] | g=1.35 | [0.79, 1.92]; p=2e-06 | <0.001 |
| Elaboration | C3-C4 | C3 | C4 | 30 | 29 | 4.35 | 3.69 | 0.659 | [0.326, 0.993] | g=0.99 | [0.45, 1.53]; p=0.000294 | <0.001 |
| Text quality | C1-C4 | C1 | C4 | 30 | 29 | 4.46 | 3.84 | 0.616 | [0.318, 0.913] | g=1.04 | [0.49, 1.58]; p=0.000165 | <0.001 |
| Text quality | C3-C4 | C3 | C4 | 30 | 29 | 4.29 | 3.84 | 0.451 | [0.120, 0.781] | g=0.68 | [0.16, 1.21]; p=0.0103 | 0.010 |
| Originality | C1-C4 | C1 | C4 | 30 | 29 | 4.88 | 4.46 | 0.422 | [0.051, 0.792] | g=0.58 | [0.05, 1.10]; p=0.0299 | 0.030 |
| Originality | C3-C4 | C3 | C4 | 30 | 29 | 4.88 | 4.46 | 0.421 | [0.074, 0.768] | g=0.62 | [0.09, 1.14]; p=0.0213 | 0.021 |
| Creativity score | C1-C4 | C1 | C4 | 30 | 29 | 4.86 | 4.35 | 0.509 | [0.192, 0.826] | g=0.81 | [0.28, 1.34]; p=0.00265 | 0.003 |
| Creativity score | C3-C4 | C3 | C4 | 30 | 29 | 4.81 | 4.35 | 0.465 | [0.160, 0.770] | g=0.77 | [0.24, 1.30]; p=0.00424 | 0.004 |

*Notes:* Supplementary Table 6 decomposes the primary contrast into the underlying rating dimensions for C1 and C3 relative to the no-AI control. This table shows whether the headline creativity gains are broad across dimensions or concentrated in one scoring component. Rows are rating dimensions and condition-minus-control contrasts. The table reports condition means, mean differences, standardized effects, and P values. Human-rated dimensions remain the primary measurement layer.

### Supplementary Table 7 (p. 34) — Creativity dimensions for convergent-stage AI and warning-framed AI

Cells found on the page: 60/60 (table_cells).

| Outcome label | Contrast | Condition a | Condition b | N a | N b | Mean A | Mean B | Mean difference | 95ci | Hedges g | 95ci | P value |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Quality | C2-C4 | C2 | C4 | 30 | 29 | 4.23 | 4.06 | 0.167 | [-0.164, 0.498] | g=0.26 | [-0.26, 0.77]; p=0.326 | 0.326 |
| Quality | C5-C4 | C5 | C4 | 29 | 29 | 4.38 | 4.06 | 0.317 | [-0.039, 0.673] | g=0.45 | [-0.07, 0.97]; p=0.0865 | 0.086 |
| Appropriateness | C2-C4 | C2 | C4 | 30 | 29 | 4.69 | 4.47 | 0.223 | [-0.042, 0.489] | g=0.43 | [-0.09, 0.94]; p=0.105 | 0.105 |
| Appropriateness | C5-C4 | C5 | C4 | 29 | 29 | 4.70 | 4.47 | 0.227 | [-0.076, 0.531] | g=0.38 | [-0.14, 0.90]; p=0.148 | 0.148 |
| Elaboration | C2-C4 | C2 | C4 | 30 | 29 | 4.07 | 3.69 | 0.382 | [0.045, 0.718] | g=0.57 | [0.05, 1.09]; p=0.0305 | 0.030 |
| Elaboration | C5-C4 | C5 | C4 | 29 | 29 | 4.11 | 3.69 | 0.417 | [0.081, 0.753] | g=0.63 | [0.10, 1.16]; p=0.0184 | 0.018 |
| Text quality | C2-C4 | C2 | C4 | 30 | 29 | 3.97 | 3.84 | 0.122 | [-0.152, 0.396] | g=0.22 | [-0.29, 0.74]; p=0.386 | 0.386 |
| Text quality | C5-C4 | C5 | C4 | 29 | 29 | 4.22 | 3.84 | 0.375 | [0.080, 0.671] | g=0.64 | [0.12, 1.17]; p=0.0161 | 0.016 |
| Originality | C2-C4 | C2 | C4 | 30 | 29 | 4.57 | 4.46 | 0.104 | [-0.273, 0.481] | g=0.14 | [-0.37, 0.65]; p=0.59 | 0.590 |
| Originality | C5-C4 | C5 | C4 | 29 | 29 | 4.76 | 4.46 | 0.300 | [-0.098, 0.698] | g=0.38 | [-0.14, 0.90]; p=0.145 | 0.145 |
| Creativity score | C2-C4 | C2 | C4 | 30 | 29 | 4.51 | 4.35 | 0.164 | [-0.162, 0.489] | g=0.25 | [-0.26, 0.77]; p=0.328 | 0.328 |
| Creativity score | C5-C4 | C5 | C4 | 29 | 29 | 4.64 | 4.35 | 0.296 | [-0.055, 0.648] | g=0.43 | [-0.09, 0.95]; p=0.104 | 0.104 |

*Notes:* Supplementary Table 7 applies the same dimension-level decomposition to C2 and C5 relative to the no-AI control. This table is important because these conditions did not produce the same aggregate lift as C1 and C3. Rows mirror the preceding dimension table but focus on the convergent-stage AI and warning conditions. Dimension-speciﬁc signals should be interpreted as supporting evidence rather than as independent primary outcomes.

### Supplementary Table 8 (p. 35) — Primary corrected timing-factor model

Cells found on the page: 22/22 (table_cells).

| Outcome label | Outcome | Term label | Estimate | HC3 SE | Coefficient | N | Adjusted R2 |
|---|---|---|---|---|---|---|---|
| Human creativity | cs_adj_mean | Stage-1 AI available | 0.491 | 0.152 | 0.491 [0.194, 0.788]; p=0.0012 | 148 | 0.150 |
| Human creativity | cs_adj_mean | Stage-2 AI available | 0.151 | 0.166 | 0.151 [-0.175, 0.477]; p=0.365 | 148 | 0.150 |
| Human creativity | cs_adj_mean | Full-process increment | -0.187 | 0.215 | -0.187 [-0.610, 0.235]; p=0.384 | 148 | 0.150 |
| Human creativity | cs_adj_mean | Warning increment | -0.214 | 0.158 | -0.214 [-0.523, 0.096]; p=0.176 | 148 | 0.150 |

*Notes:* Supplementary Table 8 reports the compact timing-factor model for the primary human-rated creativity outcome. The model replaces condition labels with interpretable design components: Stage-1 AI availability, Stage-2 AI availability, the full-process increment, and the warning increment. Coefﬁcients are from an OLS timing model with task controls and robust standard errors as implemented in the audited analysis pipeline. Stage-1 and Stage-2 terms estimate access at those phases; the full-process and warning terms estimate increments relative to the base timing components.

### Supplementary Table 9 (p. 36) — Dimension timing models for Stage-1 and Stage-2 AI availability

Cells found on the page: 60/60 (table_cells).

| Outcome label | Outcome | Term label | Estimate | HC3 SE | Coefficient | N | Adjusted R2 |
|---|---|---|---|---|---|---|---|
| Appropriateness | appropriateness_mean | Stage-1 AI available | 0.549 | 0.137 | 0.549 [0.281, 0.817]; p=5.9e-05 | 148 | 0.120 |
| Appropriateness | appropriateness_mean | Stage-2 AI available | 0.219 | 0.135 | 0.219 [-0.047, 0.484]; p=0.106 | 148 | 0.120 |
| Elaboration | elaboration_mean | Stage-1 AI available | 0.859 | 0.164 | 0.859 [0.537, 1.182]; p=0 | 148 | 0.145 |
| Elaboration | elaboration_mean | Stage-2 AI available | 0.377 | 0.176 | 0.377 [0.033, 0.721]; p=0.0318 | 148 | 0.145 |
| Originality | originality_total_mean | Stage-1 AI available | 0.409 | 0.174 | 0.409 [0.067, 0.751]; p=0.019 | 148 | 0.141 |
| Originality | originality_total_mean | Stage-2 AI available | 0.093 | 0.193 | 0.093 [-0.285, 0.471]; p=0.631 | 148 | 0.141 |
| Quality | quality_mean | Stage-1 AI available | 0.521 | 0.165 | 0.521 [0.197, 0.845]; p=0.00162 | 148 | 0.149 |
| Quality | quality_mean | Stage-2 AI available | 0.159 | 0.172 | 0.159 [-0.178, 0.496]; p=0.355 | 148 | 0.149 |
| Text quality | text_quality_mean | Stage-1 AI available | 0.604 | 0.157 | 0.604 [0.296, 0.911]; p=0.000118 | 148 | 0.110 |
| Text quality | text_quality_mean | Stage-2 AI available | 0.120 | 0.141 | 0.120 [-0.157, 0.397]; p=0.396 | 148 | 0.110 |

*Notes:* Supplementary Table 9 extends the corrected timing model to individual creativity dimensions. It shows which dimensions move with Stage-1 AI and which dimensions are more closely associated with Stage-2 AI availability. Rows are dimension-by-term coefﬁcients. Estimates retain the same timing decomposition used for the primary outcome. Dimension-level results should be used to interpret the pattern of the composite rather than to redeﬁne the primary endpoint.

### Supplementary Table 10 (p. 37) — Dimension timing models for full-process and warning increments

Cells found on the page: 50/50 (table_cells).

| Outcome label | Outcome | Term label | Estimate | HC3 SE | Coefficient | N | Adjusted R2 |
|---|---|---|---|---|---|---|---|
| Appropriateness | appropriateness_mean | Full-process increment | -0.297 | 0.188 | -0.297 [-0.665, 0.072]; p=0.115 | 148 | 0.120 |
| Appropriateness | appropriateness_mean | Warning increment | -0.329 | 0.146 | -0.329 [-0.616, -0.042]; p=0.0245 | 148 | 0.120 |
| Elaboration | elaboration_mean | Full-process increment | -0.582 | 0.259 | -0.582 [-1.089, -0.074]; p=0.0247 | 148 | 0.145 |
| Elaboration | elaboration_mean | Warning increment | -0.453 | 0.191 | -0.453 [-0.827, -0.079]; p=0.0176 | 148 | 0.145 |
| Originality | originality_total_mean | Full-process increment | -0.092 | 0.242 | -0.092 [-0.565, 0.381]; p=0.703 | 148 | 0.141 |
| Originality | originality_total_mean | Warning increment | -0.127 | 0.169 | -0.127 [-0.458, 0.204]; p=0.452 | 148 | 0.141 |
| Quality | quality_mean | Full-process increment | -0.193 | 0.220 | -0.193 [-0.624, 0.238]; p=0.38 | 148 | 0.149 |
| Quality | quality_mean | Warning increment | -0.213 | 0.158 | -0.213 [-0.522, 0.096]; p=0.177 | 148 | 0.149 |
| Text quality | text_quality_mean | Full-process increment | -0.275 | 0.239 | -0.275 [-0.744, 0.194]; p=0.25 | 148 | 0.110 |
| Text quality | text_quality_mean | Warning increment | -0.237 | 0.175 | -0.237 [-0.580, 0.107]; p=0.178 | 148 | 0.110 |

*Notes:* Supplementary Table 10 reports the remaining timing-model components for the same creativity dimensions. It isolates whether full-process access adds to the separate Stage-1 and Stage-2 components, and whether the warning changes the Stage-1 AI effect. Rows are dimension-by-term coefﬁcients for full-process and warning increments. This table completes the corrected timing decomposition for the dimension-level outcomes.

### Supplementary Table 11 (p. 38) — Human-rating reliability and rater severity

Cells found on the page: 52/52 (table_cells).

| Section | Item | N | Estimate label | Estimate | Statistic 1 label | Statistic 1 | Statistic 2 label | Statistic 2 |
|---|---|---|---|---|---|---|---|---|
| Reliability | Quality | 276 | ICC(2,k) | 0.372 | ICC(2,1) | 0.129 | Krippendorff alpha | -0.010 |
| Reliability | Appropriateness | 385 | ICC(2,k) | 0.349 | ICC(2,1) | 0.118 | Krippendorff alpha | -0.013 |
| Reliability | Elaboration | 385 | ICC(2,k) | 0.512 | ICC(2,1) | 0.208 | Krippendorff alpha | 0.099 |
| Reliability | Text quality | 299 | ICC(2,k) | 0.384 | ICC(2,1) | 0.135 | Krippendorff alpha | -0.012 |
| Reliability | Originality | 384 | ICC(2,k) | 0.404 | ICC(2,1) | 0.145 | Krippendorff alpha | 0.025 |
| Reliability | Creativity score | 384 | ICC(2,k) | 0.421 | ICC(2,1) | 0.154 | Krippendorff alpha | 0.017 |
| Rater severity | YU | 396 | Severity | -1.363 | Raw mean | 3.055 | Adjusted mean | 4.417 |
| Rater severity | ZHOU | 387 | Severity | -0.442 | Raw mean | 3.980 | Adjusted mean | 4.422 |
| Rater severity | ZHONG | 394 | Severity | 0.859 | Raw mean | 5.277 | Adjusted mean | 4.418 |
| Rater severity | LU | 395 | Severity | 0.946 | Raw mean | 5.363 | Adjusted mean | 4.417 |

*Notes:* Supplementary Table 11 documents whether the human-rated creativity outcome is sufﬁciently reliable for inference. It reports reliability metrics and rater-severity estimates, making the measurement uncertainty visible. Rows combine reliability summaries and rater calibration entries. Reliability values describe agreement across the human-rater layer; severity estimates describe systematic rater leniency or strictness before calibration.

### Supplementary Table 12 (p. 39) — Condition means after rater calibration

Cells found on the page: 25/25 (table_cells).

| Section | Item | N | Estimate label | Estimate | Statistic 1 label | Statistic 1 | Statistic 2 label | Statistic 2 |
|---|---|---|---|---|---|---|---|---|
| Condition calibration | C1 | 30 | Adjusted mean | 4.856 | Raw mean | 4.856 | Adjusted rank | 1.000 |
| Condition calibration | C2 | 30 | Adjusted mean | 4.510 | Raw mean | 4.510 | Adjusted rank | 4.000 |
| Condition calibration | C3 | 30 | Adjusted mean | 4.812 | Raw mean | 4.812 | Adjusted rank | 2.000 |
| Condition calibration | C4 | 29 | Adjusted mean | 4.347 | Raw mean | 4.347 | Adjusted rank | 5.000 |
| Condition calibration | C5 | 29 | Adjusted mean | 4.643 | Raw mean | 4.653 | Adjusted rank | 3.000 |

*Notes:* Supplementary Table 12 compares condition means after rater-severity adjustment. It tests whether the condition ranking is an artifact of rater composition or survives calibration. Rows are conditions. Adjusted means are based on the calibrated human-rating layer; raw means are included for comparison. Stability of rankings supports the use of the adjusted creativity score in the main analysis.

### Supplementary Table 13 (p. 40) — Robustness checks for the headline creativity result

Cells found on the page: 42/42 (table_cells).

| Section | Item | Subgroup | Estimate label | Estimate | 95% CI low | 95% CI high | P value | Note |
|---|---|---|---|---|---|---|---|---|
| Headline robustness | C1 vs C4 | Leave-one-rater-out | Hedges g range | 0.760 | 0.121 | 1.558 | - | 4/4 CI>0 |
| Headline robustness | C1 vs C4 | Expert-only | Hedges g | 0.926 | 0.419 | 1.543 | - | g=0.93 CI>0 |
| Headline robustness | C1 vs C4 | Mixed model | score-point b | 0.507 | 0.314 | 0.700 | <0.001 | b=0.51 p < 0.001 |
| Headline robustness | C1 vs C4 | Bootstrap | Hedges g | 0.811 | 0.339 | 1.423 | - | g=0.81 p_sig=0.88 |
| Headline robustness | C3 vs C4 | Leave-one-rater-out | Hedges g range | 0.734 | 0.084 | 1.522 | - | 4/4 CI>0 |
| Headline robustness | C3 vs C4 | Expert-only | Hedges g | 0.836 | 0.340 | 1.485 | - | g=0.84 CI>0 |
| Headline robustness | C3 vs C4 | Mixed model | score-point b | 0.453 | 0.257 | 0.650 | <0.001 | b=0.45 p < 0.001 |
| Headline robustness | C3 vs C4 | Bootstrap | Hedges g | 0.771 | 0.305 | 1.342 | - | g=0.77 p_sig=0.85 |

*Notes:* Supplementary Table 13 reports robustness speciﬁcations for the primary creativity result. These checks assess whether the main conclusion depends on a single rater, estimator, or resampling choice. Rows are robustness checks. Estimates should be read as sensitivity diagnostics around the human-rated primary outcome. The table does not replace the planned contrasts; it shows whether the conclusion is stable under reasonable alternatives.

### Supplementary Table 14 (p. 41) — Task heterogeneity and task-speciﬁc contrasts

Cells found on the page: 39/39 (table_cells).

| Section | Item | Subgroup | Estimate label | Estimate | 95% CI low | 95% CI high | P value | Note |
|---|---|---|---|---|---|---|---|---|
| Task heterogeneity | Task x condition interaction | Omnibus | F-test | 1.104 | - | - | 0.364 | F=1.10; p=0.364 |
| Task-speciﬁc contrasts | Backpack + pet | C1-C4 | Hedges g | 1.113 | 0.193 | 2.033 | 0.016 | g=1.11 [0.19, 2.03]; p=0.0155 |
| Task-speciﬁc contrasts | Backpack + pet | C3-C4 | Hedges g | 1.282 | 0.320 | 2.245 | 0.008 | g=1.28 [0.32, 2.24]; p=0.00782 |
| Task-speciﬁc contrasts | Fridge + calendar | C1-C4 | Hedges g | 0.403 | -0.506 | 1.313 | 0.374 | g=0.40 [-0.51, 1.31]; p=0.374 |
| Task-speciﬁc contrasts | Fridge + calendar | C3-C4 | Hedges g | 0.217 | -0.687 | 1.120 | 0.629 | g=0.22 [-0.69, 1.12]; p=0.629 |
| Task-speciﬁc contrasts | Shoes + map | C1-C4 | Hedges g | 1.022 | 0.065 | 1.980 | 0.031 | g=1.02 [0.06, 1.98]; p=0.0315 |
| Task-speciﬁc contrasts | Shoes + map | C3-C4 | Hedges g | 1.069 | 0.132 | 2.006 | 0.024 | g=1.07 [0.13, 2.01]; p=0.0244 |

*Notes:* Supplementary Table 14 evaluates whether the AI effects are speciﬁc to one product-design task. This matters because a single task could otherwise drive the pooled treatment effect. Rows report task-speciﬁc contrasts and interaction checks. Wider intervals are expected at the task level because each task has fewer teams than the pooled analysis. The table is used to diagnose heterogeneity, not to select tasks post hoc.

### Supplementary Table 15 (p. 42) — Mechanism metrics by condition

Cells found on the page: 25/25 (table_cells).

| Cond. | Alpha diversity | Final proposal characters | Rated proposal count | Stage-1 chat characters |
|---|---|---|---|---|
| C4 | 0.916 (0.038) | 442.241 (181.755) | 2.103 (1.263) | 602.828 (198.707) |
| C1 | 0.950 (0.019) | 665.767 (348.149) | 2.867 (1.925) | 1619.067 (1202.227) |
| C2 | 0.948 (0.026) | 753.700 (354.645) | 3.633 (2.580) | 577.867 (324.839) |
| C3 | 0.954 (0.020) | 705.700 (545.842) | 2.500 (2.080) | 1636.533 (985.698) |
| C5 | 0.946 (0.024) | 573.966 (325.138) | 2.241 (1.683) | 1736.034 (1272.485) |

*Notes:* Supplementary Table 15 summarizes the main process measures by condition, including search diversity, Stage-1 chat substance, proposal count, and related mechanism variables. The table links the experimental arms to the behavioral traces used in the mechanism ﬁgures. Rows are conditions and columns are team-level process metrics. V alues are descriptive means with dispersion where available. These descriptives motivate the mechanism models but do not by themselves establish mediation.

### Supplementary Table 16 (p. 43) — Timing models for search expansion and proposal quantity

Cells found on the page: 60/60 (table_cells).

| Outcome label | Outcome | Term label | Estimate | HC3 SE | Coefficient | N | Adjusted R2 |
|---|---|---|---|---|---|---|---|
| Alpha diversity | alpha_diversity | Stage-1 AI available | 0.033 | 0.008 | 0.033 [0.018, 0.049]; p=3.6e-05 | 148 | 0.181 |
| Alpha diversity | alpha_diversity | Stage-2 AI available | 0.032 | 0.009 | 0.032 [0.015, 0.049]; p=0.00027 | 148 | 0.181 |
| Alpha diversity | alpha_diversity | Full-process increment | -0.028 | 0.010 | -0.028 [-0.048, -0.008]; p=0.006 | 148 | 0.181 |
| Alpha diversity | alpha_diversity | Warning increment | -0.004 | 0.006 | -0.004 [-0.015, 0.008]; p=0.55 | 148 | 0.181 |
| Stage-1 chat characters | chat_raw_chars_s1 | Stage-1 AI available | 1022.171 | 227.392 | 1022.171 [576.492, 1467.850]; p=7e-06 | 148 | 0.230 |
| Stage-1 chat characters | chat_raw_chars_s1 | Stage-2 AI available | -21.480 | 75.645 | -21.480 [-169.741, 126.781]; p=0.776 | 148 | 0.230 |
| Stage-1 chat characters | chat_raw_chars_s1 | Full-process increment | 36.496 | 297.825 | 36.496 [-547.230, 620.221]; p=0.902 | 148 | 0.230 |
| Stage-1 chat characters | chat_raw_chars_s1 | Warning increment | 117.525 | 332.590 | 117.525 [-534.339, 769.389]; p=0.724 | 148 | 0.230 |
| Proposal count | n_proposals | Stage-1 AI available | 0.742 | 0.426 | 0.742 [-0.092, 1.576]; p=0.0812 | 148 | 0.049 |
| Proposal count | n_proposals | Stage-2 AI available | 1.526 | 0.542 | 1.526 [0.465, 2.588]; p=0.00484 | 148 | 0.049 |
| Proposal count | n_proposals | Full-process increment | -1.875 | 0.753 | -1.875 [-3.351, -0.399]; p=0.0128 | 148 | 0.049 |
| Proposal count | n_proposals | Warning increment | -0.618 | 0.474 | -0.618 [-1.547, 0.310]; p=0.192 | 148 | 0.049 |

*Notes:* Supplementary Table 16 estimates the corrected timing decomposition for the mechanism outcomes. It shows how Stage-1 AI, Stage-2 AI, full-process access, and the warning map onto search diversity, Stage-1 chat text, and rated proposal count. Rows are outcome-by-term coefﬁcients from timing models. These models use the same phase-contingent design logic as the creativity models, allowing process outcomes and ﬁnal creativity to be compared on a common design scale.

### Supplementary Table 17 (p. 44) — Candidate indirect paths through mechanism variables

Cells found on the page: 41/41 (table_cells).

| Section | Path | X | Mediator | Mediator label | N | A | A-path P value | B | B-path P value | Total effect | Direct effect | Indirect | 95% CI low | 95% CI high | CI excludes zero | Indirect effect |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| candidate_mechanism_paths | stage1_alpha | stage1_ai | alpha_diversity | Alpha diversity | 148 | 0.033 | <0.001 | 4.035 | 0.021 | 0.491 | 0.357 | 0.134 | 0.011 | 0.264 | True | 0.134 [0.011, 0.264] |
| candidate_mechanism_paths | stage1_chat | stage1_ai | chat_raw_chars_s1 | Stage-1 chat text | 148 | 1022.171 | <0.001 | 0.000 | 0.057 | 0.491 | 0.386 | 0.105 | 0.008 | 0.239 | True | 0.105 [0.008, 0.239] |
| candidate_mechanism_paths | stage2_quantity | stage2_ai | n_proposals | Rated proposal count | 148 | 1.526 | 0.005 | -0.165 | <0.001 | 0.151 | 0.403 | -0.252 | -0.432 | -0.089 | True | -0.252 [-0.432, -0.089] |

*Notes:* Supplementary Table 17 reports candidate mediation and suppression paths. The analysis asks whether the treatment components affect creativity through diversity, Stage-1 chat substance, or proposal quantity. Rows are candidate indirect paths. Product-of-coefﬁcients estimates and bootstrap intervals are exploratory mechanism evidence. They should be interpreted as process-consistent support rather than as deﬁnitive causal mediation.

### Supplementary Table 18 (p. 45) — Null indirect paths through total interaction volume

Cells found on the page: 60/60 (table_cells).

| Section | Path | X | Mediator | Mediator label | N | A | A-path P value | B | B-path P value | Total effect | Direct effect | Indirect | 95% CI low | 95% CI high | CI excludes zero | Indirect effect |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| null_total_interaction_paths | stage1_total_messages | stage1_ai | total_messages | Stage-1 AI -> total messages | 148 | -15.933 | 0.109 | 0.001 | 0.667 | 0.491 | 0.499 | -0.008 | -0.060 | 0.034 | False | -0.008 [-0.060, 0.034] |
| null_total_interaction_paths | stage2_total_messages | stage2_ai | total_messages | Stage-2 AI -> total messages | 148 | -13.275 | 0.242 | 0.001 | 0.667 | 0.151 | 0.158 | -0.007 | -0.056 | 0.033 | False | -0.007 [-0.056, 0.033] |
| null_total_interaction_paths | stage1_total_chars | stage1_ai | total_chars | Stage-1 AI -> total chars | 148 | 2036.773 | <0.001 | 0.000 | 0.351 | 0.491 | 0.431 | 0.060 | -0.039 | 0.188 | False | 0.060 [-0.039, 0.188] |
| null_total_interaction_paths | stage2_total_chars | stage2_ai | total_chars | Stage-2 AI -> total chars | 148 | 1801.890 | <0.001 | 0.000 | 0.351 | 0.151 | 0.098 | 0.053 | -0.033 | 0.181 | False | 0.053 [-0.033, 0.181] |
| null_total_interaction_paths | stage1_llm_calls | stage1_ai | llm_n | Stage-1 AI -> LLM calls | 118 | 7.956 | <0.001 | 0.010 | 0.214 | 1.359 | 1.278 | 0.080 | -0.045 | 0.208 | False | 0.080 [-0.045, 0.208] |
| null_total_interaction_paths | stage2_llm_calls | stage2_ai | llm_n | Stage-2 AI -> LLM calls | 118 | 6.731 | <0.001 | 0.010 | 0.214 | 1.020 | 0.952 | 0.068 | -0.037 | 0.184 | False | 0.068 [-0.037, 0.184] |

*Notes:* Supplementary Table 18 tests whether the mechanism can be reduced to total interaction volume. It evaluates indirect paths through total messages, total chat characters, and LLM-call volume. Rows are null mechanism paths. Intervals that include zero indicate that broad interaction volume does not explain the creativity pattern as well as the more speciﬁc search, discussion, and quantity measures.

### Supplementary Table 19 (p. 46) — Exploratory moderator screen

Cells found on the page: 40/40 (table_cells).

| Section | Item | Subgroup | Estimate label | Estimate | P value | Note | N | Statistic 1 label | Statistic 1 |
|---|---|---|---|---|---|---|---|---|---|
| Exploratory moderator screen | survey_ai_use_freq_mean | - | Minimum interaction p | 0.003 | - | Stage1 b=-0.024, p=0.829; Stage2 b=0.310, p=0.00335; Warning b=0.285, p=0.0673 | 148 | Adjusted R2 | 0.219 |
| Exploratory moderator screen | survey_ai_optimism_mean | - | Minimum interaction p | 0.021 | - | Stage1 b=-0.059, p=0.528; Stage2 b=0.214, p=0.0207; Warning b=0.216, p=0.195 | 148 | Adjusted R2 | 0.153 |
| Exploratory moderator screen | survey_openness_range | - | Minimum interaction p | 0.028 | - | Stage1 b=-0.024, p=0.823; Stage2 b=0.233, p=0.028; Warning b=-0.027, p=0.839 | 148 | Adjusted R2 | 0.162 |
| Exploratory moderator screen | survey_openness_sd | - | Minimum interaction p | 0.031 | - | Stage1 b=-0.032, p=0.765; Stage2 b=0.233, p=0.0306; Warning b=-0.010, p=0.939 | 148 | Adjusted R2 | 0.162 |
| Exploratory moderator screen | survey_conscientiousness_sd | - | Minimum interaction p | 0.042 | - | Stage1 b=0.081, p=0.493; Stage2 b=-0.108, p=0.338; Warning b=-0.259, p=0.0421 | 148 | Adjusted R2 | 0.150 |
| Exploratory moderator screen | survey_conscientiousness_range | - | Minimum interaction p | 0.043 | - | Stage1 b=0.081, p=0.485; Stage2 b=-0.112, p=0.31; Warning b=-0.267, p=0.0433 | 148 | Adjusted R2 | 0.152 |
| Exploratory moderator screen | survey_ai_better_work_mean | - | Minimum interaction p | 0.046 | - | Stage1 b=-0.249, p=0.0461; Stage2 b=0.168, p=0.17; Warning b=0.248, p=0.242 | 148 | Adjusted R2 | 0.172 |
| Exploratory moderator screen | survey_age_sd | - | Minimum interaction p | 0.052 | - | Stage1 b=0.234, p=0.052; Stage2 b=-0.048, p=0.688; Warning b=-0.226, p=0.219 | 148 | Adjusted R2 | 0.164 |

*Notes:* Supplementary Table 19 reports exploratory tests of whether baseline variables moderate the treatment pattern. These analyses are useful for identifying possible scope conditions but should be treated as secondary. Rows are moderator candidates. Because the screen is exploratory, emphasis should be on direction, consistency, and replication value rather than on isolated nominal signiﬁcance.

### Supplementary Table 20 (p. 47) — Semantic provenance by condition

Cells found on the page: 15/15 (table_cells).

| Cond. | Sentence embedding | Tf-idf |
|---|---|---|
| C4 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| C1 | 0.130 [0.073, 0.187] | 0.116 [0.053, 0.179] |
| C2 | 0.258 [0.176, 0.340] | 0.260 [0.171, 0.350] |
| C3 | 0.391 [0.296, 0.487] | 0.388 [0.265, 0.511] |
| C5 | 0.125 [0.069, 0.180] | 0.060 [0.027, 0.093] |

*Notes:* Supplementary Table 20 summarizes semantic-provenance measures by condition. It shows how strongly ﬁnal proposals are linked to AI-generated content under each access regime. Rows are conditions. Provenance measures quantify semantic overlap between AI outputs and ﬁnal proposals using the audited embedding and TF-IDF pipelines. These measures describe integration intensity, not creativity by themselves.

### Supplementary Table 21 (p. 48) — Provenance-creativity models and method agreement

Cells found on the page: 46/46 (table_cells).

| Section | Item | Subgroup | N | Estimate label | Estimate | Statistic 1 label | Statistic 1 | 95% CI low | 95% CI high | P value | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Provenance-creativity model | Embedding AI share | - | 148 | Coefﬁcient | -0.052 | Adjusted R2 | 0.148 | -0.161 | 0.057 | 0.347 | -0.052 [-0.161, 0.057]; p=0.347 |
| Provenance-creativity model | TF-IDF AI share | - | 148 | Coefﬁcient | -0.053 | Adjusted R2 | 0.149 | -0.155 | 0.049 | 0.307 | -0.053 [-0.155, 0.049]; p=0.307 |
| Provenance-creativity model | Embedding AI proximity | - | 118 | Coefﬁcient | 0.208 | Adjusted R2 | 0.150 | 0.073 | 0.343 | 0.002 | 0.208 [0.073, 0.343]; p=0.00249 |
| Provenance-creativity model | TF-IDF AI proximity | - | 118 | Coefﬁcient | 0.207 | Adjusted R2 | 0.151 | 0.072 | 0.342 | 0.003 | 0.207 [0.072, 0.342]; p=0.00269 |
| Provenance-creativity model | Semantic uptake max | - | 118 | Coefﬁcient | 0.187 | Adjusted R2 | 0.165 | 0.082 | 0.293 | <0.001 | 0.187 [0.082, 0.293]; p=0.000518 |
| Provenance method agreement | AI-derived sentence share | - | 148 | Pearson r | 0.913 | - | - | - | - | <0.001 | - |
| Provenance method agreement | Mean maximum AI similarity | - | 118 | Pearson r | 0.920 | - | - | - | - | <0.001 | - |

*Notes:* Supplementary Table 21 tests whether semantic-provenance measures predict human-rated creativity and whether alternative provenance methods agree. It supports the claim that useful integration, rather than raw AI volume alone, is central to the mechanism. Rows include model estimates and agreement checks across semantic methods. Embedding and TF-IDF results are reported together to show whether the conclusion depends on a particular text-representation method.

### Supplementary Table 22 (p. 49) — Timing models for semantic provenance and AI-rated creativity

Cells found on the page: 48/48 (table_cells).

| Outcome label | Outcome | Term label | Estimate | HC3 SE | Coefficient | N | Adjusted R2 |
|---|---|---|---|---|---|---|---|
| AI-rated creativity | ai_pool_z_all10 | Stage-1 AI available | 0.528 | 0.122 | 0.528 [0.289, 0.767]; p=1.5e-05 | 148 | 0.243 |
| AI-rated creativity | ai_pool_z_all10 | Stage-2 AI available | 0.491 | 0.132 | 0.491 [0.232, 0.750]; p=0.000204 | 148 | 0.243 |
| AI-rated creativity | ai_pool_z_all10 | Full-process increment | -0.199 | 0.170 | -0.199 [-0.532, 0.134]; p=0.241 | 148 | 0.243 |
| AI-rated creativity | ai_pool_z_all10 | Warning increment | -0.186 | 0.127 | -0.186 [-0.434, 0.062]; p=0.142 | 148 | 0.243 |
| Semantic proximity to AI | mean_max_ai | Stage-1 AI available | 0.205 | 0.009 | 0.205 [0.188, 0.223]; p=0 | 118 | 0.363 |
| Semantic proximity to AI | mean_max_ai | Stage-2 AI available | 0.256 | 0.009 | 0.256 [0.238, 0.274]; p=0 | 118 | 0.363 |
| Semantic proximity to AI | mean_max_ai | Full-process increment | -0.175 | 0.012 | -0.175 [-0.197, -0.152]; p=0 | 118 | 0.363 |
| Semantic proximity to AI | mean_max_ai | Warning increment | -0.064 | 0.023 | -0.064 [-0.109, -0.020]; p=0.00452 | 118 | 0.363 |

*Notes:* Supplementary Table 22 applies the timing decomposition to semantic-provenance outcomes and AI-rated creativity. This table connects the experimental manipulation to later evaluator-diagnostic layers without treating AI ratings as the primary outcome. Rows are timing-model coefﬁcients for provenance and AI-evaluation outcomes. Human ratings remain the primary endpoint; AI-rated outcomes are included to diagnose how evaluators may respond to AI-shaped proposals.

### Supplementary Table 23 (p. 50) — AI-rater scale use

Cells found on the page: 60/60 (table_cells).

| Section | Item | Subgroup | N | Estimate label | Estimate | Statistic 1 label | Statistic 1 | Statistic 2 label | Statistic 2 | Note | P value | 95% CI low | 95% CI high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AI rater scale use | claude_opus_4_6 | claude | 394 | Mean rating | 4.575 | SD | 0.582 | Fraction >= 6 | 0.003 | Unique values=12.0 | - | - | - |
| AI rater scale use | claude_opus_4_7 | claude | 394 | Mean rating | 5.246 | SD | 0.587 | Fraction >= 6 | 0.132 | Unique values=11.0 | - | - | - |
| AI rater scale use | claude_sonnet_4_6 | claude | 394 | Mean rating | 4.414 | SD | 0.633 | Fraction >= 6 | 0.005 | Unique values=14.0 | - | - | - |
| AI rater scale use | deepseek_v3 | deepseek | 394 | Mean rating | 6.002 | SD | 0.738 | Fraction >= 6 | 0.698 | Unique values=11.0 | - | - | - |
| AI rater scale use | deepseek_v4_pro | deepseek | 394 | Mean rating | 5.571 | SD | 0.647 | Fraction >= 6 | 0.340 | Unique values=12.0 | - | - | - |
| AI rater scale use | gemini_3_1_ﬂash | gemini | 394 | Mean rating | 5.276 | SD | 0.508 | Fraction >= 6 | 0.112 | Unique values=9.0 | - | - | - |
| AI rater scale use | gemini_3_1_pro | gemini | 394 | Mean rating | 5.417 | SD | 0.551 | Fraction >= 6 | 0.228 | Unique values=10.0 | - | - | - |
| AI rater scale use | gpt_5_5 | gpt | 394 | Mean rating | 5.365 | SD | 0.603 | Fraction >= 6 | 0.249 | Unique values=13.0 | - | - | - |
| AI rater scale use | gpt_5_5_pro | gpt | 394 | Mean rating | 5.398 | SD | 0.634 | Fraction >= 6 | 0.302 | Unique values=13.0 | - | - | - |
| AI rater scale use | kimi_k2_6 | kimi | 394 | Mean rating | 5.297 | SD | 0.666 | Fraction >= 6 | 0.180 | Unique values=14.0 | - | - | - |
| AI rater scale use | HUMAN_POOL | human | 1856 | Mean rating | 4.562 | SD | 1.367 | Fraction >= 6 | 0.150 | Unique values=403.0 | - | - | - |

*Notes:* Supplementary Table 23 describes how the AI raters used the creativity scales. Scale-use diagnostics are needed because agreement with humans can be distorted by differences in leniency, compression, or variance. Rows summarize AI-rater or model-family scale behavior. These descriptive statistics should be interpreted before using AI-rater outputs for agreement or divergence analysis.

### Supplementary Table 24 (p. 51) — AI-human agreement at the proposal level

Cells found on the page: 60/60 (table_cells).

| Section | Item | Subgroup | N | Estimate label | Estimate | Statistic 1 label | Statistic 1 | Statistic 2 label | Statistic 2 | Note | P value | 95% CI low | 95% CI high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AI-human proposal agreement | gemini_3_1_pro | gemini | 394 | Pearson r | 0.389 | Spearman rho | 0.373 | ICC(C,1) | 0.379 | LLM-human mean diff=0.869; RMSE=1.114 | <0.001 | - | - |
| AI-human proposal agreement | gpt_5_5_pro | gpt | 394 | Pearson r | 0.372 | Spearman rho | 0.374 | ICC(C,1) | 0.371 | LLM-human mean diff=0.850; RMSE=1.129 | <0.001 | - | - |
| AI-human proposal agreement | deepseek_v3 | deepseek | 394 | Pearson r | 0.319 | Spearman rho | 0.270 | ICC(C,1) | 0.318 | LLM-human mean diff=1.454; RMSE=1.676 | <0.001 | - | - |
| AI-human proposal agreement | gpt_5_5 | gpt | 394 | Pearson r | 0.316 | Spearman rho | 0.301 | ICC(C,1) | 0.313 | LLM-human mean diff=0.818; RMSE=1.116 | <0.001 | - | - |
| AI-human proposal agreement | claude_sonnet_4_6 | claude | 394 | Pearson r | 0.315 | Spearman rho | 0.290 | ICC(C,1) | 0.314 | LLM-human mean diff=-0.134; RMSE=0.788 | <0.001 | - | - |
| AI-human proposal agreement | gemini_3_1_ﬂash | gemini | 394 | Pearson r | 0.307 | Spearman rho | 0.291 | ICC(C,1) | 0.293 | LLM-human mean diff=0.728; RMSE=1.025 | <0.001 | - | - |
| AI-human proposal agreement | claude_opus_4_7 | claude | 394 | Pearson r | 0.291 | Spearman rho | 0.261 | ICC(C,1) | 0.287 | LLM-human mean diff=0.698; RMSE=1.036 | <0.001 | - | - |
| AI-human proposal agreement | claude_opus_4_6 | claude | 394 | Pearson r | 0.251 | Spearman rho | 0.217 | ICC(C,1) | 0.247 | LLM-human mean diff=0.027; RMSE=0.784 | <0.001 | - | - |
| AI-human proposal agreement | deepseek_v4_pro | deepseek | 394 | Pearson r | 0.231 | Spearman rho | 0.210 | ICC(C,1) | 0.231 | LLM-human mean diff=1.023; RMSE=1.317 | <0.001 | - | - |
| AI-human proposal agreement | kimi_k2_6 | kimi | 394 | Pearson r | 0.202 | Spearman rho | 0.170 | ICC(C,1) | 0.202 | LLM-human mean diff=0.749; RMSE=1.138 | <0.001 | - | - |

*Notes:* Supplementary Table 24 reports proposal-level agreement between AI-rated and human-rated creativity. It evaluates whether AI raters capture the same rank ordering as human raters. Rows are agreement summaries. Correlations and related statistics are diagnostic measures of alignment; they do not make AI ratings interchangeable with human expert judgments.

### Supplementary Table 25 (p. 52) — AI-rater reliability and measurement checks

Cells found on the page: 42/42 (table_cells).

| Section | Item | Subgroup | N | Estimate label | Estimate | Statistic 1 label | Statistic 1 | Statistic 2 label | Statistic 2 | Note | P value | 95% CI low | 95% CI high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AI family pairwise summary | different family | same_family=False | 39 | Mean correlation | 0.573 | SD | 0.163 | Range | - | 0.205 to 0.780 | - | - | - |
| AI family pairwise summary | same family | same_family=True | 6 | Mean correlation | 0.679 | SD | 0.220 | Range | - | 0.252 to 0.873 | - | - | - |
| AI pool reliability | Human 4 raters | human_only | 384 | ICC(2,k) | 0.388 | ICC(2,1) | 0.137 | Raters | 4.000 | - | - | - | - |
| AI pool reliability | AI 10 raters | ai_pooled_all10 | 394 | ICC(2,k) | 0.853 | ICC(2,1) | 0.367 | Raters | 10.000 | - | - | - | - |
| AI pool reliability | AI 9 raters | ai_pooled_no_dsv3 | 394 | ICC(2,k) | 0.883 | ICC(2,1) | 0.456 | Raters | 9.000 | - | - | - | - |
| AI measurement | CFA ﬁt conﬁgural | - | - | CFI robust | - | RMSEA robust | 0.000 | SRMR | 0.000 | TLI=nan; AIC=44709.9; BIC=44829.9 | - | - | - |
| AI measurement | CFA ﬁt metric | - | - | CFI robust | 0.987 | RMSEA robust | 0.120 | SRMR | 0.048 | TLI=0.962; AIC=44792.1; BIC=44898.7 | - | - | - |
| AI measurement | CFA ﬁt scalar | - | - | CFI robust | 0.976 | RMSEA robust | 0.116 | SRMR | 0.051 | TLI=0.964; AIC=44863.2; BIC=44956.6 | - | - | - |

*Notes:* Supplementary Table 25 reports reliability and measurement diagnostics for the AI-rater layer. This is the AI counterpart to the human-rater reliability audit. Rows are reliability, family-robustness, or measurement entries. These checks indicate whether the AI-rater layer is internally stable before comparing it with human ratings.

### Supplementary Table 26 (p. 53) — AI-human divergence and leniency models

Cells found on the page: 44/44 (table_cells).

| Section | Item | Subgroup | N | Estimate label | Estimate | Statistic 1 label | Statistic 1 | Statistic 2 label | Statistic 2 | Note | P value | 95% CI low | 95% CI high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AI-human divergence model | C1 minus C4 | rater_divergence_condition | 148 | Coefﬁcient | 0.192 | Adjusted R2 | 0.061 | - | - | 0.192 [-0.475, 0.858]; p=0.573 | 0.573 | -0.475 | 0.858 |
| AI-human divergence model | C2 minus C4 | rater_divergence_condition | 148 | Coefﬁcient | 0.668 | Adjusted R2 | 0.061 | - | - | 0.668 [-0.023, 1.359]; p=0.0582 | 0.058 | -0.023 | 1.359 |
| AI-human divergence model | C3 minus C4 | rater_divergence_condition | 148 | Coefﬁcient | 0.799 | Adjusted R2 | 0.061 | - | - | 0.799 [0.148, 1.449]; p=0.0161 | 0.016 | 0.148 | 1.449 |
| AI-human divergence model | C5 minus C4 | rater_divergence_condition | 148 | Coefﬁcient | 0.154 | Adjusted R2 | 0.061 | - | - | 0.154 [-0.548, 0.857]; p=0.667 | 0.667 | -0.548 | 0.857 |
| AI-human divergence model | Rated proposal count | quantity_leniency | 148 | Coefﬁcient | 0.200 | Adjusted R2 | 0.161 | - | - | 0.200 [0.111, 0.289]; p=1.1e-05 | <0.001 | 0.111 | 0.289 |

*Notes:* Supplementary Table 26 models where AI ratings diverge from human ratings. This table is central for the evaluator-bias claim because it shows whether proposal quantity or condition membership predicts AI-over-human leniency. Rows are divergence models and condition contrasts. The dependent variables compare AI-rated and human-rated scores after standardization. Positive values indicate relative AI leniency compared with the human benchmark.

### Supplementary Table 27 (p. 54) — Regression details for the timing and dimension panels in Main Fig. 2

Cells found on the page: 60/60 (table_cells).

| Figure | Panel | Analysis family | Model or test | Outcome | Term or contrast | Estimate [95% CI] | N | Adjusted R2 |
|---|---|---|---|---|---|---|---|---|
| Main Fig. 2 | a | Corrected timing model | OLS coefﬁcient model | cs_adj_mean | Stage-1 AI Divergent | 0.491 [0.194, 0.788]; p=0.0012 | 148 | 0.150 |
| Main Fig. 2 | a | Corrected timing model | OLS coefﬁcient model | cs_adj_mean | Stage-2 AI Convergent | 0.151 [-0.175, 0.477]; p=0.365 | 148 | 0.150 |
| Main Fig. 2 | a | Corrected timing model | OLS coefﬁcient model | cs_adj_mean | Full-process increment | -0.187 [-0.610, 0.235]; p=0.384 | 148 | 0.150 |
| Main Fig. 2 | a | Corrected timing model | OLS coefﬁcient model | cs_adj_mean | Warning increment | -0.214 [-0.523, 0.096]; p=0.176 | 148 | 0.150 |
| Main Fig. 2 | b | Creativity-dimension timing models | OLS coefﬁcient model | quality_mean | Stage-1 AI Divergent | 0.521 [0.197, 0.845]; p=0.00162 | 148 | 0.149 |
| Main Fig. 2 | b | Creativity-dimension timing models | OLS coefﬁcient model | quality_mean | Stage-2 AI Convergent | 0.159 [-0.178, 0.496]; p=0.355 | 148 | 0.149 |
| Main Fig. 2 | b | Creativity-dimension timing models | OLS coefﬁcient model | appropriateness_mean | Stage-1 AI Divergent | 0.549 [0.281, 0.817]; p=5.9e-05 | 148 | 0.120 |
| Main Fig. 2 | b | Creativity-dimension timing models | OLS coefﬁcient model | appropriateness_mean | Stage-2 AI Convergent | 0.219 [-0.047, 0.484]; p=0.106 | 148 | 0.120 |
| Main Fig. 2 | b | Creativity-dimension timing models | OLS coefﬁcient model | elaboration_mean | Stage-1 AI Divergent | 0.859 [0.537, 1.182]; p=0 | 148 | 0.145 |
| Main Fig. 2 | b | Creativity-dimension timing models | OLS coefﬁcient model | elaboration_mean | Stage-2 AI Convergent | 0.377 [0.033, 0.721]; p=0.0318 | 148 | 0.145 |
| Main Fig. 2 | b | Creativity-dimension timing models | OLS coefﬁcient model | text_quality_mean | Stage-1 AI Divergent | 0.604 [0.296, 0.911]; p=0.000118 | 148 | 0.110 |
| Main Fig. 2 | b | Creativity-dimension timing models | OLS coefﬁcient model | text_quality_mean | Stage-2 AI Convergent | 0.120 [-0.157, 0.397]; p=0.396 | 148 | 0.110 |
| Main Fig. 2 | b | Creativity-dimension timing models | OLS coefﬁcient model | originality_total_mean | Stage-1 AI Divergent | 0.409 [0.067, 0.751]; p=0.019 | 148 | 0.141 |
| Main Fig. 2 | b | Creativity-dimension timing models | OLS coefﬁcient model | originality_total_mean | Stage-2 AI Convergent | 0.093 [-0.285, 0.471]; p=0.631 | 148 | 0.141 |

*Notes:* Supplementary Table 27 gives the exact model rows behind the timing and dimension panels of Main Fig. 2. It lets readers audit the plotted coefﬁcients without relying only on the visual summary. Rows correspond to plotted model terms. This crosswalk table reports estimates, conﬁdence intervals, sample sizes, and model ﬁt where available. Audit-only administrative columns are not shown in the manuscript-facing table.

### Supplementary Table 28 (p. 55) — Regression details for task-level effects in Main Fig. 2

Cells found on the page: 36/36 (table_cells).

| Figure | Panel | Analysis family | Model or test | Outcome | Term or contrast | Estimate [95% CI] | N | Adjusted R2 |
|---|---|---|---|---|---|---|---|---|
| Main Fig. 2 | c | Task-level condition effects | Task-speciﬁc treatment-control contrast | Human creativity | C1_vs_C4 | 0.589 [0.155, 1.023]; p=0.0155 | - | - |
| Main Fig. 2 | c | Task-level condition effects | Task-speciﬁc treatment-control contrast | Human creativity | C2_vs_C4 | 0.501 [-0.145, 1.147]; p=0.151 | - | - |
| Main Fig. 2 | c | Task-level condition effects | Task-speciﬁc treatment-control contrast | Human creativity | C3_vs_C4 | 0.646 [0.223, 1.068]; p=0.00782 | - | - |
| Main Fig. 2 | c | Task-level condition effects | Task-speciﬁc treatment-control contrast | Human creativity | C5_vs_C4 | 0.262 [-0.276, 0.799]; p=0.354 | - | - |
| Main Fig. 2 | c | Task-level condition effects | Task-speciﬁc treatment-control contrast | Human creativity | C1_vs_C4 | 0.278 [-0.317, 0.873]; p=0.374 | - | - |
| Main Fig. 2 | c | Task-level condition effects | Task-speciﬁc treatment-control contrast | Human creativity | C2_vs_C4 | -0.404 [-0.911, 0.102]; p=0.143 | - | - |
| Main Fig. 2 | c | Task-level condition effects | Task-speciﬁc treatment-control contrast | Human creativity | C3_vs_C4 | 0.151 [-0.452, 0.755]; p=0.629 | - | - |
| Main Fig. 2 | c | Task-level condition effects | Task-speciﬁc treatment-control contrast | Human creativity | C5_vs_C4 | 0.228 [-0.428, 0.884]; p=0.505 | - | - |
| Main Fig. 2 | c | Task-level condition effects | Task-speciﬁc treatment-control contrast | Human creativity | C1_vs_C4 | 0.587 [0.096, 1.077]; p=0.0315 | - | - |
| Main Fig. 2 | c | Task-level condition effects | Task-speciﬁc treatment-control contrast | Human creativity | C2_vs_C4 | 0.333 [-0.109, 0.774]; p=0.159 | - | - |
| Main Fig. 2 | c | Task-level condition effects | Task-speciﬁc treatment-control contrast | Human creativity | C3_vs_C4 | 0.543 [0.117, 0.970]; p=0.0244 | - | - |
| Main Fig. 2 | c | Task-level condition effects | Task-speciﬁc treatment-control contrast | Human creativity | C5_vs_C4 | 0.315 [-0.090, 0.719]; p=0.15 | - | - |

*Notes:* Supplementary Table 28 reports the task-level contrasts behind Main Fig. 2. It shows how the pooled effect compares with task-speciﬁc estimates. Rows are task-speciﬁc treatment-control contrasts. Empty model-ﬁt cells indicate contrasts rather than full regression rows. Task-level estimates are expected to be less precise than pooled estimates.

### Supplementary Table 29 (p. 56) — Regression details for robustness checks in Main Fig. 2

Cells found on the page: 24/24 (table_cells).

| Figure | Panel | Analysis family | Model or test | Outcome | Term or contrast | Estimate [95% CI] | N | Adjusted R2 |
|---|---|---|---|---|---|---|---|---|
| Main Fig. 2 | d | Headline robustness | Robustness estimator | Human creativity | C1 vs C4 | 0.760 [0.121, 1.558] | - | - |
| Main Fig. 2 | d | Headline robustness | Robustness estimator | Human creativity | C1 vs C4 | 0.926 [0.419, 1.543] | - | - |
| Main Fig. 2 | d | Headline robustness | Robustness estimator | Human creativity | C1 vs C4 | 0.507 [0.314, 0.700]; p=0 | - | - |
| Main Fig. 2 | d | Headline robustness | Robustness estimator | Human creativity | C1 vs C4 | 0.811 [0.339, 1.423] | - | - |
| Main Fig. 2 | d | Headline robustness | Robustness estimator | Human creativity | C3 vs C4 | 0.734 [0.084, 1.522] | - | - |
| Main Fig. 2 | d | Headline robustness | Robustness estimator | Human creativity | C3 vs C4 | 0.836 [0.340, 1.485] | - | - |
| Main Fig. 2 | d | Headline robustness | Robustness estimator | Human creativity | C3 vs C4 | 0.453 [0.257, 0.650]; p=6e-06 | - | - |
| Main Fig. 2 | d | Headline robustness | Robustness estimator | Human creativity | C3 vs C4 | 0.771 [0.305, 1.342] | - | - |

*Notes:* Supplementary Table 29 lists the robustness estimates plotted in Main Fig. 2. It links each robustness marker to its underlying model or resampling check. Rows are robustness speciﬁcations. The table is a ﬁgure-to-model crosswalk and should be read alongside the headline robustness table, which summarizes the same robustness family for SI presentation.

### Supplementary Table 30 (p. 57) — Regression details for the mechanism panels in Main Fig. 3

Cells found on the page: 60/60 (table_cells).

| Figure | Panel | Analysis family | Model or test | Outcome | Term or contrast | Estimate [95% CI] | N | Adjusted R2 |
|---|---|---|---|---|---|---|---|---|
| Main Fig. 3 | a-c | Mechanism timing models | OLS coefﬁcient model | alpha_diversity | Stage-1 AI | 0.033 [0.018, 0.049]; p=3.6e-05 | 148 | 0.181 |
| Main Fig. 3 | a-c | Mechanism timing models | OLS coefﬁcient model | alpha_diversity | Stage-2 AI | 0.032 [0.015, 0.049]; p=0.00027 | 148 | 0.181 |
| Main Fig. 3 | a-c | Mechanism timing models | OLS coefﬁcient model | alpha_diversity | Full-process increment | -0.028 [-0.048, -0.008]; p=0.006 | 148 | 0.181 |
| Main Fig. 3 | a-c | Mechanism timing models | OLS coefﬁcient model | alpha_diversity | Warning increment | -0.004 [-0.015, 0.008]; p=0.55 | 148 | 0.181 |
| Main Fig. 3 | a-c | Mechanism timing models | OLS coefﬁcient model | chat_raw_chars_s1 | Stage-1 AI | 1022.171 [576.492, 1467.850]; p=7e-06 | 148 | 0.230 |
| Main Fig. 3 | a-c | Mechanism timing models | OLS coefﬁcient model | chat_raw_chars_s1 | Stage-2 AI | -21.480 [-169.741, 126.781]; p=0.776 | 148 | 0.230 |
| Main Fig. 3 | a-c | Mechanism timing models | OLS coefﬁcient model | chat_raw_chars_s1 | Full-process increment | 36.496 [-547.230, 620.221]; p=0.902 | 148 | 0.230 |
| Main Fig. 3 | a-c | Mechanism timing models | OLS coefﬁcient model | chat_raw_chars_s1 | Warning increment | 117.525 [-534.339, 769.389]; p=0.724 | 148 | 0.230 |
| Main Fig. 3 | a-c | Mechanism timing models | OLS coefﬁcient model | n_proposals | Stage-1 AI | 0.742 [-0.092, 1.576]; p=0.0812 | 148 | 0.049 |
| Main Fig. 3 | a-c | Mechanism timing models | OLS coefﬁcient model | n_proposals | Stage-2 AI | 1.526 [0.465, 2.588]; p=0.00484 | 148 | 0.049 |
| Main Fig. 3 | a-c | Mechanism timing models | OLS coefﬁcient model | n_proposals | Full-process increment | -1.875 [-3.351, -0.399]; p=0.0128 | 148 | 0.049 |
| Main Fig. 3 | a-c | Mechanism timing models | OLS coefﬁcient model | n_proposals | Warning increment | -0.618 [-1.547, 0.310]; p=0.192 | 148 | 0.049 |
| Main Fig. 3 | d | Quantity trap | Creativity residuals on proposal-count residuals | Human creativity | Rated proposal count | -0.165 [-0.207, -0.123]; p=0 | 148 | 0.405 |

*Notes:* Supplementary Table 30 provides the model rows behind Main Fig. 3. It documents the timing effects on diversity, Stage-1 chat substance, proposal count, and the residualized quantity-creativity relationship. Rows correspond to mechanism-model terms and the proposal-count residual model. Audit-only administrative columns are not shown in the manuscript-facing table.

### Supplementary Table 31 (p. 58) — Regression details for integration and evaluator-bias models in Main Fig. 4

Cells found on the page: 29/30 (table_cells).

| Figure | Panel | Analysis family | Model or test | Outcome | Term or contrast | Estimate [95% CI] | N | Adjusted R2 |
|---|---|---|---|---|---|---|---|---|
| Main Fig. 4 | a | Integration quality and evaluator bias | OLS coefﬁcient model: proximity_to_creativity | Human creativity or AI-human leniency | Semantic proximity | 0.346 [0.122, 0.570]; p=0.00249 | 118 | 0.150 |
| Main Fig. 4 | b | Integration quality and evaluator bias | OLS coefﬁcient model: proximity_plus_volume | Human creativity or AI-human leniency | Semantic proximity | 0.415 [0.177, 0.652]; p=0.00063 | 118 | 0.161 |
| Main Fig. 4 | b | Integration quality and evaluator bias | OLS coefﬁcient model: proximity_plus_volume | Human creativity or AI-human leniency | AI-similar sentences | -0.182 [-0.431, 0.066]; p=0.15 | 118 | 0.161 |
| Main Fig. 4 | b | Integration quality and evaluator bias | OLS coefﬁcient model: proximity_plus_volume | Human creativity or AI-human leniency | AI prompt count | 0.150 [-0.337, 0.637]; p=0.547 | 118 | 0.161 |
| Main Fig. 4 | b | Integration quality and evaluator bias | OLS coefﬁcient model: proximity_plus_volume | Human creativity or AI-human leniency | AI output characters | -0.055 [-0.517, 0.407]; p=0.815 | 118 | 0.161 |
| Main Fig. 4 | c | Integration quality and evaluator bias | OLS coefﬁcient model: warning_C5_vs_C1 | Human creativity or AI-human leniency | C5 minus C1 | -0.064 [-0.109, -0.019]; p=0.00539 | 58 | 0.091 |
| Main Fig. 4 | d | Integration quality and evaluator bias | OLS coefﬁcient model: quantity_leniency | Human creativity or AI-human leniency | Rated proposal count | 0.200 [0.111, 0.289]; p=1.1e-05 | 148 | 0.161 |

*Notes:* Supplementary Table 31 reports the model rows behind Main Fig. 4. It connects semantic proximity, AI-volume adjustment, warning effects, and AI-human leniency to their underlying estimates. Rows are ﬁgure-level model terms. The table is designed as a transparent model crosswalk for the main ﬁgure, not as an additional exploratory screen.

### Supplementary Table 32 (p. 59) — Regression details for semantic-provenance robustness

Cells found on the page: 20/20 (table_cells).

| Figure | Panel | Analysis family | Model or test | Outcome | Term or contrast | Estimate [95% CI] | N | Adjusted R2 |
|---|---|---|---|---|---|---|---|---|
| Extended Data Fig. 7 | c | Semantic provenance robustness | Provenance-creativity model | Human creativity | Embedding AI share | -0.052 [-0.161, 0.057]; p=0.347 | 148 | 0.148 |
| Extended Data Fig. 7 | c | Semantic provenance robustness | Provenance-creativity model | Human creativity | TF-IDF AI share | -0.053 [-0.155, 0.049]; p=0.307 | 148 | 0.149 |
| Extended Data Fig. 7 | c | Semantic provenance robustness | Provenance-creativity model | Human creativity | Embedding AI proximity | 0.208 [0.073, 0.343]; p=0.00249 | 118 | 0.150 |
| Extended Data Fig. 7 | c | Semantic provenance robustness | Provenance-creativity model | Human creativity | TF-IDF AI proximity | 0.207 [0.072, 0.342]; p=0.00269 | 118 | 0.151 |
| Extended Data Fig. 7 | c | Semantic provenance robustness | Provenance-creativity model | Human creativity | Semantic uptake max | 0.187 [0.082, 0.293]; p=0.000518 | 118 | 0.165 |

*Notes:* Supplementary Table 32 reports the model rows behind the semantic-provenance robustness ﬁgure. It documents whether the semantic-integration conclusion is stable across representation choices and threshold checks. Rows are Extended Data semantic-provenance estimates. The table complements Supplementary Tables 21 and 22 by linking the robustness ﬁgure to exact model output.

### Supplementary Table 33 (p. 60) — Regression details for mechanism robustness and null paths

Cells found on the page: 43/43 (table_cells).

| Figure | Panel | Analysis family | Model or test | Outcome | Term or contrast | Estimate [95% CI] | N | Adjusted R2 |
|---|---|---|---|---|---|---|---|---|
| Extended Data Fig. 8 | c | Bootstrap indirect effects | Bootstrap indirect effect: stage1_alpha | Human creativity | Alpha diversity | 0.134 [0.011, 0.264] | 148 | - |
| Extended Data Fig. 8 | c | Bootstrap indirect effects | Bootstrap indirect effect: stage1_chat | Human creativity | Stage-1 chat text | 0.105 [0.008, 0.239] | 148 | - |
| Extended Data Fig. 8 | c | Bootstrap indirect effects | Bootstrap indirect effect: stage2_quantity | Human creativity | Rated proposal count | -0.252 [-0.432, -0.089] | 148 | - |
| Extended Data Fig. 9 | d | Total-interaction mediation nulls | Bootstrap indirect effect: stage1_total_messages | Human creativity | Stage-1 AI -> total messages | -0.008 [-0.060, 0.034] | 148 | - |
| Extended Data Fig. 9 | d | Total-interaction mediation nulls | Bootstrap indirect effect: stage2_total_messages | Human creativity | Stage-2 AI -> total messages | -0.007 [-0.056, 0.033] | 148 | - |
| Extended Data Fig. 9 | d | Total-interaction mediation nulls | Bootstrap indirect effect: stage1_total_chars | Human creativity | Stage-1 AI -> total chars | 0.060 [-0.039, 0.188] | 148 | - |
| Extended Data Fig. 9 | d | Total-interaction mediation nulls | Bootstrap indirect effect: stage2_total_chars | Human creativity | Stage-2 AI -> total chars | 0.053 [-0.033, 0.181] | 148 | - |
| Extended Data Fig. 9 | d | Total-interaction mediation nulls | Bootstrap indirect effect: stage1_llm_calls | Human creativity | Stage-1 AI -> LLM calls | 0.080 [-0.045, 0.208] | 118 | - |
| Extended Data Fig. 9 | d | Total-interaction mediation nulls | Bootstrap indirect effect: stage2_llm_calls | Human creativity | Stage-2 AI -> LLM calls | 0.068 [-0.037, 0.184] | 118 | - |

*Notes:* Supplementary Table 33 reports model rows behind the mechanism robustness and null-mechanism ﬁgures. It clariﬁes which indirect paths support the mechanism and which broad interaction-volume paths do not. Rows include bootstrap indirect effects and null-path diagnostics. The table should be used to distinguish speciﬁc process mechanisms from generic activity-volume explanations.

### Supplementary Table 34 (p. 61) — Regression details for AI-rater divergence diagnostics

Cells found on the page: 24/24 (table_cells).

| Figure | Panel | Analysis family | Model or test | Outcome | Term or contrast | Estimate [95% CI] | N | Adjusted R2 |
|---|---|---|---|---|---|---|---|---|
| Extended Data Fig. 10 | d-e | AI-human divergence models | AI-human divergence OLS model: rater_divergence_condition | AI-human z-score divergence | C1 minus C4 | 0.192 [-0.475, 0.858]; p=0.573 | 148 | 0.061 |
| Extended Data Fig. 10 | d-e | AI-human divergence models | AI-human divergence OLS model: rater_divergence_condition | AI-human z-score divergence | C2 minus C4 | 0.668 [-0.023, 1.359]; p=0.0582 | 148 | 0.061 |
| Extended Data Fig. 10 | d-e | AI-human divergence models | AI-human divergence OLS model: rater_divergence_condition | AI-human z-score divergence | C3 minus C4 | 0.799 [0.148, 1.449]; p=0.0161 | 148 | 0.061 |
| Extended Data Fig. 10 | d-e | AI-human divergence models | AI-human divergence OLS model: rater_divergence_condition | AI-human z-score divergence | C5 minus C4 | 0.154 [-0.548, 0.857]; p=0.667 | 148 | 0.061 |
| Extended Data Fig. 10 | d-e | AI-human divergence models | AI-human divergence OLS model: quantity_leniency | AI-human z-score divergence | Rated proposal count | 0.200 [0.111, 0.289]; p=1.1e-05 | 148 | 0.161 |

*Notes:* Supplementary Table 34 reports the model rows behind the AI-rater divergence panels. It shows how evaluator-bias claims are tied to explicit AI-human comparison models. Rows are AI-rater divergence estimates. These diagnostics support caution against AI-only evaluation of creative output and preserve the distinction between human outcome measurement and AI-rater analysis.

### Figure 1 (p. 15) — Figure 1: Phase-contingent AI experiment and headline effect.

Shows the experimental timeline, AI usage by stage, and main creativity effects.

| label | value |
|---|---|
| C1 vs C4 | g = 0.81, p = 0.003 |
| C3 vs C4 | g = 0.77, p = 0.004 |
| C2 vs C4 | g = 0.25, p = 0.328 |
| C5 vs C4 | g = 0.43, p = 0.104 |
| Stage 1/2/3 LLM C1 | 448/0/0 |
| Stage 1/2/3 LLM C2 | 0/413/0 |
| Stage 1/2/3 LLM C3 | 438/319/144 |
| Stage 1/2/3 LLM C4 | 0/0/0 |
| Stage 1/2/3 LLM C5 | 362/0/0 |

Numbers found on the page: 9/9.

### Figure 2 (p. 16) — Figure 2: Divergent-stage AI improves human-valued creativity.

Shows timing model coefficients, creativity dimensions, task-level effects, and robustness checks.

### Figure 3 (p. 17) — Figure 3: Search expansion versus quantity trap.

Shows effects on alpha diversity, Stage-1 chat text, proposal count, and the association between proposal quantity and creativity.

| label | value |
|---|---|
| Stage-1 AI on chat text | b =+ 1022 characters, p < 0.001 |
| Stage-2 AI on proposal count | b =+ 1.53, p = 0.005 |
| Adjusted slope | b = ↓0.165, 95% CI [↓0.207, ↓0.123], p < 0.001 |

Numbers found on the page: 3/3.

### Figure 4 (p. 18) — Figure 4: Integration quality, warning effects and evaluator bias.

Shows the relationship between semantic proximity and creativity, effect of warning on proximity, and AI evaluator bias.

| label | value |
|---|---|
| Semantic proximity to AI outputs | b =+ 0.346, 95% CI [+0.122, +0.570], p = 0.002, n = 118 |
| Semantic proximity (joint model) | b =+ 0.415, p < 0.001 |
| Warning coefficient | ↓0.064, 95% CI [↓0.109, ↓0.019], p = 0.005 |
| AI-human leniency | b =+ 0.200, 95% CI [+0.111, +0.289], p < 0.001 |

Numbers found on the page: 4/4.

### Supplementary Figure 1 (p. 62) — Supplementary Figure 1. Experimental conduct and randomization balance

Shows AI-access windows, task structures, and randomization balance across tasks and conditions.

| label | value |
|---|---|
| C1 total | 30 |
| C2 total | 30 |
| C3 total | 30 |
| C4 total | 29 |
| C5 total | 29 |

Numbers found on the page: 5/5.

### Supplementary Figure 2 (p. 63) — Supplementary Figure 2. Baseline survey balance across randomized conditions

Shows that randomized conditions were not dominated by differences in AI attitudes, personality, or demographic composition.

| label | value |
|---|---|
| Largest continuous deviation | 0.18 SD |
| Largest categorical association | Cramer’s V=0.18 |
| Smallest omnibus p-value | 0.050 |

Numbers found on the page: 3/3.

### Supplementary Figure 3 (p. 64) — Supplementary Figure 3. Manipulation checks for phase-contingent LLM access

Shows stage-specific LLM records, team-level use inside assigned windows, and absence of off-window records.

| label | value |
|---|---|
| Stage totals C1 | {1: 448, 2: 0, 3: 0} |
| Stage totals C2 | {1: 0, 2: 413, 3: 0} |
| Stage totals C3 | {1: 438, 2: 319, 3: 144} |
| Stage totals C4 | {1: 0, 2: 0, 3: 0} |
| Stage totals C5 | {1: 362, 2: 0, 3: 0} |

Numbers found on the page: 5/5.

### Supplementary Figure 4 (p. 65) — Supplementary Figure 4. Human-rating reliability and rater calibration

Shows inter-rater reliability, pairwise agreement, and rater severity calibration.

| label | value |
|---|---|
| Composite creativity score reliability | ICC(2,4)=0.42 |
| Raw rater means spread | 2.31 points |
| Adjusted rater means spread | 0.005 points |

Numbers found on the page: 3/3.

### Supplementary Figure 5 (p. 66) — Supplementary Figure 5. Planned contrasts and dimension-speciﬁc effects

Shows planned contrasts, dimension-level condition effects, and timing-model coefficients.

| label | value |
|---|---|
| C1-C4 contrast | g=0.80, p = 0.003 |
| C3-C4 contrast | g=0.77, p = 0.004 |
| C2-C4 contrast | g=0.25, p = 0.34 |
| C5-C4 contrast | g=0.42, p = 0.11 |

Numbers found on the page: 4/4.

### Supplementary Figure 6 (p. 67) — Supplementary Figure 6. Task heterogeneity and task-by-condition interaction

Shows condition means and condition-minus-control effects across specific product-design tasks.

| label | value |
|---|---|
| Nested comparison of additive and condition-by-task models | F=1.12, p=0.353 |

Numbers found on the page: 1/1.

### Supplementary Figure 7 (p. 68) — Supplementary Figure 7. Semantic-provenance robustness

Shows robustness checks for semantic provenance across threshold sweeps, TF-IDF measures, and team-level agreements.

| label | value |
|---|---|
| Embedding and TF-IDF alignment | r=0.91, p < 0.001, n=148 |
| Embedding proximity to creativity | b=0.21, p = 0.002 |
| TF-IDF proximity to creativity | b=0.21, p = 0.003 |
| Semantic-uptake max similarity | b=0.19, p < 0.001 |

Numbers found on the page: 4/4.

### Supplementary Figure 8 (p. 69) — Supplementary Figure 8. Mechanism robustness for search expansion and the quantity trap

Shows phase-contingent effects on mechanism measures, adjusted mediator associations, and bootstrap indirect effects.

| label | value |
|---|---|
| Stage-1 AI on alpha diversity | b=+1.15, p < 0.001 |
| Stage-1 AI on chat text | b=+0.98, p < 0.001 |
| Stage-2 AI on proposal count | b=+0.76, p = 0.005 |
| Stage-1 chat text on creativity | b=+0.11, p = 0.06 |
| Proposal count on creativity | b=-0.33, p < 0.001 |
| Stage-1 AI indirect alpha diversity | indirect=+0.134 |
| Stage-1 AI indirect chat text | indirect=+0.105 |
| Stage-2 AI indirect proposal count | indirect=-0.252 |

Numbers found on the page: 8/8.

### Supplementary Figure 9 (p. 70) — Supplementary Figure 9. Null mechanism diagnostics

Shows candidate mechanisms that do not explain the pattern, such as total interaction volume or timing lag.

### Supplementary Figure 10 (p. 71) — Supplementary Figure 10. AI-rater reliability and AI-human divergence

Shows AI-rater reliability, model-family leave-one-out checks, measurement diagnostics, and divergence models.

| label | value |
|---|---|
| AI 10-rater pool reliability | ICC(2,k)=0.85 |
| Human 4-rater pool reliability | ICC(2,k)=0.39 |
| AI pooled reliability without DeepSeek V3 | ICC(2,k) to 0.88 |
| Mean pairwise AI-rater correlation within family | 0.68 |
| Mean pairwise AI-rater correlation across family | 0.57 |
| Metric CFA fit CFI | CFI=0.987 |
| Scalar CFA fit CFI | CFI=0.976 |
| Metric CFA fit RMSEA | RMSEA=0.120 |
| Scalar CFA fit RMSEA | RMSEA=0.116 |
| C3 divergence adjusted | b=+0.80, p = 0.02 |
| Proposal count predicting AI leniency | b=+0.20, p < 0.001 |

Numbers found on the page: 11/11.

### Numbers stated in the text

- p. 1 ✓ “We address this through a randomized experiment with 444 participants across 148 three-person teams completing a 40-minute product-design task.” — sample size and task duration
- p. 2 ✓ “We randomly assigned 148 three-person analytic teams to one of ﬁve AI-access regimes while they completed a product-design task: AI access during divergent ideation only, convergent selection only, all phases, no phase, or divergent ideation with a warning.” — sample size and experimental arms
- p. 2 ✓ “The archive links 148 ﬁnal proposal documents, 444 survey rows, 13,324 chat messages, 2,124 LLM records, 21,354 activity-log rows, 4,806 personal drafts, four human-rater workbooks and ten AI-rater workbooks including Claude opus, claude_sonnet, gpt, gemini, deepseek and kimi.” — multimodal data inventory dimensions
- p. 3 ✓ “Teams completed a 40-minute online product-design task with three ﬁxed stages: 15 minutes of divergent search, 15 minutes of convergent selection and 10 minutes of ﬁnal proposal review (Fig. 1).” — task timeline and stages
- p. 3 ✓ “We used a 5 ↑ 3 (condition ↑ task) between-team design, randomly assigning 10 teams to each condition-by-task combination.” — experimental design constraints
- p. 3 ✓ “Stage-speciﬁc LLM-record totals were 448/0/0 for C1, 0/413/0 for C2, 438/319/144 for C3, 0/0/0 for C4 and 362/0/0 for C5 across Stages 1, 2 and 3 (Fig. 1; Supplementary Table 1; Supplementary Fig. 3).” — compliance across stages
- p. 3 ✓ “Compared with no AI, Stage-1 divergent AI increased human-rated creativity (C1 versus C4, Hedges g = 0.81, p = 0.003), as did full-process AI (C3 versus C4, g = 0.77, p = 0.004).” — effect of divergent AI on creativity
- p. 3 ✓ “Convergent-stage AI did not signiﬁcantly improve creativity (C2 versus C4, g = 0.25, p = 0.328), and warning-framed divergent AI also did not reach signiﬁcance (C5 versus C4, g = 0.43, p = 0.104).” — effect of convergent and warning AI on creativity
- p. 3 ✓ “The four-human composite showed moderate average-rater reliability for the creativity score (ICC(2,k)=0.421), with dimension-level ICC(2, k) values ranging from 0.349 to 0.512 (Supplementary Table 11; Supplementary Fig. 4).” — reliability of human ratings
- p. 3 ✓ “Raters also differed substantially in severity, but rater-severity calibration reduced the spread in rater means from 2.31 points to 0.005 points and left the condition ranking unchanged: C1 and C3 remained the top two conditions and C4 remained last (Supplementary Table 11; Supplementary Table 12; Supplementary Fig. 4).” — calibration of human rater severities
- p. 4 ✓ “Stage-1 AI availability was positive ( b = 0.491, 95% CI [0.194, 0.788], p = 0.001).” — stage-1 timing model effect
- p. 4 ✓ “Stage-2 AI availability was smaller and not signiﬁcant ( b = 0.151, 95% CI [↓0.175, 0.477], p = 0.365).” — stage-2 timing model effect
- p. 4 ✓ “The full-process increment was not positive after the stage components were included (b = ↓0.187, p = 0.384), indicating that full access did not add beyond its Stage-1 component in this speciﬁcation.” — full-process increment effect
- p. 4 ✓ “The warning increment was negative but not signiﬁcant for the composite score (b = ↓0.214, p = 0.176).” — warning increment effect
- p. 4 ✓ “Alpha diversity, measured as the mean pairwise TF-IDF distance among paragraph-level idea units within a team’s ﬁnal document, was higher under Stage-1 AI ( b = 0.033, 95% CI [0.018, 0.049], p < 0.001).” — stage-1 effect on alpha diversity
- p. 4 ✓ “Stage-2 AI also increased alpha diversity ( b = 0.032, p < 0.001), showing that both early and late AI introduced more semantic material into proposals.” — stage-2 effect on alpha diversity
- p. 4 ✓ “Stage-1 AI increased substantive Stage-1 chat text by about 1,022 characters ( b = 1022, 95% CI [576, 1468], p < 0.001; Fig. 3; Supplementary Table 16; Supplementary Table 30).” — stage-1 effect on chat characters
- p. 4 ✓ “Stage-2 AI did not increase Stage-1 chat text ( b = ↓21, p = 0.776).” — stage-2 effect on chat characters
- p. 5 ✓ “proposal count by 1.53 units ( b = 1.526, 95% CI [0.465, 2.588], p = 0.005; Fig. 3; Supplementary138 Table 16; Supplementary Table 30” — stage-2 effect on proposal count
- p. 5 ✓ “After residualizing both proposal count and human-rated creativity for condition and task, proposal count strongly predicted lower creativity (b = ↓0.165, 95% CI [↓0.207, ↓0.123], p < 0.001; Fig. 3; Supplementary Table 30).” — proposal count and creativity association
- p. 5 ✓ “Across AI-use teams, semantic proximity between ﬁnal proposals and AI outputs predicted higher human-rated creativity after condition and task adjustment (b = 0.346, 95% CI [0.122, 0.570], p = 0.002, n = 118; Fig. 4; Supplementary Table 20; Supplementary Table 21; Supplementary Table 31).” — semantic proximity and creativity association
- p. 5 ✓ “The construct was robust to representation checks: embedding-based and TF-IDF provenance measures agreed closely at the team level ( r = 0.91, p < 0.001), and both embedding and TF-IDF proximity predicted human-rated creativity in adjusted models (Supplementary Table 21; Supplementary Table 32; Supplementary Fig. 7).” — robustness of semantic proximity measurement
- p. 5 ✓ “In a joint model controlling for raw AI volume—operationalized as AI-similar sentence count, AI prompt count, and AI output characters—alongside condition and task ﬁxed effects, semantic proximity remained a signiﬁcant positive predictor (b = 0.415, p < 0.001; Fig. 4; Supplementary Table 31).” — semantic proximity controlling for volume
- p. 5 ✓ “Rather than improving useful integration, the warning condition showed lower semantic proximity to AI content than C1 after task adjustment (b = ↓0.064, 95% CI [↓0.109, ↓0.019], p = 0.005; Fig. 4; Supplementary Table 31).” — warning condition effect on semantic proximity
- p. 6 ✓ “Using the ten AI-rater workbooks as a diagnostic layer rather than a replacement for human ratings, we ﬁrst conﬁrmed that AI raters were internally reliable: the 10-rater AI pool had a pooled ICC(2, k) of 0.85, compared with 0.39 for the four-human pool in the same AI-rater comparison table, and excluding one DeepSeek rater increased the AI pooled ICC to 0.88 (Supplementary Table 23; Supplementary Table 25; Supplementary Fig. 10).” — AI rater pool reliability
- p. 6 ✓ “Proposal-level AI-human correlations were positive but moderate, ranging from Pearson r = 0.21 to 0.41 across AI raters (Supplementary Table 24).” — AI-human agreement correlations
- p. 6 ✓ “After z-scoring human and AI team means across teams and residualizing for condition and task, rater-coded proposal count predicted greater AI-over-human leniency (b = 0.200, 95% CI [0.111, 0.289], p < 0.001; Fig. 4; Supplementary Table 26; Supplementary Table 34; Supplementary Fig. 10).” — proposal count predicting evaluator leniency

## c. The estimates mapped to the estimands

### E1 — In 40-minute product-design task, C1 versus C4 on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Supplementary Table 5, col Mean difference, row Creativity score, C1-C4 | Raw difference of means | 29 | 4.35 |  | 30 | 4.86 |  | 59 | 0.509 | 0.509 | mean_difference | points |  | [0.192, 0.826] | 0.003 |  |  |  | p. 32 ✓ “Creativity score \| C1-C4 \| C1 \| C4 \| 30 \| 29 \| 4.86 \| 4.35 \| 0.509 \| [0.192, 0.826]” | p. 3 ✓ “Compared with no AI, Stage-1 divergent AI increased human-rated creativity (C1 versus C4, Hedges g = 0.81, p = 0.003)” |
| E1_2 | main | Supplementary Table 5, col Hedges g, row Creativity score, C1-C4 | Standardized effect size (Hedges g) | 29 | 4.35 |  | 30 | 4.86 |  | 59 | g=0.81 | 0.81 | standardized_difference | SDs |  | [0.28, 1.34] | 0.003 | p=0.00265 |  |  | p. 32 ✓ “g=0.81 \| [0.28, 1.34]; p=0.00265 \| 0.003” | p. 3 ✓ “Compared with no AI, Stage-1 divergent AI increased human-rated creativity (C1 versus C4, Hedges g = 0.81, p = 0.003)” |
| E1_3 | robustness | Supplementary Table 13, col Estimate, row Headline robustness, C1 vs C4, Leave-one-rater-out | Leave-one-rater-out check |  |  |  |  |  |  |  | 0.760 | 0.76 | standardized_difference | SDs |  | [0.121, 1.558] |  |  |  |  | p. 40 ✓ “Headline robustness \| C1 vs C4 \| Leave-one-rater-out \| Hedges g range \| 0.760 \| 0.121 \| 1.558” | p. 3 ✗ “The two headline effects further survived all four leave-one-rater-out checks” |
| E1_4 | robustness | Supplementary Table 13, col Estimate, row Headline robustness, C1 vs C4, Expert-only | Expert-only ratings |  |  |  |  |  |  |  | 0.926 | 0.926 | standardized_difference | SDs |  | [0.419, 1.543] |  |  |  |  | p. 40 ✓ “Headline robustness \| C1 vs C4 \| Expert-only \| Hedges g \| 0.926 \| 0.419 \| 1.543” |  |
| E1_5 | robustness | Supplementary Table 13, col Estimate, row Headline robustness, C1 vs C4, Mixed model | Mixed model |  |  |  |  |  |  |  | 0.507 | 0.507 | regression_coefficient | points |  | [0.314, 0.7] | 0.001 | <0.001 |  |  | p. 40 ✓ “Headline robustness \| C1 vs C4 \| Mixed model \| score-point b \| 0.507 \| 0.314 \| 0.700 \| <0.001” |  |
| E1_6 | robustness | Supplementary Table 13, col Estimate, row Headline robustness, C1 vs C4, Bootstrap | Bootstrap resampling |  |  |  |  |  |  |  | 0.811 | 0.811 | standardized_difference | SDs |  | [0.339, 1.423] |  |  |  |  | p. 40 ✓ “Headline robustness \| C1 vs C4 \| Bootstrap \| Hedges g \| 0.811 \| 0.339 \| 1.423” |  |

*Why E1_1 is the main estimate:* Primary planned contrast for human-rated creativity highlighted in the main text.

### E2 — In 40-minute product-design task, C2 versus C4 on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Supplementary Table 5, col Mean difference, row Creativity score, C2-C4 | Raw difference of means | 29 | 4.35 |  | 30 | 4.51 |  | 59 | 0.164 | 0.164 | mean_difference | points |  | [-0.162, 0.489] | 0.328 |  |  |  | p. 32 ✓ “Creativity score \| C2-C4 \| C2 \| C4 \| 30 \| 29 \| 4.51 \| 4.35 \| 0.164 \| [-0.162, 0.489]” | p. 3 ✓ “Convergent-stage AI did not signícantly improve creativity (C2 versus C4, g = 0.25, p = 0.328)” |
| E2_2 | main | Supplementary Table 5, col Hedges g, row Creativity score, C2-C4 | Standardized effect size (Hedges g) | 29 | 4.35 |  | 30 | 4.51 |  | 59 | g=0.25 | 0.25 | standardized_difference | SDs |  | [-0.26, 0.77] | 0.328 | p=0.328 |  |  | p. 32 ✓ “g=0.25 \| [-0.26, 0.77]; p=0.328 \| 0.328” | p. 3 ✓ “Convergent-stage AI did not signícantly improve creativity (C2 versus C4, g = 0.25, p = 0.328)” |

*Why E2_1 is the main estimate:* Primary planned contrast for convergent AI highlighted in the text.

### E3 — In 40-minute product-design task, C3 versus C4 on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Supplementary Table 5, col Mean difference, row Creativity score, C3-C4 | Raw difference of means | 29 | 4.35 |  | 30 | 4.81 |  | 59 | 0.465 | 0.465 | mean_difference | points |  | [0.16, 0.77] | 0.004 |  |  |  | p. 32 ✓ “Creativity score \| C3-C4 \| C3 \| C4 \| 30 \| 29 \| 4.81 \| 4.35 \| 0.465 \| [0.160, 0.770]” | p. 3 ✓ “full-process AI (C3 versus C4, g = 0.77, p = 0.004)” |
| E3_2 | main | Supplementary Table 5, col Hedges g, row Creativity score, C3-C4 | Standardized effect size (Hedges g) | 29 | 4.35 |  | 30 | 4.81 |  | 59 | g=0.77 | 0.77 | standardized_difference | SDs |  | [0.24, 1.3] | 0.004 | p=0.00424 |  |  | p. 32 ✓ “g=0.77 \| [0.24, 1.30]; p=0.00424 \| 0.004” | p. 3 ✓ “full-process AI (C3 versus C4, g = 0.77, p = 0.004)” |
| E3_3 | robustness | Supplementary Table 13, col Estimate, row Headline robustness, C3 vs C4, Leave-one-rater-out | Leave-one-rater-out check |  |  |  |  |  |  |  | 0.734 | 0.734 | standardized_difference | SDs |  | [0.084, 1.522] |  |  |  |  | p. 40 ✓ “Headline robustness \| C3 vs C4 \| Leave-one-rater-out \| Hedges g range \| 0.734 \| 0.084 \| 1.522” |  |
| E3_4 | robustness | Supplementary Table 13, col Estimate, row Headline robustness, C3 vs C4, Expert-only | Expert-only ratings |  |  |  |  |  |  |  | 0.836 | 0.836 | standardized_difference | SDs |  | [0.34, 1.485] |  |  |  |  | p. 40 ✓ “Headline robustness \| C3 vs C4 \| Expert-only \| Hedges g \| 0.836 \| 0.340 \| 1.485” |  |
| E3_5 | robustness | Supplementary Table 13, col Estimate, row Headline robustness, C3 vs C4, Mixed model | Mixed model |  |  |  |  |  |  |  | 0.453 | 0.453 | regression_coefficient | points |  | [0.257, 0.65] | 0.001 | <0.001 |  |  | p. 40 ✓ “Headline robustness \| C3 vs C4 \| Mixed model \| score-point b \| 0.453 \| 0.257 \| 0.650 \| <0.001” |  |
| E3_6 | robustness | Supplementary Table 13, col Estimate, row Headline robustness, C3 vs C4, Bootstrap | Bootstrap resampling |  |  |  |  |  |  |  | 0.771 | 0.771 | standardized_difference | SDs |  | [0.305, 1.342] |  |  |  |  | p. 40 ✓ “Headline robustness \| C3 vs C4 \| Bootstrap \| Hedges g \| 0.771 \| 0.305 \| 1.342” |  |

*Why E3_1 is the main estimate:* Primary planned contrast for full-process AI highlighted in the text.

### E4 — In 40-minute product-design task, C5 versus C4 on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Supplementary Table 5, col Mean difference, row Creativity score, C5-C4 | Raw difference of means | 29 | 4.35 |  | 29 | 4.64 |  | 58 | 0.296 | 0.296 | mean_difference | points |  | [-0.055, 0.648] | 0.104 |  |  |  | p. 32 ✓ “Creativity score \| C5-C4 \| C5 \| C4 \| 29 \| 29 \| 4.64 \| 4.35 \| 0.296 \| [-0.055, 0.648]” | p. 3 ✓ “warning-framed divergent AI also did not reach signícance (C5 versus C4, g = 0.43, p = 0.104)” |
| E4_2 | main | Supplementary Table 5, col Hedges g, row Creativity score, C5-C4 | Standardized effect size (Hedges g) | 29 | 4.35 |  | 29 | 4.64 |  | 58 | g=0.43 | 0.43 | standardized_difference | SDs |  | [-0.09, 0.95] | 0.104 | p=0.104 |  |  | p. 32 ✓ “g=0.43 \| [-0.09, 0.95]; p=0.104 \| 0.104” | p. 3 ✓ “warning-framed divergent AI also did not reach signícance (C5 versus C4, g = 0.43, p = 0.104)” |

*Why E4_1 is the main estimate:* Primary planned contrast for warning AI highlighted in the text.

### E5 — In 40-minute product-design task, C1 versus C2 on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | supporting | Supplementary Table 5, col Mean difference, row Creativity score, C1-C2 | Raw difference of means | 30 | 4.51 |  | 30 | 4.86 |  | 60 | 0.345 | 0.345 | mean_difference | points |  | [0.048, 0.643] | 0.027 |  |  |  | p. 32 ✓ “Creativity score \| C1-C2 \| C1 \| C2 \| 30 \| 30 \| 4.86 \| 4.51 \| 0.345 \| [0.048, 0.643]” |  |
| E5_2 | supporting | Supplementary Table 5, col Hedges g, row Creativity score, C1-C2 | Standardized effect size (Hedges g) | 30 | 4.51 |  | 30 | 4.86 |  | 60 | g=0.58 | 0.58 | standardized_difference | SDs |  | [0.06, 1.1] | 0.027 | p=0.0265 |  |  | p. 32 ✓ “g=0.58 \| [0.06, 1.10]; p=0.0265 \| 0.027” |  |

### E6 — In 40-minute product-design task, C3 versus C1 on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | supporting | Supplementary Table 5, col Mean difference, row Creativity score, C3-C1 | Raw difference of means | 30 | 4.86 |  | 30 | 4.81 |  | 60 | -0.044 | -0.044 | mean_difference | points |  | [-0.319, 0.231] | 0.756 |  |  |  | p. 32 ✓ “Creativity score \| C3-C1 \| C3 \| C1 \| 30 \| 30 \| 4.81 \| 4.86 \| -0.044 \| [-0.319, 0.231]” |  |
| E6_2 | supporting | Supplementary Table 5, col Hedges g, row Creativity score, C3-C1 | Standardized effect size (Hedges g) | 30 | 4.86 |  | 30 | 4.81 |  | 60 | g=-0.08 | -0.08 | standardized_difference | SDs |  | [-0.59, 0.43] | 0.756 | p=0.756 |  |  | p. 32 ✓ “g=-0.08 \| [-0.59, 0.43]; p=0.756 \| 0.756” |  |

### E7 — In 40-minute product-design task, C5 versus C1 on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | supporting | Supplementary Table 5, col Mean difference, row Creativity score, C5-C1 | Raw difference of means | 30 | 4.86 |  | 29 | 4.64 |  | 59 | -0.213 | -0.213 | mean_difference | points |  | [-0.538, 0.113] | 0.206 |  |  |  | p. 32 ✓ “Creativity score \| C5-C1 \| C5 \| C1 \| 29 \| 30 \| 4.64 \| 4.86 \| -0.213 \| [-0.538, 0.113]” |  |
| E7_2 | supporting | Supplementary Table 5, col Hedges g, row Creativity score, C5-C1 | Standardized effect size (Hedges g) | 30 | 4.86 |  | 29 | 4.64 |  | 59 | g=-0.33 | -0.33 | standardized_difference | SDs |  | [-0.84, 0.18] | 0.206 | p=0.206 |  |  | p. 32 ✓ “g=-0.33 \| [-0.84, 0.18]; p=0.206 \| 0.206” |  |

### E8 — In 40-minute product-design task, C3 versus C5 on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | supporting | Supplementary Table 5, col Mean difference, row Creativity score, C3-C5 | Raw difference of means | 29 | 4.64 |  | 30 | 4.81 |  | 59 | 0.169 | 0.169 | mean_difference | points |  | [-0.145, 0.483] | 0.297 |  |  |  | p. 32 ✓ “Creativity score \| C3-C5 \| C3 \| C5 \| 30 \| 29 \| 4.81 \| 4.64 \| 0.169 \| [-0.145, 0.483]” |  |
| E8_2 | supporting | Supplementary Table 5, col Hedges g, row Creativity score, C3-C5 | Standardized effect size (Hedges g) | 29 | 4.64 |  | 30 | 4.81 |  | 59 | g=0.27 | 0.27 | standardized_difference | SDs |  | [-0.24, 0.78] | 0.297 | p=0.297 |  |  | p. 32 ✓ “g=0.27 \| [-0.24, 0.78]; p=0.297 \| 0.297” |  |

### E9 — In 40-minute product-design task, C3 versus C4 on Human-rated team creativity score

*No estimate mapped.*

### E10 — In 40-minute product-design task, C1 versus C4 on Quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | supporting | Supplementary Table 6, col Mean difference, row Quality, C1-C4 | Raw difference of means | 29 | 4.06 |  | 30 | 4.59 |  | 59 | 0.522 | 0.522 | mean_difference | points |  | [0.182, 0.863] | 0.004 |  |  |  | p. 33 ✓ “Quality \| C1-C4 \| C1 \| C4 \| 30 \| 29 \| 4.59 \| 4.06 \| 0.522 \| [0.182, 0.863]” |  |
| E10_2 | supporting | Supplementary Table 6, col Hedges g, row Quality, C1-C4 | Standardized effect size (Hedges g) | 29 | 4.06 |  | 30 | 4.59 |  | 59 | g=0.77 | 0.77 | standardized_difference | SDs |  | [0.24, 1.3] | 0.004 | p=0.00398 |  |  | p. 33 ✓ “g=0.77 \| [0.24, 1.30]; p=0.00398 \| 0.004” |  |

### E11 — In 40-minute product-design task, C3 versus C4 on Quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | supporting | Supplementary Table 6, col Mean difference, row Quality, C3-C4 | Raw difference of means | 29 | 4.06 |  | 30 | 4.56 |  | 59 | 0.496 | 0.496 | mean_difference | points |  | [0.187, 0.804] | 0.003 |  |  |  | p. 33 ✓ “Quality \| C3-C4 \| C3 \| C4 \| 30 \| 29 \| 4.56 \| 4.06 \| 0.496 \| [0.187, 0.804]” |  |
| E11_2 | supporting | Supplementary Table 6, col Hedges g, row Quality, C3-C4 | Standardized effect size (Hedges g) | 29 | 4.06 |  | 30 | 4.56 |  | 59 | g=0.81 | 0.81 | standardized_difference | SDs |  | [0.28, 1.35] | 0.003 | p=0.00279 |  |  | p. 33 ✓ “g=0.81 \| [0.28, 1.35]; p=0.00279 \| 0.003” |  |

### E12 — In 40-minute product-design task, C1 versus C4 on Appropriateness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | supporting | Supplementary Table 6, col Mean difference, row Appropriateness, C1-C4 | Raw difference of means | 29 | 4.47 |  | 30 | 5.02 |  | 59 | 0.555 | 0.555 | mean_difference | points |  | [0.286, 0.825] | 0.001 | <0.001 |  |  | p. 33 ✓ “Appropriateness \| C1-C4 \| C1 \| C4 \| 30 \| 29 \| 5.02 \| 4.47 \| 0.555 \| [0.286, 0.825]” |  |
| E12_2 | supporting | Supplementary Table 6, col Hedges g, row Appropriateness, C1-C4 | Standardized effect size (Hedges g) | 29 | 4.47 |  | 30 | 5.02 |  | 59 | g=1.04 | 1.04 | standardized_difference | SDs |  | [0.5, 1.58] | 0.001 | p=0.000168 |  |  | p. 33 ✓ “g=1.04 \| [0.50, 1.58]; p=0.000168 \| <0.001” |  |

### E13 — In 40-minute product-design task, C3 versus C4 on Appropriateness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | supporting | Supplementary Table 6, col Mean difference, row Appropriateness, C3-C4 | Raw difference of means | 29 | 4.47 |  | 30 | 4.94 |  | 59 | 0.476 | 0.476 | mean_difference | points |  | [0.203, 0.749] | 0.001 |  |  |  | p. 33 ✓ “Appropriateness \| C3-C4 \| C3 \| C4 \| 30 \| 29 \| 4.94 \| 4.47 \| 0.476 \| [0.203, 0.749]” |  |
| E13_2 | supporting | Supplementary Table 6, col Hedges g, row Appropriateness, C3-C4 | Standardized effect size (Hedges g) | 29 | 4.47 |  | 30 | 4.94 |  | 59 | g=0.88 | 0.88 | standardized_difference | SDs |  | [0.34, 1.41] | 0.001 | p=0.00121 |  |  | p. 33 ✓ “g=0.88 \| [0.34, 1.41]; p=0.00121 \| 0.001” |  |

### E14 — In 40-minute product-design task, C1 versus C4 on Elaboration

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | supporting | Supplementary Table 6, col Mean difference, row Elaboration, C1-C4 | Raw difference of means | 29 | 3.69 |  | 30 | 4.56 |  | 59 | 0.871 | 0.871 | mean_difference | points |  | [0.549, 1.194] | 0.001 | <0.001 |  |  | p. 33 ✓ “Elaboration \| C1-C4 \| C1 \| C4 \| 30 \| 29 \| 4.56 \| 3.69 \| 0.871 \| [0.549, 1.194]” |  |
| E14_2 | supporting | Supplementary Table 6, col Hedges g, row Elaboration, C1-C4 | Standardized effect size (Hedges g) | 29 | 3.69 |  | 30 | 4.56 |  | 59 | g=1.35 | 1.35 | standardized_difference | SDs |  | [0.79, 1.92] | 0.001 | p=2e-06 |  |  | p. 33 ✓ “g=1.35 \| [0.79, 1.92]; p=2e-06 \| <0.001” |  |

### E15 — In 40-minute product-design task, C3 versus C4 on Elaboration

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | supporting | Supplementary Table 6, col Mean difference, row Elaboration, C3-C4 | Raw difference of means | 29 | 3.69 |  | 30 | 4.35 |  | 59 | 0.659 | 0.659 | mean_difference | points |  | [0.326, 0.993] | 0.001 | <0.001 |  |  | p. 33 ✓ “Elaboration \| C3-C4 \| C3 \| C4 \| 30 \| 29 \| 4.35 \| 3.69 \| 0.659 \| [0.326, 0.993]” |  |
| E15_2 | supporting | Supplementary Table 6, col Hedges g, row Elaboration, C3-C4 | Standardized effect size (Hedges g) | 29 | 3.69 |  | 30 | 4.35 |  | 59 | g=0.99 | 0.99 | standardized_difference | SDs |  | [0.45, 1.53] | 0.001 | p=0.000294 |  |  | p. 33 ✓ “g=0.99 \| [0.45, 1.53]; p=0.000294 \| <0.001” |  |

### E16 — In 40-minute product-design task, C1 versus C4 on Text quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | supporting | Supplementary Table 6, col Mean difference, row Text quality, C1-C4 | Raw difference of means | 29 | 3.84 |  | 30 | 4.46 |  | 59 | 0.616 | 0.616 | mean_difference | points |  | [0.318, 0.913] | 0.001 | <0.001 |  |  | p. 33 ✓ “Text quality \| C1-C4 \| C1 \| C4 \| 30 \| 29 \| 4.46 \| 3.84 \| 0.616 \| [0.318, 0.913]” |  |
| E16_2 | supporting | Supplementary Table 6, col Hedges g, row Text quality, C1-C4 | Standardized effect size (Hedges g) | 29 | 3.84 |  | 30 | 4.46 |  | 59 | g=1.04 | 1.04 | standardized_difference | SDs |  | [0.49, 1.58] | 0.001 | p=0.000165 |  |  | p. 33 ✓ “g=1.04 \| [0.49, 1.58]; p=0.000165 \| <0.001” |  |

### E17 — In 40-minute product-design task, C3 versus C4 on Text quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | supporting | Supplementary Table 6, col Mean difference, row Text quality, C3-C4 | Raw difference of means | 29 | 3.84 |  | 30 | 4.29 |  | 59 | 0.451 | 0.451 | mean_difference | points |  | [0.12, 0.781] | 0.01 |  |  |  | p. 33 ✓ “Text quality \| C3-C4 \| C3 \| C4 \| 30 \| 29 \| 4.29 \| 3.84 \| 0.451 \| [0.120, 0.781]” |  |
| E17_2 | supporting | Supplementary Table 6, col Hedges g, row Text quality, C3-C4 | Standardized effect size (Hedges g) | 29 | 3.84 |  | 30 | 4.29 |  | 59 | g=0.68 | 0.68 | standardized_difference | SDs |  | [0.16, 1.21] | 0.01 | p=0.0103 |  |  | p. 33 ✓ “g=0.68 \| [0.16, 1.21]; p=0.0103 \| 0.010” |  |

### E18 — In 40-minute product-design task, C1 versus C4 on Originality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | supporting | Supplementary Table 6, col Mean difference, row Originality, C1-C4 | Raw difference of means | 29 | 4.46 |  | 30 | 4.88 |  | 59 | 0.422 | 0.422 | mean_difference | points |  | [0.051, 0.792] | 0.03 |  |  |  | p. 33 ✓ “Originality \| C1-C4 \| C1 \| C4 \| 30 \| 29 \| 4.88 \| 4.46 \| 0.422 \| [0.051, 0.792]” |  |
| E18_2 | supporting | Supplementary Table 6, col Hedges g, row Originality, C1-C4 | Standardized effect size (Hedges g) | 29 | 4.46 |  | 30 | 4.88 |  | 59 | g=0.58 | 0.58 | standardized_difference | SDs |  | [0.05, 1.1] | 0.03 | p=0.0299 |  |  | p. 33 ✓ “g=0.58 \| [0.05, 1.10]; p=0.0299 \| 0.030” |  |

### E19 — In 40-minute product-design task, C3 versus C4 on Originality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | supporting | Supplementary Table 6, col Mean difference, row Originality, C3-C4 | Raw difference of means | 29 | 4.46 |  | 30 | 4.88 |  | 59 | 0.421 | 0.421 | mean_difference | points |  | [0.074, 0.768] | 0.021 |  |  |  | p. 33 ✓ “Originality \| C3-C4 \| C3 \| C4 \| 30 \| 29 \| 4.88 \| 4.46 \| 0.421 \| [0.074, 0.768]” |  |
| E19_2 | supporting | Supplementary Table 6, col Hedges g, row Originality, C3-C4 | Standardized effect size (Hedges g) | 29 | 4.46 |  | 30 | 4.88 |  | 59 | g=0.62 | 0.62 | standardized_difference | SDs |  | [0.09, 1.14] | 0.021 | p=0.0213 |  |  | p. 33 ✓ “g=0.62 \| [0.09, 1.14]; p=0.0213 \| 0.021” |  |

### E20 — In 40-minute product-design task, C2 versus C4 on Quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | supporting | Supplementary Table 7, col Mean difference, row Quality, C2-C4 | Raw difference of means | 29 | 4.06 |  | 30 | 4.23 |  | 59 | 0.167 | 0.167 | mean_difference | points |  | [-0.164, 0.498] | 0.326 |  |  |  | p. 34 ✓ “Quality \| C2-C4 \| C2 \| C4 \| 30 \| 29 \| 4.23 \| 4.06 \| 0.167 \| [-0.164, 0.498]” |  |
| E20_2 | supporting | Supplementary Table 7, col Hedges g, row Quality, C2-C4 | Standardized effect size (Hedges g) | 29 | 4.06 |  | 30 | 4.23 |  | 59 | g=0.26 | 0.26 | standardized_difference | SDs |  | [-0.26, 0.77] | 0.326 | p=0.326 |  |  | p. 34 ✓ “g=0.26 \| [-0.26, 0.77]; p=0.326 \| 0.326” |  |

### E21 — In 40-minute product-design task, C5 versus C4 on Quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_ST7_MD | main | Supplementary Table 7, col Mean difference, row Quality | Welch-style condition comparison | 29 | 4.06 |  | 29 | 4.38 |  |  | 0.317 | 0.317 | mean_difference | points |  | [-0.039, 0.673] | 0.0865 |  |  |  | p. 34 ✓ “Quality \| C5-C4 \| C5 \| C4 \| 29 \| 29 \| 4.38 \| 4.06 \| 0.317 \| [-0.039, 0.673] \| g=0.45 \| [-0.07, 0.97]; p=0.0865 \| 0.086” |  |
| E21_ST7_g | supporting | Supplementary Table 7, col Hedges g, row Quality | Standardized mean difference (Hedges g) | 29 | 4.06 |  | 29 | 4.38 |  |  | g=0.45 | 0.45 | standardized_difference | SDs |  | [-0.07, 0.97] | 0.0865 |  |  |  | p. 34 ✓ “Quality \| C5-C4 \| C5 \| C4 \| 29 \| 29 \| 4.38 \| 4.06 \| 0.317 \| [-0.039, 0.673] \| g=0.45 \| [-0.07, 0.97]; p=0.0865 \| 0.086” |  |

*Why E21_ST7_MD is the main estimate:* The sole estimate of the raw unadjusted difference for this outcome and comparison.

### E22 — In 40-minute product-design task, C2 versus C4 on Appropriateness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_ST9 | main | Supplementary Table 9, col Estimate, row Appropriateness (Stage-2 AI available) | OLS timing model with task controls and robust standard errors |  | 4.47 |  |  |  |  | 148 | 0.219 | 0.219 | regression_coefficient | points | 0.135 | [-0.047, 0.484] | 0.106 |  |  |  | p. 36 ✓ “Appropriateness \| appropriateness_mean \| Stage-2 AI available \| 0.219 \| 0.135 \| 0.219 [-0.047, 0.484]; p=0.106 \| 148 \| 0.120” |  |
| E22_ST7_MD | supporting | Supplementary Table 7, col Mean difference, row Appropriateness | Welch-style condition comparison | 29 | 4.47 |  | 30 | 4.69 |  |  | 0.223 | 0.223 | mean_difference | points |  | [-0.042, 0.489] | 0.105 |  |  |  | p. 34 ✓ “Appropriateness \| C2-C4 \| C2 \| C4 \| 30 \| 29 \| 4.69 \| 4.47 \| 0.223 \| [-0.042, 0.489] \| g=0.43 \| [-0.09, 0.94]; p=0.105 \| 0.105” |  |
| E22_ST7_g | robustness | Supplementary Table 7, col Hedges g, row Appropriateness | Standardized mean difference (Hedges g) | 29 | 4.47 |  | 30 | 4.69 |  |  | g=0.43 | 0.43 | standardized_difference | SDs |  | [-0.09, 0.94] | 0.105 |  |  |  | p. 34 ✓ “Appropriateness \| C2-C4 \| C2 \| C4 \| 30 \| 29 \| 4.69 \| 4.47 \| 0.223 \| [-0.042, 0.489] \| g=0.43 \| [-0.09, 0.94]; p=0.105 \| 0.105” |  |

*Why E22_ST9 is the main estimate:* The timing model is the paper's main specification for separating the effects of AI across specific task phases.

### E23 — In 40-minute product-design task, C5 versus C4 on Appropriateness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_ST7_MD | main | Supplementary Table 7, col Mean difference, row Appropriateness | Welch-style condition comparison | 29 | 4.47 |  | 29 | 4.7 |  |  | 0.227 | 0.227 | mean_difference | points |  | [-0.076, 0.531] | 0.148 |  |  |  | p. 34 ✓ “Appropriateness \| C5-C4 \| C5 \| C4 \| 29 \| 29 \| 4.70 \| 4.47 \| 0.227 \| [-0.076, 0.531] \| g=0.38 \| [-0.14, 0.90]; p=0.148 \| 0.148” |  |
| E23_ST7_g | supporting | Supplementary Table 7, col Hedges g, row Appropriateness | Standardized mean difference (Hedges g) | 29 | 4.47 |  | 29 | 4.7 |  |  | g=0.38 | 0.38 | standardized_difference | SDs |  | [-0.14, 0.9] | 0.148 |  |  |  | p. 34 ✓ “Appropriateness \| C5-C4 \| C5 \| C4 \| 29 \| 29 \| 4.70 \| 4.47 \| 0.227 \| [-0.076, 0.531] \| g=0.38 \| [-0.14, 0.90]; p=0.148 \| 0.148” |  |

*Why E23_ST7_MD is the main estimate:* The sole estimate of the raw unadjusted difference for this outcome and comparison.

### E24 — In 40-minute product-design task, C2 versus C4 on Elaboration

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_ST9 | main | Supplementary Table 9, col Estimate, row Elaboration (Stage-2 AI available) | OLS timing model with task controls and robust standard errors |  | 3.69 |  |  |  |  | 148 | 0.377 | 0.377 | regression_coefficient | points | 0.176 | [0.033, 0.721] | 0.0318 |  |  |  | p. 36 ✓ “Elaboration \| elaboration_mean \| Stage-2 AI available \| 0.377 \| 0.176 \| 0.377 [0.033, 0.721]; p=0.0318 \| 148 \| 0.145” |  |
| E24_ST7_MD | supporting | Supplementary Table 7, col Mean difference, row Elaboration | Welch-style condition comparison | 29 | 3.69 |  | 30 | 4.07 |  |  | 0.382 | 0.382 | mean_difference | points |  | [0.045, 0.718] | 0.0305 |  |  |  | p. 34 ✓ “Elaboration \| C2-C4 \| C2 \| C4 \| 30 \| 29 \| 4.07 \| 3.69 \| 0.382 \| [0.045, 0.718] \| g=0.57 \| [0.05, 1.09]; p=0.0305 \| 0.030” |  |
| E24_ST7_g | robustness | Supplementary Table 7, col Hedges g, row Elaboration | Standardized mean difference (Hedges g) | 29 | 3.69 |  | 30 | 4.07 |  |  | g=0.57 | 0.57 | standardized_difference | SDs |  | [0.05, 1.09] | 0.0305 |  |  |  | p. 34 ✓ “Elaboration \| C2-C4 \| C2 \| C4 \| 30 \| 29 \| 4.07 \| 3.69 \| 0.382 \| [0.045, 0.718] \| g=0.57 \| [0.05, 1.09]; p=0.0305 \| 0.030” |  |

*Why E24_ST9 is the main estimate:* The timing model is the paper's main specification for separating the effects of AI across specific task phases.

### E25 — In 40-minute product-design task, C5 versus C4 on Elaboration

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_ST7_MD | main | Supplementary Table 7, col Mean difference, row Elaboration | Welch-style condition comparison | 29 | 3.69 |  | 29 | 4.11 |  |  | 0.417 | 0.417 | mean_difference | points |  | [0.081, 0.753] | 0.0184 |  |  |  | p. 34 ✓ “Elaboration \| C5-C4 \| C5 \| C4 \| 29 \| 29 \| 4.11 \| 3.69 \| 0.417 \| [0.081, 0.753] \| g=0.63 \| [0.10, 1.16]; p=0.0184 \| 0.018” |  |
| E25_ST7_g | supporting | Supplementary Table 7, col Hedges g, row Elaboration | Standardized mean difference (Hedges g) | 29 | 3.69 |  | 29 | 4.11 |  |  | g=0.63 | 0.63 | standardized_difference | SDs |  | [0.1, 1.16] | 0.0184 |  |  |  | p. 34 ✓ “Elaboration \| C5-C4 \| C5 \| C4 \| 29 \| 29 \| 4.11 \| 3.69 \| 0.417 \| [0.081, 0.753] \| g=0.63 \| [0.10, 1.16]; p=0.0184 \| 0.018” |  |

*Why E25_ST7_MD is the main estimate:* The sole estimate of the raw unadjusted difference for this outcome and comparison.

### E26 — In 40-minute product-design task, C2 versus C4 on Text quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_ST9 | main | Supplementary Table 9, col Estimate, row Text quality (Stage-2 AI available) | OLS timing model with task controls and robust standard errors |  | 3.84 |  |  |  |  | 148 | 0.120 | 0.12 | regression_coefficient | points | 0.141 | [-0.157, 0.397] | 0.396 |  |  |  | p. 36 ✓ “Text quality \| text_quality_mean \| Stage-2 AI available \| 0.120 \| 0.141 \| 0.120 [-0.157, 0.397]; p=0.396 \| 148 \| 0.110” |  |
| E26_ST7_MD | supporting | Supplementary Table 7, col Mean difference, row Text quality | Welch-style condition comparison | 29 | 3.84 |  | 30 | 3.97 |  |  | 0.122 | 0.122 | mean_difference | points |  | [-0.152, 0.396] | 0.386 |  |  |  | p. 34 ✓ “Text quality \| C2-C4 \| C2 \| C4 \| 30 \| 29 \| 3.97 \| 3.84 \| 0.122 \| [-0.152, 0.396] \| g=0.22 \| [-0.29, 0.74]; p=0.386 \| 0.386” |  |
| E26_ST7_g | robustness | Supplementary Table 7, col Hedges g, row Text quality | Standardized mean difference (Hedges g) | 29 | 3.84 |  | 30 | 3.97 |  |  | g=0.22 | 0.22 | standardized_difference | SDs |  | [-0.29, 0.74] | 0.386 |  |  |  | p. 34 ✓ “Text quality \| C2-C4 \| C2 \| C4 \| 30 \| 29 \| 3.97 \| 3.84 \| 0.122 \| [-0.152, 0.396] \| g=0.22 \| [-0.29, 0.74]; p=0.386 \| 0.386” |  |

*Why E26_ST9 is the main estimate:* The timing model is the paper's main specification for separating the effects of AI across specific task phases.

### E27 — In 40-minute product-design task, C5 versus C4 on Text quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_ST7_MD | main | Supplementary Table 7, col Mean difference, row Text quality | Welch-style condition comparison | 29 | 3.84 |  | 29 | 4.22 |  |  | 0.375 | 0.375 | mean_difference | points |  | [0.08, 0.671] | 0.0161 |  |  |  | p. 34 ✓ “Text quality \| C5-C4 \| C5 \| C4 \| 29 \| 29 \| 4.22 \| 3.84 \| 0.375 \| [0.080, 0.671] \| g=0.64 \| [0.12, 1.17]; p=0.0161 \| 0.016” |  |
| E27_ST7_g | supporting | Supplementary Table 7, col Hedges g, row Text quality | Standardized mean difference (Hedges g) | 29 | 3.84 |  | 29 | 4.22 |  |  | g=0.64 | 0.64 | standardized_difference | SDs |  | [0.12, 1.17] | 0.0161 |  |  |  | p. 34 ✓ “Text quality \| C5-C4 \| C5 \| C4 \| 29 \| 29 \| 4.22 \| 3.84 \| 0.375 \| [0.080, 0.671] \| g=0.64 \| [0.12, 1.17]; p=0.0161 \| 0.016” |  |

*Why E27_ST7_MD is the main estimate:* The sole estimate of the raw unadjusted difference for this outcome and comparison.

### E28 — In 40-minute product-design task, C2 versus C4 on Originality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_ST9 | main | Supplementary Table 9, col Estimate, row Originality (Stage-2 AI available) | OLS timing model with task controls and robust standard errors |  | 4.46 |  |  |  |  | 148 | 0.093 | 0.093 | regression_coefficient | points | 0.193 | [-0.285, 0.471] | 0.631 |  |  |  | p. 36 ✓ “Originality \| originality_total_mean \| Stage-2 AI available \| 0.093 \| 0.193 \| 0.093 [-0.285, 0.471]; p=0.631 \| 148 \| 0.141” |  |
| E28_ST7_MD | supporting | Supplementary Table 7, col Mean difference, row Originality | Welch-style condition comparison | 29 | 4.46 |  | 30 | 4.57 |  |  | 0.104 | 0.104 | mean_difference | points |  | [-0.273, 0.481] | 0.59 |  |  |  | p. 34 ✓ “Originality \| C2-C4 \| C2 \| C4 \| 30 \| 29 \| 4.57 \| 4.46 \| 0.104 \| [-0.273, 0.481] \| g=0.14 \| [-0.37, 0.65]; p=0.59 \| 0.590” |  |
| E28_ST7_g | robustness | Supplementary Table 7, col Hedges g, row Originality | Standardized mean difference (Hedges g) | 29 | 4.46 |  | 30 | 4.57 |  |  | g=0.14 | 0.14 | standardized_difference | SDs |  | [-0.37, 0.65] | 0.59 |  |  |  | p. 34 ✓ “Originality \| C2-C4 \| C2 \| C4 \| 30 \| 29 \| 4.57 \| 4.46 \| 0.104 \| [-0.273, 0.481] \| g=0.14 \| [-0.37, 0.65]; p=0.59 \| 0.590” |  |

*Why E28_ST9 is the main estimate:* The timing model is the paper's main specification for separating the effects of AI across specific task phases.

### E29 — In 40-minute product-design task, C5 versus C4 on Originality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_ST7_MD | main | Supplementary Table 7, col Mean difference, row Originality | Welch-style condition comparison | 29 | 4.46 |  | 29 | 4.76 |  |  | 0.300 | 0.3 | mean_difference | points |  | [-0.098, 0.698] | 0.145 |  |  |  | p. 34 ✓ “Originality \| C5-C4 \| C5 \| C4 \| 29 \| 29 \| 4.76 \| 4.46 \| 0.300 \| [-0.098, 0.698] \| g=0.38 \| [-0.14, 0.90]; p=0.145 \| 0.145” |  |
| E29_ST7_g | supporting | Supplementary Table 7, col Hedges g, row Originality | Standardized mean difference (Hedges g) | 29 | 4.46 |  | 29 | 4.76 |  |  | g=0.38 | 0.38 | standardized_difference | SDs |  | [-0.14, 0.9] | 0.145 |  |  |  | p. 34 ✓ “Originality \| C5-C4 \| C5 \| C4 \| 29 \| 29 \| 4.76 \| 4.46 \| 0.300 \| [-0.098, 0.698] \| g=0.38 \| [-0.14, 0.90]; p=0.145 \| 0.145” |  |

*Why E29_ST7_MD is the main estimate:* The sole estimate of the raw unadjusted difference for this outcome and comparison.

### E30 — In 40-minute product-design task, C1 versus C4 on Alpha diversity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_ST16 | main | Supplementary Table 16, col Estimate, row Alpha diversity (Stage-1 AI available) | OLS timing model with task controls and robust standard errors |  | 0.916 | 0.038 |  | 0.95 | 0.019 | 148 | 0.033 | 0.033 | regression_coefficient | index | 0.008 | [0.018, 0.049] | 3.6e-05 |  |  |  | p. 43 ✓ “Alpha diversity \| alpha_diversity \| Stage-1 AI available \| 0.033 \| 0.008 \| 0.033 [0.018, 0.049]; p=3.6e-05 \| 148 \| 0.181” | p. 4 ✓ “Alpha diversity, measured as the mean pairwise TF-IDF distance among paragraph-level idea units within a team’s final document, was higher under Stage-1 AI ( b = 0.033, 95% CI [0.018, 0.049], p < 0.001).” |

*Why E30_ST16 is the main estimate:* The timing model is presented as the primary test for mechanism variables, isolating the effect of Phase-1 AI.

### E31 — In 40-minute product-design task, C2 versus C4 on Alpha diversity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_ST16 | main | Supplementary Table 16, col Estimate, row Alpha diversity (Stage-2 AI available) | OLS timing model with task controls and robust standard errors |  | 0.916 | 0.038 |  | 0.948 | 0.026 | 148 | 0.032 | 0.032 | regression_coefficient | index | 0.009 | [0.015, 0.049] | 0.00027 |  |  |  | p. 43 ✓ “Alpha diversity \| alpha_diversity \| Stage-2 AI available \| 0.032 \| 0.009 \| 0.032 [0.015, 0.049]; p=0.00027 \| 148 \| 0.181” | p. 4 ✓ “Stage-2 AI also increased alpha diversity ( b = 0.032, p < 0.001)” |

*Why E31_ST16 is the main estimate:* The timing model is presented as the primary test for mechanism variables, isolating the effect of Phase-2 AI.

### E32 — In 40-minute product-design task, C1 versus C4 on Stage-1 chat characters

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_ST16 | main | Supplementary Table 16, col Estimate, row Stage-1 chat characters (Stage-1 AI available) | OLS timing model with task controls and robust standard errors |  | 602.828 | 198.707 |  | 1619.067 | 1202.227 | 148 | 1022.171 | 1022.171 | regression_coefficient | characters | 227.392 | [576.492, 1467.85] | 7e-06 |  |  |  | p. 43 ✓ “Stage-1 chat characters \| chat_raw_chars_s1 \| Stage-1 AI available \| 1022.171 \| 227.392 \| 1022.171 [576.492, 1467.850]; p=7e-06 \| 148 \| 0.230” | p. 4 ✓ “Stage-1 AI increased substantive Stage-1 chat text by about 1,022 characters ( b = 1022, 95% CI [576, 1468], p < 0.001; Fig. 3; Supplementary Table 16; Supplementary Table 30).” |

*Why E32_ST16 is the main estimate:* The timing model is presented as the primary test for mechanism variables, isolating the effect of Phase-1 AI.

### E33 — In 40-minute product-design task, C2 versus C4 on Stage-1 chat characters

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_ST16 | main | Supplementary Table 16, col Estimate, row Stage-1 chat characters (Stage-2 AI available) | OLS timing model with task controls and robust standard errors |  | 602.828 | 198.707 |  | 577.867 | 324.839 | 148 | -21.480 | -21.48 | regression_coefficient | characters | 75.645 | [-169.741, 126.781] | 0.776 |  |  |  | p. 43 ✓ “Stage-1 chat characters \| chat_raw_chars_s1 \| Stage-2 AI available \| -21.480 \| 75.645 \| -21.480 [-169.741, 126.781]; p=0.776 \| 148 \| 0.230” | p. 4 ✓ “Stage-2 AI did not increase Stage-1 chat text ( b = ↓21, p = 0.776).” |

*Why E33_ST16 is the main estimate:* The timing model is presented as the primary test for mechanism variables, isolating the effect of Phase-2 AI.

### E34 — In 40-minute product-design task, C1 versus C4 on Rated proposal count

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_ST16 | main | Supplementary Table 16, col Estimate, row Proposal count (Stage-1 AI available) | OLS timing model with task controls and robust standard errors |  | 2.103 | 1.263 |  | 2.867 | 1.925 | 148 | 0.742 | 0.742 | regression_coefficient | count | 0.426 | [-0.092, 1.576] | 0.0812 |  |  |  | p. 43 ✓ “Proposal count \| n_proposals \| Stage-1 AI available \| 0.742 \| 0.426 \| 0.742 [-0.092, 1.576]; p=0.0812 \| 148 \| 0.049” |  |

*Why E34_ST16 is the main estimate:* The timing model is presented as the primary test for mechanism variables, isolating the effect of Phase-1 AI.

### E35 — In 40-minute product-design task, C2 versus C4 on Rated proposal count

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_ST16 | main | Supplementary Table 16, col Estimate, row Proposal count (Stage-2 AI available) | OLS timing model with task controls and robust standard errors |  | 2.103 | 1.263 |  | 3.633 | 2.58 | 148 | 1.526 | 1.526 | regression_coefficient | count | 0.542 | [0.465, 2.588] | 0.00484 |  |  |  | p. 43 ✓ “Proposal count \| n_proposals \| Stage-2 AI available \| 1.526 \| 0.542 \| 1.526 [0.465, 2.588]; p=0.00484 \| 148 \| 0.049” | p. 5 ✓ “proposal count by 1.53 units ( b = 1.526, 95% CI [0.465, 2.588], p = 0.005; Fig. 3; Supplementary138 Table 16; Supplementary Table 30” |

*Why E35_ST16 is the main estimate:* The timing model is presented as the primary test for mechanism variables, isolating the effect of Phase-2 AI.

### E36 — In 40-minute product-design task, C1 versus C4 on AI-rated creativity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_ST22 | main | Supplementary Table 22, col Estimate, row AI-rated creativity (Stage-1 AI available) | OLS timing model with task controls and robust standard errors |  |  |  |  |  |  | 148 | 0.528 | 0.528 | regression_coefficient | z-score | 0.122 | [0.289, 0.767] | 1.5e-05 |  |  |  | p. 49 ✓ “AI-rated creativity \| ai_pool_z_all10 \| Stage-1 AI available \| 0.528 \| 0.122 \| 0.528 [0.289, 0.767]; p=1.5e-05 \| 148 \| 0.243” |  |

*Why E36_ST22 is the main estimate:* The timing model links the experimental manipulation to AI-rated outcomes.

### E37 — In 40-minute product-design task, C2 versus C4 on AI-rated creativity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_ST22 | main | Supplementary Table 22, col Estimate, row AI-rated creativity (Stage-2 AI available) | OLS timing model with task controls and robust standard errors |  |  |  |  |  |  | 148 | 0.491 | 0.491 | regression_coefficient | z-score | 0.132 | [0.232, 0.75] | 0.000204 |  |  |  | p. 49 ✓ “AI-rated creativity \| ai_pool_z_all10 \| Stage-2 AI available \| 0.491 \| 0.132 \| 0.491 [0.232, 0.750]; p=0.000204 \| 148 \| 0.243” |  |

*Why E37_ST22 is the main estimate:* The timing model links the experimental manipulation to AI-rated outcomes.

### E38 — In 40-minute product-design task, C3 versus C4 on AI-rated creativity

*No estimate mapped.*

### E39 — In 40-minute product-design task, C5 versus C1 on AI-rated creativity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_ST22 | main | Supplementary Table 22, col Estimate, row AI-rated creativity (Warning increment) | OLS timing model with task controls and robust standard errors |  |  |  |  |  |  | 148 | -0.186 | -0.186 | regression_coefficient | z-score | 0.127 | [-0.434, 0.062] | 0.142 |  |  |  | p. 49 ✓ “AI-rated creativity \| ai_pool_z_all10 \| Warning increment \| -0.186 \| 0.127 \| -0.186 [-0.434, 0.062]; p=0.142 \| 148 \| 0.243” |  |

*Why E39_ST22 is the main estimate:* The timing model isolates the effect of the warning manipulation on the outcome.

### E40 — In 40-minute product-design task, C5 versus C1 on Semantic proximity to AI outputs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_ST31 | main | Supplementary Table 31, panel c, col Estimate [95% CI], row Human creativity or AI-human leniency (C5 minus C1) | OLS coefficient model: warning_C5_vs_C1 |  |  |  |  |  |  | 58 | -0.064 | -0.064 | regression_coefficient | index |  | [-0.109, -0.019] | 0.00539 |  |  |  | p. 39 ✓ “Main Fig. 4 \| c \| Integration quality and evaluator bias \| OLS coefﬁcient model: warning_C5_vs_C1 \| Human creativity or AI-human leniency \| C5 minus C1 \| -0.064 [-0.109, -0.019]; p=0.00539 \| 58 \| 0.091” | p. 5 ✓ “Rather than improving useful integration, the warning condition showed lower semantic proximity to AI content than C1 after task adjustment (b = ↓0.064, 95% CI [↓0.109, ↓0.019], p = 0.005; Fig. 4; Supplementary Table 31).” |
| E40_ST22 | supporting | Supplementary Table 22, col Estimate, row Semantic proximity to AI (Warning increment) | OLS timing model with task controls and robust standard errors |  |  |  |  |  |  | 118 | -0.064 | -0.064 | regression_coefficient | index | 0.023 | [-0.109, -0.02] | 0.00452 |  |  |  | p. 30 ✓ “Semantic proximity to AI \| mean_max_ai \| Warning increment \| -0.064 \| 0.023 \| -0.064 [-0.109, -0.020]; p=0.00452 \| 118 \| 0.363” |  |

*Why E40_ST31 is the main estimate:* This model focuses specifically on the warning contrast directly predicting semantic proximity as quoted in the text.

### E41 — In 40-minute product-design task, C1 versus C4 on AI-human z-score divergence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_1 | main | Supplementary Table 26, col Estimate, row C1 minus C4 | OLS model for AI-human divergence on condition indicators |  |  |  |  |  |  | 148 | 0.192 | 0.192 | mean_difference | z-score |  | [-0.475, 0.858] | 0.573 | 0.573 |  |  | p. 53 ✓ “0.192 [-0.475, 0.858]; p=0.573” |  |
| E41_2 | supporting | Supplementary Table 34, panel d-e, col Estimate [95% CI], row C1 minus C4 | OLS model for AI-human divergence |  |  |  |  |  |  | 148 | 0.192 | 0.192 | mean_difference | z-score |  | [-0.475, 0.858] | 0.573 | 0.573 |  |  | p. 61 ✓ “0.192 [-0.475, 0.858]; p=0.573” |  |

*Why E41_1 is the main estimate:* Main table estimating divergence.

### E42 — In 40-minute product-design task, C2 versus C4 on AI-human z-score divergence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_1 | main | Supplementary Table 26, col Estimate, row C2 minus C4 | OLS model for AI-human divergence on condition indicators |  |  |  |  |  |  | 148 | 0.668 | 0.668 | mean_difference | z-score |  | [-0.023, 1.359] | 0.058 | 0.0582 |  |  | p. 53 ✓ “0.668 [-0.023, 1.359]; p=0.0582” |  |
| E42_2 | supporting | Supplementary Table 34, panel d-e, col Estimate [95% CI], row C2 minus C4 | OLS model for AI-human divergence |  |  |  |  |  |  | 148 | 0.668 | 0.668 | mean_difference | z-score |  | [-0.023, 1.359] | 0.058 | 0.0582 |  |  | p. 61 ✓ “0.668 [-0.023, 1.359]; p=0.0582” |  |

*Why E42_1 is the main estimate:* Main table estimating divergence.

### E43 — In 40-minute product-design task, C3 versus C4 on AI-human z-score divergence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_1 | main | Supplementary Table 26, col Estimate, row C3 minus C4 | OLS model for AI-human divergence on condition indicators |  |  |  |  |  |  | 148 | 0.799 | 0.799 | mean_difference | z-score |  | [0.148, 1.449] | 0.016 | 0.0161 |  |  | p. 53 ✓ “0.799 [0.148, 1.449]; p=0.0161” | p. 6 ✗ “C3 divergence adjusted: b=+0.80, p = 0.02” |
| E43_2 | supporting | Supplementary Table 34, panel d-e, col Estimate [95% CI], row C3 minus C4 | OLS model for AI-human divergence |  |  |  |  |  |  | 148 | 0.799 | 0.799 | mean_difference | z-score |  | [0.148, 1.449] | 0.016 | 0.0161 |  |  | p. 61 ✓ “0.799 [0.148, 1.449]; p=0.0161” |  |

*Why E43_1 is the main estimate:* Main table estimating divergence.

### E44 — In 40-minute product-design task, C5 versus C4 on AI-human z-score divergence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_1 | main | Supplementary Table 26, col Estimate, row C5 minus C4 | OLS model for AI-human divergence on condition indicators |  |  |  |  |  |  | 148 | 0.154 | 0.154 | mean_difference | z-score |  | [-0.548, 0.857] | 0.667 | 0.667 |  |  | p. 53 ✓ “0.154 [-0.548, 0.857]; p=0.667” |  |
| E44_2 | supporting | Supplementary Table 34, panel d-e, col Estimate [95% CI], row C5 minus C4 | OLS model for AI-human divergence |  |  |  |  |  |  | 148 | 0.154 | 0.154 | mean_difference | z-score |  | [-0.548, 0.857] | 0.667 | 0.667 |  |  | p. 61 ✓ “0.154 [-0.548, 0.857]; p=0.667” |  |

*Why E44_1 is the main estimate:* Main table estimating divergence.

### E45 — In 40-minute product-design task, C1 versus C4 on Human-rated team creativity score, for Task 1: Backpack + pet

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_1 | main | Supplementary Table 14, panel Task-speciﬁc contrasts, col Estimate, row C1-C4 | Task-specific condition contrast |  |  |  |  |  |  |  | 1.113 | 1.113 | standardized_difference | SDs |  | [0.193, 2.033] | 0.016 | 0.016 |  |  | p. 41 ✓ “1.113 0.193 2.033 0.016” |  |
| E45_2 | supporting | Supplementary Table 28, panel c, col Estimate [95% CI], row C1_vs_C4 | Task-specific condition contrast on raw scores |  |  |  |  |  |  |  | 0.589 | 0.589 | mean_difference | points |  | [0.155, 1.023] | 0.016 | 0.0155 |  |  | p. 55 ✓ “0.589 [0.155, 1.023]; p=0.0155” |  |

*Why E45_1 is the main estimate:* Main table testing task heterogeneity using standardized effect sizes.

### E46 — In 40-minute product-design task, C3 versus C4 on Human-rated team creativity score, for Task 1: Backpack + pet

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_1 | main | Supplementary Table 14, panel Task-speciﬁc contrasts, col Estimate, row C3-C4 | Task-specific condition contrast |  |  |  |  |  |  |  | 1.282 | 1.282 | standardized_difference | SDs |  | [0.32, 2.245] | 0.008 | 0.008 |  |  | p. 41 ✓ “1.282 0.320 2.245 0.008” |  |
| E46_2 | supporting | Supplementary Table 28, panel c, col Estimate [95% CI], row C3_vs_C4 | Task-specific condition contrast on raw scores |  |  |  |  |  |  |  | 0.646 | 0.646 | mean_difference | points |  | [0.223, 1.068] | 0.008 | 0.00782 |  |  | p. 55 ✓ “0.646 [0.223, 1.068]; p=0.00782” |  |

*Why E46_1 is the main estimate:* Main table testing task heterogeneity using standardized effect sizes.

### E47 — In 40-minute product-design task, C1 versus C4 on Human-rated team creativity score, for Task 2: Fridge + calendar

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_1 | main | Supplementary Table 14, panel Task-speciﬁc contrasts, col Estimate, row C1-C4 | Task-specific condition contrast |  |  |  |  |  |  |  | 0.403 | 0.403 | standardized_difference | SDs |  | [-0.506, 1.313] | 0.374 | 0.374 |  |  | p. 41 ✓ “0.403 -0.506 1.313 0.374” |  |
| E47_2 | supporting | Supplementary Table 28, panel c, col Estimate [95% CI], row C1_vs_C4 | Task-specific condition contrast on raw scores |  |  |  |  |  |  |  | 0.278 | 0.278 | mean_difference | points |  | [-0.317, 0.873] | 0.374 | 0.374 |  |  | p. 55 ✓ “0.278 [-0.317, 0.873]; p=0.374” |  |

*Why E47_1 is the main estimate:* Main table testing task heterogeneity using standardized effect sizes.

### E48 — In 40-minute product-design task, C3 versus C4 on Human-rated team creativity score, for Task 2: Fridge + calendar

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_1 | main | Supplementary Table 14, panel Task-speciﬁc contrasts, col Estimate, row C3-C4 | Task-specific condition contrast |  |  |  |  |  |  |  | 0.217 | 0.217 | standardized_difference | SDs |  | [-0.687, 1.12] | 0.629 | 0.629 |  |  | p. 41 ✓ “0.217 -0.687 1.120 0.629” |  |
| E48_2 | supporting | Supplementary Table 28, panel c, col Estimate [95% CI], row C3_vs_C4 | Task-specific condition contrast on raw scores |  |  |  |  |  |  |  | 0.151 | 0.151 | mean_difference | points |  | [-0.452, 0.755] | 0.629 | 0.629 |  |  | p. 55 ✓ “0.151 [-0.452, 0.755]; p=0.629” |  |

*Why E48_1 is the main estimate:* Main table testing task heterogeneity using standardized effect sizes.

### E49 — In 40-minute product-design task, C1 versus C4 on Human-rated team creativity score, for Task 3: Shoes + map

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_1 | main | Supplementary Table 14, panel Task-speciﬁc contrasts, col Estimate, row C1-C4 | Task-specific condition contrast |  |  |  |  |  |  |  | 1.022 | 1.022 | standardized_difference | SDs |  | [0.065, 1.98] | 0.031 | 0.031 |  |  | p. 41 ✓ “1.022 0.065 1.980 0.031” |  |
| E49_2 | supporting | Supplementary Table 28, panel c, col Estimate [95% CI], row C1_vs_C4 | Task-specific condition contrast on raw scores |  |  |  |  |  |  |  | 0.587 | 0.587 | mean_difference | points |  | [0.096, 1.077] | 0.032 | 0.0315 |  |  | p. 55 ✓ “0.587 [0.096, 1.077]; p=0.0315” |  |

*Why E49_1 is the main estimate:* Main table testing task heterogeneity using standardized effect sizes.

### E50 — In 40-minute product-design task, C3 versus C4 on Human-rated team creativity score, for Task 3: Shoes + map

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_1 | main | Supplementary Table 14, panel Task-speciﬁc contrasts, col Estimate, row C3-C4 | Task-specific condition contrast |  |  |  |  |  |  |  | 1.069 | 1.069 | standardized_difference | SDs |  | [0.132, 2.006] | 0.024 | 0.024 |  |  | p. 41 ✓ “1.069 0.132 2.006 0.024” |  |
| E50_2 | supporting | Supplementary Table 28, panel c, col Estimate [95% CI], row C3_vs_C4 | Task-specific condition contrast on raw scores |  |  |  |  |  |  |  | 0.543 | 0.543 | mean_difference | points |  | [0.117, 0.97] | 0.024 | 0.0244 |  |  | p. 55 ✓ “0.543 [0.117, 0.970]; p=0.0244” |  |

*Why E50_1 is the main estimate:* Main table testing task heterogeneity using standardized effect sizes.

### E51 — In 40-minute product-design task, C1 versus C4 on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_1 | main | Supplementary Table 17, panel candidate_mechanism_paths, col Indirect, row stage1_alpha | Bootstrap indirect effect via Alpha diversity |  |  |  |  |  |  | 148 | 0.134 | 0.134 | other | score |  | [0.011, 0.264] |  |  |  |  | p. 44 ✓ “0.134 0.011 0.264 True 0.134 [0.011, 0.264]” |  |
| E51_2 | supporting | Supplementary Table 33, panel c, col Estimate [95% CI], row Alpha diversity | Bootstrap indirect effect via Alpha diversity |  |  |  |  |  |  | 148 | 0.134 | 0.134 | other | score |  | [0.011, 0.264] |  |  |  |  | p. 60 ✓ “0.134 [0.011, 0.264]” |  |

*Why E51_1 is the main estimate:* Main table for indirect mediation paths.

### E52 — In 40-minute product-design task, C1 versus C4 on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_1 | main | Supplementary Table 17, panel candidate_mechanism_paths, col Indirect, row stage1_chat | Bootstrap indirect effect via Stage-1 chat text |  |  |  |  |  |  | 148 | 0.105 | 0.105 | other | score |  | [0.008, 0.239] |  |  |  |  | p. 44 ✓ “0.105 0.008 0.239 True 0.105 [0.008, 0.239]” |  |
| E52_2 | supporting | Supplementary Table 33, panel c, col Estimate [95% CI], row Stage-1 chat text | Bootstrap indirect effect via Stage-1 chat text |  |  |  |  |  |  | 148 | 0.105 | 0.105 | other | score |  | [0.008, 0.239] |  |  |  |  | p. 60 ✓ “0.105 [0.008, 0.239]” |  |

*Why E52_1 is the main estimate:* Main table for indirect mediation paths.

### E53 — In 40-minute product-design task, C2 versus C4 on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_1 | main | Supplementary Table 17, panel candidate_mechanism_paths, col Indirect, row stage2_quantity | Bootstrap indirect effect via Rated proposal count |  |  |  |  |  |  | 148 | -0.252 | -0.252 | other | score |  | [-0.432, -0.089] |  |  |  |  | p. 44 ✓ “-0.252 -0.432 -0.089 True -0.252 [-0.432, -0.089]” |  |
| E53_2 | supporting | Supplementary Table 33, panel c, col Estimate [95% CI], row Rated proposal count | Bootstrap indirect effect via Rated proposal count |  |  |  |  |  |  | 148 | -0.252 | -0.252 | other | score |  | [-0.432, -0.089] |  |  |  |  | p. 60 ✓ “-0.252 [-0.432, -0.089]” |  |

*Why E53_1 is the main estimate:* Main table for indirect mediation paths.

### E54 — In 40-minute product-design task, C1 versus C4 on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_1 | main | Supplementary Table 18, panel null_total_interaction_paths, col Indirect, row stage1_total_messages | Bootstrap indirect effect via Stage-1 total messages |  |  |  |  |  |  | 148 | -0.008 | -0.008 | other | score |  | [-0.06, 0.034] |  |  |  |  | p. 45 ✓ “-0.008 -0.060 0.034 False -0.008 [-0.060, 0.034]” |  |
| E54_2 | supporting | Supplementary Table 33, panel d, col Estimate [95% CI], row Stage-1 AI -> total messages | Bootstrap indirect effect via Stage-1 total messages |  |  |  |  |  |  | 148 | -0.008 | -0.008 | other | score |  | [-0.06, 0.034] |  |  |  |  | p. 60 ✓ “-0.008 [-0.060, 0.034]” |  |

*Why E54_1 is the main estimate:* Main table for null indirect mediation paths.

### E55 — In 40-minute product-design task, C2 versus C4 on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_1 | main | Supplementary Table 18, panel null_total_interaction_paths, col Indirect, row stage2_total_messages | Bootstrap indirect effect via Stage-2 total messages |  |  |  |  |  |  | 148 | -0.007 | -0.007 | other | score |  | [-0.056, 0.033] |  |  |  |  | p. 45 ✓ “-0.007 -0.056 0.033 False -0.007 [-0.056, 0.033]” |  |
| E55_2 | supporting | Supplementary Table 33, panel d, col Estimate [95% CI], row Stage-2 AI -> total messages | Bootstrap indirect effect via Stage-2 total messages |  |  |  |  |  |  | 148 | -0.007 | -0.007 | other | score |  | [-0.056, 0.033] |  |  |  |  | p. 60 ✓ “-0.007 [-0.056, 0.033]” |  |

*Why E55_1 is the main estimate:* Main table for null indirect mediation paths.

### E56 — In 40-minute product-design task, C1 versus C4 on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56_1 | main | Supplementary Table 18, panel null_total_interaction_paths, col Indirect, row stage1_total_chars | Bootstrap indirect effect via Stage-1 total chars |  |  |  |  |  |  | 148 | 0.060 | 0.06 | other | score |  | [-0.039, 0.188] |  |  |  |  | p. 45 ✓ “0.060 -0.039 0.188 False 0.060 [-0.039, 0.188]” |  |
| E56_2 | supporting | Supplementary Table 33, panel d, col Estimate [95% CI], row Stage-1 AI -> total chars | Bootstrap indirect effect via Stage-1 total chars |  |  |  |  |  |  | 148 | 0.060 | 0.06 | other | score |  | [-0.039, 0.188] |  |  |  |  | p. 60 ✓ “0.060 [-0.039, 0.188]” |  |

*Why E56_1 is the main estimate:* Main table for null indirect mediation paths.

### E57 — In 40-minute product-design task, C2 versus C4 on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57_1 | main | Supplementary Table 18, panel null_total_interaction_paths, col Indirect, row stage2_total_chars | Bootstrap indirect effect via Stage-2 total chars |  |  |  |  |  |  | 148 | 0.053 | 0.053 | other | score |  | [-0.033, 0.181] |  |  |  |  | p. 45 ✓ “0.053 -0.033 0.181 False 0.053 [-0.033, 0.181]” |  |
| E57_2 | supporting | Supplementary Table 33, panel d, col Estimate [95% CI], row Stage-2 AI -> total chars | Bootstrap indirect effect via Stage-2 total chars |  |  |  |  |  |  | 148 | 0.053 | 0.053 | other | score |  | [-0.033, 0.181] |  |  |  |  | p. 60 ✓ “0.053 [-0.033, 0.181]” |  |

*Why E57_1 is the main estimate:* Main table for null indirect mediation paths.

### E58 — In 40-minute product-design task, C1 versus C4 on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E58_1 | main | Supplementary Table 18, panel null_total_interaction_paths, col Indirect, row stage1_llm_calls | Bootstrap indirect effect via Stage-1 LLM calls |  |  |  |  |  |  | 118 | 0.080 | 0.08 | other | score |  | [-0.045, 0.208] |  |  |  |  | p. 45 ✓ “0.080 -0.045 0.208 False 0.080 [-0.045, 0.208]” |  |
| E58_2 | supporting | Supplementary Table 33, panel d, col Estimate [95% CI], row Stage-1 AI -> LLM calls | Bootstrap indirect effect via Stage-1 LLM calls |  |  |  |  |  |  | 118 | 0.080 | 0.08 | other | score |  | [-0.045, 0.208] |  |  |  |  | p. 60 ✓ “0.080 [-0.045, 0.208]” |  |

*Why E58_1 is the main estimate:* Main table for null indirect mediation paths.

### E59 — In 40-minute product-design task, C2 versus C4 on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E59_1 | main | Supplementary Table 18, panel null_total_interaction_paths, col Indirect, row stage2_llm_calls | Bootstrap indirect effect via Stage-2 LLM calls |  |  |  |  |  |  | 118 | 0.068 | 0.068 | other | score |  | [-0.037, 0.184] |  |  |  |  | p. 45 ✓ “0.068 -0.037 0.184 False 0.068 [-0.037, 0.184]” |  |
| E59_2 | supporting | Supplementary Table 33, panel d, col Estimate [95% CI], row Stage-2 AI -> LLM calls | Bootstrap indirect effect via Stage-2 LLM calls |  |  |  |  |  |  | 118 | 0.068 | 0.068 | other | score |  | [-0.037, 0.184] |  |  |  |  | p. 60 ✓ “0.068 [-0.037, 0.184]” |  |

*Why E59_1 is the main estimate:* Main table for null indirect mediation paths.

### E60 — In pooled over C1, C2, C3, C4, C5 for sample-wide associations, C_pool_all versus C_pool_all_ref on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E60_1 | main | Supplementary Table 30, panel d, col Estimate [95% CI], row Rated proposal count | Residualized association between proposal count and creativity controlling for condition and task |  |  |  |  |  |  | 148 | -0.165 | -0.165 | regression_coefficient | score |  | [-0.207, -0.123] | 0.0 | 0 |  |  | p. 57 ✓ “-0.165 [-0.207, -0.123]; p=0” | p. 5 ✓ “After residualizing both proposal count and human-rated creativity for condition and task, proposal count strongly predicted lower creativity (b = ↓0.165, 95% CI [↓0.207, ↓0.123], p < 0.001; Fig. 3; Supplementary Table 30).” |

*Why E60_1 is the main estimate:* The table explicitly reporting the residualized regression slope featured in the text and figure.

### E61 — In pooled over C1, C2, C3, C4, C5 for sample-wide associations, C_pool_all versus C_pool_all_ref on AI-human z-score divergence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E61_1 | main | Supplementary Table 26, panel AI-human divergence model, col Estimate, row Rated proposal count | OLS model predicting AI-human divergence from proposal count |  |  |  |  |  |  | 148 | 0.200 | 0.2 | regression_coefficient | z-score |  | [0.111, 0.289] | 1.1e-05 | 1.1e-05 |  |  | p. 53 ✓ “0.200 [0.111, 0.289]; p=1.1e-05” | p. 6 ✓ “rater-coded proposal count predicted greater AI-over-human leniency (b = 0.200, 95% CI [0.111, 0.289], p < 0.001; Fig. 4; Supplementary Table 26; Supplementary Table 34; Supplementary Fig. 10).” |
| E61_2 | supporting | Supplementary Table 31, panel d, col Estimate [95% CI], row Rated proposal count | OLS coefficient model: quantity_leniency |  |  |  |  |  |  | 148 | 0.200 | 0.2 | regression_coefficient | z-score |  | [0.111, 0.289] | 1.1e-05 | 1.1e-05 |  |  | p. 58 ✓ “0.200 [0.111, 0.289]; p=1.1e-05” |  |
| E61_3 | supporting | Supplementary Table 34, panel d-e, col Estimate [95% CI], row Rated proposal count | AI-human divergence OLS model: quantity_leniency |  |  |  |  |  |  | 148 | 0.200 | 0.2 | regression_coefficient | z-score |  | [0.111, 0.289] | 1.1e-05 | 1.1e-05 |  |  | p. 61 ✓ “0.200 [0.111, 0.289]; p=1.1e-05” |  |

*Why E61_1 is the main estimate:* Main table for AI-human divergence predicting evaluators' leniency from proposal quantity.

### E62 — In pooled over C1, C2, C3, C5 for AI-use team associations, C_pool_ai versus C_pool_ai_ref on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E62_1 | main | Supplementary Table 31, panel a, col Estimate [95% CI], row Semantic proximity | OLS coefficient model: proximity_to_creativity |  |  |  |  |  |  | 118 | 0.346 | 0.346 | regression_coefficient | score |  | [0.122, 0.57] | 0.00249 | 0.00249 |  |  | p. 58 ✓ “0.346 [0.122, 0.570]; p=0.00249” | p. 5 ✓ “Across AI-use teams, semantic proximity between ﬁnal proposals and AI outputs predicted higher human-rated creativity after condition and task adjustment (b = 0.346, 95% CI [0.122, 0.570], p = 0.002, n = 118; Fig. 4; Supplementary Table 20; Supplementary Table 21; Supplementary Table 31).” |
| E62_2 | robustness | Supplementary Table 21, panel Provenance-creativity model, col Estimate, row Embedding AI proximity | Provenance-creativity model using Embedding AI proximity |  |  |  |  |  |  | 118 | 0.208 | 0.208 | regression_coefficient | score |  | [0.073, 0.343] | 0.002 | 0.002 |  |  | p. 48 ✓ “0.208 [0.073, 0.343]; p=0.00249” |  |
| E62_3 | robustness | Supplementary Table 32, panel c, col Estimate [95% CI], row Embedding AI proximity | Provenance-creativity model using Embedding AI proximity |  |  |  |  |  |  | 118 | 0.208 | 0.208 | regression_coefficient | score |  | [0.073, 0.343] | 0.00249 | 0.00249 |  |  | p. 59 ✓ “0.208 [0.073, 0.343]; p=0.00249” |  |

*Why E62_1 is the main estimate:* Main table reporting the specific semantic proximity finding quoted in text.

### E63 — In pooled over C1, C2, C3, C5 for AI-use team associations, C_pool_ai versus C_pool_ai_ref on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E63_1 | main | Supplementary Table 21, panel Provenance-creativity model, col Estimate, row TF-IDF AI proximity | Provenance-creativity model using TF-IDF AI proximity |  |  |  |  |  |  | 118 | 0.207 | 0.207 | regression_coefficient | score |  | [0.072, 0.342] | 0.003 | 0.003 |  |  | p. 48 ✓ “0.207 [0.072, 0.342]; p=0.00269” |  |
| E63_2 | supporting | Supplementary Table 32, panel c, col Estimate [95% CI], row TF-IDF AI proximity | Provenance-creativity model using TF-IDF AI proximity |  |  |  |  |  |  | 118 | 0.207 | 0.207 | regression_coefficient | score |  | [0.072, 0.342] | 0.00269 | 0.00269 |  |  | p. 59 ✓ “0.207 [0.072, 0.342]; p=0.00269” |  |

*Why E63_1 is the main estimate:* Main table comparing alternative semantic provenance models.

### E64 — In pooled over C1, C2, C3, C5 for AI-use team associations, C_pool_ai versus C_pool_ai_ref on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E64_1 | main | Supplementary Table 21, panel Provenance-creativity model, col Estimate, row Semantic uptake max | Provenance-creativity model using Semantic uptake max |  |  |  |  |  |  | 118 | 0.187 | 0.187 | regression_coefficient | score |  | [0.082, 0.293] | 0.001 | <0.001 |  |  | p. 48 ✓ “0.187 [0.082, 0.293]; p=0.000518” |  |
| E64_2 | supporting | Supplementary Table 32, panel c, col Estimate [95% CI], row Semantic uptake max | Provenance-creativity model using Semantic uptake max |  |  |  |  |  |  | 118 | 0.187 | 0.187 | regression_coefficient | score |  | [0.082, 0.293] | 0.000518 | 0.000518 |  |  | p. 59 ✓ “0.187 [0.082, 0.293]; p=0.000518” |  |

*Why E64_1 is the main estimate:* Main table comparing alternative semantic provenance models.

### E65 — In pooled over C1, C2, C3, C5 for AI-use team associations, C_pool_ai versus C_pool_ai_ref on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E65_1 | main | Supplementary Table 21, panel Provenance-creativity model, col Estimate, row Embedding AI share | Provenance-creativity model using Embedding AI share |  |  |  |  |  |  | 148 | -0.052 | -0.052 | regression_coefficient | score |  | [-0.161, 0.057] | 0.347 | 0.347 |  |  | p. 48 ✓ “-0.052 [-0.161, 0.057]; p=0.347” |  |
| E65_2 | supporting | Supplementary Table 32, panel c, col Estimate [95% CI], row Embedding AI share | Provenance-creativity model using Embedding AI share |  |  |  |  |  |  | 148 | -0.052 | -0.052 | regression_coefficient | score |  | [-0.161, 0.057] | 0.347 | 0.347 |  |  | p. 59 ✓ “-0.052 [-0.161, 0.057]; p=0.347” |  |

*Why E65_1 is the main estimate:* Main table comparing alternative semantic provenance models.

### E66 — In pooled over C1, C2, C3, C5 for AI-use team associations, C_pool_ai versus C_pool_ai_ref on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E66_1 | main | Supplementary Table 21, panel Provenance-creativity model, col Estimate, row TF-IDF AI share | Provenance-creativity model using TF-IDF AI share |  |  |  |  |  |  | 148 | -0.053 | -0.053 | regression_coefficient | score |  | [-0.155, 0.049] | 0.307 | 0.307 |  |  | p. 48 ✓ “-0.053 [-0.155, 0.049]; p=0.307” |  |
| E66_2 | supporting | Supplementary Table 32, panel c, col Estimate [95% CI], row TF-IDF AI share | Provenance-creativity model using TF-IDF AI share |  |  |  |  |  |  | 148 | -0.053 | -0.053 | regression_coefficient | score |  | [-0.155, 0.049] | 0.307 | 0.307 |  |  | p. 59 ✓ “-0.053 [-0.155, 0.049]; p=0.307” |  |

*Why E66_1 is the main estimate:* Main table comparing alternative semantic provenance models.

### E67 — In pooled over C1, C2, C3, C5 for AI-use team associations, C_pool_ai versus C_pool_ai_ref on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E67_1 | main | Supplementary Table 31, panel b, col Estimate [95% CI], row Semantic proximity | OLS coefficient model: proximity_plus_volume (joint model) |  |  |  |  |  |  | 118 | 0.415 | 0.415 | regression_coefficient | score |  | [0.177, 0.652] | 0.00063 | 0.00063 |  |  | p. 58 ✓ “0.415 [0.177, 0.652]; p=0.00063” | p. 5 ✓ “In a joint model controlling for raw AI volume—operationalized as AI-similar sentence count, AI prompt count, and AI output characters—alongside condition and task ﬁxed effects, semantic proximity remained a signiﬁcant positive predictor (b = 0.415, p < 0.001; Fig. 4; Supplementary Table 31).” |

*Why E67_1 is the main estimate:* Main table explicitly reporting the joint model finding from text.

### E68 — In pooled over C1, C2, C3, C5 for AI-use team associations, C_pool_ai versus C_pool_ai_ref on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E68_1 | main | Supplementary Table 31, panel b, col Estimate [95% CI], row AI-similar sentences | OLS coefficient model: proximity_plus_volume (joint model) |  |  |  |  |  |  | 118 | -0.182 | -0.182 | regression_coefficient | score |  | [-0.431, 0.066] | 0.15 | 0.15 |  |  | p. 58 ✓ “-0.182 [-0.431, 0.066]; p=0.15” |  |

*Why E68_1 is the main estimate:* Main table displaying the raw volume controls included in the joint model.

### E69 — In pooled over C1, C2, C3, C5 for AI-use team associations, C_pool_ai versus C_pool_ai_ref on Human-rated team creativity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E69_1 | main | Supplementary Table 31, panel b, col Estimate [95% CI], row AI prompt count | OLS coefficient model: proximity_plus_volume (joint model) - AI prompt count |  |  |  |  |  |  | 118 | 0.150 | 0.15 | regression_coefficient | score |  | [-0.337, 0.637] | 0.547 | 0.547 |  |  | p. 58 ✓ “0.150 [-0.337, 0.637]; p=0.547” |  |
| E69_2 | main | Supplementary Table 31, panel b, col Estimate [95% CI], row AI output characters | OLS coefficient model: proximity_plus_volume (joint model) - AI output characters |  |  |  |  |  |  | 118 | -0.055 | -0.055 | regression_coefficient | score |  | [-0.517, 0.407] | 0.815 | 0.815 |  |  | p. 58 ✓ “-0.055 [-0.517, 0.407]; p=0.815” |  |

*Why E69_1 is the main estimate:* One of the two volume controls included in the joint model.

### Estimands without a number

- E9: The specified exhibits report OLS timing models with a coefficient for 'Full-process increment', which tests the interaction of phases, rather than the simple C3 vs C4 contrast defined by the estimand.
- E38: Supplementary Table 22 reports a 'full-process increment' relative to the base components (Stage-1 and Stage-2 access), rather than a direct raw or conditional estimate of C3 vs C4.

### Effect estimates in the exhibits that belong to no estimand

- Supplementary Table 8, Row 'Human creativity, Stage-1 AI available': Pooled effect of being in a condition with Stage-1 AI (C1, C3, C5) on human creativity
- Supplementary Table 8, Row 'Human creativity, Full-process increment': Additional effect of having full-process AI (C3) over having only Stage-1 and Stage-2 AI
- Supplementary Table 16, Row 'Alpha diversity, Stage-1 AI available': Pooled effect of Stage-1 AI on alpha diversity
- Supplementary Table 30, Row 'Human creativity, Rated proposal count': Association between rated proposal count and human creativity after residualizing condition and task

*Pass c was asked in 3 request(s) of 20, 20, 29 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "lab_rct" (p. 22 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "team" (p. 21 ✓) |
| data_source | ["experimental_data"] (p. 1 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 444 (p. 1 ✓) |
| preregistered | "yes" (p. 21 ✓) |
| preregistration_id | "AsPredicted #275284" (p. 21 ✓) |
| also_reported_in | null |
| incentivized | "yes" (p. 24 ✓) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The study randomizes AI access timing (divergent, convergent, full-process, none) in a team product design task." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "40-minute online product-design task" |
| task_label | "thinking_creatively" (p. 21 ✓) |
| soc_major_group | "27" (p. 3 ✓) |
| task_structure | "open_ended" (p. 24 ✓) |
| task_embodiment | "remote" (p. 21 ✓) |
| task_notes | "Participants work in three-person teams on a product design task." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "three-person analytic teams" (p. 2 ✓) |
| sample_population_type | "students" (p. 22 ✓) |
| sample_expertise | "novice" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["China"] (p. 21 ✓) |
| n_arm | 29 (p. 27 ✓) |
| arm_description | "No AI access throughout the experiment." (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Divergent AI" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "three-person analytic teams" (p. 2 ✓) |
| sample_population_type | "students" (p. 22 ✓) |
| sample_expertise | "novice" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["China"] (p. 21 ✓) |
| n_arm | 30 (p. 27 ✓) |
| arm_description | "Generative AI access during the 15-minute divergent search phase only." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek V3.2" (p. 22 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| ai_use_required | "optional" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Convergent AI" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "three-person analytic teams" (p. 2 ✓) |
| sample_population_type | "students" (p. 22 ✓) |
| sample_expertise | "novice" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["China"] (p. 21 ✓) |
| n_arm | 30 (p. 27 ✓) |
| arm_description | "Generative AI access during the 15-minute convergent selection phase only." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek V3.2" (p. 22 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| ai_use_required | "optional" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Full-process AI" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "three-person analytic teams" (p. 2 ✓) |
| sample_population_type | "students" (p. 22 ✓) |
| sample_expertise | "novice" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["China"] (p. 21 ✓) |
| n_arm | 30 (p. 27 ✓) |
| arm_description | "Generative AI access throughout all three phases of the task." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek V3.2" (p. 22 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| ai_use_required | "optional" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Divergent AI + warning" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "three-person analytic teams" (p. 2 ✓) |
| sample_population_type | "students" (p. 22 ✓) |
| sample_expertise | "novice" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["China"] (p. 21 ✓) |
| n_arm | 29 (p. 27 ✓) |
| arm_description | "Generative AI access during the divergent search phase, accompanied by a mandatory warning to treat AI outputs critically." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek V3.2" (p. 22 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| ai_use_required | "optional" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "pooled over C1, C2, C3, C4, C5 for sample-wide associations" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 2 ✗) |
| task_structure | null |
| task_embodiment | null |
| task_notes | "Pooled analysis over tasks." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Baseline for all teams" |
| is_baseline | true |
| control_type | "none" (p. 6 ✓) |
| sample_population | "148 three-person analytic teams" (p. 2 ✓) |
| sample_population_type | "students" (p. 22 ✓) |
| sample_expertise | "novice" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["China"] (p. 21 ✓) |
| n_arm | 148 (p. 6 ✓) |
| arm_description | "Baseline for sample-wide associations." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "All teams" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "148 three-person analytic teams" (p. 2 ✓) |
| sample_population_type | "students" (p. 22 ✓) |
| sample_expertise | "novice" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["China"] (p. 21 ✓) |
| n_arm | 148 (p. 5 ✓) |
| arm_description | "Continuous measures across all conditions." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek V3.2" (p. 22 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| ai_use_required | "optional" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "observed_usage" (p. 2 ✗) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "pooled over C1, C2, C3, C5 for AI-use team associations" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 2 ✗) |
| task_structure | null |
| task_embodiment | null |
| task_notes | "Pooled analysis over tasks for AI-using teams." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Baseline for AI-use teams" |
| is_baseline | true |
| control_type | "none" (p. 5 ✓) |
| sample_population | "118 AI-use teams" (p. 5 ✓) |
| sample_population_type | "students" (p. 22 ✓) |
| sample_expertise | "novice" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["China"] (p. 21 ✓) |
| n_arm | 118 (p. 5 ✓) |
| arm_description | "Baseline for AI-use team associations." (p. 5 ✓) |
| arm_notes | "118 teams = 354 participants" |
| ai_model | null |
| ai_role | "none" (p. 2 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "AI-use teams" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "118 AI-use teams" (p. 5 ✓) |
| sample_population_type | "students" (p. 22 ✓) |
| sample_expertise | "novice" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["China"] (p. 21 ✓) |
| n_arm | 118 (p. 5 ✓) |
| arm_description | "Continuous measures across AI-using conditions." (p. 5 ✓) |
| arm_notes | "118 teams = 354 participants" |
| ai_model | "DeepSeek V3.2" (p. 22 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| ai_use_required | "optional" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "observed_usage" (p. 2 ✗) |

## The assembled record and its checks

3 task(s), 9 arm(s), 158 result row(s) (22 reference-arm rows, 71 marked main). Quotes found: 413/429.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Human-rated team creativity score | full sample |  | reference | ✓ | 29 | 4.35 |  |  |  |  | Supplementary Table 5, col Mean difference, row Creativity score, C1-C4 |
| T1 | T1 | C | Human-rated team creativity score | full sample |  | main | ✓ | 30 | 4.86 |  | 0.509 |  | 0.003 | Supplementary Table 5, col Mean difference, row Creativity score, C1-C4 |
| T1 | T1 | C | Human-rated team creativity score | full sample |  | main | ✓ | 30 | 4.86 |  | g=0.81 |  | 0.003 | Supplementary Table 5, col Hedges g, row Creativity score, C1-C4 |
| T1 | T1 | C | Human-rated team creativity score | full sample |  | robustness |  |  |  |  | 0.760 |  |  | Supplementary Table 13, col Estimate, row Headline robustness, C1 vs C4, Leave-one-rater-out |
| T1 | T1 | C | Human-rated team creativity score | full sample |  | robustness |  |  |  |  | 0.926 |  |  | Supplementary Table 13, col Estimate, row Headline robustness, C1 vs C4, Expert-only |
| T1 | T1 | C | Human-rated team creativity score | full sample |  | robustness |  |  |  |  | 0.507 |  | <0.001 | Supplementary Table 13, col Estimate, row Headline robustness, C1 vs C4, Mixed model |
| T1 | T1 | C | Human-rated team creativity score | full sample |  | robustness |  |  |  |  | 0.811 |  |  | Supplementary Table 13, col Estimate, row Headline robustness, C1 vs C4, Bootstrap |
| T1 | T2 | C | Human-rated team creativity score | full sample |  | main | ✓ | 30 | 4.51 |  | 0.164 |  | 0.328 | Supplementary Table 5, col Mean difference, row Creativity score, C2-C4 |
| T1 | T2 | C | Human-rated team creativity score | full sample |  | main | ✓ | 30 | 4.51 |  | g=0.25 |  | 0.328 | Supplementary Table 5, col Hedges g, row Creativity score, C2-C4 |
| T1 | T3 | C | Human-rated team creativity score | full sample |  | main | ✓ | 30 | 4.81 |  | 0.465 |  | 0.004 | Supplementary Table 5, col Mean difference, row Creativity score, C3-C4 |
| T1 | T3 | C | Human-rated team creativity score | full sample |  | main | ✓ | 30 | 4.81 |  | g=0.77 |  | 0.004 | Supplementary Table 5, col Hedges g, row Creativity score, C3-C4 |
| T1 | T3 | C | Human-rated team creativity score | full sample |  | robustness |  |  |  |  | 0.734 |  |  | Supplementary Table 13, col Estimate, row Headline robustness, C3 vs C4, Leave-one-rater-out |
| T1 | T3 | C | Human-rated team creativity score | full sample |  | robustness |  |  |  |  | 0.836 |  |  | Supplementary Table 13, col Estimate, row Headline robustness, C3 vs C4, Expert-only |
| T1 | T3 | C | Human-rated team creativity score | full sample |  | robustness |  |  |  |  | 0.453 |  | <0.001 | Supplementary Table 13, col Estimate, row Headline robustness, C3 vs C4, Mixed model |
| T1 | T3 | C | Human-rated team creativity score | full sample |  | robustness |  |  |  |  | 0.771 |  |  | Supplementary Table 13, col Estimate, row Headline robustness, C3 vs C4, Bootstrap |
| T1 | T4 | C | Human-rated team creativity score | full sample |  | main | ✓ | 29 | 4.64 |  | 0.296 |  | 0.104 | Supplementary Table 5, col Mean difference, row Creativity score, C5-C4 |
| T1 | T4 | C | Human-rated team creativity score | full sample |  | main | ✓ | 29 | 4.64 |  | g=0.43 |  | 0.104 | Supplementary Table 5, col Hedges g, row Creativity score, C5-C4 |
| T1 | T2 |  | Human-rated team creativity score | full sample |  | reference |  | 30 | 4.51 |  |  |  |  | Supplementary Table 5, col Mean difference, row Creativity score, C1-C2 |
| T1 | T1 | T2 | Human-rated team creativity score | full sample |  | supporting |  | 30 | 4.86 |  | 0.345 |  | 0.027 | Supplementary Table 5, col Mean difference, row Creativity score, C1-C2 |
| T1 | T1 | T2 | Human-rated team creativity score | full sample |  | supporting |  | 30 | 4.86 |  | g=0.58 |  | 0.027 | Supplementary Table 5, col Hedges g, row Creativity score, C1-C2 |
| T1 | T1 |  | Human-rated team creativity score | full sample |  | reference |  | 30 | 4.86 |  |  |  |  | Supplementary Table 5, col Mean difference, row Creativity score, C3-C1 |
| T1 | T3 | T1 | Human-rated team creativity score | full sample |  | supporting |  | 30 | 4.81 |  | -0.044 |  | 0.756 | Supplementary Table 5, col Mean difference, row Creativity score, C3-C1 |
| T1 | T3 | T1 | Human-rated team creativity score | full sample |  | supporting |  | 30 | 4.81 |  | g=-0.08 |  | 0.756 | Supplementary Table 5, col Hedges g, row Creativity score, C3-C1 |
| T1 | T4 | T1 | Human-rated team creativity score | full sample |  | supporting |  | 29 | 4.64 |  | -0.213 |  | 0.206 | Supplementary Table 5, col Mean difference, row Creativity score, C5-C1 |
| T1 | T4 | T1 | Human-rated team creativity score | full sample |  | supporting |  | 29 | 4.64 |  | g=-0.33 |  | 0.206 | Supplementary Table 5, col Hedges g, row Creativity score, C5-C1 |
| T1 | T4 |  | Human-rated team creativity score | full sample |  | reference |  | 29 | 4.64 |  |  |  |  | Supplementary Table 5, col Mean difference, row Creativity score, C3-C5 |
| T1 | T3 | T4 | Human-rated team creativity score | full sample |  | supporting |  | 30 | 4.81 |  | 0.169 |  | 0.297 | Supplementary Table 5, col Mean difference, row Creativity score, C3-C5 |
| T1 | T3 | T4 | Human-rated team creativity score | full sample |  | supporting |  | 30 | 4.81 |  | g=0.27 |  | 0.297 | Supplementary Table 5, col Hedges g, row Creativity score, C3-C5 |
| T1 | C |  | Quality | full sample |  | reference |  | 29 | 4.06 |  |  |  |  | Supplementary Table 6, col Mean difference, row Quality, C1-C4 |
| T1 | T1 | C | Quality | full sample |  | supporting |  | 30 | 4.59 |  | 0.522 |  | 0.004 | Supplementary Table 6, col Mean difference, row Quality, C1-C4 |
| T1 | T1 | C | Quality | full sample |  | supporting |  | 30 | 4.59 |  | g=0.77 |  | 0.004 | Supplementary Table 6, col Hedges g, row Quality, C1-C4 |
| T1 | T3 | C | Quality | full sample |  | supporting |  | 30 | 4.56 |  | 0.496 |  | 0.003 | Supplementary Table 6, col Mean difference, row Quality, C3-C4 |
| T1 | T3 | C | Quality | full sample |  | supporting |  | 30 | 4.56 |  | g=0.81 |  | 0.003 | Supplementary Table 6, col Hedges g, row Quality, C3-C4 |
| T1 | C |  | Appropriateness | full sample |  | reference |  | 29 | 4.47 |  |  |  |  | Supplementary Table 6, col Mean difference, row Appropriateness, C1-C4 |
| T1 | T1 | C | Appropriateness | full sample |  | supporting |  | 30 | 5.02 |  | 0.555 |  | <0.001 | Supplementary Table 6, col Mean difference, row Appropriateness, C1-C4 |
| T1 | T1 | C | Appropriateness | full sample |  | supporting |  | 30 | 5.02 |  | g=1.04 |  | 0.001 | Supplementary Table 6, col Hedges g, row Appropriateness, C1-C4 |
| T1 | T3 | C | Appropriateness | full sample |  | supporting |  | 30 | 4.94 |  | 0.476 |  | 0.001 | Supplementary Table 6, col Mean difference, row Appropriateness, C3-C4 |
| T1 | T3 | C | Appropriateness | full sample |  | supporting |  | 30 | 4.94 |  | g=0.88 |  | 0.001 | Supplementary Table 6, col Hedges g, row Appropriateness, C3-C4 |
| T1 | C |  | Elaboration | full sample |  | reference |  | 29 | 3.69 |  |  |  |  | Supplementary Table 6, col Mean difference, row Elaboration, C1-C4 |
| T1 | T1 | C | Elaboration | full sample |  | supporting |  | 30 | 4.56 |  | 0.871 |  | <0.001 | Supplementary Table 6, col Mean difference, row Elaboration, C1-C4 |
| T1 | T1 | C | Elaboration | full sample |  | supporting |  | 30 | 4.56 |  | g=1.35 |  | 0.001 | Supplementary Table 6, col Hedges g, row Elaboration, C1-C4 |
| T1 | T3 | C | Elaboration | full sample |  | supporting |  | 30 | 4.35 |  | 0.659 |  | <0.001 | Supplementary Table 6, col Mean difference, row Elaboration, C3-C4 |
| T1 | T3 | C | Elaboration | full sample |  | supporting |  | 30 | 4.35 |  | g=0.99 |  | 0.001 | Supplementary Table 6, col Hedges g, row Elaboration, C3-C4 |
| T1 | C |  | Text quality | full sample |  | reference |  | 29 | 3.84 |  |  |  |  | Supplementary Table 6, col Mean difference, row Text quality, C1-C4 |
| T1 | T1 | C | Text quality | full sample |  | supporting |  | 30 | 4.46 |  | 0.616 |  | <0.001 | Supplementary Table 6, col Mean difference, row Text quality, C1-C4 |
| T1 | T1 | C | Text quality | full sample |  | supporting |  | 30 | 4.46 |  | g=1.04 |  | 0.001 | Supplementary Table 6, col Hedges g, row Text quality, C1-C4 |
| T1 | T3 | C | Text quality | full sample |  | supporting |  | 30 | 4.29 |  | 0.451 |  | 0.01 | Supplementary Table 6, col Mean difference, row Text quality, C3-C4 |
| T1 | T3 | C | Text quality | full sample |  | supporting |  | 30 | 4.29 |  | g=0.68 |  | 0.01 | Supplementary Table 6, col Hedges g, row Text quality, C3-C4 |
| T1 | C |  | Originality | full sample |  | reference |  | 29 | 4.46 |  |  |  |  | Supplementary Table 6, col Mean difference, row Originality, C1-C4 |
| T1 | T1 | C | Originality | full sample |  | supporting |  | 30 | 4.88 |  | 0.422 |  | 0.03 | Supplementary Table 6, col Mean difference, row Originality, C1-C4 |
| T1 | T1 | C | Originality | full sample |  | supporting |  | 30 | 4.88 |  | g=0.58 |  | 0.03 | Supplementary Table 6, col Hedges g, row Originality, C1-C4 |
| T1 | T3 | C | Originality | full sample |  | supporting |  | 30 | 4.88 |  | 0.421 |  | 0.021 | Supplementary Table 6, col Mean difference, row Originality, C3-C4 |
| T1 | T3 | C | Originality | full sample |  | supporting |  | 30 | 4.88 |  | g=0.62 |  | 0.021 | Supplementary Table 6, col Hedges g, row Originality, C3-C4 |
| T1 | T2 | C | Quality | full sample |  | supporting |  | 30 | 4.23 |  | 0.167 |  | 0.326 | Supplementary Table 7, col Mean difference, row Quality, C2-C4 |
| T1 | T2 | C | Quality | full sample |  | supporting |  | 30 | 4.23 |  | g=0.26 |  | 0.326 | Supplementary Table 7, col Hedges g, row Quality, C2-C4 |
| T1 | T4 | C | Quality | full sample |  | main | ✓ | 29 | 4.38 |  | 0.317 |  | 0.0865 | Supplementary Table 7, col Mean difference, row Quality |
| T1 | T4 | C | Quality | full sample |  | supporting |  | 29 | 4.38 |  | g=0.45 |  | 0.0865 | Supplementary Table 7, col Hedges g, row Quality |
| T1 | T2 | C | Appropriateness | full sample |  | main | ✓ |  |  |  | 0.219 | 0.135 | 0.106 | Supplementary Table 9, col Estimate, row Appropriateness (Stage-2 AI available) |
| T1 | T2 | C | Appropriateness | full sample |  | supporting |  | 30 | 4.69 |  | 0.223 |  | 0.105 | Supplementary Table 7, col Mean difference, row Appropriateness |
| T1 | T2 | C | Appropriateness | full sample |  | robustness |  | 30 | 4.69 |  | g=0.43 |  | 0.105 | Supplementary Table 7, col Hedges g, row Appropriateness |
| T1 | T4 | C | Appropriateness | full sample |  | main | ✓ | 29 | 4.7 |  | 0.227 |  | 0.148 | Supplementary Table 7, col Mean difference, row Appropriateness |
| T1 | T4 | C | Appropriateness | full sample |  | supporting |  | 29 | 4.7 |  | g=0.38 |  | 0.148 | Supplementary Table 7, col Hedges g, row Appropriateness |
| T1 | T2 | C | Elaboration | full sample |  | main | ✓ |  |  |  | 0.377 | 0.176 | 0.0318 | Supplementary Table 9, col Estimate, row Elaboration (Stage-2 AI available) |
| T1 | T2 | C | Elaboration | full sample |  | supporting |  | 30 | 4.07 |  | 0.382 |  | 0.0305 | Supplementary Table 7, col Mean difference, row Elaboration |
| T1 | T2 | C | Elaboration | full sample |  | robustness |  | 30 | 4.07 |  | g=0.57 |  | 0.0305 | Supplementary Table 7, col Hedges g, row Elaboration |
| T1 | T4 | C | Elaboration | full sample |  | main | ✓ | 29 | 4.11 |  | 0.417 |  | 0.0184 | Supplementary Table 7, col Mean difference, row Elaboration |
| T1 | T4 | C | Elaboration | full sample |  | supporting |  | 29 | 4.11 |  | g=0.63 |  | 0.0184 | Supplementary Table 7, col Hedges g, row Elaboration |
| T1 | T2 | C | Text quality | full sample |  | main | ✓ |  |  |  | 0.120 | 0.141 | 0.396 | Supplementary Table 9, col Estimate, row Text quality (Stage-2 AI available) |
| T1 | T2 | C | Text quality | full sample |  | supporting |  | 30 | 3.97 |  | 0.122 |  | 0.386 | Supplementary Table 7, col Mean difference, row Text quality |
| T1 | T2 | C | Text quality | full sample |  | robustness |  | 30 | 3.97 |  | g=0.22 |  | 0.386 | Supplementary Table 7, col Hedges g, row Text quality |
| T1 | T4 | C | Text quality | full sample |  | main | ✓ | 29 | 4.22 |  | 0.375 |  | 0.0161 | Supplementary Table 7, col Mean difference, row Text quality |
| T1 | T4 | C | Text quality | full sample |  | supporting |  | 29 | 4.22 |  | g=0.64 |  | 0.0161 | Supplementary Table 7, col Hedges g, row Text quality |
| T1 | T2 | C | Originality | full sample |  | main | ✓ |  |  |  | 0.093 | 0.193 | 0.631 | Supplementary Table 9, col Estimate, row Originality (Stage-2 AI available) |
| T1 | T2 | C | Originality | full sample |  | supporting |  | 30 | 4.57 |  | 0.104 |  | 0.59 | Supplementary Table 7, col Mean difference, row Originality |
| T1 | T2 | C | Originality | full sample |  | robustness |  | 30 | 4.57 |  | g=0.14 |  | 0.59 | Supplementary Table 7, col Hedges g, row Originality |
| T1 | T4 | C | Originality | full sample |  | main | ✓ | 29 | 4.76 |  | 0.300 |  | 0.145 | Supplementary Table 7, col Mean difference, row Originality |
| T1 | T4 | C | Originality | full sample |  | supporting |  | 29 | 4.76 |  | g=0.38 |  | 0.145 | Supplementary Table 7, col Hedges g, row Originality |
| T1 | C |  | Alpha diversity | full sample |  | reference | ✓ |  | 0.916 | 0.038 |  |  |  | Supplementary Table 16, col Estimate, row Alpha diversity (Stage-1 AI available) |
| T1 | T1 | C | Alpha diversity | full sample |  | main | ✓ |  | 0.95 | 0.019 | 0.033 | 0.008 | 3.6e-05 | Supplementary Table 16, col Estimate, row Alpha diversity (Stage-1 AI available) |
| T1 | T2 | C | Alpha diversity | full sample |  | main | ✓ |  | 0.948 | 0.026 | 0.032 | 0.009 | 0.00027 | Supplementary Table 16, col Estimate, row Alpha diversity (Stage-2 AI available) |
| T1 | C |  | Stage-1 chat characters | full sample |  | reference | ✓ |  | 602.828 | 198.707 |  |  |  | Supplementary Table 16, col Estimate, row Stage-1 chat characters (Stage-1 AI available) |
| T1 | T1 | C | Stage-1 chat characters | full sample |  | main | ✓ |  | 1619.067 | 1202.227 | 1022.171 | 227.392 | 7e-06 | Supplementary Table 16, col Estimate, row Stage-1 chat characters (Stage-1 AI available) |
| T1 | T2 | C | Stage-1 chat characters | full sample |  | main | ✓ |  | 577.867 | 324.839 | -21.480 | 75.645 | 0.776 | Supplementary Table 16, col Estimate, row Stage-1 chat characters (Stage-2 AI available) |
| T1 | C |  | Rated proposal count | full sample |  | reference | ✓ |  | 2.103 | 1.263 |  |  |  | Supplementary Table 16, col Estimate, row Proposal count (Stage-1 AI available) |
| T1 | T1 | C | Rated proposal count | full sample |  | main | ✓ |  | 2.867 | 1.925 | 0.742 | 0.426 | 0.0812 | Supplementary Table 16, col Estimate, row Proposal count (Stage-1 AI available) |
| T1 | T2 | C | Rated proposal count | full sample |  | main | ✓ |  | 3.633 | 2.58 | 1.526 | 0.542 | 0.00484 | Supplementary Table 16, col Estimate, row Proposal count (Stage-2 AI available) |
| T1 | C |  | AI-rated creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 22, col Estimate, row AI-rated creativity (Stage-1 AI available) |
| T1 | T1 | C | AI-rated creativity | full sample |  | main | ✓ |  |  |  | 0.528 | 0.122 | 1.5e-05 | Supplementary Table 22, col Estimate, row AI-rated creativity (Stage-1 AI available) |
| T1 | T2 | C | AI-rated creativity | full sample |  | main | ✓ |  |  |  | 0.491 | 0.132 | 0.000204 | Supplementary Table 22, col Estimate, row AI-rated creativity (Stage-2 AI available) |
| T1 | T1 |  | AI-rated creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 22, col Estimate, row AI-rated creativity (Warning increment) |
| T1 | T4 | T1 | AI-rated creativity | full sample |  | main | ✓ |  |  |  | -0.186 | 0.127 | 0.142 | Supplementary Table 22, col Estimate, row AI-rated creativity (Warning increment) |
| T1 | T1 |  | Semantic proximity to AI outputs | full sample |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 31, panel c, col Estimate [95% CI], row Human creativity or AI-human leniency (C5 minus C1) |
| T1 | T4 | T1 | Semantic proximity to AI outputs | full sample |  | main | ✓ |  |  |  | -0.064 |  | 0.00539 | Supplementary Table 31, panel c, col Estimate [95% CI], row Human creativity or AI-human leniency (C5 minus C1) |
| T1 | T4 | T1 | Semantic proximity to AI outputs | full sample |  | supporting |  |  |  |  | -0.064 | 0.023 | 0.00452 | Supplementary Table 22, col Estimate, row Semantic proximity to AI (Warning increment) |
| T1 | C |  | AI-human z-score divergence | full sample |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 26, col Estimate, row C1 minus C4 |
| T1 | T1 | C | AI-human z-score divergence | full sample |  | main | ✓ |  |  |  | 0.192 |  | 0.573 | Supplementary Table 26, col Estimate, row C1 minus C4 |
| T1 | T1 | C | AI-human z-score divergence | full sample |  | supporting |  |  |  |  | 0.192 |  | 0.573 | Supplementary Table 34, panel d-e, col Estimate [95% CI], row C1 minus C4 |
| T1 | T2 | C | AI-human z-score divergence | full sample |  | main | ✓ |  |  |  | 0.668 |  | 0.058 | Supplementary Table 26, col Estimate, row C2 minus C4 |
| T1 | T2 | C | AI-human z-score divergence | full sample |  | supporting |  |  |  |  | 0.668 |  | 0.058 | Supplementary Table 34, panel d-e, col Estimate [95% CI], row C2 minus C4 |
| T1 | T3 | C | AI-human z-score divergence | full sample |  | main | ✓ |  |  |  | 0.799 |  | 0.016 | Supplementary Table 26, col Estimate, row C3 minus C4 |
| T1 | T3 | C | AI-human z-score divergence | full sample |  | supporting |  |  |  |  | 0.799 |  | 0.016 | Supplementary Table 34, panel d-e, col Estimate [95% CI], row C3 minus C4 |
| T1 | T4 | C | AI-human z-score divergence | full sample |  | main | ✓ |  |  |  | 0.154 |  | 0.667 | Supplementary Table 26, col Estimate, row C5 minus C4 |
| T1 | T4 | C | AI-human z-score divergence | full sample |  | supporting |  |  |  |  | 0.154 |  | 0.667 | Supplementary Table 34, panel d-e, col Estimate [95% CI], row C5 minus C4 |
| T1 | C |  | Human-rated team creativity score | Task 1: Backpack + pet |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 14, panel Task-speciﬁc contrasts, col Estimate, row C1-C4 |
| T1 | T1 | C | Human-rated team creativity score | Task 1: Backpack + pet |  | main | ✓ |  |  |  | 1.113 |  | 0.016 | Supplementary Table 14, panel Task-speciﬁc contrasts, col Estimate, row C1-C4 |
| T1 | T1 | C | Human-rated team creativity score | Task 1: Backpack + pet |  | supporting |  |  |  |  | 0.589 |  | 0.016 | Supplementary Table 28, panel c, col Estimate [95% CI], row C1_vs_C4 |
| T1 | T3 | C | Human-rated team creativity score | Task 1: Backpack + pet |  | main | ✓ |  |  |  | 1.282 |  | 0.008 | Supplementary Table 14, panel Task-speciﬁc contrasts, col Estimate, row C3-C4 |
| T1 | T3 | C | Human-rated team creativity score | Task 1: Backpack + pet |  | supporting |  |  |  |  | 0.646 |  | 0.008 | Supplementary Table 28, panel c, col Estimate [95% CI], row C3_vs_C4 |
| T1 | C |  | Human-rated team creativity score | Task 2: Fridge + calendar |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 14, panel Task-speciﬁc contrasts, col Estimate, row C1-C4 |
| T1 | T1 | C | Human-rated team creativity score | Task 2: Fridge + calendar |  | main | ✓ |  |  |  | 0.403 |  | 0.374 | Supplementary Table 14, panel Task-speciﬁc contrasts, col Estimate, row C1-C4 |
| T1 | T1 | C | Human-rated team creativity score | Task 2: Fridge + calendar |  | supporting |  |  |  |  | 0.278 |  | 0.374 | Supplementary Table 28, panel c, col Estimate [95% CI], row C1_vs_C4 |
| T1 | T3 | C | Human-rated team creativity score | Task 2: Fridge + calendar |  | main | ✓ |  |  |  | 0.217 |  | 0.629 | Supplementary Table 14, panel Task-speciﬁc contrasts, col Estimate, row C3-C4 |
| T1 | T3 | C | Human-rated team creativity score | Task 2: Fridge + calendar |  | supporting |  |  |  |  | 0.151 |  | 0.629 | Supplementary Table 28, panel c, col Estimate [95% CI], row C3_vs_C4 |
| T1 | C |  | Human-rated team creativity score | Task 3: Shoes + map |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 14, panel Task-speciﬁc contrasts, col Estimate, row C1-C4 |
| T1 | T1 | C | Human-rated team creativity score | Task 3: Shoes + map |  | main | ✓ |  |  |  | 1.022 |  | 0.031 | Supplementary Table 14, panel Task-speciﬁc contrasts, col Estimate, row C1-C4 |
| T1 | T1 | C | Human-rated team creativity score | Task 3: Shoes + map |  | supporting |  |  |  |  | 0.587 |  | 0.032 | Supplementary Table 28, panel c, col Estimate [95% CI], row C1_vs_C4 |
| T1 | T3 | C | Human-rated team creativity score | Task 3: Shoes + map |  | main | ✓ |  |  |  | 1.069 |  | 0.024 | Supplementary Table 14, panel Task-speciﬁc contrasts, col Estimate, row C3-C4 |
| T1 | T3 | C | Human-rated team creativity score | Task 3: Shoes + map |  | supporting |  |  |  |  | 0.543 |  | 0.024 | Supplementary Table 28, panel c, col Estimate [95% CI], row C3_vs_C4 |
| T1 | T1 | C | Human-rated team creativity score | full sample |  | main | ✓ |  |  |  | 0.134 |  |  | Supplementary Table 17, panel candidate_mechanism_paths, col Indirect, row stage1_alpha |
| T1 | T1 | C | Human-rated team creativity score | full sample |  | supporting |  |  |  |  | 0.134 |  |  | Supplementary Table 33, panel c, col Estimate [95% CI], row Alpha diversity |
| T1 | T1 | C | Human-rated team creativity score | full sample |  | main | ✓ |  |  |  | 0.105 |  |  | Supplementary Table 17, panel candidate_mechanism_paths, col Indirect, row stage1_chat |
| T1 | T1 | C | Human-rated team creativity score | full sample |  | supporting |  |  |  |  | 0.105 |  |  | Supplementary Table 33, panel c, col Estimate [95% CI], row Stage-1 chat text |
| T1 | T2 | C | Human-rated team creativity score | full sample |  | main | ✓ |  |  |  | -0.252 |  |  | Supplementary Table 17, panel candidate_mechanism_paths, col Indirect, row stage2_quantity |
| T1 | T2 | C | Human-rated team creativity score | full sample |  | supporting |  |  |  |  | -0.252 |  |  | Supplementary Table 33, panel c, col Estimate [95% CI], row Rated proposal count |
| T1 | T1 | C | Human-rated team creativity score | full sample |  | main | ✓ |  |  |  | -0.008 |  |  | Supplementary Table 18, panel null_total_interaction_paths, col Indirect, row stage1_total_messages |
| T1 | T1 | C | Human-rated team creativity score | full sample |  | supporting |  |  |  |  | -0.008 |  |  | Supplementary Table 33, panel d, col Estimate [95% CI], row Stage-1 AI -> total messages |
| T1 | T2 | C | Human-rated team creativity score | full sample |  | main | ✓ |  |  |  | -0.007 |  |  | Supplementary Table 18, panel null_total_interaction_paths, col Indirect, row stage2_total_messages |
| T1 | T2 | C | Human-rated team creativity score | full sample |  | supporting |  |  |  |  | -0.007 |  |  | Supplementary Table 33, panel d, col Estimate [95% CI], row Stage-2 AI -> total messages |
| T1 | T1 | C | Human-rated team creativity score | full sample |  | main | ✓ |  |  |  | 0.060 |  |  | Supplementary Table 18, panel null_total_interaction_paths, col Indirect, row stage1_total_chars |
| T1 | T1 | C | Human-rated team creativity score | full sample |  | supporting |  |  |  |  | 0.060 |  |  | Supplementary Table 33, panel d, col Estimate [95% CI], row Stage-1 AI -> total chars |
| T1 | T2 | C | Human-rated team creativity score | full sample |  | main | ✓ |  |  |  | 0.053 |  |  | Supplementary Table 18, panel null_total_interaction_paths, col Indirect, row stage2_total_chars |
| T1 | T2 | C | Human-rated team creativity score | full sample |  | supporting |  |  |  |  | 0.053 |  |  | Supplementary Table 33, panel d, col Estimate [95% CI], row Stage-2 AI -> total chars |
| T1 | T1 | C | Human-rated team creativity score | full sample |  | main | ✓ |  |  |  | 0.080 |  |  | Supplementary Table 18, panel null_total_interaction_paths, col Indirect, row stage1_llm_calls |
| T1 | T1 | C | Human-rated team creativity score | full sample |  | supporting |  |  |  |  | 0.080 |  |  | Supplementary Table 33, panel d, col Estimate [95% CI], row Stage-1 AI -> LLM calls |
| T1 | T2 | C | Human-rated team creativity score | full sample |  | main | ✓ |  |  |  | 0.068 |  |  | Supplementary Table 18, panel null_total_interaction_paths, col Indirect, row stage2_llm_calls |
| T1 | T2 | C | Human-rated team creativity score | full sample |  | supporting |  |  |  |  | 0.068 |  |  | Supplementary Table 33, panel d, col Estimate [95% CI], row Stage-2 AI -> LLM calls |
| T2 | C2 |  | Human-rated team creativity score | full sample |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 30, panel d, col Estimate [95% CI], row Rated proposal count |
| T2 | T5 | C2 | Human-rated team creativity score | full sample |  | main | ✓ |  |  |  | -0.165 |  | 0.0 | Supplementary Table 30, panel d, col Estimate [95% CI], row Rated proposal count |
| T2 | C2 |  | AI-human z-score divergence | full sample |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 26, panel AI-human divergence model, col Estimate, row Rated proposal count |
| T2 | T5 | C2 | AI-human z-score divergence | full sample |  | main | ✓ |  |  |  | 0.200 |  | 1.1e-05 | Supplementary Table 26, panel AI-human divergence model, col Estimate, row Rated proposal count |
| T2 | T5 | C2 | AI-human z-score divergence | full sample |  | supporting |  |  |  |  | 0.200 |  | 1.1e-05 | Supplementary Table 31, panel d, col Estimate [95% CI], row Rated proposal count |
| T2 | T5 | C2 | AI-human z-score divergence | full sample |  | supporting |  |  |  |  | 0.200 |  | 1.1e-05 | Supplementary Table 34, panel d-e, col Estimate [95% CI], row Rated proposal count |
| T3 | C3 |  | Human-rated team creativity score | full sample |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 31, panel a, col Estimate [95% CI], row Semantic proximity |
| T3 | T6 | C3 | Human-rated team creativity score | full sample |  | main | ✓ |  |  |  | 0.346 |  | 0.00249 | Supplementary Table 31, panel a, col Estimate [95% CI], row Semantic proximity |
| T3 | T6 | C3 | Human-rated team creativity score | full sample |  | robustness |  |  |  |  | 0.208 |  | 0.002 | Supplementary Table 21, panel Provenance-creativity model, col Estimate, row Embedding AI proximity |
| T3 | T6 | C3 | Human-rated team creativity score | full sample |  | robustness |  |  |  |  | 0.208 |  | 0.00249 | Supplementary Table 32, panel c, col Estimate [95% CI], row Embedding AI proximity |
| T3 | T6 | C3 | Human-rated team creativity score | full sample |  | main | ✓ |  |  |  | 0.207 |  | 0.003 | Supplementary Table 21, panel Provenance-creativity model, col Estimate, row TF-IDF AI proximity |
| T3 | T6 | C3 | Human-rated team creativity score | full sample |  | supporting |  |  |  |  | 0.207 |  | 0.00269 | Supplementary Table 32, panel c, col Estimate [95% CI], row TF-IDF AI proximity |
| T3 | T6 | C3 | Human-rated team creativity score | full sample |  | main | ✓ |  |  |  | 0.187 |  | <0.001 | Supplementary Table 21, panel Provenance-creativity model, col Estimate, row Semantic uptake max |
| T3 | T6 | C3 | Human-rated team creativity score | full sample |  | supporting |  |  |  |  | 0.187 |  | 0.000518 | Supplementary Table 32, panel c, col Estimate [95% CI], row Semantic uptake max |
| T3 | T6 | C3 | Human-rated team creativity score | full sample |  | main | ✓ |  |  |  | -0.052 |  | 0.347 | Supplementary Table 21, panel Provenance-creativity model, col Estimate, row Embedding AI share |
| T3 | T6 | C3 | Human-rated team creativity score | full sample |  | supporting |  |  |  |  | -0.052 |  | 0.347 | Supplementary Table 32, panel c, col Estimate [95% CI], row Embedding AI share |
| T3 | T6 | C3 | Human-rated team creativity score | full sample |  | main | ✓ |  |  |  | -0.053 |  | 0.307 | Supplementary Table 21, panel Provenance-creativity model, col Estimate, row TF-IDF AI share |
| T3 | T6 | C3 | Human-rated team creativity score | full sample |  | supporting |  |  |  |  | -0.053 |  | 0.307 | Supplementary Table 32, panel c, col Estimate [95% CI], row TF-IDF AI share |
| T3 | T6 | C3 | Human-rated team creativity score | full sample |  | main | ✓ |  |  |  | 0.415 |  | 0.00063 | Supplementary Table 31, panel b, col Estimate [95% CI], row Semantic proximity |
| T3 | T6 | C3 | Human-rated team creativity score | full sample |  | main | ✓ |  |  |  | -0.182 |  | 0.15 | Supplementary Table 31, panel b, col Estimate [95% CI], row AI-similar sentences |
| T3 | T6 | C3 | Human-rated team creativity score | full sample |  | main | ✓ |  |  |  | 0.150 |  | 0.547 | Supplementary Table 31, panel b, col Estimate [95% CI], row AI prompt count |
| T3 | T6 | C3 | Human-rated team creativity score | full sample |  | main | ✓ |  |  |  | -0.055 |  | 0.815 | Supplementary Table 31, panel b, col Estimate [95% CI], row AI output characters |

### Checks: 157 failing, 627 warnings

- **fail** `tasks[1].soc_major_group` quote_not_found: quote not found in the PDF text (p. 2): "estimate the association between proposal quantity, creativity, and AI leniency across the entire sample"
- **fail** `tasks[1].knowledge_education` quote_not_found: quote not found in the PDF text (p. 2): "estimate the association between proposal quantity, creativity, and AI leniency across the entire sample"
- **fail** `tasks[1].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 2): "estimate the association between proposal quantity, creativity, and AI leniency across the entire sample"
- **fail** `tasks[1].interdependence` quote_not_found: quote not found in the PDF text (p. 2): "estimate the association between proposal quantity, creativity, and AI leniency across the entire sample"
- **fail** `tasks[1].resources_context` quote_not_found: quote not found in the PDF text (p. 2): "estimate the association between proposal quantity, creativity, and AI leniency across the entire sample"
- **fail** `tasks[1].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 2): "estimate the association between proposal quantity, creativity, and AI leniency across the entire sample"
- **fail** `tasks[1].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 2): "estimate the association between proposal quantity, creativity, and AI leniency across the entire sample"
- **fail** `tasks[2].soc_major_group` quote_not_found: quote not found in the PDF text (p. 2): "estimate the association between semantic provenance measures and creativity among teams that had AI access"
- **fail** `tasks[2].knowledge_education` quote_not_found: quote not found in the PDF text (p. 2): "estimate the association between semantic provenance measures and creativity among teams that had AI access"
- **fail** `tasks[2].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 2): "estimate the association between semantic provenance measures and creativity among teams that had AI access"
- **fail** `tasks[2].interdependence` quote_not_found: quote not found in the PDF text (p. 2): "estimate the association between semantic provenance measures and creativity among teams that had AI access"
- **fail** `tasks[2].resources_context` quote_not_found: quote not found in the PDF text (p. 2): "estimate the association between semantic provenance measures and creativity among teams that had AI access"
- **fail** `tasks[2].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 2): "estimate the association between semantic provenance measures and creativity among teams that had AI access"
- **fail** `tasks[2].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 2): "estimate the association between semantic provenance measures and creativity among teams that had AI access"
- **fail** `tasks[0].results[99].stats` quote_not_found: quote not found in the PDF text (p. 53): "0.799 [0.148, 1.449]; p=0.0161 | C3 divergence adjusted: b=+0.80, p = 0.02"
- **fail** `tasks[0].results[99].effect` quote_not_found: quote not found in the PDF text (p. 53): "0.799 [0.148, 1.449]; p=0.0161 | C3 divergence adjusted: b=+0.80, p = 0.02"
- **fail** `tasks[1].arms[0].n_arm` number_not_in_quote: n_arm = 148 does not appear in its quote
- **fail** `tasks[1].arms[1].n_arm` number_not_in_quote: n_arm = 148 does not appear in its quote
- **fail** `tasks[0].results[2].stats:mean` number_not_in_quote: mean = 4.86 does not appear in its quote
- **fail** `tasks[0].results[8].stats:mean` number_not_in_quote: mean = 4.51 does not appear in its quote
- **fail** `tasks[0].results[10].stats:mean` number_not_in_quote: mean = 4.81 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = 4.64 does not appear in its quote
- **fail** `tasks[0].results[19].stats:mean` number_not_in_quote: mean = 4.86 does not appear in its quote
- **fail** `tasks[0].results[22].stats:mean` number_not_in_quote: mean = 4.81 does not appear in its quote
- **fail** `tasks[0].results[24].stats:mean` number_not_in_quote: mean = 4.64 does not appear in its quote
- **fail** `tasks[0].results[27].stats:mean` number_not_in_quote: mean = 4.81 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 4.59 does not appear in its quote
- **fail** `tasks[0].results[32].stats:mean` number_not_in_quote: mean = 4.56 does not appear in its quote
- **fail** `tasks[0].results[35].stats:mean` number_not_in_quote: mean = 5.02 does not appear in its quote
- **fail** `tasks[0].results[37].stats:mean` number_not_in_quote: mean = 4.94 does not appear in its quote
- **fail** `tasks[0].results[40].stats:mean` number_not_in_quote: mean = 4.56 does not appear in its quote
- **fail** `tasks[0].results[42].stats:mean` number_not_in_quote: mean = 4.35 does not appear in its quote
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = 4.46 does not appear in its quote
- **fail** `tasks[0].results[47].stats:mean` number_not_in_quote: mean = 4.29 does not appear in its quote
- **fail** `tasks[0].results[50].stats:mean` number_not_in_quote: mean = 4.88 does not appear in its quote
- **fail** `tasks[0].results[52].stats:mean` number_not_in_quote: mean = 4.88 does not appear in its quote
- **fail** `tasks[0].results[54].stats:mean` number_not_in_quote: mean = 4.23 does not appear in its quote
- **fail** `tasks[0].results[77].stats:mean` number_not_in_quote: mean = 0.916 does not appear in its quote
- **fail** `tasks[0].results[77].stats:sd` number_not_in_quote: sd = 0.038 does not appear in its quote
- **fail** `tasks[0].results[78].stats:sd` number_not_in_quote: sd = 0.019 does not appear in its quote
- **fail** `tasks[0].results[79].stats:mean` number_not_in_quote: mean = 0.948 does not appear in its quote
- **fail** `tasks[0].results[79].stats:sd` number_not_in_quote: sd = 0.026 does not appear in its quote
- **fail** `tasks[0].results[80].stats:mean` number_not_in_quote: mean = 602.828 does not appear in its quote
- **fail** `tasks[0].results[80].stats:sd` number_not_in_quote: sd = 198.707 does not appear in its quote
- **fail** `tasks[0].results[81].stats:mean` number_not_in_quote: mean = 1619.067 does not appear in its quote
- **fail** `tasks[0].results[81].stats:sd` number_not_in_quote: sd = 1202.227 does not appear in its quote
- **fail** `tasks[0].results[82].stats:mean` number_not_in_quote: mean = 577.867 does not appear in its quote
- **fail** `tasks[0].results[82].stats:sd` number_not_in_quote: sd = 324.839 does not appear in its quote
- **fail** `tasks[0].results[83].stats:mean` number_not_in_quote: mean = 2.103 does not appear in its quote
- **fail** `tasks[0].results[83].stats:sd` number_not_in_quote: sd = 1.263 does not appear in its quote
- **fail** `tasks[0].results[84].stats:mean` number_not_in_quote: mean = 2.867 does not appear in its quote
- **fail** `tasks[0].results[84].stats:sd` number_not_in_quote: sd = 1.925 does not appear in its quote
- **fail** `tasks[0].results[85].stats:mean` number_not_in_quote: mean = 3.633 does not appear in its quote
- **fail** `tasks[0].results[85].stats:sd` number_not_in_quote: sd = 2.58 does not appear in its quote
- **fail** `tasks[0].results[98].effect:p_value` number_not_in_quote: p_value = 0.058 does not appear in its quote
- **fail** `tasks[0].results[100].effect:p_value` number_not_in_quote: p_value = 0.016 does not appear in its quote
- **fail** `tasks[0].results[105].effect:p_value` number_not_in_quote: p_value = 0.016 does not appear in its quote
- **fail** `tasks[0].results[117].effect:p_value` number_not_in_quote: p_value = 0.024 does not appear in its quote
- **fail** `tasks[0].results[2]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[8]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[10]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[16]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[118]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[120]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[122]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[124]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[126]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[128]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[130]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[132]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[134]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[4]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[6]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[8]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[10]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[12]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[13]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[14]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[15]` duplicate_main: a second main row for the same estimand
- **fail** `estimates[E1_4]` source_cell_mismatch: effect 0.926 is not printed in the cited cell “0.760” (Supplementary Table 13, row “Headline robustness”, column “Estimate”)
- **fail** `estimates[E1_5]` source_cell_mismatch: effect 0.507 is not printed in the cited cell “0.760” (Supplementary Table 13, row “Headline robustness”, column “Estimate”)
- **fail** `estimates[E1_6]` source_cell_mismatch: effect 0.811 is not printed in the cited cell “0.760” (Supplementary Table 13, row “Headline robustness”, column “Estimate”)
- **fail** `estimates[E2_1]` source_cell_mismatch: effect 0.164 is not printed in the cited cell “0.509” (Supplementary Table 5, row “Creativity score”, column “Mean difference”)
- **fail** `estimates[E2_2]` source_cell_mismatch: effect 0.25 is not printed in the cited cell “g=0.81” (Supplementary Table 5, row “Creativity score”, column “Hedges g”)
- **fail** `estimates[E3_1]` source_cell_mismatch: effect 0.465 is not printed in the cited cell “0.509” (Supplementary Table 5, row “Creativity score”, column “Mean difference”)
- **fail** `estimates[E3_2]` source_cell_mismatch: effect 0.77 is not printed in the cited cell “g=0.81” (Supplementary Table 5, row “Creativity score”, column “Hedges g”)
- **fail** `estimates[E3_3]` source_cell_mismatch: effect 0.734 is not printed in the cited cell “0.760” (Supplementary Table 13, row “Headline robustness”, column “Estimate”)
- **fail** `estimates[E3_4]` source_cell_mismatch: effect 0.836 is not printed in the cited cell “0.760” (Supplementary Table 13, row “Headline robustness”, column “Estimate”)
- **fail** `estimates[E3_5]` source_cell_mismatch: effect 0.453 is not printed in the cited cell “0.760” (Supplementary Table 13, row “Headline robustness”, column “Estimate”)
- **fail** `estimates[E3_6]` source_cell_mismatch: effect 0.771 is not printed in the cited cell “0.760” (Supplementary Table 13, row “Headline robustness”, column “Estimate”)
- **fail** `estimates[E4_1]` source_cell_mismatch: effect 0.296 is not printed in the cited cell “0.509” (Supplementary Table 5, row “Creativity score”, column “Mean difference”)
- **fail** `estimates[E4_2]` source_cell_mismatch: effect 0.43 is not printed in the cited cell “g=0.81” (Supplementary Table 5, row “Creativity score”, column “Hedges g”)
- **fail** `estimates[E5_1]` source_cell_mismatch: effect 0.345 is not printed in the cited cell “0.509” (Supplementary Table 5, row “Creativity score”, column “Mean difference”)
- **fail** `estimates[E5_2]` source_cell_mismatch: effect 0.58 is not printed in the cited cell “g=0.81” (Supplementary Table 5, row “Creativity score”, column “Hedges g”)
- **fail** `estimates[E6_1]` source_cell_mismatch: effect -0.044 is not printed in the cited cell “0.509” (Supplementary Table 5, row “Creativity score”, column “Mean difference”)
- **fail** `estimates[E6_2]` source_cell_mismatch: effect -0.08 is not printed in the cited cell “g=0.81” (Supplementary Table 5, row “Creativity score”, column “Hedges g”)
- **fail** `estimates[E7_1]` source_cell_mismatch: effect -0.213 is not printed in the cited cell “0.509” (Supplementary Table 5, row “Creativity score”, column “Mean difference”)
- **fail** `estimates[E7_2]` source_cell_mismatch: effect -0.33 is not printed in the cited cell “g=0.81” (Supplementary Table 5, row “Creativity score”, column “Hedges g”)
- **fail** `estimates[E8_1]` source_cell_mismatch: effect 0.169 is not printed in the cited cell “0.509” (Supplementary Table 5, row “Creativity score”, column “Mean difference”)
- **fail** `estimates[E8_2]` source_cell_mismatch: effect 0.27 is not printed in the cited cell “g=0.81” (Supplementary Table 5, row “Creativity score”, column “Hedges g”)
- **fail** `estimates[E11_1]` source_cell_mismatch: effect 0.496 is not printed in the cited cell “0.522” (Supplementary Table 6, row “Quality”, column “Mean difference”)
- **fail** `estimates[E11_2]` source_cell_mismatch: effect 0.81 is not printed in the cited cell “g=0.77” (Supplementary Table 6, row “Quality”, column “Hedges g”)
- **fail** `estimates[E13_1]` source_cell_mismatch: effect 0.476 is not printed in the cited cell “0.555” (Supplementary Table 6, row “Appropriateness”, column “Mean difference”)
- **fail** `estimates[E13_2]` source_cell_mismatch: effect 0.88 is not printed in the cited cell “g=1.04” (Supplementary Table 6, row “Appropriateness”, column “Hedges g”)
- **fail** `estimates[E15_1]` source_cell_mismatch: effect 0.659 is not printed in the cited cell “0.871” (Supplementary Table 6, row “Elaboration”, column “Mean difference”)
- **fail** `estimates[E15_2]` source_cell_mismatch: effect 0.99 is not printed in the cited cell “g=1.35” (Supplementary Table 6, row “Elaboration”, column “Hedges g”)
- **fail** `estimates[E16_1]` source_cell_mismatch: effect 0.616 is not printed in the cited cell “0.522” (Supplementary Table 6, row “Quality”, column “Mean difference”)
- **fail** `estimates[E16_2]` source_cell_mismatch: effect 1.04 is not printed in the cited cell “g=0.77” (Supplementary Table 6, row “Quality”, column “Hedges g”)
- **fail** `estimates[E17_1]` source_cell_mismatch: effect 0.451 is not printed in the cited cell “0.522” (Supplementary Table 6, row “Quality”, column “Mean difference”)
- **fail** `estimates[E17_2]` source_cell_mismatch: effect 0.68 is not printed in the cited cell “g=0.77” (Supplementary Table 6, row “Quality”, column “Hedges g”)
- **fail** `estimates[E19_1]` source_cell_mismatch: effect 0.421 is not printed in the cited cell “0.422” (Supplementary Table 6, row “Originality”, column “Mean difference”)
- **fail** `estimates[E19_2]` source_cell_mismatch: effect 0.62 is not printed in the cited cell “g=0.58” (Supplementary Table 6, row “Originality”, column “Hedges g”)
- **fail** `estimates[E21_ST7_MD]` source_cell_mismatch: effect 0.317 is not printed in the cited cell “0.167” (Supplementary Table 7, row “Quality”, column “Mean difference”)
- **fail** `estimates[E21_ST7_g]` source_cell_mismatch: effect 0.45 is not printed in the cited cell “g=0.26” (Supplementary Table 7, row “Quality”, column “Hedges g”)
- **fail** `estimates[E22_ST9]` source_cell_mismatch: effect 0.219 is not printed in the cited cell “0.549” (Supplementary Table 9, row “Appropriateness”, column “Estimate”)
- **fail** `estimates[E23_ST7_MD]` source_cell_mismatch: effect 0.227 is not printed in the cited cell “0.223” (Supplementary Table 7, row “Appropriateness”, column “Mean difference”)
- **fail** `estimates[E23_ST7_g]` source_cell_mismatch: effect 0.38 is not printed in the cited cell “g=0.43” (Supplementary Table 7, row “Appropriateness”, column “Hedges g”)
- **fail** `estimates[E24_ST9]` source_cell_mismatch: effect 0.377 is not printed in the cited cell “0.859” (Supplementary Table 9, row “Elaboration”, column “Estimate”)
- **fail** `estimates[E25_ST7_MD]` source_cell_mismatch: effect 0.417 is not printed in the cited cell “0.382” (Supplementary Table 7, row “Elaboration”, column “Mean difference”)
- **fail** `estimates[E25_ST7_g]` source_cell_mismatch: effect 0.63 is not printed in the cited cell “g=0.57” (Supplementary Table 7, row “Elaboration”, column “Hedges g”)
- **fail** `estimates[E26_ST9]` source_cell_mismatch: effect 0.12 is not printed in the cited cell “0.521” (Supplementary Table 9, row “Quality”, column “Estimate”)
- **fail** `estimates[E27_ST7_MD]` source_cell_mismatch: effect 0.375 is not printed in the cited cell “0.122” (Supplementary Table 7, row “Text quality”, column “Mean difference”)
- **fail** `estimates[E27_ST7_g]` source_cell_mismatch: effect 0.64 is not printed in the cited cell “g=0.22” (Supplementary Table 7, row “Text quality”, column “Hedges g”)
- **fail** `estimates[E28_ST9]` source_cell_mismatch: effect 0.093 is not printed in the cited cell “0.409” (Supplementary Table 9, row “Originality”, column “Estimate”)
- **fail** `estimates[E29_ST7_MD]` source_cell_mismatch: effect 0.3 is not printed in the cited cell “0.104” (Supplementary Table 7, row “Originality”, column “Mean difference”)
- **fail** `estimates[E29_ST7_g]` source_cell_mismatch: effect 0.38 is not printed in the cited cell “g=0.14” (Supplementary Table 7, row “Originality”, column “Hedges g”)
- **fail** `estimates[E31_ST16]` source_cell_mismatch: effect 0.032 is not printed in the cited cell “0.033” (Supplementary Table 16, row “Alpha diversity”, column “Estimate”)
- **fail** `estimates[E33_ST16]` source_cell_mismatch: effect -21.48 is not printed in the cited cell “1022.171” (Supplementary Table 16, row “Stage-1 chat characters”, column “Estimate”)
- **fail** `estimates[E35_ST16]` source_cell_mismatch: effect 1.526 is not printed in the cited cell “0.742” (Supplementary Table 16, row “Proposal count”, column “Estimate”)
- **fail** `estimates[E37_ST22]` source_cell_mismatch: effect 0.491 is not printed in the cited cell “0.528” (Supplementary Table 22, row “AI-rated creativity”, column “Estimate”)
- **fail** `estimates[E39_ST22]` source_cell_mismatch: effect -0.186 is not printed in the cited cell “0.528” (Supplementary Table 22, row “AI-rated creativity”, column “Estimate”)
- **fail** `estimates[E40_ST22]` source_cell_mismatch: effect -0.064 is not printed in the cited cell “0.205” (Supplementary Table 22, row “Semantic proximity to AI”, column “Estimate”)
- **fail** `estimates[E1_1]` duplicate_source_cell: 8 estimates cite the same cell (Supplementary Table 5, row 0, column 8): E1_1, E2_1, E3_1, E4_1, E5_1, E6_1, E7_1, E8_1
- **fail** `estimates[E1_2]` duplicate_source_cell: 8 estimates cite the same cell (Supplementary Table 5, row 0, column 10): E1_2, E2_2, E3_2, E4_2, E5_2, E6_2, E7_2, E8_2
- **fail** `estimates[E1_3]` duplicate_source_cell: 8 estimates cite the same cell (Supplementary Table 13, row 0, column 4): E1_3, E1_4, E1_5, E1_6, E3_3, E3_4, E3_5, E3_6
- **fail** `estimates[E10_1]` duplicate_source_cell: 4 estimates cite the same cell (Supplementary Table 6, row 0, column 8): E10_1, E11_1, E16_1, E17_1
- **fail** `estimates[E10_2]` duplicate_source_cell: 4 estimates cite the same cell (Supplementary Table 6, row 0, column 10): E10_2, E11_2, E16_2, E17_2
- **fail** `estimates[E12_1]` duplicate_source_cell: 2 estimates cite the same cell (Supplementary Table 6, row 2, column 8): E12_1, E13_1
- **fail** `estimates[E12_2]` duplicate_source_cell: 2 estimates cite the same cell (Supplementary Table 6, row 2, column 10): E12_2, E13_2
- **fail** `estimates[E14_1]` duplicate_source_cell: 2 estimates cite the same cell (Supplementary Table 6, row 4, column 8): E14_1, E15_1
- **fail** `estimates[E14_2]` duplicate_source_cell: 2 estimates cite the same cell (Supplementary Table 6, row 4, column 10): E14_2, E15_2
- **fail** `estimates[E18_1]` duplicate_source_cell: 2 estimates cite the same cell (Supplementary Table 6, row 8, column 8): E18_1, E19_1
- **fail** `estimates[E18_2]` duplicate_source_cell: 2 estimates cite the same cell (Supplementary Table 6, row 8, column 10): E18_2, E19_2
- **fail** `estimates[E20_1]` duplicate_source_cell: 2 estimates cite the same cell (Supplementary Table 7, row 0, column 8): E20_1, E21_ST7_MD
- **fail** `estimates[E20_2]` duplicate_source_cell: 2 estimates cite the same cell (Supplementary Table 7, row 0, column 10): E20_2, E21_ST7_g
- **fail** `estimates[E22_ST7_MD]` duplicate_source_cell: 2 estimates cite the same cell (Supplementary Table 7, row 2, column 8): E22_ST7_MD, E23_ST7_MD
- **fail** `estimates[E22_ST7_g]` duplicate_source_cell: 2 estimates cite the same cell (Supplementary Table 7, row 2, column 10): E22_ST7_g, E23_ST7_g
- **fail** `estimates[E24_ST7_MD]` duplicate_source_cell: 2 estimates cite the same cell (Supplementary Table 7, row 4, column 8): E24_ST7_MD, E25_ST7_MD
- **fail** `estimates[E24_ST7_g]` duplicate_source_cell: 2 estimates cite the same cell (Supplementary Table 7, row 4, column 10): E24_ST7_g, E25_ST7_g
- **fail** `estimates[E26_ST7_MD]` duplicate_source_cell: 2 estimates cite the same cell (Supplementary Table 7, row 6, column 8): E26_ST7_MD, E27_ST7_MD
- **fail** `estimates[E26_ST7_g]` duplicate_source_cell: 2 estimates cite the same cell (Supplementary Table 7, row 6, column 10): E26_ST7_g, E27_ST7_g
- **fail** `estimates[E28_ST7_MD]` duplicate_source_cell: 2 estimates cite the same cell (Supplementary Table 7, row 8, column 8): E28_ST7_MD, E29_ST7_MD
- **fail** `estimates[E28_ST7_g]` duplicate_source_cell: 2 estimates cite the same cell (Supplementary Table 7, row 8, column 10): E28_ST7_g, E29_ST7_g
- **fail** `estimates[E30_ST16]` duplicate_source_cell: 2 estimates cite the same cell (Supplementary Table 16, row 0, column 3): E30_ST16, E31_ST16
- **fail** `estimates[E32_ST16]` duplicate_source_cell: 2 estimates cite the same cell (Supplementary Table 16, row 4, column 3): E32_ST16, E33_ST16
- **fail** `estimates[E34_ST16]` duplicate_source_cell: 2 estimates cite the same cell (Supplementary Table 16, row 8, column 3): E34_ST16, E35_ST16
- **fail** `estimates[E36_ST22]` duplicate_source_cell: 3 estimates cite the same cell (Supplementary Table 22, row 0, column 3): E36_ST22, E37_ST22, E39_ST22
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 58 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].stats:n` number_on_page_not_in_quote: n = 29 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 58 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` n_not_in_quote: n_obs = 60 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[18].effect:p_value` number_on_page_not_in_quote: p_value = 0.027 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` n_not_in_quote: n_obs = 60 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[21].effect:n_obs` n_not_in_quote: n_obs = 60 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[21].effect:p_value` number_on_page_not_in_quote: p_value = 0.756 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` n_not_in_quote: n_obs = 60 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:p_value` number_on_page_not_in_quote: p_value = 0.206 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].stats:n` number_on_page_not_in_quote: n = 29 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:p_value` number_on_page_not_in_quote: p_value = 0.297 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:p_value` number_on_page_not_in_quote: p_value = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:p_value` number_on_page_not_in_quote: p_value = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:p_value` number_on_page_not_in_quote: p_value = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:p_value` number_on_page_not_in_quote: p_value = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:p_value` number_on_page_not_in_quote: p_value = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- …
