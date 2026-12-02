# Split extraction, a trial — Creative or uncreative partner: Comparing humans and AI in collaborative creative tasks (409d732b51ea)

Four passes run 2026-11-30 23:26 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 43,101 input and 11,281 output tokens, about $0.22. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Alternate Uses Task (AUT) | Participants generated as many creative uses as possible for everyday objects (bottle and book) in a structured turn-taking format. | Prolific participants in dyads | p. 4 ✓ “by asking participants to generate as many creative uses as possible for an everyday object” |
| T2 | Creative Short Story Task | Participants constructed a narrative based on a set of three words, alternating with their partner to develop a coherent story. | Prolific participants in dyads | p. 4 ✓ “In the creative short story task, participants constructed a narrative based on a given set of three words (“stamp-letter-send”) and alternate with their partner” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2 | yes | no_ai_concurrent | Human-Human | Collaborated with another human participant in a structured turn-taking format. | Prolific participants assigned to human-human dyads | 136 | p. 3 ✓ “Upon taking part in the study, participants were randomly assigned to either a human-AI (72 pairs) or human-human (68 pairs) condition.” | p. 3 ✓ “participants were randomly assigned to either a human-human or human-AI dyad and designated as either Role A (initiator) or Role B (responder).” |
| T1 | T1, T2 |  |  | Human-AI | Collaborated with ChatGPT-4o in a structured turn-taking format. | Prolific participants assigned to human-AI dyads | 72 | p. 3 ✓ “Upon taking part in the study, participants were randomly assigned to either a human-AI (72 pairs) or human-human (68 pairs) condition.” | p. 3 ✓ “The study used prompt engineering to engage ChatGPT-4o as a creativity collaborator in the human-AI condition, tasking the model with generating original ideas” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| aut_originality | Originality of AUT responses | CLAUS score | up | performance | rating | productivity_quality | output | Assessed using Cross-Lingual Alternate Uses Scoring (CLAUS), a transformer model fine-tuned to match human ratings. | p. 4 ✓ “Originality of AUT responses was assessed using Cross-Lingual Alternate Uses Scoring (CLAUS)” |
| aut_diversity_variance | Variance in AUT originality scores | variance | up | performance | dispersion | performance_dispersion | output | Levene's test for the homogeneity of variance in originality scores. | p. 4 ✓ “Levene's test for the variance differences in AUT originality scores, and forward flow (hypothesis 2).” |
| aut_diversity_flow | Semantic distance between consecutive ideas (forward flow) | cosine distance | up | performance | other | output_diversity | output | Cumulative semantic distance between consecutive responses using cosine similarity of sentence embeddings. | p. 4 ✓ “By measuring the semantic distance between consecutive thoughts, forward flow serves as a proxy for diversity and flexibility” |
| aut_elaboration | Elaboration of AUT responses | word count | up | performance | other | other | output | Operationalized through word count per response. | p. 5 ✓ “Elaboration is traditionally operationalized through word count or the number of added details, reflecting the degree of persistence and depth” |
| story_originality | Originality of short stories | DSI score | up | performance | rating | productivity_quality | output | Divergent semantic integration (DSI) based on semantic distance between pairs of words. | p. 4 ✓ “Divergent semantic integration (DSI; Johnson et al., 2022) was used as a calculation of the story's creativity by computing the semantic distance between all pairs of words” |
| story_diversity_contribution | Diversity contribution score of short stories | score | up | performance | other | output_diversity | output | Subtracting the group's diversity score (calculated without that text) from the total diversity score. | p. 5 ✓ “To assess the unique impact of each text, a diversity contribution score was computed by subtracting the group's diversity score (calculated without that text) from the total diversity score.” |
| story_diversity_flow | Semantic distance across sentences (forward flow) | cosine distance | up | performance | other | output_diversity | output | Forward flow analysis across the sequence of sentences using sentence embeddings. | p. 8 ✓ “Exploratory forward flow analysis with the sequence of sentences in the creative short story task revealed no main effect of running sequence” |
| story_elaboration | Elaboration of short stories | word count | up | performance | other | other | output | Operationalized as the total word count of the story. | p. 8 ✓ “a separate linear mixed-effects model was conducted to examine elaboration, operationalized as story word count, with condition and participant role as predictors” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| aut_orig_full | T1 | T1 vs C | aut_originality | Full sample |  | ai_vs_no_ai |  | Table 2, Fig. 3 | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Originality of AUT responses. | p. 5 ✓ “The base model (Model 1) revealed a significant main effect of condition.” |
| aut_orig_role | T1 | T1 vs C | aut_originality | Role B vs Role A |  | interaction |  | Table 2, Fig. 3 | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Originality of AUT responses, for Role B vs Role A. | p. 6 ✓ “suggesting that the effect of condition varied depending on participant role.” |
| aut_orig_human | T1 | T1 vs C | aut_originality | Human responses only |  | ai_vs_no_ai |  | Table 2 | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Originality of AUT responses, for Human responses only. | p. 6 ✓ “In this restricted sample, the condition effect re-emerged as significant” |
| aut_orig_human_role | T1 | T1 vs C | aut_originality | Role B vs Role A among human responses |  | interaction |  | Table 2 | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Originality of AUT responses, for Role B vs Role A among human responses. | p. 6 ✓ “However, the condition × participant role interaction remained non-significant” |
| aut_orig_random_human | T1 | T1 vs C | aut_originality | Randomly selected human responses |  | ai_vs_no_ai |  |  | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Originality of AUT responses, for Randomly selected human responses. | p. 7 ✓ “Results were largely the same, with humans in the human-human condition scoring higher than the human in the AI partner condition” |
| aut_div_var_full | T1 | T1 vs C | aut_diversity_variance | Full sample |  | ai_vs_no_ai |  | Fig. 4 | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Variance in AUT originality scores. | p. 7 ✓ “For the first analysis using the median as the center, Levene's test indicated a marginal significance difference in the variance” |
| aut_div_var_human | T1 | T1 vs C | aut_diversity_variance | Human responses only |  | ai_vs_no_ai |  |  | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Variance in AUT originality scores, for Human responses only. | p. 7 ✓ “However, removing the AI's responses indicated no difference” |
| aut_div_flow_full | T1 | T1 vs C | aut_diversity_flow | Full sample |  | ai_vs_no_ai |  | Fig. 5 | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Semantic distance between consecutive ideas (forward flow). | p. 7 ✓ “The model revealed a significant main effect of condition” |
| aut_div_flow_human | T1 | T1 vs C | aut_diversity_flow | Human responses only |  | ai_vs_no_ai |  |  | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Semantic distance between consecutive ideas (forward flow), for Human responses only. | p. 7 ✓ “The results from the model that focused only on the human ideas were similar to the analysis that included the AI responses” |
| aut_elab_full | T1 | T1 vs C | aut_elaboration | Full sample |  | ai_vs_no_ai |  | Table 3, Fig. 6 | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Elaboration of AUT responses. | p. 7 ✓ “The initial model (N = 2970 observations) with condition... revealed significant effects for all predictors” |
| aut_elab_role | T1 | T1 vs C | aut_elaboration | Role B vs Role A |  | interaction |  | Table 3, Fig. 6 | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Elaboration of AUT responses, for Role B vs Role A. | p. 7 ✓ “There were also significant positive effects for the scaled DAT score... and a condition × role interaction” |
| aut_elab_human | T1 | T1 vs C | aut_elaboration | Human responses only |  | ai_vs_no_ai |  | Table 3 | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Elaboration of AUT responses, for Human responses only. | p. 7 ✓ “Results across all three variations of the model remain consistent” |
| aut_elab_human_role | T1 | T1 vs C | aut_elaboration | Role B vs Role A among human responses |  | interaction |  | Table 3 | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Elaboration of AUT responses, for Role B vs Role A among human responses. | p. 7 ✓ “The human-only subset model (N = 2066) showed stronger condition × role interaction” |
| story_orig_full | T2 | T1 vs C | story_originality | Full sample |  | ai_vs_no_ai |  | Fig. 7 | In Creative Short Story Task, Human-AI versus Human-Human on Originality of short stories. | p. 8 ✓ “No significant main effects were found for condition” |
| story_orig_role | T2 | T1 vs C | story_originality | Role B vs Role A |  | interaction |  | Fig. 7 | In Creative Short Story Task, Human-AI versus Human-Human on Originality of short stories, for Role B vs Role A. | p. 8 ✓ “The interaction between condition and participant role also became significant” |
| story_div_cont_full | T2 | T1 vs C | story_diversity_contribution | Full sample |  | ai_vs_no_ai |  | Fig. 8 | In Creative Short Story Task, Human-AI versus Human-Human on Diversity contribution score of short stories. | p. 8 ✓ “The Mann-Whitney U test comparing differences in median of diversity contribution scores between Human-AI... and Human-Human... conditions found no significant difference” |
| story_div_flow_full | T2 | T1 vs C | story_diversity_flow | Full sample |  | ai_vs_no_ai |  | Fig. 8 | In Creative Short Story Task, Human-AI versus Human-Human on Semantic distance across sentences (forward flow). | p. 8 ✓ “As shown in Fig. 8b, human participants in Human-AI pairs demonstrated relatively stable semantic distance over the sentence sequence” |
| story_elab_full | T2 | T1 vs C | story_elaboration | Full sample |  | ai_vs_no_ai |  | Fig. 9 | In Creative Short Story Task, Human-AI versus Human-Human on Elaboration of short stories. | p. 8 ✓ “A significant main effect of the condition emerged” |
| story_elab_role | T2 | T1 vs C | story_elaboration | Role B vs Role A |  | interaction |  | Fig. 9 | In Creative Short Story Task, Human-AI versus Human-Human on Elaboration of short stories, for Role B vs Role A. | p. 8 ✓ “However, the interaction between condition and participant role was not significant” |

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

