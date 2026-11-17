# Split extraction, a trial — The value of generative AI in creative teams depends on when it enters collective search (b63d14fecce9)

Four passes run 2026-11-17 23:44 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 275,016 input and 142,664 output tokens, about $2.26. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | 40-minute online product-design task | Teams completed a 40-minute product-design task consisting of 15 minutes of divergent search, 15 minutes of convergent selection, and 10 minutes of ﬁnal proposal review. The task required combining two concepts into a product or service. | 148 three-person analytic teams | p. 3 ✓ “Teams completed a 40-minute online product-design task with three ﬁxed stages: 15 minutes of divergent64 search, 15 minutes of convergent selection and 10 minutes of ﬁnal proposal review (Fig. 1” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | C4 (No AI) | No AI access throughout the task. | Three-person analytic teams | 29 | p. 28 ✓ “C4 \| No AI \| 29 \| 87” | p. 3 ✓ “C4 was the no-AI control;” |
| T1 | T1 |  |  | C1 (Divergent AI) | AI access available only during the 15-minute divergent search stage. | Three-person analytic teams | 30 | p. 28 ✓ “C1 \| Divergent AI \| 30 \| 90” | p. 3 ✓ “C2 provided AI access only during Stage” |
| T2 | T1 |  |  | C2 (Convergent AI) | AI access available only during the 15-minute convergent selection stage. | Three-person analytic teams | 30 | p. 28 ✓ “C2 \| Convergent AI \| 30 \| 90” | p. 3 ✓ “C2 provided AI access only during Stage 2 and is the corrected convergent-68 stage AI condition” |
| T3 | T1 |  |  | C3 (Full-process AI) | AI access available throughout all stages of the task. | Three-person analytic teams | 30 | p. 28 ✓ “C3 \| Full-process AI \| 30 \| 90” | p. 3 ✓ “C3 provided AI access throughout the task;” |
| T4 | T1 |  |  | C5 (Divergent AI + warning) | AI access available only during Stage 1, accompanied by a generic warning to treat AI suggestions critically. | Three-person analytic teams | 29 | p. 28 ✓ “C5 \| Divergent AI + warning \| 29 \| 87” | p. 3 ✓ “C5 provided69 Stage-1 AI access plus a warning that AI suggestions should be treated as possible input requiring critical70 discussion” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| human_creativity | Human-rated team creativity score | 1-7 score | up | performance | rating | productivity_quality | output | Scored on dimensions including originality, appropriateness, and elaboration by four human raters, then combined and calibrated. | p. 3 ✓ “The primary outcome85 was a calibrated team-level creativity score from four human raters” |
| quality | Quality dimension of creativity | 1-7 rating | up | performance | rating | productivity_quality | output | Evaluated by human raters on a 1-7 scale for novelty and non-obviousness. | p. 8 ✓ “an originality-quality rating (1–7) capturing how novel and270 non-obvious the concept was” |
| appropriateness | Appropriateness dimension of creativity | 1-7 rating | up | performance | rating | productivity_quality | output | Evaluated by human raters on a 1-7 scale for market potential and practical viability. | p. 8 ✓ “Appropriateness (1–7): The degree to which the product is useful, feasible, and addresses a plausible user need.” |
| elaboration | Elaboration dimension of creativity | 1-7 rating | up | performance | rating | productivity_quality | output | Evaluated by human raters on a 1-7 scale for thorough development. | p. 8 ✓ “Elaboration (1–7): The degree to which the proposal is detailed, well-developed, and includes speciﬁc product features or implementation details.” |
| text_quality | Text quality dimension | 1-7 rating | up | performance | rating | productivity_quality | output | Evaluated by human raters on a 1-7 scale for readability and coherence. | p. 8 ✓ “Text Quality (Supplementary Indicator, 1–7): Evaluate whether the text is clearly categorized, readable, and logically coherent.” |
| originality | Originality composite score | Score | up | performance | rating | productivity_quality | output | Weighted combination of quality rating, quantity score, and naming bonus. | p. 8 ✓ “Originality = 0.9 Quality+ 0.1 Quantity+ Naming, and the primary creativity score weighted originality274 most heavily” |
| alpha_diversity | Alpha diversity | TF-IDF distance | up | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Mean pairwise TF-IDF distance among paragraph-level idea units extracted from the team's ﬁnal proposal document. | p. 9 ✓ “Alpha diversity was computed as the mean pairwise TF-IDF distance among paragraph-level idea units298 extracted from each team’s ﬁnal proposal document” |
| stage1_chat | Stage-1 chat substance | Characters | up | behaviour |  | other | worker | Measured as the volume of chat text in characters produced during the first 15 minutes. | p. 9 ✓ “Stage-1 chat substance was measured as Stage-1 chat299 text in characters” |
| proposal_count | Rated proposal count | Count | up | performance | output_count | productivity_time | output | Counted from the number of separate proposal concepts in a submission as evaluated by raters. | p. 9 ✓ “Rated proposal count was the number of ﬁnal proposal units appearing in the human-300 rater workbooks for each team” |
| semantic_proximity | Semantic proximity to AI | Embedding similarity | up | behaviour |  | adoption_usage | output | Embedding-based cosine similarity between the team's ﬁnal proposal and the AI outputs they received. | p. 9 ✓ “The primary proximity measure used embedding-based similarity between ﬁnal proposals and AI outputs307 for AI-use teams” |
| ai_human_divergence | AI-human divergence | z-score difference | neutral | performance | other | other | output | Calculated by subtracting z-scored human team means from z-scored AI team means. | p. 10 ✓ “Human and AI team means were z-scored across teams before divergence analyses. Positive divergence318 values indicate greater AI-over-human leniency” |
| ai_creativity | AI-rated creativity | Score | up | performance | rating | productivity_quality | output | Scored by ten AI models using the same rubric as human raters. | p. 6 ✓ “A ﬁnal diagnostic asked how an AI-only evaluator would have scored the same proposals.” |
| total_messages | Total messages | Count | neutral | behaviour |  | other | worker | Counted from the total number of chat messages sent by team members. | p. 5 ✓ “total messages, total chat characters, Stage-1147 message count, LLM calls, LLM output volume, prompt sophistication, timing lag, turn-taking, document148 length and related boundary measures did not account for the creativity pattern” |
| total_chars | Total chat characters | Count | neutral | behaviour |  | other | worker | Counted from the total number of chat characters typed by team members. | p. 5 ✓ “total messages, total chat characters, Stage-1147 message count, LLM calls, LLM output volume, prompt sophistication, timing lag, turn-taking, document148 length and related boundary measures did not account for the creativity pattern” |
| llm_calls | LLM calls | Count | up | behaviour |  | adoption_usage | worker | Counted from the number of requests sent to the integrated AI assistant. | p. 5 ✓ “total messages, total chat characters, Stage-1147 message count, LLM calls, LLM output volume, prompt sophistication, timing lag, turn-taking, document148 length and related boundary measures did not account for the creativity pattern” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | human_creativity | full sample |  | ai_vs_no_ai |  | Figure 1, Supplementary Table 5, Supplementary Table 13, Main Fig. 2 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for full sample. | p. 3 ✓ “Compared with no AI, Stage-1 divergent AI increased87 human-rated creativity (C1 versus C4, Hedges g = 0.81, p = 0.003), as did full-process AI (C3 versus88 C4, g = 0.77, p = 0.004” |
| E2 | T1 | T2 vs C | human_creativity | full sample |  | ai_vs_no_ai |  | Figure 1, Supplementary Table 5 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for full sample. | p. 3 ✓ “Convergent-stage AI did not signiﬁcantly improve creativity (C2 versus C4,89 g = 0.25, p = 0.328), and warning-framed divergent AI also did not reach signiﬁcance (C5 versus C4,90 g = 0.43, p = 0.104” |
| E3 | T1 | T3 vs C | human_creativity | full sample |  | ai_vs_no_ai |  | Figure 1, Supplementary Table 5, Supplementary Table 13, Main Fig. 2 | In Task1, C3 (Full-process AI) versus C4 (No AI) on Human-rated team creativity score, for full sample. | p. 3 ✓ “Compared with no AI, Stage-1 divergent AI increased87 human-rated creativity (C1 versus C4, Hedges g = 0.81, p = 0.003), as did full-process AI (C3 versus88 C4, g = 0.77, p = 0.004” |
| E4 | T1 | T4 vs C | human_creativity | full sample |  | ai_vs_no_ai |  | Figure 1, Supplementary Table 5 | In Task1, C5 (Divergent AI + warning) versus C4 (No AI) on Human-rated team creativity score, for full sample. | p. 3 ✓ “Convergent-stage AI did not signiﬁcantly improve creativity (C2 versus C4,89 g = 0.25, p = 0.328), and warning-framed divergent AI also did not reach signiﬁcance (C5 versus C4,90 g = 0.43, p = 0.104” |
| E5 | T1 | T1 vs T2 | human_creativity | full sample |  | ai_vs_ai |  | Supplementary Table 5 | In Task1, C1 (Divergent AI) versus C2 (Convergent AI) on Human-rated team creativity score, for full sample. | p. 13 ✓ “Supplementary Table 5 reports the planned condition contrasts for the primary human-rated creativity outcome.” |
| E6 | T1 | T3 vs T1 | human_creativity | full sample |  | dose |  | Supplementary Table 5 | In Task1, C3 (Full-process AI) versus C1 (Divergent AI) on Human-rated team creativity score, for full sample. | p. 13 ✓ “Supplementary Table 5 reports the planned condition contrasts for the primary human-rated creativity outcome.” |
| E7 | T1 | T4 vs T1 | human_creativity | full sample |  | ai_variant |  | Supplementary Table 5 | In Task1, C5 (Divergent AI + warning) versus C1 (Divergent AI) on Human-rated team creativity score, for full sample. | p. 13 ✓ “Supplementary Table 5 reports the planned condition contrasts for the primary human-rated creativity outcome.” |
| E8 | T1 | T3 vs T4 | human_creativity | full sample |  | ai_vs_ai |  | Supplementary Table 5 | In Task1, C3 (Full-process AI) versus C5 (Divergent AI + warning) on Human-rated team creativity score, for full sample. | p. 13 ✓ “Supplementary Table 5 reports the planned condition contrasts for the primary human-rated creativity outcome.” |
| E9 | T1 | T1 vs C | human_creativity | Backpack + pet |  | ai_vs_no_ai |  | Supplementary Table 14, Main Fig. 2, Supplementary Figure 6 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for Backpack + pet. | p. 4 ✓ “the C1-C4 and C3-C4 contrasts118 remained directionally positive across task-level displays (Supplementary Table 14; Supplementary119 Table 28; Supplementary Fig. 6” |
| E10 | T1 | T3 vs C | human_creativity | Backpack + pet |  | ai_vs_no_ai |  | Supplementary Table 14, Main Fig. 2, Supplementary Figure 6 | In Task1, C3 (Full-process AI) versus C4 (No AI) on Human-rated team creativity score, for Backpack + pet. | p. 4 ✓ “the C1-C4 and C3-C4 contrasts118 remained directionally positive across task-level displays (Supplementary Table 14; Supplementary119 Table 28; Supplementary Fig. 6” |
| E11 | T1 | T2 vs C | human_creativity | Backpack + pet |  | ai_vs_no_ai |  | Supplementary Table 28, Main Fig. 2 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for Backpack + pet. | p. 4 ✓ “Task-level intervals were wider, as expected,117 but the omnibus task-by-condition interaction was not signiﬁcant” |
| E12 | T1 | T4 vs C | human_creativity | Backpack + pet |  | ai_vs_no_ai |  | Supplementary Table 28, Main Fig. 2 | In Task1, C5 (Divergent AI + warning) versus C4 (No AI) on Human-rated team creativity score, for Backpack + pet. | p. 4 ✓ “Task-level intervals were wider, as expected,117 but the omnibus task-by-condition interaction was not signiﬁcant” |
| E13 | T1 | T1 vs C | human_creativity | Fridge + calendar |  | ai_vs_no_ai |  | Supplementary Table 14, Main Fig. 2, Supplementary Figure 6 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for Fridge + calendar. | p. 4 ✓ “the C1-C4 and C3-C4 contrasts118 remained directionally positive across task-level displays (Supplementary Table 14; Supplementary119 Table 28; Supplementary Fig. 6” |
| E14 | T1 | T3 vs C | human_creativity | Fridge + calendar |  | ai_vs_no_ai |  | Supplementary Table 14, Main Fig. 2, Supplementary Figure 6 | In Task1, C3 (Full-process AI) versus C4 (No AI) on Human-rated team creativity score, for Fridge + calendar. | p. 4 ✓ “the C1-C4 and C3-C4 contrasts118 remained directionally positive across task-level displays (Supplementary Table 14; Supplementary119 Table 28; Supplementary Fig. 6” |
| E15 | T1 | T2 vs C | human_creativity | Fridge + calendar |  | ai_vs_no_ai |  | Supplementary Table 28, Main Fig. 2 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for Fridge + calendar. | p. 4 ✓ “Task-level intervals were wider, as expected,117 but the omnibus task-by-condition interaction was not signiﬁcant” |
| E16 | T1 | T4 vs C | human_creativity | Fridge + calendar |  | ai_vs_no_ai |  | Supplementary Table 28, Main Fig. 2 | In Task1, C5 (Divergent AI + warning) versus C4 (No AI) on Human-rated team creativity score, for Fridge + calendar. | p. 4 ✓ “Task-level intervals were wider, as expected,117 but the omnibus task-by-condition interaction was not signiﬁcant” |
| E17 | T1 | T1 vs C | human_creativity | Shoes + map |  | ai_vs_no_ai |  | Supplementary Table 14, Main Fig. 2, Supplementary Figure 6 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for Shoes + map. | p. 4 ✓ “the C1-C4 and C3-C4 contrasts118 remained directionally positive across task-level displays (Supplementary Table 14; Supplementary119 Table 28; Supplementary Fig. 6” |
| E18 | T1 | T3 vs C | human_creativity | Shoes + map |  | ai_vs_no_ai |  | Supplementary Table 14, Main Fig. 2, Supplementary Figure 6 | In Task1, C3 (Full-process AI) versus C4 (No AI) on Human-rated team creativity score, for Shoes + map. | p. 4 ✓ “the C1-C4 and C3-C4 contrasts118 remained directionally positive across task-level displays (Supplementary Table 14; Supplementary119 Table 28; Supplementary Fig. 6” |
| E19 | T1 | T2 vs C | human_creativity | Shoes + map |  | ai_vs_no_ai |  | Supplementary Table 28, Main Fig. 2 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for Shoes + map. | p. 4 ✓ “Task-level intervals were wider, as expected,117 but the omnibus task-by-condition interaction was not signiﬁcant” |
| E20 | T1 | T4 vs C | human_creativity | Shoes + map |  | ai_vs_no_ai |  | Supplementary Table 28, Main Fig. 2 | In Task1, C5 (Divergent AI + warning) versus C4 (No AI) on Human-rated team creativity score, for Shoes + map. | p. 4 ✓ “Task-level intervals were wider, as expected,117 but the omnibus task-by-condition interaction was not signiﬁcant” |
| E21 | T1 | T1 vs C | human_creativity | survey_ai_use_freq_mean |  | interaction |  | Supplementary Table 19 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_ai_use_freq_mean. | p. 5 ✓ “Exploratory moderator screens150 are reported separately to avoid converting post hoc heterogeneity into a central claim (Supplementary151 Table 19” |
| E22 | T1 | T2 vs C | human_creativity | survey_ai_use_freq_mean |  | interaction |  | Supplementary Table 19 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_ai_use_freq_mean. | p. 5 ✓ “Exploratory moderator screens150 are reported separately to avoid converting post hoc heterogeneity into a central claim (Supplementary151 Table 19” |
| E23 | T1 | T1 vs C | human_creativity | survey_ai_optimism_mean |  | interaction |  | Supplementary Table 19 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_ai_optimism_mean. | p. 5 ✓ “Exploratory moderator screens150 are reported separately to avoid converting post hoc heterogeneity into a central claim (Supplementary151 Table 19” |
| E24 | T1 | T2 vs C | human_creativity | survey_ai_optimism_mean |  | interaction |  | Supplementary Table 19 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_ai_optimism_mean. | p. 5 ✓ “Exploratory moderator screens150 are reported separately to avoid converting post hoc heterogeneity into a central claim (Supplementary151 Table 19” |
| E25 | T1 | T1 vs C | human_creativity | survey_openness_range |  | interaction |  | Supplementary Table 19 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_openness_range. | p. 5 ✓ “Exploratory moderator screens150 are reported separately to avoid converting post hoc heterogeneity into a central claim (Supplementary151 Table 19” |
| E26 | T1 | T2 vs C | human_creativity | survey_openness_range |  | interaction |  | Supplementary Table 19 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_openness_range. | p. 5 ✓ “Exploratory moderator screens150 are reported separately to avoid converting post hoc heterogeneity into a central claim (Supplementary151 Table 19” |
| E27 | T1 | T1 vs C | human_creativity | survey_openness_sd |  | interaction |  | Supplementary Table 19 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_openness_sd. | p. 5 ✓ “Exploratory moderator screens150 are reported separately to avoid converting post hoc heterogeneity into a central claim (Supplementary151 Table 19” |
| E28 | T1 | T2 vs C | human_creativity | survey_openness_sd |  | interaction |  | Supplementary Table 19 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_openness_sd. | p. 5 ✓ “Exploratory moderator screens150 are reported separately to avoid converting post hoc heterogeneity into a central claim (Supplementary151 Table 19” |
| E29 | T1 | T1 vs C | human_creativity | survey_conscientiousness_sd |  | interaction |  | Supplementary Table 19 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_conscientiousness_sd. | p. 5 ✓ “Exploratory moderator screens150 are reported separately to avoid converting post hoc heterogeneity into a central claim (Supplementary151 Table 19” |
| E30 | T1 | T2 vs C | human_creativity | survey_conscientiousness_sd |  | interaction |  | Supplementary Table 19 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_conscientiousness_sd. | p. 5 ✓ “Exploratory moderator screens150 are reported separately to avoid converting post hoc heterogeneity into a central claim (Supplementary151 Table 19” |
| E31 | T1 | T1 vs C | human_creativity | survey_conscientiousness_range |  | interaction |  | Supplementary Table 19 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_conscientiousness_range. | p. 5 ✓ “Exploratory moderator screens150 are reported separately to avoid converting post hoc heterogeneity into a central claim (Supplementary151 Table 19” |
| E32 | T1 | T2 vs C | human_creativity | survey_conscientiousness_range |  | interaction |  | Supplementary Table 19 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_conscientiousness_range. | p. 5 ✓ “Exploratory moderator screens150 are reported separately to avoid converting post hoc heterogeneity into a central claim (Supplementary151 Table 19” |
| E33 | T1 | T1 vs C | human_creativity | survey_ai_better_work_mean |  | interaction |  | Supplementary Table 19 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_ai_better_work_mean. | p. 5 ✓ “Exploratory moderator screens150 are reported separately to avoid converting post hoc heterogeneity into a central claim (Supplementary151 Table 19” |
| E34 | T1 | T2 vs C | human_creativity | survey_ai_better_work_mean |  | interaction |  | Supplementary Table 19 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_ai_better_work_mean. | p. 5 ✓ “Exploratory moderator screens150 are reported separately to avoid converting post hoc heterogeneity into a central claim (Supplementary151 Table 19” |
| E35 | T1 | T1 vs C | human_creativity | survey_age_sd |  | interaction |  | Supplementary Table 19 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_age_sd. | p. 5 ✓ “Exploratory moderator screens150 are reported separately to avoid converting post hoc heterogeneity into a central claim (Supplementary151 Table 19” |
| E36 | T1 | T2 vs C | human_creativity | survey_age_sd |  | interaction |  | Supplementary Table 19 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_age_sd. | p. 5 ✓ “Exploratory moderator screens150 are reported separately to avoid converting post hoc heterogeneity into a central claim (Supplementary151 Table 19” |
| E37 | T1 | T1 vs C | quality | full sample |  | ai_vs_no_ai |  | Supplementary Table 6, Main Fig. 2 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Quality dimension of creativity, for full sample. | p. 4 ✓ “In dimension-speciﬁc timing models,111 Stage-1 AI was positive for quality, appropriateness, elaboration, text quality and originality” |
| E38 | T1 | T3 vs C | quality | full sample |  | ai_vs_no_ai |  | Supplementary Table 6 | In Task1, C3 (Full-process AI) versus C4 (No AI) on Quality dimension of creativity, for full sample. | p. 6 ✓ “Supplementary Table 6 decomposes the divergent-stage and full-process AI contrasts by rating dimension, and Supplementary Table 7 applies the same dimension-level decomposition to the convergent-stage and warning-framed conditions.” |
| E39 | T1 | T2 vs C | quality | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Main Fig. 2 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Quality dimension of creativity, for full sample. | p. 4 ✓ “Stage-2 AI showed a signiﬁcant positive coefﬁcient only for elaboration, not for114 originality or overall quality” |
| E40 | T1 | T4 vs C | quality | full sample |  | ai_vs_no_ai |  | Supplementary Table 7 | In Task1, C5 (Divergent AI + warning) versus C4 (No AI) on Quality dimension of creativity, for full sample. | p. 6 ✓ “Supplementary Table 6 decomposes the divergent-stage and full-process AI contrasts by rating dimension, and Supplementary Table 7 applies the same dimension-level decomposition to the convergent-stage and warning-framed conditions.” |
| E41 | T1 | T1 vs C | appropriateness | full sample |  | ai_vs_no_ai |  | Supplementary Table 6, Main Fig. 2 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Appropriateness dimension of creativity, for full sample. | p. 4 ✓ “In dimension-speciﬁc timing models,111 Stage-1 AI was positive for quality, appropriateness, elaboration, text quality and originality” |
| E42 | T1 | T3 vs C | appropriateness | full sample |  | ai_vs_no_ai |  | Supplementary Table 6 | In Task1, C3 (Full-process AI) versus C4 (No AI) on Appropriateness dimension of creativity, for full sample. | p. 6 ✓ “Supplementary Table 6 decomposes the divergent-stage and full-process AI contrasts by rating dimension, and Supplementary Table 7 applies the same dimension-level decomposition to the convergent-stage and warning-framed conditions.” |
| E43 | T1 | T2 vs C | appropriateness | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Main Fig. 2 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Appropriateness dimension of creativity, for full sample. | p. 4 ✓ “Stage-2 AI showed a signiﬁcant positive coefﬁcient only for elaboration, not for114 originality or overall quality” |
| E44 | T1 | T4 vs C | appropriateness | full sample |  | ai_vs_no_ai |  | Supplementary Table 7 | In Task1, C5 (Divergent AI + warning) versus C4 (No AI) on Appropriateness dimension of creativity, for full sample. | p. 6 ✓ “Supplementary Table 6 decomposes the divergent-stage and full-process AI contrasts by rating dimension, and Supplementary Table 7 applies the same dimension-level decomposition to the convergent-stage and warning-framed conditions.” |
| E45 | T1 | T1 vs C | elaboration | full sample |  | ai_vs_no_ai |  | Supplementary Table 6, Main Fig. 2 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Elaboration dimension of creativity, for full sample. | p. 4 ✓ “In dimension-speciﬁc timing models,111 Stage-1 AI was positive for quality, appropriateness, elaboration, text quality and originality” |
| E46 | T1 | T3 vs C | elaboration | full sample |  | ai_vs_no_ai |  | Supplementary Table 6 | In Task1, C3 (Full-process AI) versus C4 (No AI) on Elaboration dimension of creativity, for full sample. | p. 6 ✓ “Supplementary Table 6 decomposes the divergent-stage and full-process AI contrasts by rating dimension, and Supplementary Table 7 applies the same dimension-level decomposition to the convergent-stage and warning-framed conditions.” |
| E47 | T1 | T2 vs C | elaboration | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Main Fig. 2 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Elaboration dimension of creativity, for full sample. | p. 4 ✓ “Stage-2 AI showed a signiﬁcant positive coefﬁcient only for elaboration, not for114 originality or overall quality” |
| E48 | T1 | T4 vs C | elaboration | full sample |  | ai_vs_no_ai |  | Supplementary Table 7 | In Task1, C5 (Divergent AI + warning) versus C4 (No AI) on Elaboration dimension of creativity, for full sample. | p. 6 ✓ “Supplementary Table 6 decomposes the divergent-stage and full-process AI contrasts by rating dimension, and Supplementary Table 7 applies the same dimension-level decomposition to the convergent-stage and warning-framed conditions.” |
| E49 | T1 | T1 vs C | text_quality | full sample |  | ai_vs_no_ai |  | Supplementary Table 6, Main Fig. 2 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Text quality dimension, for full sample. | p. 4 ✓ “In dimension-speciﬁc timing models,111 Stage-1 AI was positive for quality, appropriateness, elaboration, text quality and originality” |
| E50 | T1 | T3 vs C | text_quality | full sample |  | ai_vs_no_ai |  | Supplementary Table 6 | In Task1, C3 (Full-process AI) versus C4 (No AI) on Text quality dimension, for full sample. | p. 6 ✓ “Supplementary Table 6 decomposes the divergent-stage and full-process AI contrasts by rating dimension, and Supplementary Table 7 applies the same dimension-level decomposition to the convergent-stage and warning-framed conditions.” |
| E51 | T1 | T2 vs C | text_quality | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Main Fig. 2 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Text quality dimension, for full sample. | p. 4 ✓ “Stage-2 AI showed a signiﬁcant positive coefﬁcient only for elaboration, not for114 originality or overall quality” |
| E52 | T1 | T4 vs C | text_quality | full sample |  | ai_vs_no_ai |  | Supplementary Table 7 | In Task1, C5 (Divergent AI + warning) versus C4 (No AI) on Text quality dimension, for full sample. | p. 6 ✓ “Supplementary Table 6 decomposes the divergent-stage and full-process AI contrasts by rating dimension, and Supplementary Table 7 applies the same dimension-level decomposition to the convergent-stage and warning-framed conditions.” |
| E53 | T1 | T1 vs C | originality | full sample |  | ai_vs_no_ai |  | Supplementary Table 6, Main Fig. 2 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Originality composite score, for full sample. | p. 4 ✓ “In dimension-speciﬁc timing models,111 Stage-1 AI was positive for quality, appropriateness, elaboration, text quality and originality” |
| E54 | T1 | T3 vs C | originality | full sample |  | ai_vs_no_ai |  | Supplementary Table 6 | In Task1, C3 (Full-process AI) versus C4 (No AI) on Originality composite score, for full sample. | p. 6 ✓ “Supplementary Table 6 decomposes the divergent-stage and full-process AI contrasts by rating dimension, and Supplementary Table 7 applies the same dimension-level decomposition to the convergent-stage and warning-framed conditions.” |
| E55 | T1 | T2 vs C | originality | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Main Fig. 2 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Originality composite score, for full sample. | p. 4 ✓ “Stage-2 AI showed a signiﬁcant positive coefﬁcient only for elaboration, not for114 originality or overall quality” |
| E56 | T1 | T4 vs C | originality | full sample |  | ai_vs_no_ai |  | Supplementary Table 7 | In Task1, C5 (Divergent AI + warning) versus C4 (No AI) on Originality composite score, for full sample. | p. 6 ✓ “Supplementary Table 6 decomposes the divergent-stage and full-process AI contrasts by rating dimension, and Supplementary Table 7 applies the same dimension-level decomposition to the convergent-stage and warning-framed conditions.” |
| E57 | T1 | T1 vs C | alpha_diversity | full sample |  | ai_vs_no_ai |  | Main Fig. 3, Supplementary Table 16 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Alpha diversity, for full sample. | p. 4 ✓ “Stage-1 AI increased semantic breadth in the123 ﬁnal proposal documents” |
| E58 | T1 | T2 vs C | alpha_diversity | full sample |  | ai_vs_no_ai |  | Main Fig. 3, Supplementary Table 16 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Alpha diversity, for full sample. | p. 4 ✓ “Stage-1 AI increased semantic breadth in the123 ﬁnal proposal documents” |
| E59 | T1 | T1 vs C | stage1_chat | full sample |  | ai_vs_no_ai |  | Main Fig. 3, Supplementary Table 16 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Stage-1 chat substance, for full sample. | p. 4 ✓ “Stage-1 AI increased substantive130 Stage-1 chat text by about 1,022 characters” |
| E60 | T1 | T2 vs C | stage1_chat | full sample |  | ai_vs_no_ai |  | Main Fig. 3, Supplementary Table 16 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Stage-1 chat substance, for full sample. | p. 4 ✓ “Stage-2 AI did not increase Stage-1 chat text ( b = ↓21,132 p = 0.776” |
| E61 | T1 | T1 vs C | proposal_count | full sample |  | ai_vs_no_ai |  | Main Fig. 3, Supplementary Table 16 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Rated proposal count, for full sample. | p. 4 ✗ “Stage-2 AI raised rater-coded proposal count by 1.53 units ( b = 1.526, 95% CI [0.465, 2.588], p = 0.005” |
| E62 | T1 | T2 vs C | proposal_count | full sample |  | ai_vs_no_ai |  | Main Fig. 3, Supplementary Table 16 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Rated proposal count, for full sample. | p. 4 ✗ “Stage-2 AI raised rater-coded proposal count by 1.53 units ( b = 1.526, 95% CI [0.465, 2.588], p = 0.005” |
| E63 | T1 | T4 vs T1 | semantic_proximity | full sample |  | ai_variant |  | Main Fig. 4, Supplementary Table 31 | In Task1, C5 (Divergent AI + warning) versus C1 (Divergent AI) on Semantic proximity to AI, for full sample. | p. 5 ✓ “Rather than improving useful integration,174 the warning condition showed lower semantic proximity to AI content than C1 after task adjustment175” |
| E64 | T1 | T1 vs C | ai_human_divergence | full sample |  | ai_vs_no_ai |  | Supplementary Table 26, Supplementary Table 34, Extended Data Fig. 10 | In Task1, C1 (Divergent AI) versus C4 (No AI) on AI-human divergence, for full sample. | p. 6 ✓ “Condition-level AI-human divergence was highest for193 full-process AI relative to no AI, with convergent-stage AI directionally higher but not conventionally194 signiﬁcant” |
| E65 | T1 | T2 vs C | ai_human_divergence | full sample |  | ai_vs_no_ai |  | Supplementary Table 26, Supplementary Table 34, Extended Data Fig. 10 | In Task1, C2 (Convergent AI) versus C4 (No AI) on AI-human divergence, for full sample. | p. 6 ✓ “Condition-level AI-human divergence was highest for193 full-process AI relative to no AI, with convergent-stage AI directionally higher but not conventionally194 signiﬁcant” |
| E66 | T1 | T3 vs C | ai_human_divergence | full sample |  | ai_vs_no_ai |  | Supplementary Table 26, Supplementary Table 34, Extended Data Fig. 10 | In Task1, C3 (Full-process AI) versus C4 (No AI) on AI-human divergence, for full sample. | p. 6 ✓ “Condition-level AI-human divergence was highest for193 full-process AI relative to no AI, with convergent-stage AI directionally higher but not conventionally194 signiﬁcant” |
| E67 | T1 | T4 vs C | ai_human_divergence | full sample |  | ai_vs_no_ai |  | Supplementary Table 26, Supplementary Table 34, Extended Data Fig. 10 | In Task1, C5 (Divergent AI + warning) versus C4 (No AI) on AI-human divergence, for full sample. | p. 6 ✓ “Condition-level AI-human divergence was highest for193 full-process AI relative to no AI, with convergent-stage AI directionally higher but not conventionally194 signiﬁcant” |
| E68 | T1 | T1 vs C | ai_creativity | full sample |  | ai_vs_no_ai |  | Supplementary Table 22 | In Task1, C1 (Divergent AI) versus C4 (No AI) on AI-rated creativity, for full sample. | p. 8 ✓ “Supplementary Table 22 applies the timing decomposition to semantic-provenance outcomes and AI-rated creativity.” |
| E69 | T1 | T2 vs C | ai_creativity | full sample |  | ai_vs_no_ai |  | Supplementary Table 22 | In Task1, C2 (Convergent AI) versus C4 (No AI) on AI-rated creativity, for full sample. | p. 8 ✓ “Supplementary Table 22 applies the timing decomposition to semantic-provenance outcomes and AI-rated creativity.” |
| E70 | T1 | T1 vs C | total_messages | full sample |  | ai_vs_no_ai |  | Supplementary Table 18 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Total messages, for full sample. | p. 5 ✓ “total messages, total chat characters, Stage-1147 message count, LLM calls, LLM output volume, prompt sophistication, timing lag, turn-taking, document148 length and related boundary measures did not account for the creativity pattern” |
| E71 | T1 | T2 vs C | total_messages | full sample |  | ai_vs_no_ai |  | Supplementary Table 18 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Total messages, for full sample. | p. 5 ✓ “total messages, total chat characters, Stage-1147 message count, LLM calls, LLM output volume, prompt sophistication, timing lag, turn-taking, document148 length and related boundary measures did not account for the creativity pattern” |
| E72 | T1 | T1 vs C | total_chars | full sample |  | ai_vs_no_ai |  | Supplementary Table 18 | In Task1, C1 (Divergent AI) versus C4 (No AI) on Total chat characters, for full sample. | p. 5 ✓ “total messages, total chat characters, Stage-1147 message count, LLM calls, LLM output volume, prompt sophistication, timing lag, turn-taking, document148 length and related boundary measures did not account for the creativity pattern” |
| E73 | T1 | T2 vs C | total_chars | full sample |  | ai_vs_no_ai |  | Supplementary Table 18 | In Task1, C2 (Convergent AI) versus C4 (No AI) on Total chat characters, for full sample. | p. 5 ✓ “total messages, total chat characters, Stage-1147 message count, LLM calls, LLM output volume, prompt sophistication, timing lag, turn-taking, document148 length and related boundary measures did not account for the creativity pattern” |
| E74 | T1 | T1 vs C | llm_calls | full sample |  | ai_vs_no_ai |  | Supplementary Table 18 | In Task1, C1 (Divergent AI) versus C4 (No AI) on LLM calls, for full sample. | p. 5 ✓ “total messages, total chat characters, Stage-1147 message count, LLM calls, LLM output volume, prompt sophistication, timing lag, turn-taking, document148 length and related boundary measures did not account for the creativity pattern” |
| E75 | T1 | T2 vs C | llm_calls | full sample |  | ai_vs_no_ai |  | Supplementary Table 18 | In Task1, C2 (Convergent AI) versus C4 (No AI) on LLM calls, for full sample. | p. 5 ✓ “total messages, total chat characters, Stage-1147 message count, LLM calls, LLM output volume, prompt sophistication, timing lag, turn-taking, document148 length and related boundary measures did not account for the creativity pattern” |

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

- p. 1 ✓ “We address this through a randomized experiment with9 444 participants across 148 three-person teams completing a 40-minute product-design task” — sample size and task duration
- p. 2 ✓ “We randomly assigned46 148 three-person analytic teams to one of ﬁve AI-access regimes while they completed a product-design47 task: AI access during divergent ideation only, convergent selection only, all phases, no phase, or divergent48 ideation with a warning” — sample size and experimental arms
- p. 2 ✓ “The archive links 148 ﬁnal proposal documents, 444 survey rows, 13,32449 chat messages, 2,124 LLM records, 21,354 activity-log rows, 4,806 personal drafts, four human-rater50 workbooks and ten AI-rater workbooks including Claude opus, claude_sonnet, gpt, gemini, deepseek and51 kimi” — multimodal data inventory dimensions
- p. 3 ✓ “Teams completed a 40-minute online product-design task with three ﬁxed stages: 15 minutes of divergent64 search, 15 minutes of convergent selection and 10 minutes of ﬁnal proposal review (Fig. 1” — task timeline and stages
- p. 3 ✓ “We used a65 5 ↑ 3 (condition ↑ task) between-team design, randomly assigning 10 teams to each condition-by-task66 combination” — experimental design constraints
- p. 3 ✓ “Stage-speciﬁc LLM-record totals72 were 448/0/0 for C1, 0/413/0 for C2, 438/319/144 for C3, 0/0/0 for C4 and 362/0/0 for C5 across Stages73 1, 2 and 3 (Fig. 1; Supplementary Table 1; Supplementary Fig. 3” — compliance across stages
- p. 3 ✓ “Compared with no AI, Stage-1 divergent AI increased87 human-rated creativity (C1 versus C4, Hedges g = 0.81, p = 0.003), as did full-process AI (C3 versus88 C4, g = 0.77, p = 0.004” — effect of divergent AI on creativity
- p. 3 ✓ “Convergent-stage AI did not signiﬁcantly improve creativity (C2 versus C4,89 g = 0.25, p = 0.328), and warning-framed divergent AI also did not reach signiﬁcance (C5 versus C4,90 g = 0.43, p = 0.104” — effect of convergent and warning AI on creativity
- p. 3 ✓ “The four-human composite showed moderate average-rater reliability for the creativity93 score (ICC(2,k)=0.421), with dimension-level ICC(2, k) values ranging from 0.349 to 0.512 (Supplemen-94 tary Table 11; Supplementary Fig. 4” — reliability of human ratings
- p. 3 ✓ “Raters also differed substantially in severity, but rater-severity calibration reduced the spread in rater means from 2.31 points to 0.005 points and left the condition ranking unchanged: C1 and C3 remained the top two conditions and C4 remained last (Supplementary Table 11; Supplementary Table 12; Supplementary Fig. 4).” — calibration of human rater severities
- p. 4 ✓ “Stage-1 AI availability was positive ( b = 0.491, 95% CI105 [0.194, 0.788], p = 0.001” — stage-1 timing model effect
- p. 4 ✓ “Stage-2 AI availability was smaller and not signiﬁcant ( b = 0.151, 95% CI106 [↓0.175, 0.477], p = 0.365” — stage-2 timing model effect
- p. 4 ✓ “The full-process increment was not positive after the stage components were107 included (b = ↓0.187, p = 0.384), indicating that full access did not add beyond its Stage-1 component108 in this speciﬁcation” — full-process increment effect
- p. 4 ✓ “The warning increment was negative but not signiﬁcant for the composite score109 (b = ↓0.214, p = 0.176” — warning increment effect
- p. 4 ✓ “Alpha diversity, measured as the mean pairwise TF-IDF distance among paragraph-level idea125 units within a team’s ﬁnal document, was higher under Stage-1 AI ( b = 0.033, 95% CI [0.018, 0.049],126 p < 0.001” — stage-1 effect on alpha diversity
- p. 4 ✓ “Stage-2 AI also increased alpha diversity ( b = 0.032, p < 0.001), showing that both early127 and late AI introduced more semantic material into proposals” — stage-2 effect on alpha diversity
- p. 4 ✓ “Stage-1 AI increased substantive130 Stage-1 chat text by about 1,022 characters ( b = 1022, 95% CI [576, 1468], p < 0.001; Fig. 3; Supple-131 mentary Table 16; Supplementary Table 30” — stage-1 effect on chat characters
- p. 4 ✓ “Stage-2 AI did not increase Stage-1 chat text ( b = ↓21,132 p = 0.776” — stage-2 effect on chat characters
- p. 5 ✓ “proposal count by 1.53 units ( b = 1.526, 95% CI [0.465, 2.588], p = 0.005; Fig. 3; Supplementary138 Table 16; Supplementary Table 30” — stage-2 effect on proposal count
- p. 5 ✓ “After residualizing both139 proposal count and human-rated creativity for condition and task, proposal count strongly predicted lower140 creativity (b = ↓0.165, 95% CI [↓0.207, ↓0.123], p < 0.001; Fig. 3; Supplementary Table 30” — proposal count and creativity association
- p. 5 ✓ “Across AI-use teams, semantic proximity between157 ﬁnal proposals and AI outputs predicted higher human-rated creativity after condition and task adjustment158 (b = 0.346, 95% CI [0.122, 0.570], p = 0.002, n = 118; Fig. 4; Supplementary Table 20; Supplementary159 Table 21; Supplementary Table 31” — semantic proximity and creativity association
- p. 5 ✓ “construct was robust to representation checks: embedding-based160 and TF-IDF provenance measures agreed closely at the team level ( r = 0.91, p < 0.001), and both161 embedding and TF-IDF proximity predicted human-rated creativity in adjusted models (Supplementary162 Table 21; Supplementary Table 32; Supplementary Fig. 7” — robustness of semantic proximity measurement
- p. 5 ✓ “a joint model165 controlling for raw AI volume—operationalized as AI-similar sentence count, AI prompt count, and AI166 output characters—alongside condition and task ﬁxed effects, semantic proximity remained a signiﬁcant167 positive predictor (b = 0.415, p < 0.001; Fig. 4; Supplementary Table 31” — semantic proximity controlling for volume
- p. 5 ✓ “Rather than improving useful integration, the warning condition showed lower semantic proximity to AI content than C1 after task adjustment (b = ↓0.064, 95% CI [↓0.109, ↓0.019], p = 0.005; Fig. 4; Supplementary Table 31).” — warning condition effect on semantic proximity
- p. 6 ✓ “Using the182 ten AI-rater workbooks as a diagnostic layer rather than a replacement for human ratings, we ﬁrst183 conﬁrmed that AI raters were internally reliable: the 10-rater AI pool had a pooled ICC(2, k) of 0.85,184 compared with 0.39 for the four-human pool in the same AI-rater comparison table, and excluding one185 DeepSeek rater increased the AI pooled ICC to 0.88 (Supplementary Table 23; Supplementary Table 25;186 Supplementary” — AI rater pool reliability
- p. 6 ✓ “Proposal-187 level AI-human correlations were positive but moderate, ranging from Pearson r = 0.21 to 0.41 across AI188 raters (Supplementary Table 24” — AI-human agreement correlations
- p. 6 ✓ “After z-scoring human and AI team190 means across teams and residualizing for condition and task, rater-coded proposal count predicted greater191 AI-over-human leniency (b = 0.200, 95% CI [0.111, 0.289], p < 0.001; Fig. 4; Supplementary Table 26;192 Supplementary Table 34; Supplementary Fig. 10” — proposal count predicting evaluator leniency

## c. The estimates mapped to the estimands

### E1 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Supplementary Table 5, row Creativity score, C1-C4 | Welch-style condition comparison | 29 | 4.35 |  | 30 | 4.86 |  | 59 | g=0.81 | 0.81 | standardized_difference | SDs |  | [0.28, 1.34] | 0.003 | 0.003 |  |  | p. 32 ✓ “Creativity score \| C1-C4 \| C1 \| C4 \| 30 \| 29 \| 4.86 \| 4.35 \| 0.509 \| [0.192, 0.826] \| g=0.81” |  |

*Why E1_main is the main estimate:* Main specification from the planned contrasts.

### E2 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Supplementary Table 5, row Creativity score, C2-C4 | Welch-style condition comparison | 29 | 4.35 |  | 30 | 4.51 |  | 59 | g=0.25 | 0.25 | standardized_difference | SDs |  | [-0.26, 0.77] | 0.328 | 0.328 |  |  | p. 32 ✓ “Creativity score \| C2-C4 \| C2 \| C4 \| 30 \| 29 \| 4.51 \| 4.35 \| 0.164 \| [-0.162, 0.489] \| g=0.25” |  |

*Why E2_main is the main estimate:* Main specification from the planned contrasts.

### E3 — In Task1, C3 (Full-process AI) versus C4 (No AI) on Human-rated team creativity score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Supplementary Table 5, row Creativity score, C3-C4 | Welch-style condition comparison | 29 | 4.35 |  | 30 | 4.81 |  | 59 | g=0.77 | 0.77 | standardized_difference | SDs |  | [0.24, 1.3] | 0.004 | 0.004 |  |  | p. 32 ✓ “Creativity score \| C3-C4 \| C3 \| C4 \| 30 \| 29 \| 4.81 \| 4.35 \| 0.465 \| [0.160, 0.770] \| g=0.77” |  |

*Why E3_main is the main estimate:* Main specification from the planned contrasts.

### E4 — In Task1, C5 (Divergent AI + warning) versus C4 (No AI) on Human-rated team creativity score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Supplementary Table 5, row Creativity score, C5-C4 | Welch-style condition comparison | 29 | 4.35 |  | 29 | 4.64 |  | 58 | g=0.43 | 0.43 | standardized_difference | SDs |  | [-0.09, 0.95] | 0.104 | 0.104 |  |  | p. 32 ✓ “Creativity score \| C5-C4 \| C5 \| C4 \| 29 \| 29 \| 4.64 \| 4.35 \| 0.296 \| [-0.055, 0.648] \| g=0.43” |  |

*Why E4_main is the main estimate:* Main specification from the planned contrasts.

### E5 — In Task1, C1 (Divergent AI) versus C2 (Convergent AI) on Human-rated team creativity score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Supplementary Table 5, row Creativity score, C1-C2 | Welch-style condition comparison | 30 | 4.51 |  | 30 | 4.86 |  | 60 | g=0.58 | 0.58 | standardized_difference | SDs |  | [0.06, 1.1] | 0.027 | 0.027 |  |  | p. 32 ✓ “Creativity score \| C1-C2 \| C1 \| C2 \| 30 \| 30 \| 4.86 \| 4.51 \| 0.345 \| [0.048, 0.643] \| g=0.58” |  |

*Why E5_main is the main estimate:* Main specification from the planned contrasts.

### E6 — In Task1, C3 (Full-process AI) versus C1 (Divergent AI) on Human-rated team creativity score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Supplementary Table 5, row Creativity score, C3-C1 | Welch-style condition comparison | 30 | 4.86 |  | 30 | 4.81 |  | 60 | g=-0.08 | -0.08 | standardized_difference | SDs |  | [-0.59, 0.43] | 0.756 | 0.756 |  |  | p. 32 ✓ “Creativity score \| C3-C1 \| C3 \| C1 \| 30 \| 30 \| 4.81 \| 4.86 \| -0.044 \| [-0.319, 0.231] \| g=-0.08” |  |

*Why E6_main is the main estimate:* Main specification from the planned contrasts.

### E7 — In Task1, C5 (Divergent AI + warning) versus C1 (Divergent AI) on Human-rated team creativity score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Supplementary Table 5, row Creativity score, C5-C1 | Welch-style condition comparison | 30 | 4.86 |  | 29 | 4.64 |  | 59 | g=-0.33 | -0.33 | standardized_difference | SDs |  | [-0.84, 0.18] | 0.206 | 0.206 |  |  | p. 32 ✓ “Creativity score \| C5-C1 \| C5 \| C1 \| 29 \| 30 \| 4.64 \| 4.86 \| -0.213 \| [-0.538, 0.113] \| g=-0.33” |  |

*Why E7_main is the main estimate:* Main specification from the planned contrasts.

### E8 — In Task1, C3 (Full-process AI) versus C5 (Divergent AI + warning) on Human-rated team creativity score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Supplementary Table 5, row Creativity score, C3-C5 | Welch-style condition comparison | 29 | 4.64 |  | 30 | 4.81 |  | 59 | g=0.27 | 0.27 | standardized_difference | SDs |  | [-0.24, 0.78] | 0.297 | 0.297 |  |  | p. 32 ✓ “Creativity score \| C3-C5 \| C3 \| C5 \| 30 \| 29 \| 4.81 \| 4.64 \| 0.169 \| [-0.145, 0.483] \| g=0.27” |  |

*Why E8_main is the main estimate:* Main specification from the planned contrasts.

### E9 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for Backpack + pet.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Supplementary Table 14, panel Task-speciﬁc contrasts, row Backpack + pet, C1-C4 | Task-speciﬁc contrast |  |  |  |  |  |  |  | 1.113 | 1.113 | standardized_difference | SDs |  | [0.193, 2.033] | 0.016 | 0.016 |  |  | p. 41 ✓ “Task-speciﬁc contrasts \| Backpack + pet \| C1-C4 \| Hedges g \| 1.113 \| 0.193 \| 2.033 \| 0.016” |  |

*Why E9_main is the main estimate:* Main specification for task subgroup.

### E10 — In Task1, C3 (Full-process AI) versus C4 (No AI) on Human-rated team creativity score, for Backpack + pet.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Supplementary Table 14, panel Task-speciﬁc contrasts, row Backpack + pet, C3-C4 | Task-speciﬁc contrast |  |  |  |  |  |  |  | 1.282 | 1.282 | standardized_difference | SDs |  | [0.32, 2.245] | 0.008 | 0.008 |  |  | p. 41 ✓ “Task-speciﬁc contrasts \| Backpack + pet \| C3-C4 \| Hedges g \| 1.282 \| 0.320 \| 2.245 \| 0.008” |  |

*Why E10_main is the main estimate:* Main specification for task subgroup.

### E11 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for Backpack + pet.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Supplementary Table 28, panel c, row C2_vs_C4 | Task-speciﬁc contrast |  |  |  |  |  |  |  | 0.501 | 0.501 | mean_difference | score |  | [-0.145, 1.147] | 0.151 | 0.151 |  |  | p. 55 ✓ “Main Fig. 2 \| c \| Task-level condition effects \| Task-speciﬁc treatment-control contrast \| Human creativity \| C2_vs_C4 \| 0.501 [-0.145, 1.147]; p=0.151” |  |

*Why E11_main is the main estimate:* Main specification for task subgroup.

### E12 — In Task1, C5 (Divergent AI + warning) versus C4 (No AI) on Human-rated team creativity score, for Backpack + pet.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Supplementary Table 28, panel c, row C5_vs_C4 | Task-speciﬁc contrast |  |  |  |  |  |  |  | 0.262 | 0.262 | mean_difference | score |  | [-0.276, 0.799] | 0.354 | 0.354 |  |  | p. 55 ✓ “Main Fig. 2 \| c \| Task-level condition effects \| Task-speciﬁc treatment-control contrast \| Human creativity \| C5_vs_C4 \| 0.262 [-0.276, 0.799]; p=0.354” |  |

*Why E12_main is the main estimate:* Main specification for task subgroup.

### E13 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for Fridge + calendar.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | Supplementary Table 14, panel Task-speciﬁc contrasts, row Fridge + calendar, C1-C4 | Task-speciﬁc contrast |  |  |  |  |  |  |  | 0.403 | 0.403 | standardized_difference | SDs |  | [-0.506, 1.313] | 0.374 | 0.374 |  |  | p. 41 ✓ “Task-speciﬁc contrasts \| Fridge + calendar \| C1-C4 \| Hedges g \| 0.403 \| -0.506 \| 1.313 \| 0.374” |  |

*Why E13_main is the main estimate:* Main specification for task subgroup.

### E14 — In Task1, C3 (Full-process AI) versus C4 (No AI) on Human-rated team creativity score, for Fridge + calendar.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | Supplementary Table 14, panel Task-speciﬁc contrasts, row Fridge + calendar, C3-C4 | Task-speciﬁc contrast |  |  |  |  |  |  |  | 0.217 | 0.217 | standardized_difference | SDs |  | [-0.687, 1.12] | 0.629 | 0.629 |  |  | p. 41 ✓ “Task-speciﬁc contrasts \| Fridge + calendar \| C3-C4 \| Hedges g \| 0.217 \| -0.687 \| 1.120 \| 0.629” |  |

*Why E14_main is the main estimate:* Main specification for task subgroup.

### E15 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for Fridge + calendar.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | Supplementary Table 28, panel c, row C2_vs_C4 | Task-speciﬁc contrast |  |  |  |  |  |  |  | -0.404 | -0.404 | mean_difference | score |  | [-0.911, 0.102] | 0.143 | 0.143 |  |  | p. 55 ✓ “Main Fig. 2 \| c \| Task-level condition effects \| Task-speciﬁc treatment-control contrast \| Human creativity \| C2_vs_C4 \| -0.404 [-0.911, 0.102]; p=0.143” |  |

*Why E15_main is the main estimate:* Main specification for task subgroup.

### E16 — In Task1, C5 (Divergent AI + warning) versus C4 (No AI) on Human-rated team creativity score, for Fridge + calendar.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Supplementary Table 28, panel c, row C5_vs_C4 | Task-speciﬁc contrast |  |  |  |  |  |  |  | 0.228 | 0.228 | mean_difference | score |  | [-0.428, 0.884] | 0.505 | 0.505 |  |  | p. 55 ✓ “Main Fig. 2 \| c \| Task-level condition effects \| Task-speciﬁc treatment-control contrast \| Human creativity \| C5_vs_C4 \| 0.228 [-0.428, 0.884]; p=0.505” |  |

*Why E16_main is the main estimate:* Main specification for task subgroup.

### E17 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for Shoes + map.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | Supplementary Table 14, panel Task-speciﬁc contrasts, row Shoes + map, C1-C4 | Task-speciﬁc contrast |  |  |  |  |  |  |  | 1.022 | 1.022 | standardized_difference | SDs |  | [0.065, 1.98] | 0.031 | 0.031 |  |  | p. 41 ✓ “Task-speciﬁc contrasts \| Shoes + map \| C1-C4 \| Hedges g \| 1.022 \| 0.065 \| 1.980 \| 0.031” |  |

*Why E17_main is the main estimate:* Main specification for task subgroup.

### E18 — In Task1, C3 (Full-process AI) versus C4 (No AI) on Human-rated team creativity score, for Shoes + map.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | Supplementary Table 14, panel Task-speciﬁc contrasts, row Shoes + map, C3-C4 | Task-speciﬁc contrast |  |  |  |  |  |  |  | 1.069 | 1.069 | standardized_difference | SDs |  | [0.132, 2.006] | 0.024 | 0.024 |  |  | p. 41 ✓ “Task-speciﬁc contrasts \| Shoes + map \| C3-C4 \| Hedges g \| 1.069 \| 0.132 \| 2.006 \| 0.024” |  |

*Why E18_main is the main estimate:* Main specification for task subgroup.

### E19 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for Shoes + map.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | Supplementary Table 28, panel c, row C2_vs_C4 | Task-speciﬁc contrast |  |  |  |  |  |  |  | 0.333 | 0.333 | mean_difference | score |  | [-0.109, 0.774] | 0.159 | 0.159 |  |  | p. 55 ✓ “Main Fig. 2 \| c \| Task-level condition effects \| Task-speciﬁc treatment-control contrast \| Human creativity \| C2_vs_C4 \| 0.333 [-0.109, 0.774]; p=0.159” |  |

*Why E19_main is the main estimate:* Main specification for task subgroup.

### E20 — In Task1, C5 (Divergent AI + warning) versus C4 (No AI) on Human-rated team creativity score, for Shoes + map.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | Supplementary Table 28, panel c, row C5_vs_C4 | Task-speciﬁc contrast |  |  |  |  |  |  |  | 0.315 | 0.315 | mean_difference | score |  | [-0.09, 0.719] | 0.15 | 0.15 |  |  | p. 55 ✓ “Main Fig. 2 \| c \| Task-level condition effects \| Task-speciﬁc treatment-control contrast \| Human creativity \| C5_vs_C4 \| 0.315 [-0.090, 0.719]; p=0.15” |  |

*Why E20_main is the main estimate:* Main specification for task subgroup.

### E21 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_ai_use_freq_mean.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_main | main | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_ai_use_freq_mean | Interaction model |  |  |  |  |  |  | 148 | -0.024 | -0.024 | interaction | score |  |  | 0.829 | 0.829 |  |  | p. 46 ✓ “survey_ai_use_freq_mean \| - \| Minimum interaction p \| 0.003 \| - \| Stage1 b=-0.024, p=0.829” |  |

*Why E21_main is the main estimate:* Main interaction specification.

### E22 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_ai_use_freq_mean.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_main | main | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_ai_use_freq_mean | Interaction model |  |  |  |  |  |  | 148 | 0.310 | 0.31 | interaction | score |  |  | 0.00335 | 0.00335 |  |  | p. 46 ✓ “Stage1 b=-0.024, p=0.829; Stage2 b=0.310, p=0.00335” |  |

*Why E22_main is the main estimate:* Main interaction specification.

### E23 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_ai_optimism_mean.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_ai_optimism_mean | Interaction model |  |  |  |  |  |  | 148 | -0.059 | -0.059 | interaction | score |  |  | 0.528 | 0.528 |  |  | p. 46 ✓ “survey_ai_optimism_mean \| - \| Minimum interaction p \| 0.021 \| - \| Stage1 b=-0.059, p=0.528” |  |

*Why E23_main is the main estimate:* Main interaction specification.

### E24 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_ai_optimism_mean.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_main | main | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_ai_optimism_mean | Interaction model |  |  |  |  |  |  | 148 | 0.214 | 0.214 | interaction | score |  |  | 0.0207 | 0.0207 |  |  | p. 46 ✓ “Stage1 b=-0.059, p=0.528; Stage2 b=0.214, p=0.0207” |  |

*Why E24_main is the main estimate:* Main interaction specification.

### E25 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_openness_range.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_main | main | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_openness_range | Interaction model |  |  |  |  |  |  | 148 | -0.024 | -0.024 | interaction | score |  |  | 0.823 | 0.823 |  |  | p. 46 ✓ “survey_openness_range \| - \| Minimum interaction p \| 0.028 \| - \| Stage1 b=-0.024, p=0.823” |  |

*Why E25_main is the main estimate:* Main interaction specification.

### E26 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_openness_range.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_main | main | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_openness_range | Interaction model |  |  |  |  |  |  | 148 | 0.233 | 0.233 | interaction | score |  |  | 0.028 | 0.028 |  |  | p. 46 ✓ “Stage1 b=-0.024, p=0.823; Stage2 b=0.233, p=0.028” |  |

*Why E26_main is the main estimate:* Main interaction specification.

### E27 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_openness_sd.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_main | main | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_openness_sd | Interaction model |  |  |  |  |  |  | 148 | -0.032 | -0.032 | interaction | score |  |  | 0.765 | 0.765 |  |  | p. 46 ✓ “survey_openness_sd \| - \| Minimum interaction p \| 0.031 \| - \| Stage1 b=-0.032, p=0.765” |  |

*Why E27_main is the main estimate:* Main interaction specification.

### E28 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_openness_sd.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_main | main | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_openness_sd | Interaction model |  |  |  |  |  |  | 148 | 0.233 | 0.233 | interaction | score |  |  | 0.0306 | 0.0306 |  |  | p. 46 ✓ “Stage1 b=-0.032, p=0.765; Stage2 b=0.233, p=0.0306” |  |

*Why E28_main is the main estimate:* Main interaction specification.

### E29 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_conscientiousness_sd.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_main | main | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_conscientiousness_sd | Interaction model |  |  |  |  |  |  | 148 | 0.081 | 0.081 | interaction | score |  |  | 0.493 | 0.493 |  |  | p. 46 ✓ “survey_conscientiousness_sd \| - \| Minimum interaction p \| 0.042 \| - \| Stage1 b=0.081, p=0.493” |  |

*Why E29_main is the main estimate:* Main interaction specification.

### E30 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_conscientiousness_sd.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_main | main | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_conscientiousness_sd | Interaction model |  |  |  |  |  |  | 148 | -0.108 | -0.108 | interaction | score |  |  | 0.338 | 0.338 |  |  | p. 46 ✓ “Stage1 b=0.081, p=0.493; Stage2 b=-0.108, p=0.338” |  |

*Why E30_main is the main estimate:* Main interaction specification.

### E31 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_conscientiousness_range.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_main | main | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_conscientiousness_range | Interaction model |  |  |  |  |  |  | 148 | 0.081 | 0.081 | interaction | score |  |  | 0.485 | 0.485 |  |  | p. 46 ✓ “survey_conscientiousness_range \| - \| Minimum interaction p \| 0.043 \| - \| Stage1 b=0.081, p=0.485” |  |

*Why E31_main is the main estimate:* Main interaction specification.

### E32 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_conscientiousness_range.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_main | main | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_conscientiousness_range | Interaction model |  |  |  |  |  |  | 148 | -0.112 | -0.112 | interaction | score |  |  | 0.31 | 0.31 |  |  | p. 46 ✓ “Stage1 b=0.081, p=0.485; Stage2 b=-0.112, p=0.31” |  |

*Why E32_main is the main estimate:* Main interaction specification.

### E33 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_ai_better_work_mean.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_main | main | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_ai_better_work_mean | Interaction model |  |  |  |  |  |  | 148 | -0.249 | -0.249 | interaction | score |  |  | 0.0461 | 0.0461 |  |  | p. 46 ✓ “survey_ai_better_work_mean \| - \| Minimum interaction p \| 0.046 \| - \| Stage1 b=-0.249, p=0.0461” |  |

*Why E33_main is the main estimate:* Main interaction specification.

### E34 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_ai_better_work_mean.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_main | main | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_ai_better_work_mean | Interaction model |  |  |  |  |  |  | 148 | 0.168 | 0.168 | interaction | score |  |  | 0.17 | 0.17 |  |  | p. 46 ✓ “Stage1 b=-0.249, p=0.0461; Stage2 b=0.168, p=0.17” |  |

*Why E34_main is the main estimate:* Main interaction specification.

### E35 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_age_sd.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_main | main | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_age_sd | Interaction model |  |  |  |  |  |  | 148 | 0.234 | 0.234 | interaction | score |  |  | 0.052 | 0.052 |  |  | p. 46 ✓ “survey_age_sd \| - \| Minimum interaction p \| 0.052 \| - \| Stage1 b=0.234, p=0.052” |  |

*Why E35_main is the main estimate:* Main interaction specification.

### E36 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Human-rated team creativity score, for survey_age_sd.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_main | main | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_age_sd | Interaction model |  |  |  |  |  |  | 148 | -0.048 | -0.048 | interaction | score |  |  | 0.688 | 0.688 |  |  | p. 46 ✓ “Stage1 b=0.234, p=0.052; Stage2 b=-0.048, p=0.688” |  |

*Why E36_main is the main estimate:* Main interaction specification.

### E37 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Quality dimension of creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_main | main | Supplementary Table 6, row Quality, C1-C4 | Welch-style condition comparison | 29 | 4.06 |  | 30 | 4.59 |  | 59 | g=0.77 | 0.77 | standardized_difference | SDs |  | [0.24, 1.3] | 0.004 | 0.004 |  |  | p. 33 ✓ “Quality \| C1-C4 \| C1 \| C4 \| 30 \| 29 \| 4.59 \| 4.06 \| 0.522 \| [0.182, 0.863] \| g=0.77” |  |

*Why E37_main is the main estimate:* Main specification from the planned contrasts.

### E38 — In Task1, C3 (Full-process AI) versus C4 (No AI) on Quality dimension of creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_main | main | Supplementary Table 6, row Quality, C3-C4 | Welch-style condition comparison | 29 | 4.06 |  | 30 | 4.56 |  | 59 | g=0.81 | 0.81 | standardized_difference | SDs |  | [0.28, 1.35] | 0.003 | 0.003 |  |  | p. 33 ✓ “Quality \| C3-C4 \| C3 \| C4 \| 30 \| 29 \| 4.56 \| 4.06 \| 0.496 \| [0.187, 0.804] \| g=0.81” |  |

*Why E38_main is the main estimate:* Main specification from the planned contrasts.

### E39 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Quality dimension of creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_main | main | Supplementary Table 7, row Quality, C2-C4 | Welch-style condition comparison | 29 | 4.06 |  | 30 | 4.23 |  | 59 | g=0.26 | 0.26 | standardized_difference | SDs |  | [-0.26, 0.77] | 0.326 | 0.326 |  |  | p. 34 ✓ “Quality \| C2-C4 \| C2 \| C4 \| 30 \| 29 \| 4.23 \| 4.06 \| 0.167 \| [-0.164, 0.498] \| g=0.26” |  |

*Why E39_main is the main estimate:* Main specification from the planned contrasts.

### E40 — In Task1, C5 (Divergent AI + warning) versus C4 (No AI) on Quality dimension of creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_main | main | Supplementary Table 7, row Quality, C5-C4 | Welch-style condition comparison | 29 | 4.06 |  | 29 | 4.38 |  | 58 | g=0.45 | 0.45 | standardized_difference | SDs |  | [-0.07, 0.97] | 0.086 | 0.086 |  |  | p. 34 ✓ “Quality \| C5-C4 \| C5 \| C4 \| 29 \| 29 \| 4.38 \| 4.06 \| 0.317 \| [-0.039, 0.673] \| g=0.45” |  |

*Why E40_main is the main estimate:* Main specification from the planned contrasts.

### E41 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Appropriateness dimension of creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_main | main | Supplementary Table 6, row Appropriateness, C1-C4 | Welch-style condition comparison | 29 | 4.47 |  | 30 | 5.02 |  | 59 | g=1.04 | 1.04 | standardized_difference | SDs |  | [0.5, 1.58] | 0.001 | <0.001 |  |  | p. 33 ✓ “Appropriateness \| C1-C4 \| C1 \| C4 \| 30 \| 29 \| 5.02 \| 4.47 \| 0.555 \| [0.286, 0.825] \| g=1.04” |  |

*Why E41_main is the main estimate:* Main specification from the planned contrasts.

### E42 — In Task1, C3 (Full-process AI) versus C4 (No AI) on Appropriateness dimension of creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_main | main | Supplementary Table 6, row Appropriateness, C3-C4 | Welch-style condition comparison | 29 | 4.47 |  | 30 | 4.94 |  | 59 | g=0.88 | 0.88 | standardized_difference | SDs |  | [0.34, 1.41] | 0.001 | 0.001 |  |  | p. 33 ✓ “Appropriateness \| C3-C4 \| C3 \| C4 \| 30 \| 29 \| 4.94 \| 4.47 \| 0.476 \| [0.203, 0.749] \| g=0.88” |  |

*Why E42_main is the main estimate:* Main specification from the planned contrasts.

### E43 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Appropriateness dimension of creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_main | main | Supplementary Table 7, row Appropriateness, C2-C4 | Welch-style condition comparison | 29 | 4.47 |  | 30 | 4.69 |  | 59 | g=0.43 | 0.43 | standardized_difference | SDs |  | [-0.09, 0.94] | 0.105 | 0.105 |  |  | p. 34 ✓ “Appropriateness \| C2-C4 \| C2 \| C4 \| 30 \| 29 \| 4.69 \| 4.47 \| 0.223 \| [-0.042, 0.489] \| g=0.43” |  |

*Why E43_main is the main estimate:* Main specification from the planned contrasts.

### E44 — In Task1, C5 (Divergent AI + warning) versus C4 (No AI) on Appropriateness dimension of creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_main | main | Supplementary Table 7, row Appropriateness, C5-C4 | Welch-style condition comparison | 29 | 4.47 |  | 29 | 4.7 |  | 58 | g=0.38 | 0.38 | standardized_difference | SDs |  | [-0.14, 0.9] | 0.148 | 0.148 |  |  | p. 34 ✓ “Appropriateness \| C5-C4 \| C5 \| C4 \| 29 \| 29 \| 4.70 \| 4.47 \| 0.227 \| [-0.076, 0.531] \| g=0.38” |  |

*Why E44_main is the main estimate:* Main specification from the planned contrasts.

### E45 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Elaboration dimension of creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_main | main | Supplementary Table 6, row Elaboration, C1-C4 | Welch-style condition comparison | 29 | 3.69 |  | 30 | 4.56 |  | 59 | g=1.35 | 1.35 | standardized_difference | SDs |  | [0.79, 1.92] | 0.001 | <0.001 |  |  | p. 33 ✓ “Elaboration \| C1-C4 \| C1 \| C4 \| 30 \| 29 \| 4.56 \| 3.69 \| 0.871 \| [0.549, 1.194] \| g=1.35” |  |

*Why E45_main is the main estimate:* Main specification from the planned contrasts.

### E46 — In Task1, C3 (Full-process AI) versus C4 (No AI) on Elaboration dimension of creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_main | main | Supplementary Table 6, row Elaboration, C3-C4 | Welch-style condition comparison | 29 | 3.69 |  | 30 | 4.35 |  | 59 | g=0.99 | 0.99 | standardized_difference | SDs |  | [0.45, 1.53] | 0.001 | <0.001 |  |  | p. 33 ✓ “Elaboration \| C3-C4 \| C3 \| C4 \| 30 \| 29 \| 4.35 \| 3.69 \| 0.659 \| [0.326, 0.993] \| g=0.99” |  |

*Why E46_main is the main estimate:* Main specification from the planned contrasts.

### E47 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Elaboration dimension of creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_main | main | Supplementary Table 7, row Elaboration, C2-C4 | Welch-style condition comparison | 29 | 3.69 |  | 30 | 4.07 |  | 59 | g=0.57 | 0.57 | standardized_difference | SDs |  | [0.05, 1.09] | 0.03 | 0.030 |  |  | p. 34 ✓ “Elaboration \| C2-C4 \| C2 \| C4 \| 30 \| 29 \| 4.07 \| 3.69 \| 0.382 \| [0.045, 0.718] \| g=0.57” |  |

*Why E47_main is the main estimate:* Main specification from the planned contrasts.

### E48 — In Task1, C5 (Divergent AI + warning) versus C4 (No AI) on Elaboration dimension of creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_main | main | Supplementary Table 7, row Elaboration, C5-C4 | Welch-style condition comparison | 29 | 3.69 |  | 29 | 4.11 |  | 58 | g=0.63 | 0.63 | standardized_difference | SDs |  | [0.1, 1.16] | 0.018 | 0.018 |  |  | p. 34 ✓ “Elaboration \| C5-C4 \| C5 \| C4 \| 29 \| 29 \| 4.11 \| 3.69 \| 0.417 \| [0.081, 0.753] \| g=0.63” |  |

*Why E48_main is the main estimate:* Main specification from the planned contrasts.

### E49 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Text quality dimension, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_main | main | Supplementary Table 6, row Text quality, C1-C4 | Welch-style condition comparison | 29 | 3.84 |  | 30 | 4.46 |  | 59 | g=1.04 | 1.04 | standardized_difference | SDs |  | [0.49, 1.58] | 0.001 | <0.001 |  |  | p. 33 ✓ “Text quality \| C1-C4 \| C1 \| C4 \| 30 \| 29 \| 4.46 \| 3.84 \| 0.616 \| [0.318, 0.913] \| g=1.04” |  |

*Why E49_main is the main estimate:* Main specification from the planned contrasts.

### E50 — In Task1, C3 (Full-process AI) versus C4 (No AI) on Text quality dimension, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_main | main | Supplementary Table 6, row Text quality, C3-C4 | Welch-style condition comparison | 29 | 3.84 |  | 30 | 4.29 |  | 59 | g=0.68 | 0.68 | standardized_difference | SDs |  | [0.16, 1.21] | 0.01 | 0.010 |  |  | p. 33 ✓ “Text quality \| C3-C4 \| C3 \| C4 \| 30 \| 29 \| 4.29 \| 3.84 \| 0.451 \| [0.120, 0.781] \| g=0.68” |  |

*Why E50_main is the main estimate:* Main specification from the planned contrasts.

### E51 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Text quality dimension, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_main | main | Supplementary Table 7, row Text quality, C2-C4 | Welch-style condition comparison | 29 | 3.84 |  | 30 | 3.97 |  | 59 | g=0.22 | 0.22 | standardized_difference | SDs |  | [-0.29, 0.74] | 0.386 | 0.386 |  |  | p. 34 ✓ “Text quality \| C2-C4 \| C2 \| C4 \| 30 \| 29 \| 3.97 \| 3.84 \| 0.122 \| [-0.152, 0.396] \| g=0.22” |  |

*Why E51_main is the main estimate:* Main specification from the planned contrasts.

### E52 — In Task1, C5 (Divergent AI + warning) versus C4 (No AI) on Text quality dimension, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_main | main | Supplementary Table 7, row Text quality, C5-C4 | Welch-style condition comparison | 29 | 3.84 |  | 29 | 4.22 |  | 58 | g=0.64 | 0.64 | standardized_difference | SDs |  | [0.12, 1.17] | 0.016 | 0.016 |  |  | p. 34 ✓ “Text quality \| C5-C4 \| C5 \| C4 \| 29 \| 29 \| 4.22 \| 3.84 \| 0.375 \| [0.080, 0.671] \| g=0.64” |  |

*Why E52_main is the main estimate:* Main specification from the planned contrasts.

### E53 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Originality composite score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_main | main | Supplementary Table 6, row Originality, C1-C4 | Welch-style condition comparison | 29 | 4.46 |  | 30 | 4.88 |  | 59 | g=0.58 | 0.58 | standardized_difference | SDs |  | [0.05, 1.1] | 0.03 | 0.030 |  |  | p. 33 ✓ “Originality \| C1-C4 \| C1 \| C4 \| 30 \| 29 \| 4.88 \| 4.46 \| 0.422 \| [0.051, 0.792] \| g=0.58” |  |

*Why E53_main is the main estimate:* Main specification from the planned contrasts.

### E54 — In Task1, C3 (Full-process AI) versus C4 (No AI) on Originality composite score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_main | main | Supplementary Table 6, row Originality, C3-C4 | Welch-style condition comparison | 29 | 4.46 |  | 30 | 4.88 |  | 59 | g=0.62 | 0.62 | standardized_difference | SDs |  | [0.09, 1.14] | 0.021 | 0.021 |  |  | p. 33 ✓ “Originality \| C3-C4 \| C3 \| C4 \| 30 \| 29 \| 4.88 \| 4.46 \| 0.421 \| [0.074, 0.768] \| g=0.62” |  |

*Why E54_main is the main estimate:* Main specification from the planned contrasts.

### E55 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Originality composite score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_main | main | Supplementary Table 7, row Originality, C2-C4 | Welch-style condition comparison | 29 | 4.46 |  | 30 | 4.57 |  | 59 | g=0.14 | 0.14 | standardized_difference | SDs |  | [-0.37, 0.65] | 0.59 | 0.590 |  |  | p. 34 ✓ “Originality \| C2-C4 \| C2 \| C4 \| 30 \| 29 \| 4.57 \| 4.46 \| 0.104 \| [-0.273, 0.481] \| g=0.14” |  |

*Why E55_main is the main estimate:* Main specification from the planned contrasts.

### E56 — In Task1, C5 (Divergent AI + warning) versus C4 (No AI) on Originality composite score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56_main | main | Supplementary Table 7, row Originality, C5-C4 | Welch-style condition comparison | 29 | 4.46 |  | 29 | 4.76 |  | 58 | g=0.38 | 0.38 | standardized_difference | SDs |  | [-0.14, 0.9] | 0.145 | 0.145 |  |  | p. 34 ✓ “Originality \| C5-C4 \| C5 \| C4 \| 29 \| 29 \| 4.76 \| 4.46 \| 0.300 \| [-0.098, 0.698] \| g=0.38” |  |

*Why E56_main is the main estimate:* Main specification from the planned contrasts.

### E57 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Alpha diversity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57_main | main | Supplementary Table 16, row Alpha diversity, Stage-1 AI available | OLS timing model |  |  |  |  |  |  | 148 | 0.033 | 0.033 | mean_difference | TF-IDF distance | 0.008 | [0.018, 0.049] | 3.6e-05 | 3.6e-05 |  |  | p. 24 ✓ “Alpha diversity \| alpha_diversity \| Stage-1 AI available \| 0.033 \| 0.008 \| 0.033 [0.018, 0.049]; p=3.6e-05” |  |

*Why E57_main is the main estimate:* Main specification for the mechanism timing model.

### E58 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Alpha diversity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E58_main | main | Supplementary Table 16, row Alpha diversity, Stage-2 AI available | OLS timing model |  |  |  |  |  |  | 148 | 0.032 | 0.032 | mean_difference | TF-IDF distance | 0.009 | [0.015, 0.049] | 0.00027 | 0.00027 |  |  | p. 24 ✓ “Alpha diversity \| alpha_diversity \| Stage-2 AI available \| 0.032 \| 0.009 \| 0.032 [0.015, 0.049]; p=0.00027” |  |

*Why E58_main is the main estimate:* Main specification for the mechanism timing model.

### E59 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Stage-1 chat substance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E59_main | main | Supplementary Table 16, row Stage-1 chat characters, Stage-1 AI available | OLS timing model |  |  |  |  |  |  | 148 | 1022.171 | 1022.171 | mean_difference | characters | 227.392 | [576.492, 1467.85] | 7e-06 | 7e-06 |  |  | p. 24 ✓ “Stage-1 chat characters \| chat_raw_chars_s1 \| Stage-1 AI available \| 1022.171 \| 227.392” |  |

*Why E59_main is the main estimate:* Main specification for the mechanism timing model.

### E60 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Stage-1 chat substance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E60_main | main | Supplementary Table 16, row Stage-1 chat characters, Stage-2 AI available | OLS timing model |  |  |  |  |  |  | 148 | -21.480 | -21.48 | mean_difference | characters | 75.645 | [-169.741, 126.781] | 0.776 | 0.776 |  |  | p. 24 ✓ “Stage-1 chat characters \| chat_raw_chars_s1 \| Stage-2 AI available \| -21.480 \| 75.645” |  |

*Why E60_main is the main estimate:* Main specification for the mechanism timing model.

### E61 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Rated proposal count, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E61_main | main | Supplementary Table 16, row Proposal count, Stage-1 AI available | OLS timing model |  |  |  |  |  |  | 148 | 0.742 | 0.742 | mean_difference | count | 0.426 | [-0.092, 1.576] | 0.0812 | 0.0812 |  |  | p. 24 ✓ “Proposal count \| n_proposals \| Stage-1 AI available \| 0.742 \| 0.426 \| 0.742 [-0.092, 1.576]; p=0.0812” |  |

*Why E61_main is the main estimate:* Main specification for the mechanism timing model.

### E62 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Rated proposal count, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E62_main | main | Supplementary Table 16, row Proposal count, Stage-2 AI available | OLS timing model |  |  |  |  |  |  | 148 | 1.526 | 1.526 | mean_difference | count | 0.542 | [0.465, 2.588] | 0.00484 | 0.00484 |  |  | p. 24 ✓ “Proposal count \| n_proposals \| Stage-2 AI available \| 1.526 \| 0.542 \| 1.526 [0.465, 2.588]; p=0.00484” |  |

*Why E62_main is the main estimate:* Main specification for the mechanism timing model.

### E63 — In Task1, C5 (Divergent AI + warning) versus C1 (Divergent AI) on Semantic proximity to AI, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E63_main | main | Supplementary Table 31, panel c, row C5 minus C1 | OLS model |  |  |  |  |  |  | 58 | -0.064 | -0.064 | mean_difference | score |  | [-0.109, -0.019] | 0.00539 | 0.00539 |  |  | p. 39 ✓ “Main Fig. 4 \| c \| Integration quality and evaluator bias \| OLS coefﬁcient model: warning_C5_vs_C1 \| Human creativity or AI-human leniency \| C5 minus C1 \| -0.064” |  |

*Why E63_main is the main estimate:* Main specification from the integration quality models.

### E64 — In Task1, C1 (Divergent AI) versus C4 (No AI) on AI-human divergence, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E64_main | main | Supplementary Table 26, row C1 minus C4 | OLS divergence model |  |  |  |  |  |  | 148 | 0.192 | 0.192 | mean_difference | z-score difference |  | [-0.475, 0.858] | 0.573 | 0.573 |  |  | p. 34 ✓ “AI-human divergence model \| C1 minus C4 \| rater_divergence_condition \| 148 \| Coefﬁcient \| 0.192” |  |

*Why E64_main is the main estimate:* Main specification for AI-human divergence model.

### E65 — In Task1, C2 (Convergent AI) versus C4 (No AI) on AI-human divergence, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E65_main | main | Supplementary Table 26, row C2 minus C4 | OLS divergence model |  |  |  |  |  |  | 148 | 0.668 | 0.668 | mean_difference | z-score difference |  | [-0.023, 1.359] | 0.0582 | 0.0582 |  |  | p. 34 ✓ “AI-human divergence model \| C2 minus C4 \| rater_divergence_condition \| 148 \| Coefﬁcient \| 0.668” |  |

*Why E65_main is the main estimate:* Main specification for AI-human divergence model.

### E66 — In Task1, C3 (Full-process AI) versus C4 (No AI) on AI-human divergence, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E66_main | main | Supplementary Table 26, row C3 minus C4 | OLS divergence model |  |  |  |  |  |  | 148 | 0.799 | 0.799 | mean_difference | z-score difference |  | [0.148, 1.449] | 0.0161 | 0.0161 |  |  | p. 34 ✓ “AI-human divergence model \| C3 minus C4 \| rater_divergence_condition \| 148 \| Coefﬁcient \| 0.799” |  |

*Why E66_main is the main estimate:* Main specification for AI-human divergence model.

### E67 — In Task1, C5 (Divergent AI + warning) versus C4 (No AI) on AI-human divergence, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E67_main | main | Supplementary Table 26, row C5 minus C4 | OLS divergence model |  |  |  |  |  |  | 148 | 0.154 | 0.154 | mean_difference | z-score difference |  | [-0.548, 0.857] | 0.667 | 0.667 |  |  | p. 34 ✓ “AI-human divergence model \| C5 minus C4 \| rater_divergence_condition \| 148 \| Coefﬁcient \| 0.154” |  |

*Why E67_main is the main estimate:* Main specification for AI-human divergence model.

### E68 — In Task1, C1 (Divergent AI) versus C4 (No AI) on AI-rated creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E68_main | main | Supplementary Table 22, row Stage-1 AI available | OLS timing model |  |  |  |  |  |  | 148 | 0.528 | 0.528 | mean_difference | score | 0.122 | [0.289, 0.767] | 1.5e-05 | 1.5e-05 |  |  | p. 30 ✓ “AI-rated creativity \| ai_pool_z_all10 \| Stage-1 AI available \| 0.528 \| 0.122 \| 0.528 [0.289, 0.767]; p=1.5e-05” |  |

*Why E68_main is the main estimate:* Main specification from the timing model for AI-rated creativity.

### E69 — In Task1, C2 (Convergent AI) versus C4 (No AI) on AI-rated creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E69_main | main | Supplementary Table 22, row Stage-2 AI available | OLS timing model |  |  |  |  |  |  | 148 | 0.491 | 0.491 | mean_difference | score | 0.132 | [0.232, 0.75] | 0.000204 | 0.000204 |  |  | p. 30 ✓ “AI-rated creativity \| ai_pool_z_all10 \| Stage-2 AI available \| 0.491 \| 0.132 \| 0.491 [0.232, 0.750]; p=0.000204” |  |

*Why E69_main is the main estimate:* Main specification from the timing model for AI-rated creativity.

### E70 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Total messages, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E70_main | main | Supplementary Table 18, panel null_total_interaction_paths, col A, row Stage-1 AI -> total messages | Mediation model A path |  |  |  |  |  |  | 148 | -15.933 | -15.933 | mean_difference | messages |  |  | 0.109 | 0.109 |  |  | p. 26 ✓ “null_total_interaction_paths \| stage1_total_messages \| stage1_ai \| total_messages \| Stage-1 AI -> total messages \| 148 \| -15.933” |  |

*Why E70_main is the main estimate:* Main mechanism indirect path diagnostic.

### E71 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Total messages, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E71_main | main | Supplementary Table 18, panel null_total_interaction_paths, col A, row Stage-2 AI -> total messages | Mediation model A path |  |  |  |  |  |  | 148 | -13.275 | -13.275 | mean_difference | messages |  |  | 0.242 | 0.242 |  |  | p. 26 ✓ “null_total_interaction_paths \| stage2_total_messages \| stage2_ai \| total_messages \| Stage-2 AI -> total messages \| 148 \| -13.275” |  |

*Why E71_main is the main estimate:* Main mechanism indirect path diagnostic.

### E72 — In Task1, C1 (Divergent AI) versus C4 (No AI) on Total chat characters, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E72_main | main | Supplementary Table 18, panel null_total_interaction_paths, col A, row Stage-1 AI -> total chars | Mediation model A path |  |  |  |  |  |  | 148 | 2036.773 | 2036.773 | mean_difference | characters |  |  | 0.001 | <0.001 |  |  | p. 26 ✓ “null_total_interaction_paths \| stage1_total_chars \| stage1_ai \| total_chars \| Stage-1 AI -> total chars \| 148 \| 2036.773 \| <0.001” |  |

*Why E72_main is the main estimate:* Main mechanism indirect path diagnostic.

### E73 — In Task1, C2 (Convergent AI) versus C4 (No AI) on Total chat characters, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E73_main | main | Supplementary Table 18, panel null_total_interaction_paths, col A, row Stage-2 AI -> total chars | Mediation model A path |  |  |  |  |  |  | 148 | 1801.890 | 1801.89 | mean_difference | characters |  |  | 0.001 | <0.001 |  |  | p. 26 ✓ “null_total_interaction_paths \| stage2_total_chars \| stage2_ai \| total_chars \| Stage-2 AI -> total chars \| 148 \| 1801.890 \| <0.001” |  |

*Why E73_main is the main estimate:* Main mechanism indirect path diagnostic.

### E74 — In Task1, C1 (Divergent AI) versus C4 (No AI) on LLM calls, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E74_main | main | Supplementary Table 18, panel null_total_interaction_paths, col A, row Stage-1 AI -> LLM calls | Mediation model A path |  |  |  |  |  |  | 118 | 7.956 | 7.956 | mean_difference | calls |  |  | 0.001 | <0.001 |  |  | p. 26 ✓ “null_total_interaction_paths \| stage1_llm_calls \| stage1_ai \| llm_n \| Stage-1 AI -> LLM calls \| 118 \| 7.956 \| <0.001” |  |

*Why E74_main is the main estimate:* Main mechanism indirect path diagnostic.

### E75 — In Task1, C2 (Convergent AI) versus C4 (No AI) on LLM calls, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E75_main | main | Supplementary Table 18, panel null_total_interaction_paths, col A, row Stage-2 AI -> LLM calls | Mediation model A path |  |  |  |  |  |  | 118 | 6.731 | 6.731 | mean_difference | calls |  |  | 0.001 | <0.001 |  |  | p. 26 ✓ “null_total_interaction_paths \| stage2_llm_calls \| stage2_ai \| llm_n \| Stage-2 AI -> LLM calls \| 118 \| 6.731 \| <0.001” |  |

*Why E75_main is the main estimate:* Main mechanism indirect path diagnostic.

### Effect estimates in the exhibits that belong to no estimand

- Supplementary Table 8, Corrected timing model OLS coefficients for cs_adj_mean: Timing effects for Human creativity beyond simple planned contrasts.
- Supplementary Table 9, Dimension timing models for Stage-1 and Stage-2 AI availability: Phase-specific effects on creativity dimensions beyond planned contrasts.
- Supplementary Table 10, Dimension timing models for full-process and warning increments: Increment effects of full-process and warning on creativity dimensions.
- Supplementary Table 17, Indirect paths through mechanism variables: Mediation indirect effects for diversity, stage-1 chat, and proposal count.
- Supplementary Table 21, Provenance-creativity models and method agreement: Associations between AI content integration and creativity.
- Supplementary Table 22, Full-process and warning increments for semantic provenance and AI-rated creativity: Increment timing effects on AI-rated outcomes.
- Supplementary Table 27, Regression details for timing and dimension panels: Crosswalk tables corresponding to previously reported timing model coefficients.
- Supplementary Table 29, Regression details for robustness checks: Crosswalk tables corresponding to robustness bounds and specifications.
- Supplementary Table 30, Regression details for mechanism panels: Crosswalk tables corresponding to mechanism timing model coefficients.
- Supplementary Table 31, Regression details for integration and evaluator-bias models: Crosswalk tables corresponding to warning, integration, and leniency models.
- Supplementary Table 32, Regression details for semantic-provenance robustness: Crosswalk tables corresponding to provenance measure associations.
- Supplementary Table 33, Regression details for mechanism robustness: Crosswalk tables corresponding to bootstrap indirect effects.
- Supplementary Table 34, Regression details for AI-rater divergence diagnostics: Crosswalk tables corresponding to divergence timing model coefficients.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "online_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "team" (p. 21 ✓) |
| data_source | ["experimental_data"] (p. 21 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 444 (p. 1 ✓) |
| preregistered | "yes" (p. 21 ✓) |
| incentivized | "yes" (p. 21 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "40-minute online product-design task" |
| task_label | "ideation" (p. 21 ✓) |
| soc_major_group | "27" (p. 21 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "C4 (No AI)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "three-person teams" (p. 1 ✓) |
| sample_population_type | "students" (p. 22 ✓) |
| sample_expertise | "novice" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["China"] (p. 1 ✓) |
| n_arm | 29 (p. 28 ✓) |
| arm_description | "No AI access throughout the task." (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "C1 (Divergent AI)" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "three-person teams" (p. 1 ✓) |
| sample_population_type | "students" (p. 22 ✓) |
| sample_expertise | "novice" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["China"] (p. 1 ✓) |
| n_arm | 30 (p. 28 ✓) |
| arm_description | "AI access available only during the 15-minute divergent search stage." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek V3.2" (p. 22 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "C2 (Convergent AI)" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "three-person teams" (p. 1 ✓) |
| sample_population_type | "students" (p. 22 ✓) |
| sample_expertise | "novice" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["China"] (p. 1 ✓) |
| n_arm | 30 (p. 28 ✓) |
| arm_description | "AI access available only during the 15-minute convergent selection stage." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek V3.2" (p. 22 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "C3 (Full-process AI)" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "three-person teams" (p. 1 ✓) |
| sample_population_type | "students" (p. 22 ✓) |
| sample_expertise | "novice" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["China"] (p. 1 ✓) |
| n_arm | 30 (p. 28 ✓) |
| arm_description | "AI access available throughout all stages of the task." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek V3.2" (p. 22 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "C5 (Divergent AI + warning)" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "three-person teams" (p. 1 ✓) |
| sample_population_type | "students" (p. 22 ✓) |
| sample_expertise | "novice" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["China"] (p. 1 ✓) |
| n_arm | 29 (p. 28 ✓) |
| arm_description | "AI access available only during Stage 1, accompanied by a generic warning to treat AI suggestions critically." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek V3.2" (p. 22 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

## The assembled record and its checks

1 task(s), 5 arm(s), 104 result row(s) (29 reference-arm rows, 104 marked main). Quotes found: 254/255.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Human-rated team creativity score | full sample |  | reference | ✓ | 29 | 4.35 |  |  |  |  | Supplementary Table 5, row Creativity score, C1-C4 |
| T1 | T1 | C | Human-rated team creativity score | full sample |  | main | ✓ | 30 | 4.86 |  | g=0.81 |  | 0.003 | Supplementary Table 5, row Creativity score, C1-C4 |
| T1 | T2 | C | Human-rated team creativity score | full sample |  | main | ✓ | 30 | 4.51 |  | g=0.25 |  | 0.328 | Supplementary Table 5, row Creativity score, C2-C4 |
| T1 | T3 | C | Human-rated team creativity score | full sample |  | main | ✓ | 30 | 4.81 |  | g=0.77 |  | 0.004 | Supplementary Table 5, row Creativity score, C3-C4 |
| T1 | T4 | C | Human-rated team creativity score | full sample |  | main | ✓ | 29 | 4.64 |  | g=0.43 |  | 0.104 | Supplementary Table 5, row Creativity score, C5-C4 |
| T1 | T2 |  | Human-rated team creativity score | full sample |  | reference | ✓ | 30 | 4.51 |  |  |  |  | Supplementary Table 5, row Creativity score, C1-C2 |
| T1 | T1 | T2 | Human-rated team creativity score | full sample |  | main | ✓ | 30 | 4.86 |  | g=0.58 |  | 0.027 | Supplementary Table 5, row Creativity score, C1-C2 |
| T1 | T1 |  | Human-rated team creativity score | full sample |  | reference | ✓ | 30 | 4.86 |  |  |  |  | Supplementary Table 5, row Creativity score, C3-C1 |
| T1 | T3 | T1 | Human-rated team creativity score | full sample |  | main | ✓ | 30 | 4.81 |  | g=-0.08 |  | 0.756 | Supplementary Table 5, row Creativity score, C3-C1 |
| T1 | T4 | T1 | Human-rated team creativity score | full sample |  | main | ✓ | 29 | 4.64 |  | g=-0.33 |  | 0.206 | Supplementary Table 5, row Creativity score, C5-C1 |
| T1 | T4 |  | Human-rated team creativity score | full sample |  | reference | ✓ | 29 | 4.64 |  |  |  |  | Supplementary Table 5, row Creativity score, C3-C5 |
| T1 | T3 | T4 | Human-rated team creativity score | full sample |  | main | ✓ | 30 | 4.81 |  | g=0.27 |  | 0.297 | Supplementary Table 5, row Creativity score, C3-C5 |
| T1 | C |  | Human-rated team creativity score | Backpack + pet |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 14, panel Task-speciﬁc contrasts, row Backpack + pet, C1-C4 |
| T1 | T1 | C | Human-rated team creativity score | Backpack + pet |  | main | ✓ |  |  |  | 1.113 |  | 0.016 | Supplementary Table 14, panel Task-speciﬁc contrasts, row Backpack + pet, C1-C4 |
| T1 | T3 | C | Human-rated team creativity score | Backpack + pet |  | main | ✓ |  |  |  | 1.282 |  | 0.008 | Supplementary Table 14, panel Task-speciﬁc contrasts, row Backpack + pet, C3-C4 |
| T1 | T2 | C | Human-rated team creativity score | Backpack + pet |  | main | ✓ |  |  |  | 0.501 |  | 0.151 | Supplementary Table 28, panel c, row C2_vs_C4 |
| T1 | T4 | C | Human-rated team creativity score | Backpack + pet |  | main | ✓ |  |  |  | 0.262 |  | 0.354 | Supplementary Table 28, panel c, row C5_vs_C4 |
| T1 | C |  | Human-rated team creativity score | Fridge + calendar |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 14, panel Task-speciﬁc contrasts, row Fridge + calendar, C1-C4 |
| T1 | T1 | C | Human-rated team creativity score | Fridge + calendar |  | main | ✓ |  |  |  | 0.403 |  | 0.374 | Supplementary Table 14, panel Task-speciﬁc contrasts, row Fridge + calendar, C1-C4 |
| T1 | T3 | C | Human-rated team creativity score | Fridge + calendar |  | main | ✓ |  |  |  | 0.217 |  | 0.629 | Supplementary Table 14, panel Task-speciﬁc contrasts, row Fridge + calendar, C3-C4 |
| T1 | T2 | C | Human-rated team creativity score | Fridge + calendar |  | main | ✓ |  |  |  | -0.404 |  | 0.143 | Supplementary Table 28, panel c, row C2_vs_C4 |
| T1 | T4 | C | Human-rated team creativity score | Fridge + calendar |  | main | ✓ |  |  |  | 0.228 |  | 0.505 | Supplementary Table 28, panel c, row C5_vs_C4 |
| T1 | C |  | Human-rated team creativity score | Shoes + map |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 14, panel Task-speciﬁc contrasts, row Shoes + map, C1-C4 |
| T1 | T1 | C | Human-rated team creativity score | Shoes + map |  | main | ✓ |  |  |  | 1.022 |  | 0.031 | Supplementary Table 14, panel Task-speciﬁc contrasts, row Shoes + map, C1-C4 |
| T1 | T3 | C | Human-rated team creativity score | Shoes + map |  | main | ✓ |  |  |  | 1.069 |  | 0.024 | Supplementary Table 14, panel Task-speciﬁc contrasts, row Shoes + map, C3-C4 |
| T1 | T2 | C | Human-rated team creativity score | Shoes + map |  | main | ✓ |  |  |  | 0.333 |  | 0.159 | Supplementary Table 28, panel c, row C2_vs_C4 |
| T1 | T4 | C | Human-rated team creativity score | Shoes + map |  | main | ✓ |  |  |  | 0.315 |  | 0.15 | Supplementary Table 28, panel c, row C5_vs_C4 |
| T1 | C |  | Human-rated team creativity score | survey_ai_use_freq_mean |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_ai_use_freq_mean |
| T1 | T1 | C | Human-rated team creativity score | survey_ai_use_freq_mean |  | main | ✓ |  |  |  | -0.024 |  | 0.829 | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_ai_use_freq_mean |
| T1 | T2 | C | Human-rated team creativity score | survey_ai_use_freq_mean |  | main | ✓ |  |  |  | 0.310 |  | 0.00335 | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_ai_use_freq_mean |
| T1 | C |  | Human-rated team creativity score | survey_ai_optimism_mean |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_ai_optimism_mean |
| T1 | T1 | C | Human-rated team creativity score | survey_ai_optimism_mean |  | main | ✓ |  |  |  | -0.059 |  | 0.528 | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_ai_optimism_mean |
| T1 | T2 | C | Human-rated team creativity score | survey_ai_optimism_mean |  | main | ✓ |  |  |  | 0.214 |  | 0.0207 | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_ai_optimism_mean |
| T1 | C |  | Human-rated team creativity score | survey_openness_range |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_openness_range |
| T1 | T1 | C | Human-rated team creativity score | survey_openness_range |  | main | ✓ |  |  |  | -0.024 |  | 0.823 | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_openness_range |
| T1 | T2 | C | Human-rated team creativity score | survey_openness_range |  | main | ✓ |  |  |  | 0.233 |  | 0.028 | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_openness_range |
| T1 | C |  | Human-rated team creativity score | survey_openness_sd |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_openness_sd |
| T1 | T1 | C | Human-rated team creativity score | survey_openness_sd |  | main | ✓ |  |  |  | -0.032 |  | 0.765 | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_openness_sd |
| T1 | T2 | C | Human-rated team creativity score | survey_openness_sd |  | main | ✓ |  |  |  | 0.233 |  | 0.0306 | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_openness_sd |
| T1 | C |  | Human-rated team creativity score | survey_conscientiousness_sd |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_conscientiousness_sd |
| T1 | T1 | C | Human-rated team creativity score | survey_conscientiousness_sd |  | main | ✓ |  |  |  | 0.081 |  | 0.493 | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_conscientiousness_sd |
| T1 | T2 | C | Human-rated team creativity score | survey_conscientiousness_sd |  | main | ✓ |  |  |  | -0.108 |  | 0.338 | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_conscientiousness_sd |
| T1 | C |  | Human-rated team creativity score | survey_conscientiousness_range |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_conscientiousness_range |
| T1 | T1 | C | Human-rated team creativity score | survey_conscientiousness_range |  | main | ✓ |  |  |  | 0.081 |  | 0.485 | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_conscientiousness_range |
| T1 | T2 | C | Human-rated team creativity score | survey_conscientiousness_range |  | main | ✓ |  |  |  | -0.112 |  | 0.31 | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_conscientiousness_range |
| T1 | C |  | Human-rated team creativity score | survey_ai_better_work_mean |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_ai_better_work_mean |
| T1 | T1 | C | Human-rated team creativity score | survey_ai_better_work_mean |  | main | ✓ |  |  |  | -0.249 |  | 0.0461 | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_ai_better_work_mean |
| T1 | T2 | C | Human-rated team creativity score | survey_ai_better_work_mean |  | main | ✓ |  |  |  | 0.168 |  | 0.17 | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_ai_better_work_mean |
| T1 | C |  | Human-rated team creativity score | survey_age_sd |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_age_sd |
| T1 | T1 | C | Human-rated team creativity score | survey_age_sd |  | main | ✓ |  |  |  | 0.234 |  | 0.052 | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_age_sd |
| T1 | T2 | C | Human-rated team creativity score | survey_age_sd |  | main | ✓ |  |  |  | -0.048 |  | 0.688 | Supplementary Table 19, panel Exploratory moderator screen, col Note, row survey_age_sd |
| T1 | C |  | Quality dimension of creativity | full sample |  | reference | ✓ | 29 | 4.06 |  |  |  |  | Supplementary Table 6, row Quality, C1-C4 |
| T1 | T1 | C | Quality dimension of creativity | full sample |  | main | ✓ | 30 | 4.59 |  | g=0.77 |  | 0.004 | Supplementary Table 6, row Quality, C1-C4 |
| T1 | T3 | C | Quality dimension of creativity | full sample |  | main | ✓ | 30 | 4.56 |  | g=0.81 |  | 0.003 | Supplementary Table 6, row Quality, C3-C4 |
| T1 | T2 | C | Quality dimension of creativity | full sample |  | main | ✓ | 30 | 4.23 |  | g=0.26 |  | 0.326 | Supplementary Table 7, row Quality, C2-C4 |
| T1 | T4 | C | Quality dimension of creativity | full sample |  | main | ✓ | 29 | 4.38 |  | g=0.45 |  | 0.086 | Supplementary Table 7, row Quality, C5-C4 |
| T1 | C |  | Appropriateness dimension of creativity | full sample |  | reference | ✓ | 29 | 4.47 |  |  |  |  | Supplementary Table 6, row Appropriateness, C1-C4 |
| T1 | T1 | C | Appropriateness dimension of creativity | full sample |  | main | ✓ | 30 | 5.02 |  | g=1.04 |  | <0.001 | Supplementary Table 6, row Appropriateness, C1-C4 |
| T1 | T3 | C | Appropriateness dimension of creativity | full sample |  | main | ✓ | 30 | 4.94 |  | g=0.88 |  | 0.001 | Supplementary Table 6, row Appropriateness, C3-C4 |
| T1 | T2 | C | Appropriateness dimension of creativity | full sample |  | main | ✓ | 30 | 4.69 |  | g=0.43 |  | 0.105 | Supplementary Table 7, row Appropriateness, C2-C4 |
| T1 | T4 | C | Appropriateness dimension of creativity | full sample |  | main | ✓ | 29 | 4.7 |  | g=0.38 |  | 0.148 | Supplementary Table 7, row Appropriateness, C5-C4 |
| T1 | C |  | Elaboration dimension of creativity | full sample |  | reference | ✓ | 29 | 3.69 |  |  |  |  | Supplementary Table 6, row Elaboration, C1-C4 |
| T1 | T1 | C | Elaboration dimension of creativity | full sample |  | main | ✓ | 30 | 4.56 |  | g=1.35 |  | <0.001 | Supplementary Table 6, row Elaboration, C1-C4 |
| T1 | T3 | C | Elaboration dimension of creativity | full sample |  | main | ✓ | 30 | 4.35 |  | g=0.99 |  | <0.001 | Supplementary Table 6, row Elaboration, C3-C4 |
| T1 | T2 | C | Elaboration dimension of creativity | full sample |  | main | ✓ | 30 | 4.07 |  | g=0.57 |  | 0.03 | Supplementary Table 7, row Elaboration, C2-C4 |
| T1 | T4 | C | Elaboration dimension of creativity | full sample |  | main | ✓ | 29 | 4.11 |  | g=0.63 |  | 0.018 | Supplementary Table 7, row Elaboration, C5-C4 |
| T1 | C |  | Text quality dimension | full sample |  | reference | ✓ | 29 | 3.84 |  |  |  |  | Supplementary Table 6, row Text quality, C1-C4 |
| T1 | T1 | C | Text quality dimension | full sample |  | main | ✓ | 30 | 4.46 |  | g=1.04 |  | <0.001 | Supplementary Table 6, row Text quality, C1-C4 |
| T1 | T3 | C | Text quality dimension | full sample |  | main | ✓ | 30 | 4.29 |  | g=0.68 |  | 0.01 | Supplementary Table 6, row Text quality, C3-C4 |
| T1 | T2 | C | Text quality dimension | full sample |  | main | ✓ | 30 | 3.97 |  | g=0.22 |  | 0.386 | Supplementary Table 7, row Text quality, C2-C4 |
| T1 | T4 | C | Text quality dimension | full sample |  | main | ✓ | 29 | 4.22 |  | g=0.64 |  | 0.016 | Supplementary Table 7, row Text quality, C5-C4 |
| T1 | C |  | Originality composite score | full sample |  | reference | ✓ | 29 | 4.46 |  |  |  |  | Supplementary Table 6, row Originality, C1-C4 |
| T1 | T1 | C | Originality composite score | full sample |  | main | ✓ | 30 | 4.88 |  | g=0.58 |  | 0.03 | Supplementary Table 6, row Originality, C1-C4 |
| T1 | T3 | C | Originality composite score | full sample |  | main | ✓ | 30 | 4.88 |  | g=0.62 |  | 0.021 | Supplementary Table 6, row Originality, C3-C4 |
| T1 | T2 | C | Originality composite score | full sample |  | main | ✓ | 30 | 4.57 |  | g=0.14 |  | 0.59 | Supplementary Table 7, row Originality, C2-C4 |
| T1 | T4 | C | Originality composite score | full sample |  | main | ✓ | 29 | 4.76 |  | g=0.38 |  | 0.145 | Supplementary Table 7, row Originality, C5-C4 |
| T1 | C |  | Alpha diversity | full sample |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 16, row Alpha diversity, Stage-1 AI available |
| T1 | T1 | C | Alpha diversity | full sample |  | main | ✓ |  |  |  | 0.033 | 0.008 | 3.6e-05 | Supplementary Table 16, row Alpha diversity, Stage-1 AI available |
| T1 | T2 | C | Alpha diversity | full sample |  | main | ✓ |  |  |  | 0.032 | 0.009 | 0.00027 | Supplementary Table 16, row Alpha diversity, Stage-2 AI available |
| T1 | C |  | Stage-1 chat substance | full sample |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 16, row Stage-1 chat characters, Stage-1 AI available |
| T1 | T1 | C | Stage-1 chat substance | full sample |  | main | ✓ |  |  |  | 1022.171 | 227.392 | 7e-06 | Supplementary Table 16, row Stage-1 chat characters, Stage-1 AI available |
| T1 | T2 | C | Stage-1 chat substance | full sample |  | main | ✓ |  |  |  | -21.480 | 75.645 | 0.776 | Supplementary Table 16, row Stage-1 chat characters, Stage-2 AI available |
| T1 | C |  | Rated proposal count | full sample |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 16, row Proposal count, Stage-1 AI available |
| T1 | T1 | C | Rated proposal count | full sample |  | main | ✓ |  |  |  | 0.742 | 0.426 | 0.0812 | Supplementary Table 16, row Proposal count, Stage-1 AI available |
| T1 | T2 | C | Rated proposal count | full sample |  | main | ✓ |  |  |  | 1.526 | 0.542 | 0.00484 | Supplementary Table 16, row Proposal count, Stage-2 AI available |
| T1 | T1 |  | Semantic proximity to AI | full sample |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 31, panel c, row C5 minus C1 |
| T1 | T4 | T1 | Semantic proximity to AI | full sample |  | main | ✓ |  |  |  | -0.064 |  | 0.00539 | Supplementary Table 31, panel c, row C5 minus C1 |
| T1 | C |  | AI-human divergence | full sample |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 26, row C1 minus C4 |
| T1 | T1 | C | AI-human divergence | full sample |  | main | ✓ |  |  |  | 0.192 |  | 0.573 | Supplementary Table 26, row C1 minus C4 |
| T1 | T2 | C | AI-human divergence | full sample |  | main | ✓ |  |  |  | 0.668 |  | 0.0582 | Supplementary Table 26, row C2 minus C4 |
| T1 | T3 | C | AI-human divergence | full sample |  | main | ✓ |  |  |  | 0.799 |  | 0.0161 | Supplementary Table 26, row C3 minus C4 |
| T1 | T4 | C | AI-human divergence | full sample |  | main | ✓ |  |  |  | 0.154 |  | 0.667 | Supplementary Table 26, row C5 minus C4 |
| T1 | C |  | AI-rated creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 22, row Stage-1 AI available |
| T1 | T1 | C | AI-rated creativity | full sample |  | main | ✓ |  |  |  | 0.528 | 0.122 | 1.5e-05 | Supplementary Table 22, row Stage-1 AI available |
| T1 | T2 | C | AI-rated creativity | full sample |  | main | ✓ |  |  |  | 0.491 | 0.132 | 0.000204 | Supplementary Table 22, row Stage-2 AI available |
| T1 | C |  | Total messages | full sample |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 18, panel null_total_interaction_paths, col A, row Stage-1 AI -> total messages |
| T1 | T1 | C | Total messages | full sample |  | main | ✓ |  |  |  | -15.933 |  | 0.109 | Supplementary Table 18, panel null_total_interaction_paths, col A, row Stage-1 AI -> total messages |
| T1 | T2 | C | Total messages | full sample |  | main | ✓ |  |  |  | -13.275 |  | 0.242 | Supplementary Table 18, panel null_total_interaction_paths, col A, row Stage-2 AI -> total messages |
| T1 | C |  | Total chat characters | full sample |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 18, panel null_total_interaction_paths, col A, row Stage-1 AI -> total chars |
| T1 | T1 | C | Total chat characters | full sample |  | main | ✓ |  |  |  | 2036.773 |  | <0.001 | Supplementary Table 18, panel null_total_interaction_paths, col A, row Stage-1 AI -> total chars |
| T1 | T2 | C | Total chat characters | full sample |  | main | ✓ |  |  |  | 1801.890 |  | <0.001 | Supplementary Table 18, panel null_total_interaction_paths, col A, row Stage-2 AI -> total chars |
| T1 | C |  | LLM calls | full sample |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 18, panel null_total_interaction_paths, col A, row Stage-1 AI -> LLM calls |
| T1 | T1 | C | LLM calls | full sample |  | main | ✓ |  |  |  | 7.956 |  | <0.001 | Supplementary Table 18, panel null_total_interaction_paths, col A, row Stage-1 AI -> LLM calls |
| T1 | T2 | C | LLM calls | full sample |  | main | ✓ |  |  |  | 6.731 |  | <0.001 | Supplementary Table 18, panel null_total_interaction_paths, col A, row Stage-2 AI -> LLM calls |

### Checks: 7 failing, 369 warnings

- **fail** `tasks[0].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 15): "combining two concepts into a product or service"
- **fail** `tasks[0].results[80].effect:ci_low` number_not_in_quote: ci_low = 576.492 does not appear in its quote
- **fail** `tasks[0].results[80].effect:ci_high` number_not_in_quote: ci_high = 1467.85 does not appear in its quote
- **fail** `tasks[0].results[80].effect:p_value` number_not_in_quote: p_value = 7e-06 does not appear in its quote
- **fail** `tasks[0].results[81].effect:ci_low` number_not_in_quote: ci_low = -169.741 does not appear in its quote
- **fail** `tasks[0].results[81].effect:ci_high` number_not_in_quote: ci_high = 126.781 does not appear in its quote
- **fail** `tasks[0].results[81].effect:p_value` number_not_in_quote: p_value = 0.776 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.28 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:ci_high` number_on_page_not_in_quote: ci_high = 1.34 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:p_value` number_on_page_not_in_quote: p_value = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.26 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.77 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:p_value` number_on_page_not_in_quote: p_value = 0.328 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.24 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:ci_high` number_on_page_not_in_quote: ci_high = 1.3 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:p_value` number_on_page_not_in_quote: p_value = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 58 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.09 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.95 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:p_value` number_on_page_not_in_quote: p_value = 0.104 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 60 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.06 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:ci_high` number_on_page_not_in_quote: ci_high = 1.1 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:p_value` number_on_page_not_in_quote: p_value = 0.027 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 60 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.59 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.43 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:p_value` number_on_page_not_in_quote: p_value = 0.756 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.84 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.18 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:p_value` number_on_page_not_in_quote: p_value = 0.206 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.24 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.78 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:p_value` number_on_page_not_in_quote: p_value = 0.297 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.24 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:ci_high` number_on_page_not_in_quote: ci_high = 1.3 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:p_value` number_on_page_not_in_quote: p_value = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.28 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:ci_high` number_on_page_not_in_quote: ci_high = 1.35 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:p_value` number_on_page_not_in_quote: p_value = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:n_obs` number_on_page_not_in_quote: n_obs = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.77 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:p_value` number_on_page_not_in_quote: p_value = 0.326 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 58 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 5 of 5; outcomes 15 of 15
- estimands: 75 in both runs, 0 only here, 0 only in r2
- estimates: 75 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 4/4, arms 40/40
- design cells over 0 runs and the primary: 55 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'lab_rct' by 2 of 3 readings; also online_rct (1)
- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('productivity',) (1)
