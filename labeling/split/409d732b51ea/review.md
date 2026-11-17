# Split extraction, a trial — Creative or uncreative partner: Comparing humans and AI in collaborative creative tasks (409d732b51ea)

Four passes run 2026-11-18 00:43 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 128,276 input and 89,672 output tokens, about $1.33. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Alternate Uses Task (AUT) | Participants collaborate in pairs to generate creative uses for everyday objects in a turn-taking format. | US residents from Prolific | p. 3 ✓ “The core experimental session consisted of two trials of the Alternate Uses Task (AUT) and a short story writing task, both utilizing a structured turn-taking format.” |
| T2 | Creative Short Story Task | Participants collaborate to construct a narrative based on three provided words, contributing one sentence per turn. | US residents from Prolific | p. 4 ✓ “In the creative short story task, participants constructed a narrative based on a given set of three words (“stamp-letter-send”) and alternate with their partner (human or AI)” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2 | yes | no_ai_concurrent | Human-Human condition | Participants were paired with another human participant. | US residents from Prolific | 136 | p. 5 ✓ “208 72 136” | p. 3 ✓ “Upon taking part in the study, participants were randomly assigned to either a human-AI (72 pairs) or human-human (68 pairs) condition.” |
| T1 | T1, T2 |  |  | Human-AI condition | Participants were paired with ChatGPT-4o. | US residents from Prolific | 72 | p. 5 ✓ “208 72 136” | p. 3 ✓ “Upon taking part in the study, participants were randomly assigned to either a human-AI (72 pairs) or human-human (68 pairs) condition.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | AUT originality score | score | up | performance | rating | productivity_quality | output | Assessed using Cross-Lingual Alternate Uses Scoring (CLAUS) | p. 4 ✓ “Originality of AUT responses was assessed using Cross-Lingual Alternate Uses Scoring (CLAUS) (Patterson et al., 2025), a transformer model fine-tuned to match human ratings” |
| O2 | Variance of AUT originality scores | variance | up | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Levene's test for homogeneity of variance on originality scores | p. 7 ✓ “For the first analysis using the median as the center, Levene's test indicated a marginal significance difference in the variance of scores between the two conditions” |
| O3 | Semantic distance between consecutive AUT responses | semantic distance (1 - cosine similarity) | up | performance | other | output_diversity | output | Pairwise semantic distances using cosine similarity of sentence embeddings from a multilingual sentence transformer model | p. 5 ✓ “similarity between consecutive response embeddings, where higher values indicate greater conceptual divergence” |
| O4 | Elaboration of AUT responses | words | up | performance | other | productivity_time | output | Word count | p. 5 ✓ “We expected that AI collaborations to yield higher elaboration (word count) in hypothesis 3, as AI can rapidly expand ideas with detailed explanations.” |
| O5 | Originality of creative short stories | score | up | performance | rating | productivity_quality | output | Assessed using a linear mixed-effects model for originality accuracy | p. 9 ✓ “Following the model indicated in the pre-registration, a linear mixed-effects model was conducted to examine the effects of condition and participant role on originality” |
| O6 | Diversity contribution score of short stories | score | up | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Sentence-BERT sentence embeddings calculating mean pairwise cosine dissimilarity | p. 5 ✓ “To assess the unique impact of each text, a diversity contribution score was computed by subtracting the group's diversity score (calculated without that text) from the total diversity score.” |
| O7 | Semantic distance across sentences in short stories | semantic distance | up | performance | other | output_diversity | output | Forward flow analysis with the sequence of sentences | p. 9 ✓ “Exploratory forward flow analysis with the sequence of sentences in the creative short story task revealed no main effect of running sequence” |
| O8 | Elaboration of short stories | words | up | performance | other | productivity_time | output | Story word count | p. 9 ✓ “a separate linear mixed-effects model was conducted to examine elaboration, operationalized as story word count, with condition and participant role as predictors” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Role A |  | ai_vs_no_ai |  | Table 2 | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on AUT originality score, for Role A. | p. 5 ✓ “The Human-Human condition showed a negative effect (B = -0.065, SE = 0.007, t = -9.69, p < .001), while participant role B had a small but significant positive effect” |
| E2 | T1 | T1 vs C | O1 | Role B vs Role A |  | interaction |  | Table 2 | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on AUT originality score, for Role B vs Role A. | p. 6 ✓ “Additionally, a significant interaction between the Human-Human condition and participant role B was observed (B = -0.021, SE = 0.007, t = -2.87, p = .005)” |
| E3 | T1 | T1 vs C | O1 | Role A |  | ai_vs_no_ai |  | Table 2 | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on AUT originality score, for Role A. | p. 6 ✓ “The inclusion of covariates eliminated both the main effect of condition (B = 0.010, SE = 0.008, t = 1.28, p = .201), and the condition × participant role interaction” |
| E4 | T1 | T1 vs C | O1 | Role B vs Role A |  | interaction |  | Table 2 | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on AUT originality score, for Role B vs Role A. | p. 6 ✓ “The inclusion of covariates eliminated both the main effect of condition (B = 0.010, SE = 0.008, t = 1.28, p = .201), and the condition × participant role interaction” |
| E5 | T1 | T1 vs C | O1 | human responses only, Role A |  | ai_vs_no_ai |  | Table 2 | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on AUT originality score, for human responses only, Role A. | p. 6 ✓ “In this restricted sample, the condition effect re-emerged as significant (B = 0.0293, SE = 0.0104, t = 2.83, p = .005), with human-human pairs showing more originality.” |
| E6 | T1 | T1 vs C | O1 | human responses only, Role B vs Role A |  | interaction |  | Table 2, Fig. 3 | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on AUT originality score, for human responses only, Role B vs Role A. | p. 6 ✓ “However, the condition × participant role interaction remained non-significant (B = 0.0119, SE = 0.0106, t = 1.12, p = .263), suggesting that partner role did not substantially moderate the effect of condition.” |
| E7 | T1 | T1 vs C | O1 | randomly selected humans only |  | ai_vs_no_ai |  |  | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on AUT originality score, for randomly selected humans only. | p. 7 ✓ “Results were largely the same, with humans in the human-human condition scoring higher than the human in the AI partner condition, B = 0.027, SE = 0.011, t(175.5) = 2.518, p = .013.” |
| E8 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Fig. 4 | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Variance of AUT originality scores, for full sample. | p. 7 ✓ “For the first analysis using the median as the center, Levene's test indicated a marginal significance difference in the variance of scores between the two conditions, F(1, 3036) = 3.72, p = .054.” |
| E9 | T1 | T1 vs C | O2 | human responses only |  | ai_vs_no_ai |  |  | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Variance of AUT originality scores, for human responses only. | p. 7 ✓ “However, removing the AI's responses indicated no difference, F(1, 2132) = 0.15, p = .70.” |
| E10 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Fig. 5 | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Semantic distance between consecutive AUT responses, for full sample. | p. 7 ✓ “The model revealed a significant main effect of condition, (B = 0.091, SE = 0.014, t = 6.34, p < .001) and running idea sequence (B = 0.003, SE = 0.001, t = 2.43, p = .015) and no significant interaction (p = .50).” |
| E11 | T1 | T1 vs C | O3 | by sequence position |  | interaction |  |  | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Semantic distance between consecutive AUT responses, for by sequence position. | p. 7 ✓ “The model revealed a significant main effect of condition, (B = 0.091, SE = 0.014, t = 6.34, p < .001) and running idea sequence (B = 0.003, SE = 0.001, t = 2.43, p = .015) and no significant interaction (p = .50).” |
| E12 | T1 | T1 vs C | O3 | human responses only |  | ai_vs_no_ai |  |  | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Semantic distance between consecutive AUT responses, for human responses only. | p. 7 ✓ “The model revealed a significant main effect of condition (B = 0.064, SE = 0.024, t = 2.65, p = .008).” |
| E13 | T1 | T1 vs C | O3 | human responses only, by sequence position |  | interaction |  |  | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Semantic distance between consecutive AUT responses, for human responses only, by sequence position. | p. 7 ✓ “Running sequence (p = .47) and their interaction (p = .34) were both not significant.” |
| E14 | T1 | T1 vs C | O4 | Role A |  | ai_vs_no_ai |  | Table 3 | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Elaboration of AUT responses, for Role A. | p. 7 ✓ “The initial model (N = 2970 observations) with condition, participant role, scaled DAT score, and condition x participant role interaction revealed significant effects for all predictors (ps < 0.001)” |
| E15 | T1 | T1 vs C | O4 | Role B vs Role A |  | interaction |  | Table 3, Fig. 6 | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Elaboration of AUT responses, for Role B vs Role A. | p. 7 ✓ “There were also significant positive effects for the scaled DAT score (B = 2.12, SE = 0.14, t = 14.73, p < .001) and a condition × role interaction (B = -2.44, SE = 0.47, t = -5.20, p < .001) (see Fig. 6).” |
| E16 | T1 | T1 vs C | O4 | Role A |  | ai_vs_no_ai |  | Table 3 | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Elaboration of AUT responses, for Role A. | p. 7 ✓ “When adding item type and fluency covariates (N = 2970), the model showed comparable effects with significant negative fluency effects (B = -0.31, SE = 0.05, t = -5.88, p < .001)” |
| E17 | T1 | T1 vs C | O4 | Role B vs Role A |  | interaction |  | Table 3 | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Elaboration of AUT responses, for Role B vs Role A. | p. 7 ✓ “It maintained similar effects for the scaled DAT score (B = 2.09, SE = 0.14, t = 14.78, p < .001) while showing a slightly stronger interaction (B = -2.56, SE = 0.46, t = -5.51, p < .001).” |
| E18 | T1 | T1 vs C | O4 | human responses only, Role A |  | ai_vs_no_ai |  | Table 3 | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Elaboration of AUT responses, for human responses only, Role A. | p. 7 ✓ “The human-only subset model (N = 2066) showed stronger condition × role interaction (B = -3.15, SE = 0.69, t = -4.55, p < .001) and non-significant DAT score effects (p = .956).” |
| E19 | T1 | T1 vs C | O4 | human responses only, Role B vs Role A |  | interaction |  | Table 3 | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Elaboration of AUT responses, for human responses only, Role B vs Role A. | p. 7 ✓ “The human-only subset model (N = 2066) showed stronger condition × role interaction (B = -3.15, SE = 0.69, t = -4.55, p < .001) and non-significant DAT score effects (p = .956).” |
| E20 | T2 | T1 vs C | O5 | Role A |  | ai_vs_no_ai |  |  | In Creative Short Story Task, Human-AI condition versus Human-Human condition on Originality of creative short stories, for Role A. | p. 9 ✓ “No significant main effects were found for condition (B = -0.006, SE = 0.008, t = -0.79, p = .431) or participant role (B = 0.003, SE = 0.007, t = 0.43, p = .667)” |
| E21 | T2 | T1 vs C | O5 | Role B vs Role A |  | interaction |  |  | In Creative Short Story Task, Human-AI condition versus Human-Human condition on Originality of creative short stories, for Role B vs Role A. | p. 9 ✓ “The interaction between condition and participant role approached significance (B = -0.019, SE = 0.010, t = -1.83, p = .070).” |
| E22 | T2 | T1 vs C | O5 | Role A |  | ai_vs_no_ai |  |  | In Creative Short Story Task, Human-AI condition versus Human-Human condition on Originality of creative short stories, for Role A. | p. 9 ✓ “while main effects for condition (B = 0.006, SE = 0.008, t = 0.72, p = .472) and participant role (B = 0.006, SE = 0.007, t = 0.86, p = .393) remained non-significant (see Fig. 7).” |
| E23 | T2 | T1 vs C | O5 | Role B vs Role A |  | interaction |  | Fig. 7 | In Creative Short Story Task, Human-AI condition versus Human-Human condition on Originality of creative short stories, for Role B vs Role A. | p. 9 ✓ “The interaction between condition and participant role also became significant (B = -0.020, SE = 0.010, t = -2.03, p = .045), indicating that the effect of condition on originality accuracy differed significantly” |
| E24 | T2 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  |  | In Creative Short Story Task, Human-AI condition versus Human-Human condition on Diversity contribution score of short stories, for full sample. | p. 9 ✓ “The Mann-Whitney U test comparing differences in median of diversity contribution scores between Human-AI (n = 72 pairs) and Human-Human (n = 68 pairs) conditions found no significant difference in their central tendencies” |
| E25 | T2 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Fig. 8 | In Creative Short Story Task, Human-AI condition versus Human-Human condition on Diversity contribution score of short stories, for full sample. | p. 9 ✓ “However, the Kolmogorov-Smirnov test examining overall distributional differences to determine if two independent samples are drawn from the same underlying probability distribution yielded a marginally non-significant result (D = 0.217, p = .061)” |
| E26 | T2 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  |  | In Creative Short Story Task, Human-AI condition versus Human-Human condition on Semantic distance across sentences in short stories, for full sample. | p. 9 ✓ “The main effect of condition was not significant (B = 0.002, SE = 0.016, t = 0.17, p = .90).” |
| E27 | T2 | T1 vs C | O7 | by sequence position |  | interaction |  | Fig. 8 | In Creative Short Story Task, Human-AI condition versus Human-Human condition on Semantic distance across sentences in short stories, for by sequence position. | p. 9 ✓ “and a significant interaction between condition and running sequence (B = 0.004, SE = 0.002, t = 2.37, p = .018).” |
| E28 | T2 | T1 vs C | O8 | Role A |  | ai_vs_no_ai |  |  | In Creative Short Story Task, Human-AI condition versus Human-Human condition on Elaboration of short stories, for Role A. | p. 9 ✓ “A significant main effect of the condition emerged (B = -48.38, SE = 7.68, t = -6.30, p < .001), with human-human interactions producing significantly fewer words compared to the AI condition.” |
| E29 | T2 | T1 vs C | O8 | Role B vs Role A |  | interaction |  | Fig. 9 | In Creative Short Story Task, Human-AI condition versus Human-Human condition on Elaboration of short stories, for Role B vs Role A. | p. 9 ✓ “However, the interaction between condition and participant role was not significant (B = 7.14, SE = 8.05, t = 0.89, p = .377), indicating that the effect of condition on elaboration did not differ significantly” |