### aut_orig_full — In Alternate Uses Task (AUT), Human-AI versus Human-Human on Originality of AUT responses.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| aut_orig_full_cov | main | Table 2, col Covariates, row Condition (Human- Human) | Covariates model controlling for item type, fluency, and word count |  |  |  |  | 0.458 |  | 2970 | 0.010 | 0.01 | regression_coefficient | CLAUS score | 0.008 |  |  |  |  | Group ID and Response ID | p. 6 ✓ “Notably, the inclusion of covariates eliminated both the main effect of condition ( B = 0.010, SE = 0.008, t = 1.28, p = .201)” | p. 6 ✓ “Notably, the inclusion of covariates eliminated both the main effect of condition ( B = 0.010, SE = 0.008, t = 1.28, p = .201)” |
| aut_orig_full_base | supporting | Table 2, col Base, row Condition (Human- Human) | Base model controlling for DAT |  |  |  |  | 0.569 |  | 2970 | 0.065*** | 0.065 | regression_coefficient | CLAUS score | 0.007 |  |  | <.001 |  | Group ID and Response ID | p. 6 ✓ “The Human-Human condition showed a negative effect ( B =   0.065, SE = 0.007, t =   9.69, p < .001)” | p. 6 ✓ “The Human-Human condition showed a negative effect ( B =   0.065, SE = 0.007, t =   9.69, p < .001)” |

*Why aut_orig_full_cov is the main estimate:* The authors state that the inclusion of covariates substantially improved model fit and eliminated the main effect, indicating it as their preferred specification.

### aut_orig_role — In Alternate Uses Task (AUT), Human-AI versus Human-Human on Originality of AUT responses, for Role B vs Role A.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| aut_orig_role_cov | main | Table 2, col Covariates, row Condition × Role B | Covariates model interaction term |  |  |  |  |  |  | 2970 | 0.002 | 0.002 | interaction | CLAUS score | 0.006 |  |  |  |  | Group ID and Response ID | p. 6 ✓ “and the condition × participant role interaction ( B = 0.002, SE = 0.006, t = 0.24, p = .814).” | p. 6 ✓ “and the condition × participant role interaction ( B = 0.002, SE = 0.006, t = 0.24, p = .814).” |
| aut_orig_role_base | supporting | Table 2, col Base, row Condition × Role B | Base model interaction term |  |  |  |  |  |  | 2970 | 0.021** | 0.021 | interaction | CLAUS score | 0.007 |  |  |  |  | Group ID and Response ID | p. 6 ✓ “Additionally, a significant interaction between the Human-Human condition and participant role B was observed ( B =   0.021, SE = 0.007, t =   2.87, p = .005)” | p. 6 ✓ “Additionally, a significant interaction between the Human-Human condition and participant role B was observed ( B =   0.021, SE = 0.007, t =   2.87, p = .005)” |

*Why aut_orig_role_cov is the main estimate:* Interaction from the preferred covariates model.

### aut_orig_human — In Alternate Uses Task (AUT), Human-AI versus Human-Human on Originality of AUT responses, for Human responses only.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| aut_orig_human_only | main | Table 2, col Human-Only, row Condition (Human- Human) | Human-Only Model excluding AI-generated responses |  |  |  |  | 0.431 |  | 2066 | 0.029** | 0.029 | regression_coefficient | CLAUS score | 0.01 |  |  |  |  | Group ID and Response ID | p. 6 ✓ “In this restricted sample, the condition effect re- emerged as significant ( B = 0.0293, SE = 0.0104, t = 2.83, p = .005)” | p. 6 ✓ “In this restricted sample, the condition effect re- emerged as significant ( B = 0.0293, SE = 0.0104, t = 2.83, p = .005)” |

*Why aut_orig_human_only is the main estimate:* Main estimate restricting the sample to human responses only.

### aut_orig_human_role — In Alternate Uses Task (AUT), Human-AI versus Human-Human on Originality of AUT responses, for Role B vs Role A among human responses.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| aut_orig_human_role_only | main | Table 2, col Human-Only, row Condition × Role B | Human-Only Model interaction excluding AI-generated responses |  |  |  |  |  |  | 2066 | 0.012 | 0.012 | interaction | CLAUS score | 0.011 |  |  |  |  | Group ID and Response ID | p. 6 ✓ “However, the condition × participant role interaction remained non-significant ( B = 0.0119, SE = 0.0106, t = 1.12, p = .263)” | p. 6 ✓ “However, the condition × participant role interaction remained non-significant ( B = 0.0119, SE = 0.0106, t = 1.12, p = .263)” |

*Why aut_orig_human_role_only is the main estimate:* Main estimate of interaction restricting the sample to human responses only.