## b. The exhibits as printed

### Table 1 (p. 5) — Demographics of participants in study.

Cells found on the page: 60/60 (table_cells).

|  | Overall | AI | Human | p |
|---|---|---|---|---|
| n | 208 | 72 | 136 |  |
| Age (mean (SD)) | 35.18 (12.07) | 36.46 (11.96) | 34.51 (12.12) | 0.269 |
| Race (%) | ​ | ​ | ​ | 0.516 |
| African or African American | 55 (26.4) | 22 (30.6) | 33 (24.3) | ​ |
| Asian | 6 (2.9) | 2 (2.8) | 4 (2.9) | ​ |
| Caucasian | 112 (53.8) | 37 (51.4) | 75 (55.1) | ​ |
| Hispanic | 9 (4.3) | 5 (6.9) | 4 (2.9) | ​ |
| Mixed Race/Other | 22 (10.6) | 5 (6.9) | 17 (12.5) | ​ |
| Native American/ Alaskan Native | 2 (1.0) | 0 (0.0) | 2 (1.5) | ​ |
| Prefer not to say | 2 (1.0) | 1 (1.4) | 1 (0.7) | ​ |
| Gender (%) | ​ | ​ | ​ | 0.018 |
| Female | 114 (54.8) | 42 (58.3) | 72 (52.9) | ​ |
| Male | 88 (42.3) | 25 (34.7) | 63 (46.3) | ​ |
| Other/Unspecified | 6 (2.9) | 5 (6.9) | 1 (0.7) | ​ |
| Education (%) | ​ | ​ | ​ | 0.123 |
| Associate (2-year college degree) | 19 (9.1) | 5 (6.9) | 14 (10.3) | ​ |
| Bachelor's (4-year college degree) | 96 (46.2) | 28 (38.9) | 68 (50.0) | ​ |
| Doctorate | 5 (2.4) | 4 (5.6) | 1 (0.7) | ​ |
| High School (or equivalent) | 54 (26.0) | 21 (29.2) | 33 (24.3) | ​ |
| Master's | 26 (12.5) | 12 (16.7) | 14 (10.3) | ​ |
| Vocational | 8 (3.8) | 2 (2.8) | 6 (4.4) | ​ |
| English as First Language ¼ Yes (%) | 202 (97.1) | 69 (95.8) | 133 (97.8) | 0.713 |
| Extraversion (mean (SD)) | 2.86 (1.01) | 2.90 (1.01) | 2.84 (1.01) | 0.715 |
| Agreeableness (mean (SD)) | 3.45 (0.93) | 3.44 (0.95) | 3.46 (0.93) | 0.933 |
| Conscientiousness (mean (SD)) | 3.89 (0.88) | 3.88 (0.97) | 3.90 (0.84) | 0.864 |
| Neuroticism (mean (SD)) | 2.72 (1.11) | 2.77 (1.13) | 2.69 (1.10) | 0.64 |
| Openness (mean (SD)) | 3.71 (0.94) | 3.81 (0.99) | 3.66 (0.91) | 0.273 |