### aut_orig_random_human — In Alternate Uses Task (AUT), Human-AI versus Human-Human on Originality of AUT responses, for Randomly selected human responses.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| aut_orig_random_human | main | text | Randomly selected humans in the human-human condition compared to the human in the AI partner condition |  |  |  |  |  |  |  | 0.027 | 0.027 | regression_coefficient | CLAUS score | 0.011 |  | 0.013 |  | t (175.5) = 2.518 |  | p. 7 ✓ “Results were largely the same, with humans in the human-human condition scoring higher than the human in the AI partner condition, B = 0.027, SE = 0.011, t (175.5) = 2.518, p = .013.” |  |

*Why aut_orig_random_human is the main estimate:* Robustness check with randomly selected human responses to ensure results were not driven by sample size differences.

### aut_div_var_full — In Alternate Uses Task (AUT), Human-AI versus Human-Human on Variance in AUT originality scores.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| aut_div_var_full_levene | main | text | Levene's test for homogeneity of variance on all responses |  |  |  |  |  |  |  |  |  | other |  |  |  | 0.054 |  | F (1, 3036) = 3.72 |  | p. 7 ✓ “For the first analysis using the median as the center, Levene's test indicated a marginal significance difference in the variance of scores between the two conditions, F (1, 3036) = 3.72, p = .054.” |  |

*Why aut_div_var_full_levene is the main estimate:* Primary test reported for variance differences.

### aut_div_var_human — In Alternate Uses Task (AUT), Human-AI versus Human-Human on Variance in AUT originality scores, for Human responses only.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| aut_div_var_human_levene | main | text | Levene's test for homogeneity of variance removing AI's responses |  |  |  |  |  |  |  |  |  | other |  |  |  | 0.7 |  | F(1, 2132) = 0.15 |  | p. 7 ✓ “However, removing the AI's responses indicated no difference, F(1, 2132) = 0.15, p = .70.” |  |

*Why aut_div_var_human_levene is the main estimate:* Primary test reported for variance differences restricting to human responses.

### aut_div_flow_full — In Alternate Uses Task (AUT), Human-AI versus Human-Human on Semantic distance between consecutive ideas (forward flow).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| aut_div_flow_full_reg | main | text | Linear regression predicting semantic distance over sequence position |  |  |  |  |  |  |  | 0.091 | 0.091 | regression_coefficient | cosine distance | 0.014 |  |  | <.001 | t = 6.34 |  | p. 7 ✓ “The model revealed a significant main effect of condition, ( B = 0.091, SE = 0.014, t = 6.34, p < .001) and running idea sequence ( B = 0.003, SE = 0.001, t = 2.43, p = .015) and no significant interaction ( p = .50).” |  |

*Why aut_div_flow_full_reg is the main estimate:* Main effect of condition from forward flow analysis.

### aut_div_flow_human — In Alternate Uses Task (AUT), Human-AI versus Human-Human on Semantic distance between consecutive ideas (forward flow), for Human responses only.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| aut_div_flow_human_reg | main | text | Linear regression focused only on human ideas |  |  |  |  |  |  |  | 0.064 | 0.064 | regression_coefficient | cosine distance | 0.024 |  | 0.008 |  | t = 2.65 |  | p. 7 ✓ “The model revealed a significant main effect of condition ( B = 0.064, SE = 0.024, t = 2.65, p = .008).” |  |

*Why aut_div_flow_human_reg is the main estimate:* Main effect of condition from forward flow analysis restricted to human responses.

### aut_elab_full — In Alternate Uses Task (AUT), Human-AI versus Human-Human on Elaboration of AUT responses.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| aut_elab_full_cov | main | Table 3, col Covariates, row Condition (Human- Human) | Covariates model adding item type and fluency |  | 3.34 |  |  | 12.7 |  | 2970 | 9.13*** | 9.13 | regression_coefficient | word count | 0.63 |  |  |  |  | Group ID and Response ID | p. 8 ✓ “Condition (Human- Human) \| 7.08*** (0.55) \| 9.13*** (0.63)” |  |
| aut_elab_full_base | supporting | Table 3, col Base, row Condition (Human- Human) | Base Model includes condition, participant role, and DAT as predictors. |  | 3.34 |  |  | 12.7 |  | 2970 | 7.08*** | 7.08 | regression_coefficient | word count | 0.55 |  |  |  |  | Group ID and Response ID | p. 8 ✓ “with a negative Human-Human condition effect ( B =   7.08, SE = 0.55, t =   12.79)” | p. 7 ✓ “with a negative Human-Human condition effect ( B =   7.08, SE = 0.55, t =   12.79)” |

*Why aut_elab_full_cov is the main estimate:* Covariates model treated as the primary test for elaboration effect.