### Table 2 (p. 6) — Multilevel model results for alternate uses task originality predictions.

Cells found on the page: 39/39 (table_cells).

| Variable | Base | Covariates | Human-Only |
|---|---|---|---|
| Fixed Effects | B (SE) | B (SE) | B (SE) |
| Intercept | 0.569*** (0.005) | 0.458*** (0.010) | 0.431*** (0.014) |
| Condition (Human- Human) | 0.065*** (0.007) | 0.010 (0.008) | 0.029** (0.010) |
| Role B | 0.018*** (0.004) | 0.004 (0.004) | 0.015 (0.009) |
| DAT (scaled) | 0.021*** (0.002) | 0.008*** (0.002) | 0.002 (0.002) |
| Item (Bottle) | — | 0.007* (0.003) | 0.008* (0.004) |
| Fluency | — | 0.001 (0.001) | 0.003** (0.001) |
| Word Count | — | 0.009*** (0.000) | 0.009*** (0.001) |
| Condition × Role B | 0.021** (0.007) | 0.002 (0.006) | 0.012 (0.011) |
| Random Effects |  |  |  |
| Group ID | 0.0004 | 0.0003 | 0.0004 |
| Group ID:Response ID | 0.0004 | 0.0002 | 0.0002 |
| Residual | 0.0079 | 0.0059 | 0.0068 |
| Model Fit |  |  |  |
| REML | 5750.7 | 6579.2 | 4248.2 |
| N (observations) | 2970 | 2970 | 2066 |
| N (groups) | 139 | 139 | 137 |

*Notes:* Note. Base Model includes condition, participant role, and DAT as predictors. Covariates Model adds item type, fluency, and word count. Human-Only Model excludes AI-generated responses. Reference categories: Condition = AI-Human, Participant Role = A, Item = Book. Dashes indicate variables not included in the model. *p < .05. ** p < .01. *** p < .001.

### Table 3 (p. 8) — Multilevel Model Results for Alternate Uses Task Elaboration (word count).

Cells found on the page: 37/37 (table_cells).

| Variable | Base | Covariates | Human-Only |
|---|---|---|---|
| Fixed Effects | B (SE) | B (SE) | B (SE) |
| Intercept | 11.04*** (0.38) | 14.35*** (0.73) | 10.04*** (0.69) |
| Condition (Human- Human) | 7.08*** (0.55) | 9.13*** (0.63) | 5.04*** (0.64) |
| Role B | 2.56*** (0.24) | 2.57*** (0.24) | 2.67*** (0.67) |
| DAT Scaled | 2.12*** (0.14) | 2.09*** (0.14) | 0.01 (0.13) |
| Item (Bottle) | — | 0.71*** (0.18) | 0.34** (0.11) |
| Fluency | — | 0.31*** (0.05) | 0.32*** (0.04) |
| Condition × Role B | 2.44*** (0.47) | 2.56*** (0.46) | 3.15*** (0.69) |
| Random Effects |  |  |  |
| Group ID | 5.50 | 4.55 | 6.29 |
| Group ID:Response ID | 2.69 | 2.63 | 0.63 |
| Residual | 23.45 | 23.18 | 6.42 |
| Model Fit |  |  |  |
| REML | 18125.2 | 18078.7 | 10124.2 |
| N (observations) | 2970 | 2970 | 2066 |
| N (groups) | 139 | 139 | 137 |

*Notes:* Note. Base Model includes condition, participant role, and DAT as predictors. Covariates Model adds item type and fluency. Human-Only Model excludes AI- generated responses. Reference categories: Condition = AI-Human, Participant Role = A, Item = Book. Dashes indicate variables not included in the model. *p < .05. **p < .01. ***p < .001.

### Fig. 1 (p. 3) — Task procedure.

Flowchart representing the experimental workflow with no numerical results shown.

### Fig. 2 (p. 3) — Chat interface.

Screenshot of chat interface; no numerical effect results or arm statistics shown.

### Fig. 3 (p. 6) — Interaction between condition and participant role for AUT originality score.

Bar chart illustrating interaction effects; direct values are not available from the text layer.

### Fig. 4 (p. 7) — Comparing diversity of AUT originality scores between condition with score variance.

Violin or box plots showing score variance without directly transcribable numbers.

### Fig. 5 (p. 8) — Comparing diversity of AUT responses between condition with semantic distance.

Line graph showing semantic distance trends across conditions; no labels directly extracted.

### Fig. 6 (p. 9) — Interaction between condition and participant role for elaboration of AUT responses.

Bar chart for condition and role interactions on AUT elaboration.

### Fig. 7 (p. 9) — Interaction between condition and participant role for originality of short stories.

Bar chart showing effects of condition and role on the originality of short stories.

### Fig. 8 (p. 10) — Comparing diversity of short stories between condition.

Graph illustrating narrative diversity across conditions without transcribable plotted text numbers.

### Fig. 9 (p. 10) — Interaction between condition and participant role for the elaboration of short stories.

Chart representing story length (elaboration) by condition and role.

### Numbers stated in the text