### aut_elab_role — In Alternate Uses Task (AUT), Human-AI versus Human-Human on Elaboration of AUT responses, for Role B vs Role A.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| aut_elab_role_cov | main | Table 3, col Covariates, row Condition × Role B | Covariates model adding item type and fluency |  |  |  |  |  |  | 2970 | 2.56*** | 2.56 | interaction | word count | 0.46 |  |  |  |  | Group ID and Response ID | p. 8 ✓ “while showing a slightly stronger interaction ( B =   2.56, SE = 0.46, t =   5.51, p < .001).” | p. 7 ✓ “while showing a slightly stronger interaction ( B =   2.56, SE = 0.46, t =   5.51, p < .001).” |
| aut_elab_role_base | supporting | Table 3, col Base, row Condition × Role B | Base Model includes condition, participant role, and DAT as predictors. |  |  |  |  |  |  | 2970 | 2.44*** | 2.44 | interaction | word count | 0.47 |  |  |  |  | Group ID and Response ID | p. 8 ✓ “and a condition × role interaction ( B =   2.44, SE = 0.47, t =   5.20, p < .001)” | p. 7 ✓ “and a condition × role interaction ( B =   2.44, SE = 0.47, t =   5.20, p < .001)” |

*Why aut_elab_role_cov is the main estimate:* Interaction in the preferred covariates model.

### aut_elab_human — In Alternate Uses Task (AUT), Human-AI versus Human-Human on Elaboration of AUT responses, for Human responses only.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| aut_elab_human_only | main | Table 3, col Human-Only, row Condition (Human- Human) | Human-Only Model excludes AI-generated responses. |  | 3.34 |  |  | 10.04 |  | 2066 | 5.04*** | 5.04 | regression_coefficient | word count | 0.64 |  |  |  |  | Group ID and Response ID | p. 8 ✓ “Condition (Human- Human) \| 7.08*** (0.55) \| 9.13*** (0.63) \| 5.04*** (0.64)” |  |

*Why aut_elab_human_only is the main estimate:* Main estimate restricting the sample to human responses.

### aut_elab_human_role — In Alternate Uses Task (AUT), Human-AI versus Human-Human on Elaboration of AUT responses, for Role B vs Role A among human responses.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| aut_elab_human_role_only | main | Table 3, col Human-Only, row Condition × Role B | Human-Only Model excludes AI-generated responses. |  |  |  |  |  |  | 2066 | 3.15*** | 3.15 | interaction | word count | 0.69 |  |  |  |  | Group ID and Response ID | p. 8 ✓ “The human-only subset model (N = 2066) showed stronger condition × role interaction ( B =   3.15, SE = 0.69, t =   4.55, p < .001)” | p. 7 ✓ “The human-only subset model (N = 2066) showed stronger condition × role interaction ( B =   3.15, SE = 0.69, t =   4.55, p < .001)” |

*Why aut_elab_human_role_only is the main estimate:* Main interaction estimate in the human-only sample.

### story_orig_full — In Creative Short Story Task, Human-AI versus Human-Human on Originality of short stories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| story_orig_full_cov | main | text | Covariates model adding word count |  |  |  |  |  |  |  | 0.006 | 0.006 | regression_coefficient | DSI score | 0.008 |  | 0.472 |  | t = 0.72 | Group ID | p. 8 ✓ “while main effects for condition ( B = 0.006, SE = 0.008, t = 0.72, p = .472) and participant role... remained non-significant” |  |
| story_orig_full_base | supporting | text | Base model controlling for scaled DAT and accounting for random effects of group ID |  |  |  |  | 0.812 |  |  | 0.006 | 0.006 | regression_coefficient | DSI score | 0.008 |  | 0.431 |  | t =   0.79 | Group ID | p. 8 ✓ “No significant main effects were found for condition ( B =   0.006, SE = 0.008, t =   0.79, p = .431)” |  |

*Why story_orig_full_cov is the main estimate:* Model with word count covariate presented as final analysis.

### story_orig_role — In Creative Short Story Task, Human-AI versus Human-Human on Originality of short stories, for Role B vs Role A.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| story_orig_role_cov | main | text | Model adding word count as a predictor |  |  |  |  |  |  |  | 0.020 | 0.02 | interaction | DSI score | 0.01 |  | 0.045 |  | t =   2.03 | Group ID | p. 8 ✓ “The interaction between condition and participant role also became significant ( B =   0.020, SE = 0.010, t =   2.03, p = .045)” |  |
| story_orig_role_base | supporting | text | Base model with scaled DAT controlling for random effects of group ID |  |  |  |  |  |  |  | 0.019 | 0.019 | interaction | DSI score | 0.01 |  | 0.07 |  | t =   1.83 | Group ID | p. 8 ✓ “The interaction between condition and participant role approached significance ( B =   0.019, SE = 0.010, t =   1.83, p = .070).” |  |

*Why story_orig_role_cov is the main estimate:* Interaction in the preferred model controlling for word count.

### story_div_cont_full — In Creative Short Story Task, Human-AI versus Human-Human on Diversity contribution score of short stories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| story_div_cont_full_mw | main | text | Mann-Whitney U test comparing differences in median | 68 |  |  | 72 |  |  |  |  |  | other |  |  |  | 0.347 |  | U = 2674 |  | p. 8 ✓ “The Mann- Whitney U test comparing differences in median of diversity contribution scores between Human-AI (n = 72 pairs) and Human-Human (n = 68 pairs) conditions found no significant difference in their cen - tral tendencies (U = 2674, p = .347).” |  |
| story_div_cont_full_ks | robustness | text | Kolmogorov-Smirnov test examining overall distributional differences |  |  |  |  |  |  |  |  |  | other |  |  |  | 0.061 |  | D = 0.217 |  | p. 8 ✓ “However, the Kolmogorov- Smirnov test examining overall distributional differences... yielded a marginally non-significant result (D = 0.217, p = .061)” |  |

*Why story_div_cont_full_mw is the main estimate:* Primary non-parametric test comparing central tendencies.

### story_div_flow_full — In Creative Short Story Task, Human-AI versus Human-Human on Semantic distance across sentences (forward flow).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| story_div_flow_full_reg | main | text | Exploratory forward flow analysis with the sequence of sentences |  |  |  |  |  |  |  | 0.002 | 0.002 | regression_coefficient | cosine distance | 0.016 |  | 0.9 |  | t = 0.17 |  | p. 8 ✓ “The main effect of condition was not significant ( B = 0.002, SE = 0.016, t = 0.17, p = .90).” |  |

*Why story_div_flow_full_reg is the main estimate:* Main effect of condition from story forward flow analysis.

### story_elab_full — In Creative Short Story Task, Human-AI versus Human-Human on Elaboration of short stories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| story_elab_full_reg | main | text | Linear mixed-effects model examining elaboration (story word count) |  |  |  |  | 133.36 |  |  | 48.38 | 48.38 | regression_coefficient | word count | 7.68 |  |  | <.001 | t =   6.30 | Group ID | p. 8 ✓ “A significant main effect of the condition emerged ( B =   48.38, SE = 7.68, t =   6.30, p < .001), with human-human in - teractions producing significantly fewer words compared to the AI condition.” |  |

*Why story_elab_full_reg is the main estimate:* Only model reported estimating elaboration for creative short stories.

### story_elab_role — In Creative Short Story Task, Human-AI versus Human-Human on Elaboration of short stories, for Role B vs Role A.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| story_elab_role_reg | main | text | Linear mixed-effects model interaction term |  |  |  |  |  |  |  | 7.14 | 7.14 | interaction | word count | 8.05 |  | 0.377 |  | t = 0.89 | Group ID | p. 8 ✓ “However, the interaction between condition and participant role was not significant ( B = 7.14, SE = 8.05, t = 0.89, p = .377)” |  |

*Why story_elab_role_reg is the main estimate:* Only interaction reported estimating elaboration depending on role.

### Effect estimates in the exhibits that belong to no estimand