- p. 1 ✓ “For instance, collaborative research has a greater impact than single-authored works, with 70% of citations concentrated in 30% of papers and single-authored works consistently receiving the fewest citations ( Hsu & Huang, 2010 ).” — percentage of citations and papers
- p. 2 ✓ “Analysis of semantic divergence in LLMs and a substantial dataset of 100,000 humans found that while LLMs can surpass average human performance on associative thinking tasks, they consistently fall short of the scores achieved by the most creative human participants ( Bellemare-Pepin et al., 2026 ).” — sample size of humans in cited dataset
- p. 3 ✓ “A total of 208 participants were recruited from Prolific for the study.” — total study sample size
- p. 3 ✓ “For an independent two-samples t -test with a small effect size ( d = 0.35), a significance level of 0.05, and a power of 0.8 to minimize Type II errors, a minimum sample size of 65 pairs per group was required to detect a statistically significant difference.” — power analysis assumptions and target sample size
- p. 3 ✓ “Upon taking part in the study, participants were randomly assigned to either a human-AI (72 pairs) or human-human (68 pairs) condition.” — number of pairs in each condition
- p. 3 ✓ “To ensure high data quality and a standardized demographic context, recruitment was restricted to current residents of the United States who maintained a minimum Prolific approval rating of 99%.” — minimum approval rating for participation
- p. 3 ✓ “In exchange for their participation for 30 min, participants received $6.” — participant compensation and study duration
- p. 3 ✓ “Participants were instructed to “ pass ” if unable to generate a response within 30 s.” — response time limit constraint
- p. 3 ✓ “For the AUT, a 5-s delay was implemented between the participant's prompt and ChatGPT-4o ′ s response, while a 10-s delay was imposed for the creative short story writing task.” — AI response delay implementations
- p. 4 ✓ “by asking participants to generate as many creative uses as possible for an everyday object in 3 min ( Guilford, 1967” — time limit for Alternate Uses Task
- p. 4 ✓ “Participants were given a total of 10 min to complete the story.” — time limit for short story task
- p. 4 ✓ “The average semantic distance across all word pairs was multiplied by 100 to yield the final DAT score.” — score calculation multiplier for DAT
- p. 4 ✓ “Three single-item measures evaluated partner characteristics: creativity (1 = Not at all creative to 7 = Exceptionally creative), cooperativeness (1 = Not at all cooperative to 7 = Extremely cooperative), and ease of collaboration (1 = Extremely difficult to 7 = Extremely easy).” — scale ranges for partner evaluation survey
- p. 5 ✓ “The analysis yielded a Cronbach's α = .72, indicating acceptable internal consistency and suggesting that the creativity measure was stable across different divergent thinking prompts.” — Cronbach's alpha for AUT items
- p. 5 ✓ “Both the Human-Human and Human-AI diversity contribution score distributions violated normality (Shapiro-Wilk test: Human-Human W = 0.856, p < .001; Human-AI W = 0.946, p = .004).” — Shapiro-Wilk normality test results
- p. 5 ✓ “A chi-square test of independence showed a statistically significant association between gender and condition, χ2(2, N = 208) = 8.07, p = .018.” — chi-square test result for gender association
- p. 5 ✓ “However, this result was driven by the low-frequency ‘Other/ Unspecified ’ category ( n = 6 total), which was higher in the AI collaborator condition (6.9%) than in the human collaborator condition (0.7%).” — demographic distribution of Other/Unspecified gender
- p. 5 ✓ “No differences were observed for Female (58.3% vs. 52.9%) or Male (34.7% vs. 46.3%).” — female and male gender percentages across conditions
- p. 5 ✓ “On average, pairs in the human-human condition produced 10 responses (book: 9.81; bottle: 10.20) with 3.34 words per idea, while pairs in the human-AI condition produced 11.7 responses (book: 11.80; bottle: 11.50) with 12.7 words per idea.” — average responses and words per idea by condition
- p. 5 ✓ “Humans in the human-human condition had an average DAT score of 75.4 while the humans in the AI group had a DAT score of 76.7.” — average DAT scores for human participants across conditions
- p. 6 ✓ “had a small but significant positive effect ( B = 0.018, SE = 0.004, t = 4.22, p < .001).” — participant role B effect
- p. 6 ✓ “Additionally, a significant interaction between the Human-Human condition and participant role B was observed ( B =   0.021, SE = 0.007, t =   2.87, p = .005), suggesting that the effect of condition varied depending on participant role.” — interaction effect between condition and participant role
- p. 6 ✓ “The scaled DAT score covariate (dat_scaled), measuring individual verbal creativity, was also significant ( B = 0.021, SE = 0.002, t = 9.67, p < .001).” — effect of scaled DAT score covariate
- p. 6 ✓ “The addition of these covariates substantially improved model fit (REML =   6579.2 vs.   5750.7).” — model fit REML comparison
- p. 6 ✓ “Notably, the inclusion of covariates eliminated both the main effect of condition ( B = 0.010, SE = 0.008, t = 1.28, p = .201), and the condition × participant role interaction ( B = 0.002, SE = 0.006, t = 0.24, p = .814).” — covariate effect inclusion outcomes
- p. 6 ✓ “The scaled DAT score (dat_scaled) continued to have a positive effect ( B = 0.0078, SE = 0.0019, t = 4.02, p < .001).” — positive effect of scaled DAT score
- p. 6 ✓ “Among additional covariates, word count emerged as a strong predictor ( B = 0.009, SE = 0.0003, t = 31.61, p < .001), while item (Bottle) showed a slight negative effect ( B =   0.0069, SE = 0.0029, t =   2.43, p = .015), and fluency was marginally significant ( B = 0.001, SE = 0.001, t = 1.80, p = .072).” — additional covariates effects including word count and fluency
- p. 6 ✓ “In this restricted sample, the condition effect re- emerged as significant ( B = 0.0293, SE = 0.0104, t = 2.83, p = .005), with human-human pairs showing more originality.” — condition effect in the human-only restricted sample
- p. 6 ✓ “However, the condition × participant role interaction remained non-significant ( B = 0.0119, SE = 0.0106, t = 1.12, p = .263), suggesting that partner role did not substantially moderate the effect of condition.” — non-significant interaction of condition and role in human-only model
- p. 6 ✓ “Among covariates, fluency ( B = 0.0026, SE = 0.0009, t = 2.97, p = .003) became significant in this model, while DAT scores were no longer significant Table 2 Multilevel model results” — fluency and DAT score effects in restricted human-only sample
- p. 7 ✓ “Results were largely the same, with humans in the human-human condition scoring higher than the human in the AI partner condition, B = 0.027, SE = 0.011, t (175.5) = 2.518, p = .013.” — results from random human selection comparison model
- p. 7 ✓ “For the first analysis using the median as the center, Levene's test indicated a marginal significance difference in the variance of scores between the two conditions, F (1, 3036) = 3.72, p = .054.” — Levene's test for variance difference on all responses
- p. 7 ✓ “However, removing the AI's responses indicated no difference, F(1, 2132) = 0.15, p = .70.” — Levene's test for variance difference on human-only responses
- p. 7 ✓ “The model revealed a significant main effect of condition, ( B = 0.091, SE = 0.014, t = 6.34, p < .001) and running idea sequence ( B = 0.003, SE = 0.001, t = 2.43, p = .015) and no significant interaction ( p = .50).” — main effect of condition and running sequence in forward flow analysis
- p. 7 ✓ “The model revealed a significant main effect of condition ( B = 0.064, SE = 0.024, t = 2.65, p = .008).” — main effect of condition in human-only forward flow analysis
- p. 7 ✓ “The initial model (N = 2970 observations) with condition, participant role, scaled DAT score, and condition x participant role interaction revealed significant effects for all predictors (ps < 0.001) with a negative Human-Human condition effect ( B =   7.08, SE = 0.55, t =   12.79) and positive participant role effect ( B = 2.56, SE = 0.24, t = 10.71).” — main effects of initial elaboration mixed-effects model
- p. 7 ✓ “There were also significant positive effects for the scaled DAT score ( B = 2.12, SE = 0.14, t = 14.73, p < .001) and a condition × role interaction ( B =   2.44, SE = 0.47, t =   5.20, p < .001) (see Fig. 6 ).” — DAT score and interaction effects for elaboration model
- p. 7 ✓ “When adding item type and fluency covariates (N = 2970), the model showed comparable effects with significant negative fluency effects ( B =   0.31, SE = 0.05, t =   5.88, p < .001) and positive Bottle item effects ( B = 0.71, SE = 0.18, t = 3.97, p < .001).” — fluency and item effects in covariate elaboration model
- p. 7 ✓ “It maintained similar effects for the scaled DAT score ( B = 2.09, SE = 0.14, t = 14.78, p < .001) while showing a slightly stronger interaction ( B =   2.56, SE = 0.46, t =   5.51, p < .001).” — DAT score and interaction effects in covariate elaboration model
- p. 7 ✓ “The human-only subset model (N = 2066) showed stronger condition × role interaction ( B =   3.15, SE = 0.69, t =   4.55, p < .001) and non-significant DAT score effects ( p = .956).” — interaction and DAT score effects in human-only elaboration model
- p. 8 ✓ “The initial model revealed a significant intercept ( B = 0.812, SE = 0.005, t = 151.86, p < .001), indicating high overall originality accuracy.” — intercept for originality in creative short story model
- p. 8 ✓ “No significant main effects were found for condition ( B =   0.006, SE = 0.008, t =   0.79, p = .431) or participant role ( B = 0.003, SE = 0.007, t = 0.43, p = .667), and the scaled DAT covariate was not significant ( B = 0.001, SE = 0.003, t = 0.26, p = .795).” — non-significant main effects in short story originality model
- p. 8 ✓ “The interaction between condition and participant role approached significance ( B =   0.019, SE = 0.010, t =   1.83, p = .070).” — interaction effect for short story originality model
- p. 8 ✓ “When word count was added to the model, it emerged as a significant predictor ( B = 0.0002, SE = 0.00006, t = 4.05, p < .001), with higher word counts associated with increased originality accuracy.” — word count effect in short story originality model
- p. 8 ✓ “The interaction between condition and participant role also became significant ( B =   0.020, SE = 0.010, t =   2.03, p = .045), indicating that the effect of condition on originality accuracy differed significantly depending on participant role, while main effects for condition ( B = 0.006, SE = 0.008, t = 0.72, p = .472) and participant role ( B = 0.006, SE = 0.007, t = 0.86, p = .393) remained non-significant (see Fig. 7 ).” — interaction and main effects with word count in short story model
- p. 8 ✓ “The Mann- Whitney U test comparing differences in median of diversity contribution scores between Human-AI (n = 72 pairs) and Human-Human (n = 68 pairs) conditions found no significant difference in their cen - tral tendencies (U = 2674, p = .347).” — Mann-Whitney U test result for story diversity
- p. 8 ✓ “However, the Kolmogorov- Smirnov test examining overall distributional differences to determine if two independent samples are drawn from the same underlying prob - ability distribution yielded a marginally non-significant result (D = 0.217, p = .061), suggesting potential differences in distribution shape or spread that warrant further investigation with larger sample sizes (see Fig. 8 a).” — Kolmogorov-Smirnov test result for story diversity
- p. 8 ✓ “Exploratory forward flow analysis with the sequence of sentences in the creative short story task revealed no main effect of running sequence ( B = 0.001, SE = 0.001, t = 1.50, p = .14) and a significant interaction between condition and running sequence ( B = 0.004, SE = 0.002, t = 2.37, p = .018).” — forward flow analysis effects for creative short story
- p. 8 ✓ “The main effect of condition was not significant ( B = 0.002, SE = 0.016, t = 0.17, p = .90).” — main effect of condition in short story forward flow
- p. 8 ✓ “The overall model was significant ( R2 = 0.014, F (3, 1762) = 8.60, p < .001).” — overall significance of the short story forward flow model
- p. 8 ✓ “The model revealed a significant intercept ( B = 133.36, SE = 5.34, t = 24.97, p < .001), indicating substantial baseline word count.” — intercept for elaboration in creative short story model
- p. 8 ✓ “A significant main effect of the condition emerged ( B =   48.38, SE = 7.68, t =   6.30, p < .001), with human-human in - teractions producing significantly fewer words compared to the AI condition.” — condition main effect on short story elaboration
- p. 8 ✓ “Additionally, there was a significant main effect of partici - pant role ( B =   12.04, SE = 5.59, t =   2.15, p = .033), indicating that role B participants used fewer words than role A participants.” — participant role main effect on short story elaboration
- p. 8 ✓ “The scaled DAT covariate was also significant ( B = 8.44, SE = 2.61, t = 3.24, p = .001), suggesting that word count increased for participants with higher verbal creativity.” — DAT covariate effect on short story elaboration
- p. 8 ✓ “However, the interaction between condition and participant role was not significant ( B = 7.14, SE = 8.05, t = 0.89, p = .377), indicating that the effect of condition on elaboration did not differ significantly between participant roles (see Fig. 9 ).” — interaction effect for short story elaboration

## c. The estimates mapped to the estimands

### E1 — In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on AUT originality score, for Role A.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_base | supporting | Table 2, panel Fixed Effects, col Base, row Condition (Human- Human) | Base model |  |  |  |  |  |  | 2970 | 0.065*** | 0.065 | regression_coefficient |  | 0.007 |  |  | *** |  |  | p. 6 ✓ “Condition (Human- Human) \| 0.065*** (0.007) \| 0.010 (0.008) \| 0.029** (0.010)” | p. 6 ✓ “The Human-Human condition showed a negative effect ( B =   0.065, SE = 0.007, t =   9.69, p < .001)” |
| est_E1_cov | main | Table 2, panel Fixed Effects, col Covariates, row Condition (Human- Human) | Covariates model |  |  |  |  |  |  | 2970 | 0.010 | 0.01 | regression_coefficient |  | 0.008 |  |  |  |  |  | p. 6 ✓ “Condition (Human- Human) \| 0.065*** (0.007) \| 0.010 (0.008) \| 0.029** (0.010)” | p. 6 ✓ “Notably, the inclusion of covariates eliminated both the main effect of condition ( B = 0.010, SE = 0.008, t = 1.28, p = .201)” |

*Why est_E1_cov is the main estimate:* Preferred full-sample specification in text that controls for verbosity bias.

### E2 — In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on AUT originality score, for Role B vs Role A.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_base | supporting | Table 2, panel Fixed Effects, col Base, row Condition × Role B | Base model |  |  |  |  |  |  | 2970 | 0.021** | 0.021 | interaction |  | 0.007 |  |  | ** |  |  | p. 6 ✓ “Condition × Role B \| 0.021** (0.007) \| 0.002 (0.006) \| 0.012 (0.011)” | p. 6 ✓ “Additionally, a significant interaction between the Human-Human condition and participant role B was observed ( B =   0.021, SE = 0.007, t =   2.87, p = .005)” |
| est_E2_cov | main | Table 2, panel Fixed Effects, col Covariates, row Condition × Role B | Covariates model |  |  |  |  |  |  | 2970 | 0.002 | 0.002 | interaction |  | 0.006 |  |  |  |  |  | p. 6 ✓ “Condition × Role B \| 0.021** (0.007) \| 0.002 (0.006) \| 0.012 (0.011)” | p. 6 ✓ “and the condition × participant role interaction ( B = 0.002, SE = 0.006, t = 0.24, p = .814).” |

*Why est_E2_cov is the main estimate:* Preferred full-sample specification in text.

### E3 — In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on AUT originality score, for Role A.

*No estimate mapped.*

### E4 — In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on AUT originality score, for Role B vs Role A.

*No estimate mapped.*

### E5 — In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on AUT originality score, for human responses only, Role A.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | Table 2, panel Fixed Effects, col Human-Only, row Condition (Human- Human) | Human-Only model |  |  |  |  |  |  | 2066 | 0.029** | 0.029 | regression_coefficient |  | 0.01 |  |  | ** |  |  | p. 6 ✓ “Condition (Human- Human) \| 0.065*** (0.007) \| 0.010 (0.008) \| 0.029** (0.010)” | p. 6 ✓ “In this restricted sample, the condition effect re- emerged as significant ( B = 0.0293, SE = 0.0104, t = 2.83, p = .005)” |

*Why est_E5 is the main estimate:* The authors highlight this as the key model comparing only human responses.

### E6 — In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on AUT originality score, for human responses only, Role B vs Role A.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6 | main | Table 2, panel Fixed Effects, col Human-Only, row Condition × Role B | Human-Only model |  |  |  |  |  |  | 2066 | 0.012 | 0.012 | interaction |  | 0.011 |  |  |  |  |  | p. 6 ✓ “Condition × Role B \| 0.021** (0.007) \| 0.002 (0.006) \| 0.012 (0.011)” | p. 6 ✓ “However, the condition × participant role interaction remained non-significant ( B = 0.0119, SE = 0.0106, t = 1.12, p = .263)” |

*Why est_E6 is the main estimate:* The authors highlight this as the key model comparing only human responses.

### E7 — In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on AUT originality score, for randomly selected humans only.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7 | main | text | Randomly selected humans in the human-human condition vs human in the AI condition |  |  |  |  |  |  |  | 0.027 | 0.027 | regression_coefficient |  | 0.011 |  | 0.013 |  | t (175.5) = 2.518 |  | p. 7 ✓ “Results were largely the same, with humans in the human-human condition scoring higher than the human in the AI partner condition, B = 0.027, SE = 0.011, t (175.5) = 2.518, p = .013.” |  |

*Why est_E7 is the main estimate:* Reported in text as a robustness check for the human-only analysis.

### E8 — In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Variance of AUT originality scores, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8 | main | text | Levene's test using the median as the center on all responses |  |  |  |  |  |  |  |  |  | other |  |  |  | 0.054 |  | F (1, 3036) = 3.72 |  | p. 7 ✓ “For the first analysis using the median as the center, Levene's test indicated a marginal significance difference in the variance of scores between the two conditions, F (1, 3036) = 3.72, p = .054.” |  |

*Why est_E8 is the main estimate:* Main test of variance difference between conditions.

### E9 — In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Variance of AUT originality scores, for human responses only.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9 | main | text | Levene's test removing the AI's responses |  |  |  |  |  |  |  |  |  | other |  |  |  | 0.7 |  | F(1, 2132) = 0.15 |  | p. 7 ✓ “However, removing the AI's responses indicated no difference, F(1, 2132) = 0.15, p = .70.” |  |

*Why est_E9 is the main estimate:* Main test of variance difference for human responses only.

### E10 — In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Semantic distance between consecutive AUT responses, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | text | Forward flow analysis, full sample |  |  |  |  |  |  |  | 0.091 | 0.091 | regression_coefficient |  | 0.014 |  |  | < .001 | t = 6.34 |  | p. 7 ✓ “The model revealed a significant main effect of condition, ( B = 0.091, SE = 0.014, t = 6.34, p < .001)” |  |

*Why est_E10 is the main estimate:* Main effect in forward flow analysis.

### E11 — In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Semantic distance between consecutive AUT responses, for by sequence position.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11 | main | text | Forward flow analysis, full sample interaction with running sequence |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.5 |  |  |  | p. 7 ✓ “and running idea sequence ( B = 0.003, SE = 0.001, t = 2.43, p = .015) and no significant interaction ( p = .50).” |  |

*Why est_E11 is the main estimate:* Interaction test in forward flow analysis.

### E12 — In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Semantic distance between consecutive AUT responses, for human responses only.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12 | main | text | Forward flow analysis, human responses only |  |  |  |  |  |  |  | 0.064 | 0.064 | regression_coefficient |  | 0.024 |  | 0.008 |  | t = 2.65 |  | p. 7 ✓ “The model revealed a significant main effect of condition ( B = 0.064, SE = 0.024, t = 2.65, p = .008).” |  |

*Why est_E12 is the main estimate:* Main effect in human-only forward flow analysis.

### E13 — In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Semantic distance between consecutive AUT responses, for human responses only, by sequence position.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13 | main | text | Forward flow analysis, human responses only interaction with sequence |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.34 |  |  |  | p. 7 ✓ “Running sequence ( p = .47) and their interaction ( p = .34) were both not significant.” |  |

*Why est_E13 is the main estimate:* Interaction test in human-only forward flow analysis.

### E14 — In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Elaboration of AUT responses, for Role A.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_base | supporting | Table 3, panel Fixed Effects, col Base, row Condition (Human- Human) | Base model |  |  |  |  |  |  | 2970 | 7.08*** | 7.08 | regression_coefficient |  | 0.55 |  |  | *** |  |  | p. 8 ✓ “Condition (Human- Human) \| 7.08*** (0.55) \| 9.13*** (0.63) \| 5.04*** (0.64)” | p. 7 ✓ “with a negative Human-Human condition effect ( B =   7.08, SE = 0.55, t =   12.79)” |
| est_E14_cov | main | Table 3, panel Fixed Effects, col Covariates, row Condition (Human- Human) | Covariates model |  |  |  |  |  |  | 2970 | 9.13*** | 9.13 | regression_coefficient |  | 0.63 |  |  | *** |  |  | p. 8 ✓ “Condition (Human- Human) \| 7.08*** (0.55) \| 9.13*** (0.63) \| 5.04*** (0.64)” |  |

*Why est_E14_cov is the main estimate:* Preferred full sample model with covariates.

### E15 — In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Elaboration of AUT responses, for Role B vs Role A.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_base | supporting | Table 3, panel Fixed Effects, col Base, row Condition × Role B | Base model |  |  |  |  |  |  | 2970 | 2.44*** | 2.44 | interaction |  | 0.47 |  |  | *** |  |  | p. 8 ✓ “Condition × Role B \| 2.44*** (0.47) \| 2.56*** (0.46) \| 3.15*** (0.69)” | p. 7 ✓ “and a condition × role interaction ( B =   2.44, SE = 0.47, t =   5.20, p < .001)” |
| est_E15_cov | main | Table 3, panel Fixed Effects, col Covariates, row Condition × Role B | Covariates model |  |  |  |  |  |  | 2970 | 2.56*** | 2.56 | interaction |  | 0.46 |  |  | *** |  |  | p. 8 ✓ “Condition × Role B \| 2.44*** (0.47) \| 2.56*** (0.46) \| 3.15*** (0.69)” | p. 7 ✓ “while showing a slightly stronger interaction ( B =   2.56, SE = 0.46, t =   5.51, p < .001).” |

*Why est_E15_cov is the main estimate:* Preferred full sample model with covariates.

### E16 — In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Elaboration of AUT responses, for Role A.

*No estimate mapped.*

### E17 — In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Elaboration of AUT responses, for Role B vs Role A.

*No estimate mapped.*

### E18 — In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Elaboration of AUT responses, for human responses only, Role A.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18 | main | Table 3, panel Fixed Effects, col Human-Only, row Condition (Human- Human) | Human-Only model |  |  |  |  |  |  | 2066 | 5.04*** | 5.04 | regression_coefficient |  | 0.64 |  |  | *** |  |  | p. 8 ✓ “Condition (Human- Human) \| 7.08*** (0.55) \| 9.13*** (0.63) \| 5.04*** (0.64)” |  |

*Why est_E18 is the main estimate:* Key model restricting to human responses.

### E19 — In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Elaboration of AUT responses, for human responses only, Role B vs Role A.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19 | main | Table 3, panel Fixed Effects, col Human-Only, row Condition × Role B | Human-Only model |  |  |  |  |  |  | 2066 | 3.15*** | 3.15 | interaction |  | 0.69 |  |  | *** |  |  | p. 8 ✓ “Condition × Role B \| 2.44*** (0.47) \| 2.56*** (0.46) \| 3.15*** (0.69)” | p. 7 ✓ “The human-only subset model (N = 2066) showed stronger condition × role interaction ( B =   3.15, SE = 0.69, t =   4.55, p < .001)” |

*Why est_E19 is the main estimate:* Key model restricting to human responses.

### E20 — In Creative Short Story Task, Human-AI condition versus Human-Human condition on Originality of creative short stories, for Role A.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_base | supporting | text | Initial model |  |  |  |  |  |  |  | 0.006 | 0.006 | regression_coefficient |  | 0.008 |  | 0.431 |  | t =   0.79 |  | p. 8 ✓ “No significant main effects were found for condition ( B =   0.006, SE = 0.008, t =   0.79, p = .431)” |  |
| est_E20_cov | main | text | Model with word count |  |  |  |  |  |  |  | 0.006 | 0.006 | regression_coefficient |  | 0.008 |  | 0.472 |  | t = 0.72 |  | p. 8 ✓ “while main effects for condition ( B = 0.006, SE = 0.008, t = 0.72, p = .472) and participant role ( B = 0.006, SE = 0.007, t = 0.86, p = .393) remained non-significant” |  |

*Why est_E20_cov is the main estimate:* Preferred model controlling for word count.

### E21 — In Creative Short Story Task, Human-AI condition versus Human-Human condition on Originality of creative short stories, for Role B vs Role A.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21_base | supporting | text | Initial model |  |  |  |  |  |  |  | 0.019 | 0.019 | interaction |  | 0.01 |  | 0.07 |  | t =   1.83 |  | p. 8 ✓ “The interaction between condition and participant role approached significance ( B =   0.019, SE = 0.010, t =   1.83, p = .070).” |  |
| est_E21_cov | main | text | Model with word count |  |  |  |  |  |  |  | 0.020 | 0.02 | interaction |  | 0.01 |  | 0.045 |  | t =   2.03 |  | p. 8 ✓ “The interaction between condition and participant role also became significant ( B =   0.020, SE = 0.010, t =   2.03, p = .045)” |  |

*Why est_E21_cov is the main estimate:* Preferred model controlling for word count.

### E22 — In Creative Short Story Task, Human-AI condition versus Human-Human condition on Originality of creative short stories, for Role A.

*No estimate mapped.*

### E23 — In Creative Short Story Task, Human-AI condition versus Human-Human condition on Originality of creative short stories, for Role B vs Role A.

*No estimate mapped.*

### E24 — In Creative Short Story Task, Human-AI condition versus Human-Human condition on Diversity contribution score of short stories, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24_mw | main | text | Mann-Whitney U test comparing differences in median | 68 |  |  | 72 |  |  |  |  |  | other |  |  |  | 0.347 |  | U = 2674 |  | p. 8 ✓ “The Mann- Whitney U test comparing differences in median of diversity contribution scores between Human-AI (n = 72 pairs) and Human-Human (n = 68 pairs) conditions found no significant difference in their cen - tral tendencies (U = 2674, p = .347).” |  |
| est_E24_ks | supporting | text | Kolmogorov-Smirnov test examining overall distributional differences |  |  |  |  |  |  |  |  |  | other |  |  |  | 0.061 |  | D = 0.217 |  | p. 8 ✓ “However, the Kolmogorov- Smirnov test examining overall distributional differences to determine if two independent samples are drawn from the same underlying prob - ability distribution yielded a marginally non-significant result (D = 0.217, p = .061)” |  |

*Why est_E24_mw is the main estimate:* Main test of diversity difference between conditions for short stories.

### E25 — In Creative Short Story Task, Human-AI condition versus Human-Human condition on Diversity contribution score of short stories, for full sample.

*No estimate mapped.*

### E26 — In Creative Short Story Task, Human-AI condition versus Human-Human condition on Semantic distance across sentences in short stories, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26 | main | text | Exploratory forward flow analysis |  |  |  |  |  |  |  | 0.002 | 0.002 | regression_coefficient |  | 0.016 |  | 0.9 |  | t = 0.17 |  | p. 8 ✓ “The main effect of condition was not significant ( B = 0.002, SE = 0.016, t = 0.17, p = .90).” |  |

*Why est_E26 is the main estimate:* Main effect in short story forward flow analysis.

### E27 — In Creative Short Story Task, Human-AI condition versus Human-Human condition on Semantic distance across sentences in short stories, for by sequence position.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27 | main | text | Exploratory forward flow analysis interaction with sequence |  |  |  |  |  |  |  | 0.004 | 0.004 | interaction |  | 0.002 |  | 0.018 |  | t = 2.37 |  | p. 8 ✓ “and a significant interaction between condition and running sequence ( B = 0.004, SE = 0.002, t = 2.37, p = .018).” |  |

*Why est_E27 is the main estimate:* Interaction test in short story forward flow analysis.

### E28 — In Creative Short Story Task, Human-AI condition versus Human-Human condition on Elaboration of short stories, for Role A.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28 | main | text | Linear mixed-effects model for word count |  |  |  |  |  |  |  | 48.38 | 48.38 | regression_coefficient |  | 7.68 |  |  | < .001 | t =   6.30 |  | p. 8 ✓ “A significant main effect of the condition emerged ( B =   48.38, SE = 7.68, t =   6.30, p < .001)” |  |

*Why est_E28 is the main estimate:* Main effect in short story elaboration analysis.

### E29 — In Creative Short Story Task, Human-AI condition versus Human-Human condition on Elaboration of short stories, for Role B vs Role A.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29 | main | text | Linear mixed-effects model for word count interaction |  |  |  |  |  |  |  | 7.14 | 7.14 | interaction |  | 8.05 |  | 0.377 |  | t = 0.89 |  | p. 8 ✓ “However, the interaction between condition and participant role was not significant ( B = 7.14, SE = 8.05, t = 0.89, p = .377)” |  |

*Why est_E29 is the main estimate:* Interaction effect in short story elaboration analysis.

### Estimands without a number

- E3: Duplicate of E1 (multiple model columns mapped as supporting/main for the same estimand).
- E4: Duplicate of E2 (multiple model columns mapped as supporting/main for the same estimand).
- E16: Duplicate of E14 (multiple model columns mapped as supporting/main for the same estimand).
- E17: Duplicate of E15 (multiple model columns mapped as supporting/main for the same estimand).
- E22: Duplicate of E20 (same comparisons evaluated across multiple tests recorded under E20/E21).
- E23: Duplicate of E21 (same comparisons evaluated across multiple tests recorded under E20/E21).
- E25: Fig 8 plotted data for diversity but holds no transcribable numbers.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "online_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 3 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 208 (p. 3 ✓) |
| preregistered | "yes" (p. 3 ✓) |
| incentivized | "no" (p. 3 ✓) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Alternate Uses Task (AUT)" |
| task_label | "ideation" (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human-Human condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "residents of the United States who maintained a minimum Prolific approval rating of 99%" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States"] (p. 3 ✓) |
| n_arm | 136 (p. 5 ✓) |
| arm_description | "Participants were paired with another human participant." (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Human-AI condition" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "residents of the United States who maintained a minimum Prolific approval rating of 99%" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States"] (p. 3 ✓) |
| n_arm | 72 (p. 5 ✓) |
| arm_description | "Participants were paired with ChatGPT-4o." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4o" (p. 3 ✓) |
| ai_role | "other" [proposed: collaborative partner] (p. 3 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Creative Short Story Task" |
| task_label | "writing" (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human-Human condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "residents of the United States who maintained a minimum Prolific approval rating of 99%" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States"] (p. 3 ✓) |
| n_arm | 136 (p. 5 ✓) |
| arm_description | "Participants were paired with another human participant." (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Human-AI condition" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "residents of the United States who maintained a minimum Prolific approval rating of 99%" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States"] (p. 3 ✓) |
| n_arm | 72 (p. 5 ✓) |
| arm_description | "Participants were paired with ChatGPT-4o." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4o" (p. 3 ✓) |
| ai_role | "other" [proposed: collaborative partner] (p. 3 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 51 result row(s) (22 reference-arm rows, 44 marked main). Quotes found: 149/149.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | T1 | C | AUT originality score | Role A |  | supporting |  |  |  |  | 0.065*** | 0.007 | *** | Table 2, panel Fixed Effects, col Base, row Condition (Human- Human) |
| T1 | C |  | AUT originality score | Role A |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Fixed Effects, col Covariates, row Condition (Human- Human) |
| T1 | T1 | C | AUT originality score | Role A |  | main | ✓ |  |  |  | 0.010 | 0.008 |  | Table 2, panel Fixed Effects, col Covariates, row Condition (Human- Human) |
| T1 | T1 | C | AUT originality score | Role B vs Role A |  | supporting |  |  |  |  | 0.021** | 0.007 | ** | Table 2, panel Fixed Effects, col Base, row Condition × Role B |
| T1 | C |  | AUT originality score | Role B vs Role A |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Fixed Effects, col Covariates, row Condition × Role B |
| T1 | T1 | C | AUT originality score | Role B vs Role A |  | main | ✓ |  |  |  | 0.002 | 0.006 |  | Table 2, panel Fixed Effects, col Covariates, row Condition × Role B |
| T1 | C |  | AUT originality score | human responses only, Role A |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Fixed Effects, col Human-Only, row Condition (Human- Human) |
| T1 | T1 | C | AUT originality score | human responses only, Role A |  | main | ✓ |  |  |  | 0.029** | 0.01 | ** | Table 2, panel Fixed Effects, col Human-Only, row Condition (Human- Human) |
| T1 | C |  | AUT originality score | human responses only, Role B vs Role A |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Fixed Effects, col Human-Only, row Condition × Role B |
| T1 | T1 | C | AUT originality score | human responses only, Role B vs Role A |  | main | ✓ |  |  |  | 0.012 | 0.011 |  | Table 2, panel Fixed Effects, col Human-Only, row Condition × Role B |
| T1 | C |  | AUT originality score | randomly selected humans only |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | AUT originality score | randomly selected humans only |  | main | ✓ |  |  |  | 0.027 | 0.011 | 0.013 | text |
| T1 | C |  | Variance of AUT originality scores | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Variance of AUT originality scores | full sample |  | main | ✓ |  |  |  |  |  | 0.054 | text |
| T1 | C |  | Variance of AUT originality scores | human responses only |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Variance of AUT originality scores | human responses only |  | main | ✓ |  |  |  |  |  | 0.7 | text |
| T1 | C |  | Semantic distance between consecutive AUT responses | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Semantic distance between consecutive AUT responses | full sample |  | main | ✓ |  |  |  | 0.091 | 0.014 | < .001 | text |
| T1 | C |  | Semantic distance between consecutive AUT responses | by sequence position |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Semantic distance between consecutive AUT responses | by sequence position |  | main | ✓ |  |  |  |  |  | 0.5 | text |
| T1 | C |  | Semantic distance between consecutive AUT responses | human responses only |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Semantic distance between consecutive AUT responses | human responses only |  | main | ✓ |  |  |  | 0.064 | 0.024 | 0.008 | text |
| T1 | C |  | Semantic distance between consecutive AUT responses | human responses only, by sequence position |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Semantic distance between consecutive AUT responses | human responses only, by sequence position |  | main | ✓ |  |  |  |  |  | 0.34 | text |
| T1 | T1 | C | Elaboration of AUT responses | Role A |  | supporting |  |  |  |  | 7.08*** | 0.55 | *** | Table 3, panel Fixed Effects, col Base, row Condition (Human- Human) |
| T1 | C |  | Elaboration of AUT responses | Role A |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Fixed Effects, col Covariates, row Condition (Human- Human) |
| T1 | T1 | C | Elaboration of AUT responses | Role A |  | main | ✓ |  |  |  | 9.13*** | 0.63 | *** | Table 3, panel Fixed Effects, col Covariates, row Condition (Human- Human) |
| T1 | T1 | C | Elaboration of AUT responses | Role B vs Role A |  | supporting |  |  |  |  | 2.44*** | 0.47 | *** | Table 3, panel Fixed Effects, col Base, row Condition × Role B |
| T1 | C |  | Elaboration of AUT responses | Role B vs Role A |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Fixed Effects, col Covariates, row Condition × Role B |
| T1 | T1 | C | Elaboration of AUT responses | Role B vs Role A |  | main | ✓ |  |  |  | 2.56*** | 0.46 | *** | Table 3, panel Fixed Effects, col Covariates, row Condition × Role B |
| T1 | C |  | Elaboration of AUT responses | human responses only, Role A |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Fixed Effects, col Human-Only, row Condition (Human- Human) |
| T1 | T1 | C | Elaboration of AUT responses | human responses only, Role A |  | main | ✓ |  |  |  | 5.04*** | 0.64 | *** | Table 3, panel Fixed Effects, col Human-Only, row Condition (Human- Human) |
| T1 | C |  | Elaboration of AUT responses | human responses only, Role B vs Role A |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Fixed Effects, col Human-Only, row Condition × Role B |
| T1 | T1 | C | Elaboration of AUT responses | human responses only, Role B vs Role A |  | main | ✓ |  |  |  | 3.15*** | 0.69 | *** | Table 3, panel Fixed Effects, col Human-Only, row Condition × Role B |
| T2 | T1 | C | Originality of creative short stories | Role A |  | supporting |  |  |  |  | 0.006 | 0.008 | 0.431 | text |
| T2 | C |  | Originality of creative short stories | Role A |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Originality of creative short stories | Role A |  | main | ✓ |  |  |  | 0.006 | 0.008 | 0.472 | text |
| T2 | T1 | C | Originality of creative short stories | Role B vs Role A |  | supporting |  |  |  |  | 0.019 | 0.01 | 0.07 | text |
| T2 | C |  | Originality of creative short stories | Role B vs Role A |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Originality of creative short stories | Role B vs Role A |  | main | ✓ |  |  |  | 0.020 | 0.01 | 0.045 | text |
| T2 | C |  | Diversity contribution score of short stories | full sample |  | reference | ✓ | 68 |  |  |  |  |  | text |
| T2 | T1 | C | Diversity contribution score of short stories | full sample |  | main | ✓ | 72 |  |  |  |  | 0.347 | text |
| T2 | T1 | C | Diversity contribution score of short stories | full sample |  | supporting |  |  |  |  |  |  | 0.061 | text |
| T2 | C |  | Semantic distance across sentences in short stories | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Semantic distance across sentences in short stories | full sample |  | main | ✓ |  |  |  | 0.002 | 0.016 | 0.9 | text |
| T2 | C |  | Semantic distance across sentences in short stories | by sequence position |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Semantic distance across sentences in short stories | by sequence position |  | main | ✓ |  |  |  | 0.004 | 0.002 | 0.018 | text |
| T2 | C |  | Elaboration of short stories | Role A |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Elaboration of short stories | Role A |  | main | ✓ |  |  |  | 48.38 | 7.68 | < .001 | text |
| T2 | C |  | Elaboration of short stories | Role B vs Role A |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Elaboration of short stories | Role B vs Role A |  | main | ✓ |  |  |  | 7.14 | 8.05 | 0.377 | text |

### Checks: 0 failing, 27 warnings

- **warn** `tasks[0].results[0].effect:n_obs` number_on_page_not_in_quote: n_obs = 2970 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 2970 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 2970 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 2970 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 2066 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 2066 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 2970 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 2970 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 2970 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 2970 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 2066 is on the cited page but not in the quote
- **warn** `exhibits[Table 2].panels[0].rows[12]` exhibit_row_unreferenced: row “Residual” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[11]` exhibit_row_unreferenced: row “Residual” of Table 3 carries coefficients but no estimate cites it
- **warn** `estimates[est_E21_cov]` p_se_inconsistent: p = 0.045 but effect/se implies p between 4.13e-05 and 0.194
- **warn** `estimates[est_E27]` p_se_inconsistent: p = 0.018 but effect/se implies p between 0.0027 and 0.162
- **warn** `estimates[0]` cell_text_mismatch: cell_as_printed '0.065***' differs from the transcribed cell '  0.065*** (0.007)'
- **warn** `estimates[1]` cell_text_mismatch: cell_as_printed '0.010' differs from the transcribed cell '0.010 (0.008)'
- **warn** `estimates[2]` cell_text_mismatch: cell_as_printed '0.021**' differs from the transcribed cell '  0.021** (0.007)'
- **warn** `estimates[3]` cell_text_mismatch: cell_as_printed '0.002' differs from the transcribed cell '0.002 (0.006)'
- **warn** `estimates[4]` cell_text_mismatch: cell_as_printed '0.029**' differs from the transcribed cell '0.029** (0.010)'
- **warn** `estimates[5]` cell_text_mismatch: cell_as_printed '0.012' differs from the transcribed cell '0.012 (0.011)'
- **warn** `estimates[13]` cell_text_mismatch: cell_as_printed '7.08***' differs from the transcribed cell '  7.08*** (0.55)'
- **warn** `estimates[14]` cell_text_mismatch: cell_as_printed '9.13***' differs from the transcribed cell '  9.13*** (0.63)'
- **warn** `estimates[15]` cell_text_mismatch: cell_as_printed '2.44***' differs from the transcribed cell '  2.44*** (0.47)'
- **warn** `estimates[16]` cell_text_mismatch: cell_as_printed '2.56***' differs from the transcribed cell '  2.56*** (0.46)'
- **warn** `estimates[17]` cell_text_mismatch: cell_as_printed '5.04***' differs from the transcribed cell '  5.04*** (0.64)'
- **warn** `estimates[18]` cell_text_mismatch: cell_as_printed '3.15***' differs from the transcribed cell '  3.15*** (0.69)'

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 2 of 2; outcomes 8 of 8
- estimands: 29 in both runs, 0 only here, 0 only in r2
- estimates: 29 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 8/8, arms 32/32
- design cells over 0 runs and the primary: 48 agree, 6 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'other' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('substitute_complement',) (1)
- `tasks[0].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