- text, p. 8: Interaction between condition and running sequence on story semantic distance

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
| preregistration_id | "https://osf.io/tveaf/overview" (p. 3 ✓) |
| also_reported_in | null |
| incentivized | "no" (p. 3 ✓) |
| focus_topic | "substitute_complement" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "Focus is on collaborative creativity by comparing human-human and human-AI dyads." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Alternate Uses Task (AUT)" |
| task_label | "thinking_creatively" (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "Participants completed the Alternate Uses Task for a bottle and a book by taking turns with a partner." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human-Human" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "current residents of the United States who maintained a minimum Prolific approval rating of 99%" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States"] (p. 3 ✓) |
| n_arm | 136 (p. 3 ✓) |
| arm_description | "Collaborated with another human participant in a structured turn-taking format." (p. 3 ✓) |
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
| arm_label | "Human-AI" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "current residents of the United States who maintained a minimum Prolific approval rating of 99%" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States"] (p. 3 ✓) |
| n_arm | 72 (p. 3 ✓) |
| arm_description | "Collaborated with ChatGPT-4o in a structured turn-taking format." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4o" (p. 3 ✓) |
| ai_role | "ai_as_counterpart" (p. 3 ✓) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Creative Short Story Task" |
| task_label | "thinking_creatively" (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "Participants built a story sequentially, sentence by sentence, incorporating a set of three specific words." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human-Human" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "current residents of the United States who maintained a minimum Prolific approval rating of 99%" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States"] (p. 3 ✓) |
| n_arm | 136 (p. 3 ✓) |
| arm_description | "Collaborated with another human participant in a structured turn-taking format." (p. 3 ✓) |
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
| arm_label | "Human-AI" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "current residents of the United States who maintained a minimum Prolific approval rating of 99%" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States"] (p. 3 ✓) |
| n_arm | 72 (p. 3 ✓) |
| arm_description | "Collaborated with ChatGPT-4o in a structured turn-taking format." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4o" (p. 3 ✓) |
| ai_role | "ai_as_counterpart" (p. 3 ✓) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 45 result row(s) (19 reference-arm rows, 38 marked main). Quotes found: 143/143.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Originality of AUT responses | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Covariates, row Condition (Human- Human) |
| T1 | T1 | C | Originality of AUT responses | Full sample |  | main | ✓ |  | 0.458 |  | 0.010 | 0.008 |  | Table 2, col Covariates, row Condition (Human- Human) |
| T1 | T1 | C | Originality of AUT responses | Full sample |  | supporting |  |  | 0.569 |  | 0.065*** | 0.007 | <.001 | Table 2, col Base, row Condition (Human- Human) |
| T1 | C |  | Originality of AUT responses | Role B vs Role A |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Covariates, row Condition × Role B |
| T1 | T1 | C | Originality of AUT responses | Role B vs Role A |  | main | ✓ |  |  |  | 0.002 | 0.006 |  | Table 2, col Covariates, row Condition × Role B |
| T1 | T1 | C | Originality of AUT responses | Role B vs Role A |  | supporting |  |  |  |  | 0.021** | 0.007 |  | Table 2, col Base, row Condition × Role B |
| T1 | C |  | Originality of AUT responses | Human responses only |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Human-Only, row Condition (Human- Human) |
| T1 | T1 | C | Originality of AUT responses | Human responses only |  | main | ✓ |  | 0.431 |  | 0.029** | 0.01 |  | Table 2, col Human-Only, row Condition (Human- Human) |
| T1 | C |  | Originality of AUT responses | Role B vs Role A among human responses |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Human-Only, row Condition × Role B |
| T1 | T1 | C | Originality of AUT responses | Role B vs Role A among human responses |  | main | ✓ |  |  |  | 0.012 | 0.011 |  | Table 2, col Human-Only, row Condition × Role B |
| T1 | C |  | Originality of AUT responses | Randomly selected human responses |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Originality of AUT responses | Randomly selected human responses |  | main | ✓ |  |  |  | 0.027 | 0.011 | 0.013 | text |
| T1 | C |  | Variance in AUT originality scores | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Variance in AUT originality scores | Full sample |  | main | ✓ |  |  |  |  |  | 0.054 | text |
| T1 | C |  | Variance in AUT originality scores | Human responses only |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Variance in AUT originality scores | Human responses only |  | main | ✓ |  |  |  |  |  | 0.7 | text |
| T1 | C |  | Semantic distance between consecutive ideas (forward flow) | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Semantic distance between consecutive ideas (forward flow) | Full sample |  | main | ✓ |  |  |  | 0.091 | 0.014 | <.001 | text |
| T1 | C |  | Semantic distance between consecutive ideas (forward flow) | Human responses only |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Semantic distance between consecutive ideas (forward flow) | Human responses only |  | main | ✓ |  |  |  | 0.064 | 0.024 | 0.008 | text |
| T1 | C |  | Elaboration of AUT responses | Full sample |  | reference | ✓ |  | 3.34 |  |  |  |  | Table 3, col Covariates, row Condition (Human- Human) |
| T1 | T1 | C | Elaboration of AUT responses | Full sample |  | main | ✓ |  | 12.7 |  | 9.13*** | 0.63 |  | Table 3, col Covariates, row Condition (Human- Human) |
| T1 | T1 | C | Elaboration of AUT responses | Full sample |  | supporting |  |  | 12.7 |  | 7.08*** | 0.55 |  | Table 3, col Base, row Condition (Human- Human) |
| T1 | C |  | Elaboration of AUT responses | Role B vs Role A |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Covariates, row Condition × Role B |
| T1 | T1 | C | Elaboration of AUT responses | Role B vs Role A |  | main | ✓ |  |  |  | 2.56*** | 0.46 |  | Table 3, col Covariates, row Condition × Role B |
| T1 | T1 | C | Elaboration of AUT responses | Role B vs Role A |  | supporting |  |  |  |  | 2.44*** | 0.47 |  | Table 3, col Base, row Condition × Role B |
| T1 | C |  | Elaboration of AUT responses | Human responses only |  | reference | ✓ |  | 3.34 |  |  |  |  | Table 3, col Human-Only, row Condition (Human- Human) |
| T1 | T1 | C | Elaboration of AUT responses | Human responses only |  | main | ✓ |  | 10.04 |  | 5.04*** | 0.64 |  | Table 3, col Human-Only, row Condition (Human- Human) |
| T1 | C |  | Elaboration of AUT responses | Role B vs Role A among human responses |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Human-Only, row Condition × Role B |
| T1 | T1 | C | Elaboration of AUT responses | Role B vs Role A among human responses |  | main | ✓ |  |  |  | 3.15*** | 0.69 |  | Table 3, col Human-Only, row Condition × Role B |
| T2 | C |  | Originality of short stories | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Originality of short stories | Full sample |  | main | ✓ |  |  |  | 0.006 | 0.008 | 0.472 | text |
| T2 | T1 | C | Originality of short stories | Full sample |  | supporting |  |  | 0.812 |  | 0.006 | 0.008 | 0.431 | text |
| T2 | C |  | Originality of short stories | Role B vs Role A |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Originality of short stories | Role B vs Role A |  | main | ✓ |  |  |  | 0.020 | 0.01 | 0.045 | text |
| T2 | T1 | C | Originality of short stories | Role B vs Role A |  | supporting |  |  |  |  | 0.019 | 0.01 | 0.07 | text |
| T2 | C |  | Diversity contribution score of short stories | Full sample |  | reference | ✓ | 68 |  |  |  |  |  | text |
| T2 | T1 | C | Diversity contribution score of short stories | Full sample |  | main | ✓ | 72 |  |  |  |  | 0.347 | text |
| T2 | T1 | C | Diversity contribution score of short stories | Full sample |  | robustness |  |  |  |  |  |  | 0.061 | text |
| T2 | C |  | Semantic distance across sentences (forward flow) | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Semantic distance across sentences (forward flow) | Full sample |  | main | ✓ |  |  |  | 0.002 | 0.016 | 0.9 | text |
| T2 | C |  | Elaboration of short stories | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Elaboration of short stories | Full sample |  | main | ✓ |  | 133.36 |  | 48.38 | 7.68 | <.001 | text |
| T2 | C |  | Elaboration of short stories | Role B vs Role A |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Elaboration of short stories | Role B vs Role A |  | main | ✓ |  |  |  | 7.14 | 8.05 | 0.377 | text |

### Checks: 12 failing, 43 warnings

- **fail** `tasks[0].arms[0].n_arm` number_not_in_quote: n_arm = 136 does not appear in its quote
- **fail** `tasks[1].arms[0].n_arm` number_not_in_quote: n_arm = 136 does not appear in its quote
- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 0.458 does not appear in its quote
- **fail** `tasks[0].results[2].stats:mean` number_not_in_quote: mean = 0.569 does not appear in its quote
- **fail** `tasks[0].results[7].stats:mean` number_not_in_quote: mean = 0.431 does not appear in its quote
- **fail** `tasks[0].results[7].effect:effect_value` number_not_in_quote: effect_value = 0.029 does not appear in its quote
- **fail** `tasks[0].results[9].effect:effect_value` number_not_in_quote: effect_value = 0.012 does not appear in its quote
- **fail** `tasks[0].results[21].stats:mean` number_not_in_quote: mean = 12.7 does not appear in its quote
- **fail** `tasks[0].results[22].stats:mean` number_not_in_quote: mean = 12.7 does not appear in its quote
- **fail** `tasks[0].results[27].stats:mean` number_not_in_quote: mean = 10.04 does not appear in its quote
- **fail** `tasks[1].results[2].stats:mean` number_not_in_quote: mean = 0.812 does not appear in its quote
- **fail** `tasks[1].results[12].stats:mean` number_not_in_quote: mean = 133.36 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 2970 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 2970 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 2970 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 2970 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 2066 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 2066 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.011 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 2970 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 2970 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 2970 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 2970 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 2066 is on the cited page but not in the quote
- **warn** `estimates[aut_orig_full_cov]` number_not_in_source_row: mean_treat = 0.458 is not in the cited row “Condition (Human- Human)” nor its SE row
- **warn** `estimates[aut_orig_full_base]` number_not_in_source_row: mean_treat = 0.569 is not in the cited row “Condition (Human- Human)” nor its SE row
- **warn** `estimates[aut_orig_human_only]` number_not_in_source_row: mean_treat = 0.431 is not in the cited row “Condition (Human- Human)” nor its SE row
- **warn** `estimates[aut_elab_full_cov]` number_not_in_source_row: mean_ref = 3.34 is not in the cited row “Condition (Human- Human)” nor its SE row
- **warn** `estimates[aut_elab_full_cov]` number_not_in_source_row: mean_treat = 12.7 is not in the cited row “Condition (Human- Human)” nor its SE row
- **warn** `estimates[aut_elab_full_base]` number_not_in_source_row: mean_ref = 3.34 is not in the cited row “Condition (Human- Human)” nor its SE row
- **warn** `estimates[aut_elab_full_base]` number_not_in_source_row: mean_treat = 12.7 is not in the cited row “Condition (Human- Human)” nor its SE row
- **warn** `estimates[aut_elab_human_only]` number_not_in_source_row: mean_ref = 3.34 is not in the cited row “Condition (Human- Human)” nor its SE row
- **warn** `estimates[aut_elab_human_only]` number_not_in_source_row: mean_treat = 10.04 is not in the cited row “Condition (Human- Human)” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[12]` exhibit_row_unreferenced: row “Residual” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[11]` exhibit_row_unreferenced: row “Residual” of Table 3 carries coefficients but no estimate cites it
- **warn** `estimates[story_orig_role_cov]` p_se_inconsistent: p = 0.045 but effect/se implies p between 4.13e-05 and 0.194
- **info** `estimates[aut_orig_full_cov]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[aut_orig_full_base]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[aut_orig_role_cov]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[aut_orig_role_base]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[aut_orig_human_only]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[aut_orig_random_human]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[aut_orig_random_human]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[aut_div_flow_full_reg]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[aut_div_flow_human_reg]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[aut_elab_role_cov]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[aut_elab_role_base]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[story_orig_full_cov]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[story_orig_full_base]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[story_orig_role_cov]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[story_orig_role_base]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[story_div_flow_full_reg]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[story_elab_full_reg]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[story_elab_role_reg]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
