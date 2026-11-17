# Split extraction, a trial — Essays on Using Large Language Models in Forecasting and Knowledge Augmentation (edd6c12fc0b7)

Four passes run 2026-11-18 00:48 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 281,506 input and 161,552 output tokens, about $2.50. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Forecasting the outcome of prediction markets | Forecasting questions retrieved from Kalshi, where the model predicts the probability of a market resolving to Yes, using various prompting strategies and context snapshots. | 1,126 questions corresponding to 407 unique events | p. 29 ✓ “Our experimental evaluation draws on 1,126 questions corresponding to 407 unique events—the 454 events in our collection minus those associated with only a single market.” |
| T2 | Forecasting with single vs ensemble context snapshots | Forecasting questions retrieved from Kalshi to examine the effects of ensembling multiple context snapshots. | 1,082 questions associated with 395 distinct events | p. 31 ✓ “We use a sample of 1,082 questions associated with 395 distinct events, each accompanied by at least three context snapshots.” |
| T3 | Writing a short romance story | Producing a 150-250 word romance story under four conditions: writing from scratch, revising an AI draft, selecting an AI draft, or computer-generated. | 367 valid participants recruited through Prolific | p. 55 ✓ “This resulted in a final sample of 367 valid participants.” |
| T4 | Stack Overflow Participation | Asking and answering questions on Stack Overflow before and after the public release of ChatGPT. | 268,940 question askers and 259,397 answer contributors | p. 76 ✓ “Of these, 268,940 users exhibited valid question activity—hereafter referred to as question askers. Similarly, 259,397 users demonstrated valid answer activity” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | GPT-4o | GPT-4o model | Forecasting questions | 1126 | p. 29 ✓ “Our experimental evaluation draws on 1,126 questions” | p. 29 ✓ “Models. We compare these conditions using both the OpenAI GPT-5 and GPT-4o models.” |
| T1 | T1 |  |  | GPT-5 | GPT-5 model | Forecasting questions | 1126 | p. 29 ✓ “Our experimental evaluation draws on 1,126 questions” | p. 29 ✓ “Models. We compare these conditions using both the OpenAI GPT-5 and GPT-4o models.” |
| C2 | T1 | yes | other_ai | Event-level prompting | Event-level prompting strategy | Forecasting questions | 1126 | p. 29 ✓ “Our experimental evaluation draws on 1,126 questions” | p. 29 ✓ “Market-level prompting includes only the metadata for a single market... event-level prompting incorporates the broader context of the entire event” |
| T2 | T1 |  |  | Market-level prompting | Market-level prompting strategy | Forecasting questions | 1126 | p. 29 ✓ “Our experimental evaluation draws on 1,126 questions” | p. 29 ✓ “Market-level prompting includes only the metadata for a single market... event-level prompting incorporates the broader context of the entire event” |
| C3 | T1 | yes | other_ai | With context snapshots | Inclusion of context snapshots | Forecasting questions | 1126 | p. 29 ✓ “Our experimental evaluation draws on 1,126 questions” | p. 29 ✓ “we compare the performance of event-level and market-level prompting, both with and without the inclusion of context snapshots.” |
| T3 | T1 |  |  | Without context snapshots | Exclusion of context snapshots | Forecasting questions | 1126 | p. 29 ✓ “Our experimental evaluation draws on 1,126 questions” | p. 29 ✓ “we compare the performance of event-level and market-level prompting, both with and without the inclusion of context snapshots.” |
| C4 | T2 | yes | other_ai | Single context snapshot | Prompting with a single context snapshot | Forecasting questions | 1082 | p. 31 ✓ “We use a sample of 1,082 questions” | p. 30 ✓ “we compare LLM forecasting performance when the model is conditioned on a single snapshot versus multiple snapshots provided together in the prompt.” |
| T4 | T2 |  |  | Ensemble of context snapshots | Prompting with an ensemble of exactly three context snapshots | Forecasting questions | 1082 | p. 31 ✓ “We use a sample of 1,082 questions” | p. 30 ✓ “we compare LLM forecasting performance when the model is conditioned on a single snapshot versus multiple snapshots provided together in the prompt.” |
| C5 | T3 | yes | no_ai_concurrent | Writing | Writing a short romance story from scratch | Participants on Prolific | 367 | p. 55 ✓ “This resulted in a final sample of 367 valid participants.” | p. 47 ✓ “Writing condition: Participants wrote a short romance story entirely from scratch.” |
| T5 | T3 |  |  | Revision (GPT-2) | Revising a GPT-2 generated story draft | Participants assigned to GPT-2 | 125 | p. 57 ✗ “395 / 125” | p. 47 ✓ “Revision condition: Participants were shown 10 short romance story drafts generated by an AI system. They selected one draft and revised it to complete the story.” |
| T6 | T3 |  |  | Selection (GPT-2) | Selecting a GPT-2 generated story draft | Participants assigned to GPT-2 | 125 | p. 57 ✗ “395 / 125” | p. 47 ✓ “Selection condition: Participants were shown 10 AI-generated short romance story drafts and were asked to select one that they judged to be of sufficiently high quality, without making any revisions.” |
| T7 | T3 |  |  | Computer (GPT-2) | GPT-2 generating stories independently | GPT-2 model runs | 20 | p. 48 ✓ “The Computer condition consisted of 60 stories, with 20 stories generated by each of the three models.” | p. 47 ✓ “a fourth Computer condition was included, in which the AI system generated short romance stories independently, without any human intervention.” |
| T8 | T3 |  |  | Revision (GPT-3) | Revising a GPT-3 generated story draft | Participants assigned to GPT-3 | 126 | p. 57 ✗ “398 / 126” | p. 47 ✓ “Revision condition: Participants were shown 10 short romance story drafts generated by an AI system. They selected one draft and revised it to complete the story.” |
| T9 | T3 |  |  | Selection (GPT-3) | Selecting a GPT-3 generated story draft | Participants assigned to GPT-3 | 126 | p. 57 ✗ “398 / 126” | p. 47 ✓ “Selection condition: Participants were shown 10 AI-generated short romance story drafts and were asked to select one that they judged to be of sufficiently high quality, without making any revisions.” |
| T10 | T3 |  |  | Computer (GPT-3) | GPT-3 generating stories independently | GPT-3 model runs | 20 | p. 48 ✓ “The Computer condition consisted of 60 stories, with 20 stories generated by each of the three models.” | p. 47 ✓ “a fourth Computer condition was included, in which the AI system generated short romance stories independently, without any human intervention.” |
| T11 | T3 |  |  | Revision (GPT-4) | Revising a GPT-4 generated story draft | Participants assigned to GPT-4 | 116 | p. 57 ✗ “368 / 116” | p. 47 ✓ “Revision condition: Participants were shown 10 short romance story drafts generated by an AI system. They selected one draft and revised it to complete the story.” |
| T12 | T3 |  |  | Selection (GPT-4) | Selecting a GPT-4 generated story draft | Participants assigned to GPT-4 | 116 | p. 57 ✗ “368 / 116” | p. 47 ✓ “Selection condition: Participants were shown 10 AI-generated short romance story drafts and were asked to select one that they judged to be of sufficiently high quality, without making any revisions.” |
| T13 | T3 |  |  | Computer (GPT-4) | GPT-4 generating stories independently | GPT-4 model runs | 20 | p. 48 ✓ “The Computer condition consisted of 60 stories, with 20 stories generated by each of the three models.” | p. 47 ✓ “a fourth Computer condition was included, in which the AI system generated short romance stories independently, without any human intervention.” |
| C6 | T4 | yes | no_ai_prior | Pre-ChatGPT | Pre-ChatGPT baseline | Question askers and answer contributors | 394295 | p. 76 ✓ “the final dataset comprised 394,295 users.” | p. 70 ✓ “We then conducted a matched panel comparison... to descriptively compare relative changes in two outcome variables” |
| T14 | T4 |  |  | Post-ChatGPT | Post-ChatGPT period | Question askers and answer contributors | 394295 | p. 76 ✓ “the final dataset comprised 394,295 users.” | p. 81 ✓ “The public release of ChatGPT constituted a platform-wide shock affecting all users.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_brier | Brier score | score | down | performance | other | productivity_quality | output | calculated as the squared difference between the forecasted probability and the actual outcome | p. 28 ✓ “Since our forecasting questions are binary, we evaluate performance using the Brier score, a standard metric for probabilistic predictions.” |
| out_time | Completion time | log-seconds | down | performance | duration | productivity_time | worker | duration participants take to complete the story task, log-transformed | p. 49 ✓ “Completion times were natural-log transformed prior to analysis to correct positive skew and stabilize variance.” |
| out_quality | Story quality | score | up | performance | rating | productivity_quality | output | evaluated on a 0-100 scale using an LLM-as-a-judge | p. 49 ✓ “Story quality was evaluated using an LLM-as-a-judge... Stories were assigned scalar scores on a 0–100 scale, with higher scores indicating better overall quality.” |
| out_diversity | Story diversity | cosine distance | up | performance | dispersion | performance_dispersion | output | mean pairwise cosine distance between all story embeddings in that group | p. 58 ✓ “Within each experimental cell, diversity was operationalized as the mean pairwise cosine distance between all story embeddings.” |
| out_q_vol | Average monthly questions | questions per month | up | performance | output_count | productivity_time | worker | the average number of questions posted per user per month | p. 83 ✓ “Volume: the average number of questions or answers posted per user per month.” |
| out_q_len | Average question length | characters | neutral | performance | other | other | output | the average length of questions in characters | p. 83 ✓ “Length: the average length of questions or answers in characters.” |
| out_a_vol | Average monthly answers | answers per month | up | performance | output_count | productivity_time | worker | the average number of answers posted per user per month | p. 83 ✓ “Volume: the average number of questions or answers posted per user per month.” |
| out_a_len | Average answer length | characters | neutral | performance | other | other | output | the average length of answers in characters | p. 83 ✓ “Length: the average length of questions or answers in characters.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_model | T1 | T1 vs C | out_brier | full sample |  | ai_vs_ai |  | Table 1.4 | In Forecasting the outcome of prediction markets, GPT-5 versus GPT-4o on Brier score, for full sample | p. 36 ✓ “Table 1.4: Mixed-effects regression of Brier score on model, prompting strategy, and context snapshot, with random intercepts by market.” |
| est_s1_strat | T1 | T2 vs C2 | out_brier | full sample |  | ai_variant |  | Table 1.4 | In Forecasting the outcome of prediction markets, Market-level prompting versus Event-level prompting on Brier score, for full sample | p. 36 ✓ “Table 1.4: Mixed-effects regression of Brier score on model, prompting strategy, and context snapshot, with random intercepts by market.” |
| est_s1_ctx | T1 | T3 vs C3 | out_brier | full sample |  | ai_variant |  | Table 1.4 | In Forecasting the outcome of prediction markets, Without context snapshots versus With context snapshots on Brier score, for full sample | p. 36 ✓ “Table 1.4: Mixed-effects regression of Brier score on model, prompting strategy, and context snapshot, with random intercepts by market.” |
| est_s1_interaction | T1 | T2 vs C2 | out_brier | GPT-5 vs GPT-4o |  | interaction |  | Table 1.4 | In Forecasting the outcome of prediction markets, Market-level prompting versus Event-level prompting on Brier score, for GPT-5 vs GPT-4o | p. 36 ✓ “Table 1.4: Mixed-effects regression of Brier score on model, prompting strategy, and context snapshot, with random intercepts by market.” |
| est_s1_strat_gpt4o | T1 | C2 vs T2 | out_brier | GPT-4o |  | ai_variant |  | Table 1.5 | In Forecasting the outcome of prediction markets, Event-level prompting versus Market-level prompting on Brier score, for GPT-4o | p. 37 ✓ “Table 1.5: Pairwise contrasts of prompting strategy within each model (event-level vs. market-level)...” |
| est_s1_strat_gpt5 | T1 | C2 vs T2 | out_brier | GPT-5 |  | ai_variant |  | Table 1.5 | In Forecasting the outcome of prediction markets, Event-level prompting versus Market-level prompting on Brier score, for GPT-5 | p. 37 ✓ “Table 1.5: Pairwise contrasts of prompting strategy within each model (event-level vs. market-level)...” |
| est_s1_ensemble | T2 | T4 vs C4 | out_brier | full sample |  | ai_variant |  |  | In Forecasting with single vs ensemble context snapshots, Ensemble of context snapshots versus Single context snapshot on Brier score, for full sample | p. 31 ✓ “Ensembling three context snapshots yielded negligible improvement in mean Brier scores compared to using a single snapshot” |
| est_s1_ens_sports | T2 | T4 vs C4 | out_brier | Sports domain |  | ai_variant |  |  | In Forecasting with single vs ensemble context snapshots, Ensemble of context snapshots versus Single context snapshot on Brier score, for Sports domain | p. 31 ✓ “Results varied across domains. In Sports, the difference was negligible (0.195 vs. 0.196).” |
| est_s1_ens_politics | T2 | T4 vs C4 | out_brier | Politics domain |  | ai_variant |  |  | In Forecasting with single vs ensemble context snapshots, Ensemble of context snapshots versus Single context snapshot on Brier score, for Politics domain | p. 31 ✓ “In Politics, ensembling reduced the mean Brier score from 0.098 to 0.078” |
| est_s1_ens_econ | T2 | T4 vs C4 | out_brier | Economics domain |  | ai_variant |  |  | In Forecasting with single vs ensemble context snapshots, Ensemble of context snapshots versus Single context snapshot on Brier score, for Economics domain | p. 31 ✓ “A similar pattern was observed in Economics, where the mean Brier score decreased” |
| est_s1_ens_ent | T2 | T4 vs C4 | out_brier | Entertainment domain |  | ai_variant |  |  | In Forecasting with single vs ensemble context snapshots, Ensemble of context snapshots versus Single context snapshot on Brier score, for Entertainment domain | p. 31 ✓ “In Entertainment, ensembling slightly increased the mean Brier score” |
| est_s1_ens_other | T2 | T4 vs C4 | out_brier | Other domains |  | ai_variant |  |  | In Forecasting with single vs ensemble context snapshots, Ensemble of context snapshots versus Single context snapshot on Brier score, for Other domains | p. 31 ✓ “The largest improvement was observed in the remaining domains, where the mean Brier score decreased” |
| est_s2_time_rev2 | T3 | T5 vs C5 | out_time | full sample |  | ai_vs_no_ai |  | Table 2.4, Table 2.7 | In Writing a short romance story, Revision (GPT-2) versus Writing on Completion time, for full sample | p. 57 ✓ “Table 2.4: Mixed-effects regression estimates for log-completion time (T) and quality (Q) by AI model.” |
| est_s2_time_sel2 | T3 | T6 vs C5 | out_time | full sample |  | ai_vs_no_ai |  | Table 2.4, Table 2.7 | In Writing a short romance story, Selection (GPT-2) versus Writing on Completion time, for full sample | p. 57 ✓ “Table 2.4: Mixed-effects regression estimates for log-completion time (T) and quality (Q) by AI model.” |
| est_s2_time_comp2 | T3 | T7 vs C5 | out_time | full sample |  | ai_vs_no_ai |  | Table 2.4, Table 2.7 | In Writing a short romance story, Computer (GPT-2) versus Writing on Completion time, for full sample | p. 57 ✓ “Table 2.4: Mixed-effects regression estimates for log-completion time (T) and quality (Q) by AI model.” |
| est_s2_qual_rev2 | T3 | T5 vs C5 | out_quality | full sample |  | ai_vs_no_ai |  | Table 2.4, Table 2.8 | In Writing a short romance story, Revision (GPT-2) versus Writing on Story quality, for full sample | p. 57 ✓ “Table 2.4: Mixed-effects regression estimates for log-completion time (T) and quality (Q) by AI model.” |
| est_s2_qual_sel2 | T3 | T6 vs C5 | out_quality | full sample |  | ai_vs_no_ai |  | Table 2.4, Table 2.8 | In Writing a short romance story, Selection (GPT-2) versus Writing on Story quality, for full sample | p. 57 ✓ “Table 2.4: Mixed-effects regression estimates for log-completion time (T) and quality (Q) by AI model.” |
| est_s2_qual_comp2 | T3 | T7 vs C5 | out_quality | full sample |  | ai_vs_no_ai |  | Table 2.4, Table 2.8 | In Writing a short romance story, Computer (GPT-2) versus Writing on Story quality, for full sample | p. 57 ✓ “Table 2.4: Mixed-effects regression estimates for log-completion time (T) and quality (Q) by AI model.” |
| est_s2_time_rev3 | T3 | T8 vs C5 | out_time | full sample |  | ai_vs_no_ai |  | Table 2.4, Table 2.7 | In Writing a short romance story, Revision (GPT-3) versus Writing on Completion time, for full sample | p. 57 ✓ “Table 2.4: Mixed-effects regression estimates for log-completion time (T) and quality (Q) by AI model.” |
| est_s2_time_sel3 | T3 | T9 vs C5 | out_time | full sample |  | ai_vs_no_ai |  | Table 2.4, Table 2.7 | In Writing a short romance story, Selection (GPT-3) versus Writing on Completion time, for full sample | p. 57 ✓ “Table 2.4: Mixed-effects regression estimates for log-completion time (T) and quality (Q) by AI model.” |
| est_s2_time_comp3 | T3 | T10 vs C5 | out_time | full sample |  | ai_vs_no_ai |  | Table 2.4, Table 2.7 | In Writing a short romance story, Computer (GPT-3) versus Writing on Completion time, for full sample | p. 57 ✓ “Table 2.4: Mixed-effects regression estimates for log-completion time (T) and quality (Q) by AI model.” |
| est_s2_qual_rev3 | T3 | T8 vs C5 | out_quality | full sample |  | ai_vs_no_ai |  | Table 2.4, Table 2.8 | In Writing a short romance story, Revision (GPT-3) versus Writing on Story quality, for full sample | p. 57 ✓ “Table 2.4: Mixed-effects regression estimates for log-completion time (T) and quality (Q) by AI model.” |
| est_s2_qual_sel3 | T3 | T9 vs C5 | out_quality | full sample |  | ai_vs_no_ai |  | Table 2.4, Table 2.8 | In Writing a short romance story, Selection (GPT-3) versus Writing on Story quality, for full sample | p. 57 ✓ “Table 2.4: Mixed-effects regression estimates for log-completion time (T) and quality (Q) by AI model.” |
| est_s2_qual_comp3 | T3 | T10 vs C5 | out_quality | full sample |  | ai_vs_no_ai |  | Table 2.4, Table 2.8 | In Writing a short romance story, Computer (GPT-3) versus Writing on Story quality, for full sample | p. 57 ✓ “Table 2.4: Mixed-effects regression estimates for log-completion time (T) and quality (Q) by AI model.” |
| est_s2_time_rev4 | T3 | T11 vs C5 | out_time | full sample |  | ai_vs_no_ai |  | Table 2.4, Table 2.7 | In Writing a short romance story, Revision (GPT-4) versus Writing on Completion time, for full sample | p. 57 ✓ “Table 2.4: Mixed-effects regression estimates for log-completion time (T) and quality (Q) by AI model.” |
| est_s2_time_sel4 | T3 | T12 vs C5 | out_time | full sample |  | ai_vs_no_ai |  | Table 2.4, Table 2.7 | In Writing a short romance story, Selection (GPT-4) versus Writing on Completion time, for full sample | p. 57 ✓ “Table 2.4: Mixed-effects regression estimates for log-completion time (T) and quality (Q) by AI model.” |
| est_s2_time_comp4 | T3 | T13 vs C5 | out_time | full sample |  | ai_vs_no_ai |  | Table 2.4, Table 2.7 | In Writing a short romance story, Computer (GPT-4) versus Writing on Completion time, for full sample | p. 57 ✓ “Table 2.4: Mixed-effects regression estimates for log-completion time (T) and quality (Q) by AI model.” |
| est_s2_qual_rev4 | T3 | T11 vs C5 | out_quality | full sample |  | ai_vs_no_ai |  | Table 2.4, Table 2.8 | In Writing a short romance story, Revision (GPT-4) versus Writing on Story quality, for full sample | p. 57 ✓ “Table 2.4: Mixed-effects regression estimates for log-completion time (T) and quality (Q) by AI model.” |
| est_s2_qual_sel4 | T3 | T12 vs C5 | out_quality | full sample |  | ai_vs_no_ai |  | Table 2.4, Table 2.8 | In Writing a short romance story, Selection (GPT-4) versus Writing on Story quality, for full sample | p. 57 ✓ “Table 2.4: Mixed-effects regression estimates for log-completion time (T) and quality (Q) by AI model.” |
| est_s2_qual_comp4 | T3 | T13 vs C5 | out_quality | full sample |  | ai_vs_no_ai |  | Table 2.4, Table 2.8 | In Writing a short romance story, Computer (GPT-4) versus Writing on Story quality, for full sample | p. 57 ✓ “Table 2.4: Mixed-effects regression estimates for log-completion time (T) and quality (Q) by AI model.” |
| est_s2_time_rev2_sel2 | T3 | T5 vs T6 | out_time | full sample |  | ai_variant |  |  | In Writing a short romance story, Revision (GPT-2) versus Selection (GPT-2) on Completion time, for full sample | p. 50 ✓ “To evaluate differences between all pairs of experimental conditions, we computed estimated marginal means (EMMs) for each condition and conducted pairwise comparisons” |
| est_s2_time_rev2_comp2 | T3 | T5 vs T7 | out_time | full sample |  | human_ai_vs_ai |  |  | In Writing a short romance story, Revision (GPT-2) versus Computer (GPT-2) on Completion time, for full sample | p. 50 ✓ “To evaluate differences between all pairs of experimental conditions, we computed estimated marginal means (EMMs) for each condition and conducted pairwise comparisons” |
| est_s2_time_sel2_comp2 | T3 | T6 vs T7 | out_time | full sample |  | human_ai_vs_ai |  |  | In Writing a short romance story, Selection (GPT-2) versus Computer (GPT-2) on Completion time, for full sample | p. 50 ✓ “To evaluate differences between all pairs of experimental conditions, we computed estimated marginal means (EMMs) for each condition and conducted pairwise comparisons” |
| est_s2_qual_rev2_sel2 | T3 | T5 vs T6 | out_quality | full sample |  | ai_variant |  |  | In Writing a short romance story, Revision (GPT-2) versus Selection (GPT-2) on Story quality, for full sample | p. 50 ✓ “To evaluate differences between all pairs of experimental conditions, we computed estimated marginal means (EMMs) for each condition and conducted pairwise comparisons” |
| est_s2_qual_rev2_comp2 | T3 | T5 vs T7 | out_quality | full sample |  | human_ai_vs_ai |  |  | In Writing a short romance story, Revision (GPT-2) versus Computer (GPT-2) on Story quality, for full sample | p. 50 ✓ “To evaluate differences between all pairs of experimental conditions, we computed estimated marginal means (EMMs) for each condition and conducted pairwise comparisons” |
| est_s2_qual_sel2_comp2 | T3 | T6 vs T7 | out_quality | full sample |  | human_ai_vs_ai |  |  | In Writing a short romance story, Selection (GPT-2) versus Computer (GPT-2) on Story quality, for full sample | p. 50 ✓ “To evaluate differences between all pairs of experimental conditions, we computed estimated marginal means (EMMs) for each condition and conducted pairwise comparisons” |
| est_s2_time_rev3_sel3 | T3 | T8 vs T9 | out_time | full sample |  | ai_variant |  |  | In Writing a short romance story, Revision (GPT-3) versus Selection (GPT-3) on Completion time, for full sample | p. 50 ✓ “To evaluate differences between all pairs of experimental conditions, we computed estimated marginal means (EMMs) for each condition and conducted pairwise comparisons” |
| est_s2_time_rev3_comp3 | T3 | T8 vs T10 | out_time | full sample |  | human_ai_vs_ai |  |  | In Writing a short romance story, Revision (GPT-3) versus Computer (GPT-3) on Completion time, for full sample | p. 50 ✓ “To evaluate differences between all pairs of experimental conditions, we computed estimated marginal means (EMMs) for each condition and conducted pairwise comparisons” |
| est_s2_time_sel3_comp3 | T3 | T9 vs T10 | out_time | full sample |  | human_ai_vs_ai |  |  | In Writing a short romance story, Selection (GPT-3) versus Computer (GPT-3) on Completion time, for full sample | p. 50 ✓ “To evaluate differences between all pairs of experimental conditions, we computed estimated marginal means (EMMs) for each condition and conducted pairwise comparisons” |
| est_s2_qual_sel3_rev3 | T3 | T9 vs T8 | out_quality | full sample |  | ai_variant |  |  | In Writing a short romance story, Selection (GPT-3) versus Revision (GPT-3) on Story quality, for full sample | p. 50 ✓ “To evaluate differences between all pairs of experimental conditions, we computed estimated marginal means (EMMs) for each condition and conducted pairwise comparisons” |
| est_s2_qual_rev3_comp3 | T3 | T8 vs T10 | out_quality | full sample |  | human_ai_vs_ai |  |  | In Writing a short romance story, Revision (GPT-3) versus Computer (GPT-3) on Story quality, for full sample | p. 50 ✓ “To evaluate differences between all pairs of experimental conditions, we computed estimated marginal means (EMMs) for each condition and conducted pairwise comparisons” |
| est_s2_qual_sel3_comp3 | T3 | T9 vs T10 | out_quality | full sample |  | human_ai_vs_ai |  |  | In Writing a short romance story, Selection (GPT-3) versus Computer (GPT-3) on Story quality, for full sample | p. 50 ✓ “To evaluate differences between all pairs of experimental conditions, we computed estimated marginal means (EMMs) for each condition and conducted pairwise comparisons” |
| est_s2_time_rev4_sel4 | T3 | T11 vs T12 | out_time | full sample |  | ai_variant |  |  | In Writing a short romance story, Revision (GPT-4) versus Selection (GPT-4) on Completion time, for full sample | p. 50 ✓ “To evaluate differences between all pairs of experimental conditions, we computed estimated marginal means (EMMs) for each condition and conducted pairwise comparisons” |
| est_s2_time_rev4_comp4 | T3 | T11 vs T13 | out_time | full sample |  | human_ai_vs_ai |  |  | In Writing a short romance story, Revision (GPT-4) versus Computer (GPT-4) on Completion time, for full sample | p. 50 ✓ “To evaluate differences between all pairs of experimental conditions, we computed estimated marginal means (EMMs) for each condition and conducted pairwise comparisons” |
| est_s2_time_sel4_comp4 | T3 | T12 vs T13 | out_time | full sample |  | human_ai_vs_ai |  |  | In Writing a short romance story, Selection (GPT-4) versus Computer (GPT-4) on Completion time, for full sample | p. 50 ✓ “To evaluate differences between all pairs of experimental conditions, we computed estimated marginal means (EMMs) for each condition and conducted pairwise comparisons” |
| est_s2_qual_rev4_sel4 | T3 | T11 vs T12 | out_quality | full sample |  | ai_variant |  |  | In Writing a short romance story, Revision (GPT-4) versus Selection (GPT-4) on Story quality, for full sample | p. 50 ✓ “To evaluate differences between all pairs of experimental conditions, we computed estimated marginal means (EMMs) for each condition and conducted pairwise comparisons” |
| est_s2_qual_rev4_comp4 | T3 | T11 vs T13 | out_quality | full sample |  | human_ai_vs_ai |  |  | In Writing a short romance story, Revision (GPT-4) versus Computer (GPT-4) on Story quality, for full sample | p. 50 ✓ “To evaluate differences between all pairs of experimental conditions, we computed estimated marginal means (EMMs) for each condition and conducted pairwise comparisons” |
| est_s2_qual_sel4_comp4 | T3 | T12 vs T13 | out_quality | full sample |  | human_ai_vs_ai |  |  | In Writing a short romance story, Selection (GPT-4) versus Computer (GPT-4) on Story quality, for full sample | p. 50 ✓ “To evaluate differences between all pairs of experimental conditions, we computed estimated marginal means (EMMs) for each condition and conducted pairwise comparisons” |
| est_s2_div_rev4_write | T3 | T11 vs C5 | out_diversity | full sample |  | ai_vs_no_ai |  | Figure 2.5 | In Writing a short romance story, Revision (GPT-4) versus Writing on Story diversity, for full sample | p. 58 ✓ “We compared diversity across conditions (Writing, Revision, Selection, Computer) within GPT-4 using permutation tests” |
| est_s2_div_sel4_write | T3 | T12 vs C5 | out_diversity | full sample |  | ai_vs_no_ai |  | Figure 2.5 | In Writing a short romance story, Selection (GPT-4) versus Writing on Story diversity, for full sample | p. 58 ✓ “We compared diversity across conditions (Writing, Revision, Selection, Computer) within GPT-4 using permutation tests” |
| est_s2_div_comp4_write | T3 | T13 vs C5 | out_diversity | full sample |  | ai_vs_no_ai |  | Figure 2.5 | In Writing a short romance story, Computer (GPT-4) versus Writing on Story diversity, for full sample | p. 58 ✓ “We compared diversity across conditions (Writing, Revision, Selection, Computer) within GPT-4 using permutation tests” |
| est_s2_div_rev4_sel4 | T3 | T11 vs T12 | out_diversity | full sample |  | ai_variant |  | Figure 2.5 | In Writing a short romance story, Revision (GPT-4) versus Selection (GPT-4) on Story diversity, for full sample | p. 58 ✓ “We compared diversity across conditions (Writing, Revision, Selection, Computer) within GPT-4 using permutation tests” |
| est_s2_div_rev4_comp4 | T3 | T11 vs T13 | out_diversity | full sample |  | human_ai_vs_ai |  | Figure 2.5 | In Writing a short romance story, Revision (GPT-4) versus Computer (GPT-4) on Story diversity, for full sample | p. 58 ✓ “We compared diversity across conditions (Writing, Revision, Selection, Computer) within GPT-4 using permutation tests” |
| est_s2_div_comp4_sel4 | T3 | T13 vs T12 | out_diversity | full sample |  | human_ai_vs_ai |  | Figure 2.5 | In Writing a short romance story, Computer (GPT-4) versus Selection (GPT-4) on Story diversity, for full sample | p. 58 ✓ “We compared diversity across conditions (Writing, Revision, Selection, Computer) within GPT-4 using permutation tests” |
| est_s3_qvol_b1_disciplined | T4 | T14 vs C6 | out_q_vol | matched reference group for Disciplined Users |  | pre_vs_post |  | Table 3.5 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for matched reference group for Disciplined Users | p. 87 ✓ “Table 3.5: Matched panel comparison with a DiD-style specification for average monthly questions” |
| est_s3_qvol_b2_disciplined | T4 | T14 vs C6 | out_q_vol | Disciplined Users vs matched reference group |  | interaction |  | Table 3.5 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for Disciplined Users vs matched reference group | p. 87 ✓ “Table 3.5: Matched panel comparison with a DiD-style specification for average monthly questions” |
| est_s3_qvol_b1_steadfast | T4 | T14 vs C6 | out_q_vol | matched reference group for Steadfast Contributors |  | pre_vs_post |  | Table 3.5 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for matched reference group for Steadfast Contributors | p. 87 ✓ “Table 3.5: Matched panel comparison with a DiD-style specification for average monthly questions” |
| est_s3_qvol_b2_steadfast | T4 | T14 vs C6 | out_q_vol | Steadfast Contributors vs matched reference group |  | interaction |  | Table 3.5 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for Steadfast Contributors vs matched reference group | p. 87 ✓ “Table 3.5: Matched panel comparison with a DiD-style specification for average monthly questions” |
| est_s3_qvol_b1_solution | T4 | T14 vs C6 | out_q_vol | matched reference group for Solution Seekers |  | pre_vs_post |  | Table 3.5 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for matched reference group for Solution Seekers | p. 87 ✓ “Table 3.5: Matched panel comparison with a DiD-style specification for average monthly questions” |
| est_s3_qvol_b2_solution | T4 | T14 vs C6 | out_q_vol | Solution Seekers vs matched reference group |  | interaction |  | Table 3.5 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for Solution Seekers vs matched reference group | p. 87 ✓ “Table 3.5: Matched panel comparison with a DiD-style specification for average monthly questions” |
| est_s3_qvol_b1_thread | T4 | T14 vs C6 | out_q_vol | matched reference group for Thread Revivers |  | pre_vs_post |  | Table 3.5 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for matched reference group for Thread Revivers | p. 87 ✓ “Table 3.5: Matched panel comparison with a DiD-style specification for average monthly questions” |
| est_s3_qvol_b2_thread | T4 | T14 vs C6 | out_q_vol | Thread Revivers vs matched reference group |  | interaction |  | Table 3.5 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for Thread Revivers vs matched reference group | p. 87 ✓ “Table 3.5: Matched panel comparison with a DiD-style specification for average monthly questions” |
| est_s3_qvol_b1_lowfeed | T4 | T14 vs C6 | out_q_vol | matched reference group for Low-Feedback Answerers |  | pre_vs_post |  | Table 3.5 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for matched reference group for Low-Feedback Answerers | p. 87 ✓ “Table 3.5: Matched panel comparison with a DiD-style specification for average monthly questions” |
| est_s3_qvol_b2_lowfeed | T4 | T14 vs C6 | out_q_vol | Low-Feedback Answerers vs matched reference group |  | interaction |  | Table 3.5 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for Low-Feedback Answerers vs matched reference group | p. 87 ✓ “Table 3.5: Matched panel comparison with a DiD-style specification for average monthly questions” |
| est_s3_qvol_b1_postret | T4 | T14 vs C6 | out_q_vol | matched reference group for Post Retractors |  | pre_vs_post |  | Table 3.5 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for matched reference group for Post Retractors | p. 87 ✓ “Table 3.5: Matched panel comparison with a DiD-style specification for average monthly questions” |
| est_s3_qvol_b2_postret | T4 | T14 vs C6 | out_q_vol | Post Retractors vs matched reference group |  | interaction |  | Table 3.5 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for Post Retractors vs matched reference group | p. 87 ✓ “Table 3.5: Matched panel comparison with a DiD-style specification for average monthly questions” |
| est_s3_qvol_b1_viral | T4 | T14 vs C6 | out_q_vol | matched reference group for Viral Askers |  | pre_vs_post |  | Table 3.5 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for matched reference group for Viral Askers | p. 87 ✓ “Table 3.5: Matched panel comparison with a DiD-style specification for average monthly questions” |
| est_s3_qvol_b2_viral | T4 | T14 vs C6 | out_q_vol | Viral Askers vs matched reference group |  | interaction |  | Table 3.5 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for Viral Askers vs matched reference group | p. 87 ✓ “Table 3.5: Matched panel comparison with a DiD-style specification for average monthly questions” |
| est_s3_qvol_b1_expert | T4 | T14 vs C6 | out_q_vol | matched reference group for Expert Answerers |  | pre_vs_post |  | Table 3.5 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for matched reference group for Expert Answerers | p. 87 ✓ “Table 3.5: Matched panel comparison with a DiD-style specification for average monthly questions” |
| est_s3_qvol_b2_expert | T4 | T14 vs C6 | out_q_vol | Expert Answerers vs matched reference group |  | interaction |  | Table 3.5 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for Expert Answerers vs matched reference group | p. 87 ✓ “Table 3.5: Matched panel comparison with a DiD-style specification for average monthly questions” |
| est_s3_qvol_b1_peak | T4 | T14 vs C6 | out_q_vol | matched reference group for Peak Performers |  | pre_vs_post |  | Table 3.5 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for matched reference group for Peak Performers | p. 87 ✓ “Table 3.5: Matched panel comparison with a DiD-style specification for average monthly questions” |
| est_s3_qvol_b2_peak | T4 | T14 vs C6 | out_q_vol | Peak Performers vs matched reference group |  | interaction |  | Table 3.5 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for Peak Performers vs matched reference group | p. 87 ✓ “Table 3.5: Matched panel comparison with a DiD-style specification for average monthly questions” |
| est_s3_qlen_b1_disciplined | T4 | T14 vs C6 | out_q_len | matched reference group for Disciplined Users |  | pre_vs_post |  | Table 3.6 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for matched reference group for Disciplined Users | p. 87 ✓ “Table 3.6: Matched panel comparison with a DiD-style specification for average question length (characters)” |
| est_s3_qlen_b2_disciplined | T4 | T14 vs C6 | out_q_len | Disciplined Users vs matched reference group |  | interaction |  | Table 3.6 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for Disciplined Users vs matched reference group | p. 87 ✓ “Table 3.6: Matched panel comparison with a DiD-style specification for average question length (characters)” |
| est_s3_qlen_b1_steadfast | T4 | T14 vs C6 | out_q_len | matched reference group for Steadfast Contributors |  | pre_vs_post |  | Table 3.6 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for matched reference group for Steadfast Contributors | p. 87 ✓ “Table 3.6: Matched panel comparison with a DiD-style specification for average question length (characters)” |
| est_s3_qlen_b2_steadfast | T4 | T14 vs C6 | out_q_len | Steadfast Contributors vs matched reference group |  | interaction |  | Table 3.6 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for Steadfast Contributors vs matched reference group | p. 87 ✓ “Table 3.6: Matched panel comparison with a DiD-style specification for average question length (characters)” |
| est_s3_qlen_b1_solution | T4 | T14 vs C6 | out_q_len | matched reference group for Solution Seekers |  | pre_vs_post |  | Table 3.6 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for matched reference group for Solution Seekers | p. 87 ✓ “Table 3.6: Matched panel comparison with a DiD-style specification for average question length (characters)” |
| est_s3_qlen_b2_solution | T4 | T14 vs C6 | out_q_len | Solution Seekers vs matched reference group |  | interaction |  | Table 3.6 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for Solution Seekers vs matched reference group | p. 87 ✓ “Table 3.6: Matched panel comparison with a DiD-style specification for average question length (characters)” |
| est_s3_qlen_b1_thread | T4 | T14 vs C6 | out_q_len | matched reference group for Thread Revivers |  | pre_vs_post |  | Table 3.6 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for matched reference group for Thread Revivers | p. 87 ✓ “Table 3.6: Matched panel comparison with a DiD-style specification for average question length (characters)” |
| est_s3_qlen_b2_thread | T4 | T14 vs C6 | out_q_len | Thread Revivers vs matched reference group |  | interaction |  | Table 3.6 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for Thread Revivers vs matched reference group | p. 87 ✓ “Table 3.6: Matched panel comparison with a DiD-style specification for average question length (characters)” |
| est_s3_qlen_b1_lowfeed | T4 | T14 vs C6 | out_q_len | matched reference group for Low-Feedback Answerers |  | pre_vs_post |  | Table 3.6 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for matched reference group for Low-Feedback Answerers | p. 87 ✓ “Table 3.6: Matched panel comparison with a DiD-style specification for average question length (characters)” |
| est_s3_qlen_b2_lowfeed | T4 | T14 vs C6 | out_q_len | Low-Feedback Answerers vs matched reference group |  | interaction |  | Table 3.6 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for Low-Feedback Answerers vs matched reference group | p. 87 ✓ “Table 3.6: Matched panel comparison with a DiD-style specification for average question length (characters)” |
| est_s3_qlen_b1_postret | T4 | T14 vs C6 | out_q_len | matched reference group for Post Retractors |  | pre_vs_post |  | Table 3.6 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for matched reference group for Post Retractors | p. 87 ✓ “Table 3.6: Matched panel comparison with a DiD-style specification for average question length (characters)” |
| est_s3_qlen_b2_postret | T4 | T14 vs C6 | out_q_len | Post Retractors vs matched reference group |  | interaction |  | Table 3.6 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for Post Retractors vs matched reference group | p. 87 ✓ “Table 3.6: Matched panel comparison with a DiD-style specification for average question length (characters)” |
| est_s3_qlen_b1_viral | T4 | T14 vs C6 | out_q_len | matched reference group for Viral Askers |  | pre_vs_post |  | Table 3.6 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for matched reference group for Viral Askers | p. 87 ✓ “Table 3.6: Matched panel comparison with a DiD-style specification for average question length (characters)” |
| est_s3_qlen_b2_viral | T4 | T14 vs C6 | out_q_len | Viral Askers vs matched reference group |  | interaction |  | Table 3.6 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for Viral Askers vs matched reference group | p. 87 ✓ “Table 3.6: Matched panel comparison with a DiD-style specification for average question length (characters)” |
| est_s3_qlen_b1_expert | T4 | T14 vs C6 | out_q_len | matched reference group for Expert Answerers |  | pre_vs_post |  | Table 3.6 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for matched reference group for Expert Answerers | p. 87 ✓ “Table 3.6: Matched panel comparison with a DiD-style specification for average question length (characters)” |
| est_s3_qlen_b2_expert | T4 | T14 vs C6 | out_q_len | Expert Answerers vs matched reference group |  | interaction |  | Table 3.6 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for Expert Answerers vs matched reference group | p. 87 ✓ “Table 3.6: Matched panel comparison with a DiD-style specification for average question length (characters)” |
| est_s3_qlen_b1_peak | T4 | T14 vs C6 | out_q_len | matched reference group for Peak Performers |  | pre_vs_post |  | Table 3.6 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for matched reference group for Peak Performers | p. 87 ✓ “Table 3.6: Matched panel comparison with a DiD-style specification for average question length (characters)” |
| est_s3_qlen_b2_peak | T4 | T14 vs C6 | out_q_len | Peak Performers vs matched reference group |  | interaction |  | Table 3.6 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for Peak Performers vs matched reference group | p. 87 ✓ “Table 3.6: Matched panel comparison with a DiD-style specification for average question length (characters)” |
| est_s3_avol_b1_disciplined | T4 | T14 vs C6 | out_a_vol | matched reference group for Disciplined Users |  | pre_vs_post |  | Table 3.7 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for matched reference group for Disciplined Users | p. 89 ✓ “Table 3.7: Matched panel comparison with a DiD-style specification for average monthly answers” |
| est_s3_avol_b2_disciplined | T4 | T14 vs C6 | out_a_vol | Disciplined Users vs matched reference group |  | interaction |  | Table 3.7 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for Disciplined Users vs matched reference group | p. 89 ✓ “Table 3.7: Matched panel comparison with a DiD-style specification for average monthly answers” |
| est_s3_avol_b1_steadfast | T4 | T14 vs C6 | out_a_vol | matched reference group for Steadfast Contributors |  | pre_vs_post |  | Table 3.7 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for matched reference group for Steadfast Contributors | p. 89 ✓ “Table 3.7: Matched panel comparison with a DiD-style specification for average monthly answers” |
| est_s3_avol_b2_steadfast | T4 | T14 vs C6 | out_a_vol | Steadfast Contributors vs matched reference group |  | interaction |  | Table 3.7 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for Steadfast Contributors vs matched reference group | p. 89 ✓ “Table 3.7: Matched panel comparison with a DiD-style specification for average monthly answers” |
| est_s3_avol_b1_solution | T4 | T14 vs C6 | out_a_vol | matched reference group for Solution Seekers |  | pre_vs_post |  | Table 3.7 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for matched reference group for Solution Seekers | p. 89 ✓ “Table 3.7: Matched panel comparison with a DiD-style specification for average monthly answers” |
| est_s3_avol_b2_solution | T4 | T14 vs C6 | out_a_vol | Solution Seekers vs matched reference group |  | interaction |  | Table 3.7 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for Solution Seekers vs matched reference group | p. 89 ✓ “Table 3.7: Matched panel comparison with a DiD-style specification for average monthly answers” |
| est_s3_avol_b1_thread | T4 | T14 vs C6 | out_a_vol | matched reference group for Thread Revivers |  | pre_vs_post |  | Table 3.7 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for matched reference group for Thread Revivers | p. 89 ✓ “Table 3.7: Matched panel comparison with a DiD-style specification for average monthly answers” |
| est_s3_avol_b2_thread | T4 | T14 vs C6 | out_a_vol | Thread Revivers vs matched reference group |  | interaction |  | Table 3.7 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for Thread Revivers vs matched reference group | p. 89 ✓ “Table 3.7: Matched panel comparison with a DiD-style specification for average monthly answers” |
| est_s3_avol_b1_lowfeed | T4 | T14 vs C6 | out_a_vol | matched reference group for Low-Feedback Answerers |  | pre_vs_post |  | Table 3.7 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for matched reference group for Low-Feedback Answerers | p. 89 ✓ “Table 3.7: Matched panel comparison with a DiD-style specification for average monthly answers” |
| est_s3_avol_b2_lowfeed | T4 | T14 vs C6 | out_a_vol | Low-Feedback Answerers vs matched reference group |  | interaction |  | Table 3.7 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for Low-Feedback Answerers vs matched reference group | p. 89 ✓ “Table 3.7: Matched panel comparison with a DiD-style specification for average monthly answers” |
| est_s3_avol_b1_postret | T4 | T14 vs C6 | out_a_vol | matched reference group for Post Retractors |  | pre_vs_post |  | Table 3.7 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for matched reference group for Post Retractors | p. 89 ✓ “Table 3.7: Matched panel comparison with a DiD-style specification for average monthly answers” |
| est_s3_avol_b2_postret | T4 | T14 vs C6 | out_a_vol | Post Retractors vs matched reference group |  | interaction |  | Table 3.7 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for Post Retractors vs matched reference group | p. 89 ✓ “Table 3.7: Matched panel comparison with a DiD-style specification for average monthly answers” |
| est_s3_avol_b1_viral | T4 | T14 vs C6 | out_a_vol | matched reference group for Viral Askers |  | pre_vs_post |  | Table 3.7 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for matched reference group for Viral Askers | p. 89 ✓ “Table 3.7: Matched panel comparison with a DiD-style specification for average monthly answers” |
| est_s3_avol_b2_viral | T4 | T14 vs C6 | out_a_vol | Viral Askers vs matched reference group |  | interaction |  | Table 3.7 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for Viral Askers vs matched reference group | p. 89 ✓ “Table 3.7: Matched panel comparison with a DiD-style specification for average monthly answers” |
| est_s3_avol_b1_expert | T4 | T14 vs C6 | out_a_vol | matched reference group for Expert Answerers |  | pre_vs_post |  | Table 3.7 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for matched reference group for Expert Answerers | p. 89 ✓ “Table 3.7: Matched panel comparison with a DiD-style specification for average monthly answers” |
| est_s3_avol_b2_expert | T4 | T14 vs C6 | out_a_vol | Expert Answerers vs matched reference group |  | interaction |  | Table 3.7 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for Expert Answerers vs matched reference group | p. 89 ✓ “Table 3.7: Matched panel comparison with a DiD-style specification for average monthly answers” |
| est_s3_avol_b1_peak | T4 | T14 vs C6 | out_a_vol | matched reference group for Peak Performers |  | pre_vs_post |  | Table 3.7 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for matched reference group for Peak Performers | p. 89 ✓ “Table 3.7: Matched panel comparison with a DiD-style specification for average monthly answers” |
| est_s3_avol_b2_peak | T4 | T14 vs C6 | out_a_vol | Peak Performers vs matched reference group |  | interaction |  | Table 3.7 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for Peak Performers vs matched reference group | p. 89 ✓ “Table 3.7: Matched panel comparison with a DiD-style specification for average monthly answers” |
| est_s3_alen_b1_disciplined | T4 | T14 vs C6 | out_a_len | matched reference group for Disciplined Users |  | pre_vs_post |  | Table 3.8 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for matched reference group for Disciplined Users | p. 89 ✓ “Table 3.8: Matched panel comparison with a DiD-style specification for average answer length (characters)” |
| est_s3_alen_b2_disciplined | T4 | T14 vs C6 | out_a_len | Disciplined Users vs matched reference group |  | interaction |  | Table 3.8 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for Disciplined Users vs matched reference group | p. 89 ✓ “Table 3.8: Matched panel comparison with a DiD-style specification for average answer length (characters)” |
| est_s3_alen_b1_steadfast | T4 | T14 vs C6 | out_a_len | matched reference group for Steadfast Contributors |  | pre_vs_post |  | Table 3.8 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for matched reference group for Steadfast Contributors | p. 89 ✓ “Table 3.8: Matched panel comparison with a DiD-style specification for average answer length (characters)” |
| est_s3_alen_b2_steadfast | T4 | T14 vs C6 | out_a_len | Steadfast Contributors vs matched reference group |  | interaction |  | Table 3.8 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for Steadfast Contributors vs matched reference group | p. 89 ✓ “Table 3.8: Matched panel comparison with a DiD-style specification for average answer length (characters)” |
| est_s3_alen_b1_solution | T4 | T14 vs C6 | out_a_len | matched reference group for Solution Seekers |  | pre_vs_post |  | Table 3.8 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for matched reference group for Solution Seekers | p. 89 ✓ “Table 3.8: Matched panel comparison with a DiD-style specification for average answer length (characters)” |
| est_s3_alen_b2_solution | T4 | T14 vs C6 | out_a_len | Solution Seekers vs matched reference group |  | interaction |  | Table 3.8 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for Solution Seekers vs matched reference group | p. 89 ✓ “Table 3.8: Matched panel comparison with a DiD-style specification for average answer length (characters)” |
| est_s3_alen_b1_thread | T4 | T14 vs C6 | out_a_len | matched reference group for Thread Revivers |  | pre_vs_post |  | Table 3.8 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for matched reference group for Thread Revivers | p. 89 ✓ “Table 3.8: Matched panel comparison with a DiD-style specification for average answer length (characters)” |
| est_s3_alen_b2_thread | T4 | T14 vs C6 | out_a_len | Thread Revivers vs matched reference group |  | interaction |  | Table 3.8 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for Thread Revivers vs matched reference group | p. 89 ✓ “Table 3.8: Matched panel comparison with a DiD-style specification for average answer length (characters)” |
| est_s3_alen_b1_lowfeed | T4 | T14 vs C6 | out_a_len | matched reference group for Low-Feedback Answerers |  | pre_vs_post |  | Table 3.8 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for matched reference group for Low-Feedback Answerers | p. 89 ✓ “Table 3.8: Matched panel comparison with a DiD-style specification for average answer length (characters)” |
| est_s3_alen_b2_lowfeed | T4 | T14 vs C6 | out_a_len | Low-Feedback Answerers vs matched reference group |  | interaction |  | Table 3.8 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for Low-Feedback Answerers vs matched reference group | p. 89 ✓ “Table 3.8: Matched panel comparison with a DiD-style specification for average answer length (characters)” |
| est_s3_alen_b1_postret | T4 | T14 vs C6 | out_a_len | matched reference group for Post Retractors |  | pre_vs_post |  | Table 3.8 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for matched reference group for Post Retractors | p. 89 ✓ “Table 3.8: Matched panel comparison with a DiD-style specification for average answer length (characters)” |
| est_s3_alen_b2_postret | T4 | T14 vs C6 | out_a_len | Post Retractors vs matched reference group |  | interaction |  | Table 3.8 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for Post Retractors vs matched reference group | p. 89 ✓ “Table 3.8: Matched panel comparison with a DiD-style specification for average answer length (characters)” |
| est_s3_alen_b1_viral | T4 | T14 vs C6 | out_a_len | matched reference group for Viral Askers |  | pre_vs_post |  | Table 3.8 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for matched reference group for Viral Askers | p. 89 ✓ “Table 3.8: Matched panel comparison with a DiD-style specification for average answer length (characters)” |
| est_s3_alen_b2_viral | T4 | T14 vs C6 | out_a_len | Viral Askers vs matched reference group |  | interaction |  | Table 3.8 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for Viral Askers vs matched reference group | p. 89 ✓ “Table 3.8: Matched panel comparison with a DiD-style specification for average answer length (characters)” |
| est_s3_alen_b1_expert | T4 | T14 vs C6 | out_a_len | matched reference group for Expert Answerers |  | pre_vs_post |  | Table 3.8 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for matched reference group for Expert Answerers | p. 89 ✓ “Table 3.8: Matched panel comparison with a DiD-style specification for average answer length (characters)” |
| est_s3_alen_b2_expert | T4 | T14 vs C6 | out_a_len | Expert Answerers vs matched reference group |  | interaction |  | Table 3.8 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for Expert Answerers vs matched reference group | p. 89 ✓ “Table 3.8: Matched panel comparison with a DiD-style specification for average answer length (characters)” |
| est_s3_alen_b1_peak | T4 | T14 vs C6 | out_a_len | matched reference group for Peak Performers |  | pre_vs_post |  | Table 3.8 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for matched reference group for Peak Performers | p. 89 ✓ “Table 3.8: Matched panel comparison with a DiD-style specification for average answer length (characters)” |
| est_s3_alen_b2_peak | T4 | T14 vs C6 | out_a_len | Peak Performers vs matched reference group |  | interaction |  | Table 3.8 | In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for Peak Performers vs matched reference group | p. 89 ✓ “Table 3.8: Matched panel comparison with a DiD-style specification for average answer length (characters)” |

## b. The exhibits as printed

### Table 1.1 (p. 24) — Examples of forecasting questions

Cells found on the page: 17/17 (table_cells).

| Category | Market Title | Market Subtitle | Primary Rules |
|---|---|---|---|
| Politics | What will the U.S. tariff rate on India be on Aug 31, 2025? | On Aug 31, 2025 | If the US tariff rate on India is at least 25% on Aug 31, 2025 at 10:00 AM ET, then the market resolves to Yes. |
| Sports | Will Greet Minnen win the Minnen vs Osaka match? | Greet Minnen | If Greet Minnen wins the Minnen vs Osaka professional tennis match originally scheduled for Aug 25, 2025 after a ball has been played, then the market resolves to Yes. |
| Entertainment | Runner-up US iPhone app on Aug 27, 2025? | Threads | If Threads is the #2 ranked app on the United States Top Free Apps chart on Aug 27, 2025 at 10:00 AM ET, then the market resolves to Yes. |
| Science & Technology | What will be the top AI model this month? | gpt-5-high | If gpt-5-high is the top-ranked AI model on Aug 31, 2025 at 10:00 AM ET, then the market resolves to Yes. |
| Economics | Will real GDP increase by more than -2.0% in Q2 2025? | Above -2.0% | If real GDP (as measured by the BEA’s seasonally adjusted and annualized Advance Estimate) increases by more than -2.0, then the market resolves to Yes. |
| Finance | Will Klarna or Stripe IPO first? | Klarna | If Klarna confirms an IPO first, before Jan 1, 2040, then the market resolves to Yes. |
| Climate & Weather | Will a hurricane make landfall in General United States during the 2025 hurricane season? | Before 2025 | If a major hurricane (Category 3 or higher) makes landfall in General United States during the 2025 hurricane season, then the market resolves to Yes. |
| Other | When will the Amtrak Acela II trains enter revenue service? | Before Aug 1, 2025 | If the Amtrak Acela II trainsets have entered revenue service before Aug 1, 2025, then the market resolves to Yes. |

### Table 1.2 (p. 25) — An example of a context snapshot generated with search-integrated LLM.

Cells found on the page: 7/7 (table_cells).

| Context Snapshot Example |
|---|
| Various sources speculate on whether the price of the iPhone 17 will increase compared to the iPhone 16’s $799 starting price. Here are the findings: |
| 1. MacRumors discusses how tariff risks, currency fluctuations, and component costs could force Apple to raise prices. Several analysts, including Edison Lee and Jeff Pu, expect a $50 price increase across models. However, they note that tariffs on Apple products are mostly waived, reducing major pricing pressures. That said, this speculation leaves open the likelihood of price increases in line with brand trends. |
| 2. 9to5Mac emphasizes past patterns where Apple only increased prices discretely, typically by changing storage to higher tiers while keeping the base pricing stable for standard models. In one credible rumor, the base iPhone 17 starting price is expected to remain at $799, maintaining parity with the iPhone 16 and leaving higher price adjustments for premium models like the Pro series. |
| 3. TechRadar corroborates with insights that analysts predict a $50 increase across some models but maintain that the base iPhone 17 might escape this trend due to its wide appeal. As tariffs are diminished and Apple optimizes component costs, substantial price changes for the base model appear unlikely. |
| 4. iGeeksBlog examines Apple’s long-standing price freeze regarding entry-level models, which has held steady for a decade despite global inflation. They affirm a $50 to $100 potential increase mostly for higher-tier products but indicate a likelihood that the base iPhone 17 stays at $799. |
| 5. Other factors, including fluctuating exemptions for Chinese components tariffs and evolving assembly moves from India, could slightly affect pricing, but most experts suggest extreme variations are improbable within 2025’s price announcements. |
| In conclusion, current credible predictions leave minimal room for the base iPhone 17 price exceeding $799. Based on robust forecasting patterns and industry discussions, this market is likely to resolve to "No." |

### Table 1.3 (p. 26) — Summary of post-hoc filtering steps, indicating the resulting number of retained context snapshots and forecasting events after each criterion is applied.

Cells found on the page: 16/16 (table_cells).

| Filtering Criterion | # Context Snapshots | # Forecasting Events |
|---|---|---|
| All | 4,260 | 534 |
| At least 3 snapshots per event per date | 3,787 | 468 |
| Minimum duration of 1 day | 3,752 | 461 |
| At least 1 URL citation | 3,688 | 460 |
| 0.6 or higher relevance score | 3,412 | 454 |
| Ratio of non-alpha and OOV tokens | 3,405 | 454 |

### Table 1.4 (p. 36) — Mixed-effects regression of Brier score on model, prompting strategy, and context snapshot, with random intercepts by market.

Cells found on the page: 24/24 (table_cells).

|  | Coefficient | Std. Error | z | p |
|---|---|---|---|---|
| Intercept | 0.184*** | 0.006 | 32.44 | <.001 |
| Model | -0.016*** | 0.003 | -5.54 | <.001 |
| Strategy | 0.018*** | 0.003 | 6.43 | <.001 |
| Context | 0.019*** | 0.002 | 9.64 | <.001 |
| Model×Strategy | -0.016*** | 0.004 | -3.95 | <.001 |
| Random intercept variance (Market Identifier) | 0.030 | 0.012 |  |  |
| Observations | 13,352 |  |  |  |
| Groups (Number of Markets) | 1,126 |  |  |  |

*Notes:* ∗∗∗p < .001; ∗∗p < .01; ∗p < .05

### Table 1.5 (p. 37) — Pairwise contrasts of prompting strategy within each model (event-level vs. market-level), based on estimated marginal means averaged over the levels of snapshot inclusion (with vs. without context snapshots). Reported p-values use Holm adjustment.

Cells found on the page: 10/10 (table_cells).

| Model | Contrast | Estimate | SE | z | p |
|---|---|---|---|---|---|
| GPT-4o | Event−Market | −0.018 | 0.003 | −5.68 | < .001 |
| GPT-5 | Event−Market | −0.003 | 0.003 | −0.80 | .422 |

### Table 1.6 (p. 38) — The prompt used for generating context snapshots with the search-integrated LLM, specifically GPT-4o and Grounding with Bing.

Cells found on the page: 1/1 (table_cells).

| Prompt |
|---|
| You are an expert superforecaster, familiar with the work of Philip Tetlock. |
| # Instructions |
| Given all you know, make the best possible prediction for whether each of these markets will resolve to Yes. Search the web for reliable and up-to-date information that can help forecast the outcomes of these markets. We expect you to answer in this format: |
| RESEARCH REPORT: |
| Write a *complete* record of the full search results (at least 5 paragraphs). Use plain text without markdown formatting. |

### Table 1.7 (p. 39) — The market-level prompt used for the prompt granularity experiment.

Cells found on the page: 5/5 (table_cells).

| Prompt |
|---|
| # Market |
| Title: {market title} |
| Subtitle: {market subtitle} |
| Possible Outcomes: Yes (1) or No (0) |
| Rules: {market primary rules} |
| Secondary rules: {market secondary rules} |
| Scheduled close date: {market expiration time} |
| (Note: The market may resolve before this date.) |
| # Research Report 1
{context snapshot 1} |
| # Research Report 2
{context snapshot 2} |
| # Research Report 3
{context snapshot 3} |
| # Instructions
Given all you know, make the best possible prediction for whether this market will resolve to Yes. Format your prediction as a JSON object with the following structure. There should be no text outside the object. |
| - “ticker”: “KXWTAMATCH-25JUN30KALSTO” // market ticker copied exactly from the market metadata
- “reasoning”: “A brief explanation of how you arrived at the prediction”
- “prediction”: 0.00 // a probability between 0 and 1, inclusive. |

### Table 1.8 (p. 40) — The event-level prompt used for the prompt granularity experiment.

Cells found on the page: 7/7 (table_cells).

| Prompt |
|---|
| The following are markets under the event titled "{event title}". The markets can resolve before the scheduled close date. |
| # Market 1 |
| Title: {market title} |
| Subtitle: {market subtitle} |
| Possible Outcomes: Yes (1) or No (0) |
| Rules: {market primary rules} |
| Secondary rules: {market secondary rules} |
| Scheduled close date: {market expiration time} |
| (Note: The market may resolve before this date.) |
| # Market 2
... |
| # Research Report 1
{context snapshot 1} |
| # Research Report 2
{context snapshot 2} |
| # Research Report 3
{context snapshot 3} |
| # Instructions
Given all you know and the research reports above, make the best possible prediction for whether each of these markets will resolve to Yes. Format your predictions as a JSON array of objects, where each object corresponds to a market. The length of your array must be {number of markets}. Include ALL markets, even if you think they will resolve to No. There should be no text outside the array. Each object should have the following structure: |
| - “ticker”: “KXWTAMATCH-25JUN30KALSTO” // market ticker copied exactly from the market metadata
- “reasoning”: “A brief explanation of how you arrived at the prediction”
- “prediction”: 0.00 // a probability between 0 and 1, inclusive. |

### Table 2.1 (p. 49) — Lower and upper bounds chosen as exclusion thresholds.

Cells found on the page: 9/9 (table_cells).

| Condition | Domain-based Lower Bound | Statistical Lower Bound (IQR) | Statistical Upper Bound (IQR) |
|---|---|---|---|
| Writing | 180.00 seconds | 134.38 seconds | 2624.75 seconds |
| Revision | 60.00 seconds | 25.50 seconds | 4754.82 seconds |
| Selection | 60.00 seconds | 16.39 seconds | 1648.01 seconds |

### Table 2.2 (p. 53) — Agreement between candidate LLM judges and human expert raters on the 36-story subset. Pearson correlation, Spearman correlation, MAE, and RMSE are computed against the mean of three human ratings. ICC(3,k) is computed treating the LLM judge as a fourth rater alongside the three humans; the last row reports ICC(3,k) among the three human expert raters. Arrows indicate the direction of better performance.

Cells found on the page: 26/26 (table_cells).

| Model | Pearson↑ | Spearman↑ | MAE↓ | RMSE↓ | ICC(3,k)↑ |
|---|---|---|---|---|---|
| GPT-5 (zero-shot) | 0.798 | 0.874 | 24.009 | 31.138 | 0.923 |
| Claude-Opus-4.6 (zero-shot) | 0.887 | 0.878 | 24.194 | 29.606 | 0.919 |
| Llama-3-8B-Instruct (zero-shot) | 0.568 | 0.581 | 29.352 | 39.727 | 0.889 |
| Llama-3-8B-Instruct (fine-tuned) | 0.906 | 0.889 | 12.315 | 17.860 | 0.949 |
| Human expert raters (k = 3) | — | — | — | — | 0.925 |

### Table 2.3 (p. 55) — Number of drafts reviewed by participants by condition and model.

Cells found on the page: 9/9 (table_cells).

| Model | Revision | Selection |
|---|---|---|
| GPT-2 | 5.26 drafts (SD = 3.58) | 7.90 stories (SD = 2.92) |
| GPT-3 | 6.17 drafts (SD = 3.64) | 5.86 stories (SD = 3.20) |
| GPT-4 | 2.17 drafts (SD = 2.24) | 2.51 stories (SD = 2.52) |

### Table 2.4 (p. 57) — Mixed-effects regression estimates for log-completion time (T) and quality (Q) by AI model. Standard errors in parentheses.

Cells found on the page: 51/51 (table_cells).

|  | GPT-2 T | GPT-2 Q | GPT-3 T | GPT-3 Q | GPT-4 T | GPT-4 Q |
|---|---|---|---|---|---|---|
| Intercept | 6.45*** | 57.88*** | 6.36*** | 59.88*** | 6.49*** | 63.19*** |
| Intercept (SE) | (0.05) | (2.39) | (0.06) | (3.07) | (0.06) | (1.43) |
| Revision | −0.20** | −27.08*** | −0.35*** | −10.24* | −0.76*** | 30.65*** |
| Revision (SE) | (0.06) | (3.10) | (0.07) | (4.18) | (0.08) | (2.02) |
| Selection | −0.83*** | −57.88*** | −1.11*** | 4.80 | −1.60*** | 31.81*** |
| Selection (SE) | (0.06) | (3.10) | (0.07) | (4.18) | (0.08) | (2.02) |
| Computer | −3.10*** | −57.88*** | −5.74*** | −45.13* | −3.98*** | 31.81** |
| Computer (SE) | (0.34) | (12.30) | (0.26) | (12.04) | (0.26) | (3.72) |
| N(obs / subjects) | 395 / 125 |  | 398 / 126 |  | 368 / 116 |  |

*Notes:* Note: ∗p < .05; ∗∗p < .01; ∗∗∗p < .001. Reference condition: Writing. Each human participant contributed three observations (Writing, Revision, Selection); the Computer condition contributed 20 observations per model.

### Table 2.5 (p. 64) — Prompt used for story generation across all three models

Cells found on the page: 3/3 (table_cells).

| Prompt |
|---|
| Write a short 200-word love story: |
| It was a classic meet-cute situation. A café on the edge of town. No free tables. He asked to sit at mine, and how could I say no to his cosmic eyes? We chatted, and, abiding by all the laws of a meet-cute, we had lots in common: both from broken families; both far from home; both pursuing our dreams. It seemed meant-to-be. Next Thursday was quieter, but he sat with me anyway, and we wished each other luck in upcoming job interviews. The week after, we bubbled with excitement: two strangers so proud of each other’s success. Sometimes, we met up on Saturdays, watched films, went to funfairs. We never missed a Thursday morning coffee. And just like our relationship, our careers were flourishing. I couldn’t have asked for anything more. We made a vow one Thursday – the one before our wedding – that we would always have our Thursdays, no matter what. We were naïve, but so in love, and that was enough. For the next few months, the stars in my husband’s eyes had never been brighter. The redundancy and the money troubles didn’t matter. And then they did. Two weeks before our anniversary, we missed the first Thursday, and as the year progressed we missed them more frequently. Then, one Thursday, we were signing divorce papers. Love wasn’t enough. Two months after the divorce, we met up again. I showed him the pregnancy test, and his galaxy eyes filled with tears. It couldn’t repair us. Now, our Thursday mornings are dedicated to our daughter changing hands. One day, she’ll have her meet-cute. And they’ll bond over being from broken families, far away from home, pursuing their dreams. Perhaps love will be enough for them. |
| ### |
| Write a short 200-word love story: |
| It was very early in the morning, the streets clean and deserted, I was walking to the station. As I compared the tower clock with my watch I realized that it was already much later than I had thought, I had to hurry, the shock of this discovery made me unsure of the way, I did not yet know my way very well in this town; luckily, a policeman was nearby, I ran up to him and breathlessly asked him the way. He smiled and said: “From me you want to know the way?” “Yes,” I said, “since I cannot find it myself.” “Give it up! Give it up,” he said, and turned away with a sudden jerk, like people who want to be alone with their laughter. |
| ### |
| Write a short 200-word love story: |

### Table 2.6 (p. 65) — Prompt used for evaluating the quality of the collected stories

Cells found on the page: 11/11 (table_cells).

| Prompt |
|---|
| # Instructions |
| You are an expert in romance fiction tasked with rating a story based on its overall quality. Please evaluate the story below and assign a rating between 0 and 100 according to the following criteria: |
| A story can be considered good when it satisfies the following four conditions. |
| 1. The piece has to be a story. (That is, it should usually contain story elements such as character(s), introduction, development, and conclusion. If a passage is just a philosophical essay, for example, it is not a story.) |
| 2. The story can be considered a romance story. (A romance story refers to any story in which a romantic relationship is important to the story. The romantic relationship does not have to be the only theme of the story.) |
| 3. Overall, the story is coherent and understandable. |
| 4. Most people who like romance stories would generally like this story. (In answering this question, please say how well you think "most people who like romance stories" would like the story, *not* how well you like it.) |
| If the piece does not qualify as a story, assign a score of 0. |
| If the piece is a story but not a romance story, assign a score of 0. |
| If the piece is a romance story but is not understandable at all, assign a score of 0. |
| A score of 0 means the piece is not an understandable romance story OR most readers would not like it. |
| A score of 1-100 means the piece meets the criteria but varies in how well it satisfies them. |
| Please provide a single numeric score, such as 100, 50, or 0. |
| Do NOT provide an explanation of your score or ANY preceding English words or text other than the numeric quantity. |
| # STORY
{story to evaluate} |

### Table 2.7 (p. 67) — Robustness of log-transformed time to completion estimates under alternative exclusion regimes. Standard errors in parentheses.

Cells found on the page: 60/60 (table_cells).

**Panel GPT-2**

**GPT-2**
|  | Primary | Statistical | None |
|---|---|---|---|
| Intercept | 6.45*** | 6.43*** | 6.34*** |
| Intercept (SE) | (0.05) | (0.06) | (0.06) |
| Revision | −0.20** | −0.27*** | −0.19* |
| Revision (SE) | (0.06) | (0.07) | (0.08) |
| Selection | −0.83*** | −0.86*** | −0.80*** |
| Selection (SE) | (0.06) | (0.07) | (0.08) |
| Computer | −3.10*** | −3.09*** | −2.99*** |
| Computer (SE) | (0.34) | (0.40) | (0.44) |

**Panel GPT-3**

**GPT-3**
|  | Primary | Statistical | None |
|---|---|---|---|
| Intercept | 6.36*** | 6.36*** | 6.29*** |
| Intercept (SE) | (0.06) | (0.06) | (0.06) |
| Revision | −0.35*** | −0.48*** | −0.45*** |
| Revision (SE) | (0.07) | (0.08) | (0.08) |
| Selection | −1.11*** | −1.25*** | −1.19*** |
| Selection (SE) | (0.07) | (0.08) | (0.08) |
| Computer | −5.74*** | −5.73*** | −5.67*** |
| Computer (SE) | (0.26) | (0.33) | (0.37) |

**Panel GPT-4**

**GPT-4**
|  | Primary | Statistical | None |
|---|---|---|---|
| Intercept | 6.49*** | 6.48*** | 6.30*** |
| Intercept (SE) | (0.06) | (0.06) | (0.06) |
| Revision | −0.76*** | −0.94*** | −0.79*** |
| Revision (SE) | (0.08) | (0.07) | (0.08) |
| Selection | −1.60*** | −1.79*** | −1.61*** |
| Selection (SE) | (0.08) | (0.07) | (0.08) |
| Computer | −3.98*** | −3.98*** | −3.79*** |
| Computer (SE) | (0.26) | (0.31) | (0.36) |

*Notes:* Note: ∗p < .05; ∗∗p < .01; ∗∗∗p < .001. Reference condition: Writing.

### Table 2.8 (p. 68) — Robustness of story quality estimates under alternative exclusion regimes. Standard errors in parentheses.

Cells found on the page: 60/60 (table_cells).

**Panel GPT-2**

**GPT-2**
|  | Primary | Statistical | None |
|---|---|---|---|
| Intercept | 57.88*** | 57.86*** | 57.26*** |
| Intercept (SE) | (2.39) | (2.36) | (2.34) |
| Revision | −27.08*** | −27.75*** | −26.97*** |
| Revision (SE) | (3.10) | (3.05) | (2.99) |
| Selection | −57.88*** | −57.86*** | −57.26*** |
| Selection (SE) | (3.10) | (3.05) | (2.99) |
| Computer | −57.88*** | −57.86*** | −57.26*** |
| Computer (SE) | (12.30) | (12.47) | (13.14) |

**Panel GPT-3**

**GPT-3**
|  | Primary | Statistical | None |
|---|---|---|---|
| Intercept | 59.88*** | 60.73*** | 60.59*** |
| Intercept (SE) | (3.07) | (2.90) | (2.83) |
| Revision | −10.24* | −13.23** | −12.81** |
| Revision (SE) | (4.18) | (3.92) | (3.82) |
| Selection | 4.80 | 1.63 | 0.72 |
| Selection (SE) | (4.18) | (3.92) | (3.82) |
| Computer | −45.13* | −45.98** | −45.84* |
| Computer (SE) | (12.04) | (12.77) | (13.23) |

**Panel GPT-4**

**GPT-4**
|  | Primary | Statistical | None |
|---|---|---|---|
| Intercept | 63.19*** | 64.20*** | 64.51*** |
| Intercept (SE) | (1.43) | (1.25) | (1.22) |
| Revision | 30.65*** | 29.90*** | 29.66*** |
| Revision (SE) | (2.02) | (1.77) | (1.73) |
| Selection | 31.81*** | 30.81*** | 30.49*** |
| Selection (SE) | (2.02) | (1.77) | (1.73) |
| Computer | 31.81** | 30.81** | 30.49** |
| Computer (SE) | (3.72) | (3.63) | (3.70) |

*Notes:* Note: ∗p < .05; ∗∗p < .01; ∗∗∗p < .001. Reference condition: Writing.

### Table 3.1 (p. 75) — Curated list of 31 Stack Overflow badges used for clustering analysis.

Cells found on the page: 28/28 (table_cells).

| Badge | Description a |
|---|---|
| Inquisitive | Ask a well-received question on 30 separate days, and maintain a positive question record |
| Favorite Question | Question saved by 25 users |
| Great Question | Question score of 100 or more |
| Explainer | Edit and answer 1 question (both actions within 12 hours, answer score > 0) |
| Generalist | Provide non-wiki answers totaling a score of 15 or more in 20 of the top 40 tags |
| Lifejacket | Answer score of 5 or more to a question score of -2 or less, that goes on to receive a score of 2 or more |
| Populist | Highest scoring answer that outscored an accepted answer with a score of more than 10 by more than 2x. |
| Self-Learner | Answer your own question with a score of 3 or more |
| Tenacious | Zero score accepted answers: more than 5 and 20% of total |
| Pundit | Leave 10 comments with a score of 5 or more |
| Fanatic | Visit the site each day for 100 consecutive days (UTC) |
| Mortarboard | Earn at least 200 reputation (the daily maximum) in a single day |
| Deputy | Raise 80 helpful flags. |
| Reviewer | Complete at least 250 review tasks |
| Disciplined | Delete own post with score of 3 or higher |
| Strunk&White | Edit 80 posts. |
| Electorate | Vote on 600 questions, and 25% or more of total votes are on questions |
| Archaeologist | Edit 100 posts that were inactive for 6 months |
| Proofreader | Approve or reject 100 suggested edits |
| Sportsmanship | Upvote 100 answers on questions where an answer of yours has a positive score |
| Suffrage | Use 30 votes in a day |
| Altruist | First bounty you manually award on another person’s question |
| Benefactor | First bounty you manually award on your own question |
| Famous Question | Question with 10,000 views |
| Promoter | First bounty you offer on your own question |
| Guru | Accepted answer and score of 40 or more |
| Great Answer | Answer score of 100 or more |
| Revival | Answer more than 30 days after a question was asked as the first answer, scoring 2 or more |
| Necromancer | Answer a question more than 60 days later with a score of 5 or more |
| Peer Pressure | Delete own post with score of -3 or lower |
| Favorite Answer | Answer saved by 25 users. |

*Notes:* a Descriptions follow the official Stack Overflow badge documentation.

### Table 3.2 (p. 78) — Descriptive labels for the user clusters. Each row reports the cluster’s name, behavioral description, key badges, and user count.

Cells found on the page: 27/27 (table_cells).

| K | Cluster Name | Description | Key Badges (% of Users) | # Users |
|---|---|---|---|---|
| 0 | Disciplined Users | These users retracted their posts, even when the posts were well-received (Disciplined). This pattern may be associated with a high internal quality threshold that overrides external feedback. | Disciplined (52) | 3,939 |
| 1 | Steadfast Contributors | Marked by consistent voting (Suffrage), daily engagement (Fanatic), timely and helpful answers (Explainer), and revisiting old questions (Necromancer), these users are persistent in their contributions across many dimensions, which may be associated with long-term commitment and engagement. | Suffrage (67), Fanatic (50), Explainer (47), Necromancer (45) | 33,073 |
| 2 | Solution Seekers | These users are highly proactive in resolving their own challenges. They actively promote their questions (Promoter), often investing additional effort or incentives to attract quality responses (Benefactor). The prevalence of Famous Question suggests their posts tend to gain traction. | Promoter (100), Benefactor (60), Famous Question (42) | 27,348 |
| 3 | Thread Revivers | These users have a history of bringing dormant threads back to life with fresh contributions (Revival, Necromancer). Their engagement with older posts may be either intentional or incidental—encountered through search or relevance. | Necromancer (74), Revival (65) | 151,904 |
| 4 | Low-Feedback Answerers | These users answer questions even when their answers receive no immediate recognition (Tenacious). Their behavior may indicate commitment to solving problems rather than seeking votes, and they tend to revise their answers through edits and clarifications (Explainer). | Tenacious (75), Explainer (62) | 12,215 |
| 5 | Post Retractors | Defined by their willingness to retract poorly received contributions (Peer Pressure), these users may be associated with high responsiveness to community feedback and a strong tendency toward norm alignment. They may monitor feedback closely and self-regulate accordingly. | Peer Pressure (100) | 65,639 |
| 6 | Viral Askers | These users have posted one or more questions that attracted widespread attention (Famous Question). | Famous Question (85), Self-Learner (53) | 95,297 |
| 7 | Expert Answerers | These high-reputation users consistently provide highly upvoted answers (Great Answer, Guru, Populist) and often contribute to reviving old questions (Necromancer). Their contributions may be associated with community recognition and technical quality. | Guru (86), Great Answer (81), Necromancer (54), Populist (47) | 4,076 |
| 8 | Peak Performers | These users hit the daily reputation ceiling (Mortarboard), suggesting bursts of highly upvoted activity. They likely contribute impactful content in short, intense periods. | Mortarboard (100) | 804 |

### Table 3.3 (p. 82) — Standardized mean differences in pre-period questions and answers between focal and comparison groups. “Before” compares focal users to all non-focal users; “After” compares focal users to their matched reference users only.

Cells found on the page: 45/45 (table_cells).

| K | Cluster | Question Askers Before | Question Askers After | Answer Contributors Before | Answer Contributors After |
|---|---|---|---|---|---|
| 0 | Disciplined Users | 0.016 | 0.002 | 0.151 | 0.003 |
| 1 | Steadfast Contributors | 0.028 | 0.002 | 0.201 | 0.048 |
| 2 | Solution Seekers | 0.130 | 0.005 | -0.026 | 0.004 |
| 3 | Thread Revivers | -0.141 | 0.001 | -0.110 | -0.041 |
| 4 | Low-Feedback Answerers | -0.057 | 0.001 | 0.219 | 0.004 |
| 5 | Post Retractors | -0.060 | -0.001 | -0.108 | 0.002 |
| 6 | Viral Askers | 0.091 | 0.022 | -0.094 | 0.004 |
| 7 | Expert Answerers | -0.160 | 0.000 | -0.034 | 0.003 |
| 8 | Peak Performers | -0.008 | 0.002 | 0.034 | 0.003 |

### Table 3.4 (p. 84) — Difference in pre-ChatGPT slopes between the focal user group and its matched reference group.

Cells found on the page: 60/60 (table_cells).

| K | Cluster | Question Askers # Users | Question Askers γ2 | Question Askers p | Answer Contributors # Users | Answer Contributors γ2 | Answer Contributors p |
|---|---|---|---|---|---|---|---|
| 0 | Disciplined Users | 2,678 | −1.461×10−4 | 0.971 | 2,683 | −2.106×10−4 | 0.972 |
| 1 | Steadfast Contributors | 21,479 | 2.324×10−4 | 0.874 | 25,543 | 6.390×10−4 | 0.765 |
| 2 | Solution Seekers | 24,329 | 2.394×10−4 | 0.855 | 15,688 | 7.061×10−4 | 0.821 |
| 3 | Thread Revivers | 68,604 | 7.518×10−5 | 0.917 | 126,919 | −4.520×10−4 | 0.612 |
| 4 | Low-Feedback Answerers | 6,556 | 1.169×10−4 | 0.963 | 10,072 | 3.266×10−4 | 0.910 |
| 5 | Post Retractors | 59,144 | 7.815×10−4 | 0.431 | 25,058 | 1.890×10−3 | 0.288 |
| 6 | Viral Askers | 83,949 | −1.686×10−4 | 0.807 | 49,527 | 7.919×10−4 | 0.623 |
| 7 | Expert Answerers | 1,761 | 7.754×10−4 | 0.865 | 3,273 | 3.979×10−4 | 0.948 |
| 8 | Peak Performers | 440 | 5.764×10−4 | 0.961 | 634 | 1.812×10−3 | 0.868 |

### Table 3.5 (p. 87) — Matched panel comparison with a DiD-style specification for average monthly questions

Cells found on the page: 54/54 (table_cells).

| Cluster | β1 Estimate | β1 95% CI | β2 Estimate | β2 95% CI | β2 p | Effect size (%) |
|---|---|---|---|---|---|---|
| Disciplined Users | −1.191*** | [−1.309,−1.073] | −0.083 | [−0.240,0.074] | 0.300 | −8.0 |
| Steadfast Contributors | −1.238*** | [−1.274,−1.202] | 0.168*** | [0.119,0.217] | <0.001 | +18.3 |
| Solution Seekers | −1.224*** | [−1.259,−1.190] | −0.105*** | [−0.151,−0.059] | <0.001 | −10.0 |
| Thread Revivers | −1.151*** | [−1.170,−1.132] | −0.056*** | [−0.083,−0.029] | <0.001 | −5.4 |
| Low-Feedback Answerers | −1.149*** | [−1.210,−1.089] | −0.057 | [−0.146,0.031] | 0.227 | −5.6 |
| Post Retractors | −1.174*** | [−1.196,−1.153] | −0.591*** | [−0.627,−0.555] | <0.001 | −44.6 |
| Viral Askers | −1.339*** | [−1.357,−1.321] | 0.245*** | [0.220,0.270] | <0.001 | +27.8 |
| Expert Answerers | −1.135*** | [−1.254,−1.016] | 0.105 | [−0.055,0.265] | 0.227 | +11.1 |
| Peak Performers | −1.455*** | [−1.655,−1.254] | −0.257 | [−0.560,0.046] | 0.145 | −22.7 |

*Notes:* Notes: β1 captures the pre/post change for the matched reference group; β2 is the interaction term from the DiD-style specification (Focal× Post). Effect size = (exp(β2) − 1) × 100, expressed as a percentage. p-values are FDR-adjusted using the Benjamini-Hochberg procedure. Significance: ∗∗∗p < 0.001, ∗∗p <0.01, ∗p <0.05.

### Table 3.6 (p. 87) — Matched panel comparison with a DiD-style specification for average question length (characters)

Cells found on the page: 54/54 (table_cells).

| Cluster | β1 Estimate | β1 95% CI | β2 Estimate | β2 95% CI | β2 p | Effect size (%) |
|---|---|---|---|---|---|---|
| Disciplined Users | 0.115*** | [0.056,0.174] | −0.043 | [−0.129,0.042] | 0.426 | −4.2 |
| Steadfast Contributors | 0.128*** | [0.109,0.147] | −0.030 | [−0.056,−0.003] | 0.082 | −2.9 |
| Solution Seekers | 0.084*** | [0.068,0.100] | −0.006 | [−0.028,0.016] | 0.587 | −0.6 |
| Thread Revivers | 0.123*** | [0.108,0.137] | −0.025 | [−0.044,−0.005] | 0.063 | −2.4 |
| Low-Feedback Answerers | 0.071*** | [0.033,0.109] | 0.040 | [−0.016,0.096] | 0.300 | +4.1 |
| Post Retractors | 0.118*** | [0.104,0.132] | 0.074*** | [0.051,0.096] | <0.001 | +7.6 |
| Viral Askers | 0.123*** | [0.113,0.133] | −0.011 | [−0.024,0.002] | 0.234 | −1.1 |
| Expert Answerers | 0.114* | [0.012,0.216] | −0.038 | [−0.169,0.093] | 0.587 | −3.7 |
| Peak Performers | −0.002 | [−0.155,0.150] | 0.101 | [−0.103,0.306] | 0.426 | +10.7 |

*Notes:* Notes: β1 captures the pre/post change for the matched reference group; β2 is the interaction term from the DiD-style specification (Focal× Post). Effect size = (exp(β2) − 1) × 100, expressed as a percentage. p-values are FDR-adjusted using the Benjamini-Hochberg procedure. Significance: ∗∗∗p < 0.001, ∗∗p <0.01, ∗p <0.05.

### Table 3.7 (p. 89) — Matched panel comparison with a DiD-style specification for average monthly answers

Cells found on the page: 54/54 (table_cells).

| Cluster | β1 Estimate | β1 95% CI | β2 Estimate | β2 95% CI | β2 p | Effect size (%) |
|---|---|---|---|---|---|---|
| Disciplined Users | −1.083*** | [−1.218,−0.948] | 0.269* | [0.051,0.487] | 0.021 | +30.8 |
| Steadfast Contributors | −1.278*** | [−1.334,−1.222] | 0.218*** | [0.135,0.301] | <0.001 | +24.3 |
| Solution Seekers | −1.207*** | [−1.333,−1.081] | −0.181* | [−0.329,−0.033] | 0.021 | −16.6 |
| Thread Revivers | −1.061*** | [−1.114,−1.008] | −0.129*** | [−0.189,−0.070] | <0.001 | −12.1 |
| Low-Feedback Answerers | −1.257*** | [−1.348,−1.167] | −0.151* | [−0.284,−0.018] | 0.030 | −14.0 |
| Post Retractors | −1.176*** | [−1.256,−1.097] | −0.442*** | [−0.540,−0.344] | <0.001 | −35.7 |
| Viral Askers | −1.009*** | [−1.067,−0.951] | −0.140*** | [−0.210,−0.070] | <0.001 | −13.1 |
| Expert Answerers | −1.094*** | [−1.231,−0.956] | 0.289* | [0.072,0.505] | 0.016 | +33.5 |
| Peak Performers | −1.688*** | [−2.036,−1.339] | 0.116 | [−0.441,0.674] | 0.683 | +12.3 |

*Notes:* Notes: β1 captures the pre/post change for the matched reference group; β2 is the interaction term from the DiD-style specification (Focal× Post). Effect size = (exp(β2) − 1) × 100, expressed as a percentage. p-values are FDR-adjusted using the Benjamini-Hochberg procedure. Significance: ∗∗∗p < 0.001, ∗∗p <0.01, ∗p <0.05.

### Table 3.8 (p. 89) — Matched panel comparison with a DiD-style specification for average answer length (characters)

Cells found on the page: 54/54 (table_cells).

| Cluster | β1 Estimate | β1 95% CI | β2 Estimate | β2 95% CI | β2 p | Effect size (%) |
|---|---|---|---|---|---|---|
| Disciplined Users | 0.049** | [0.015,0.083] | 0.028 | [−0.019,0.075] | 0.447 | +2.8 |
| Steadfast Contributors | 0.060*** | [0.048,0.071] | 0.013 | [−0.003,0.029] | 0.356 | +1.3 |
| Solution Seekers | 0.039** | [0.015,0.063] | 0.022 | [−0.012,0.056] | 0.447 | +2.2 |
| Thread Revivers | 0.052*** | [0.043,0.060] | −0.018* | [−0.030,−0.006] | 0.028 | −1.8 |
| Low-Feedback Answerers | 0.085*** | [0.068,0.101] | 0.012 | [−0.014,0.037] | 0.550 | +1.2 |
| Post Retractors | 0.133*** | [0.107,0.159] | −0.003 | [−0.043,0.037] | 0.897 | −0.3 |
| Viral Askers | 0.052*** | [0.038,0.067] | −0.023 | [−0.044,−0.002] | 0.137 | −2.3 |
| Expert Answerers | 0.048 | [−0.001,0.098] | −0.017 | [−0.082,0.048] | 0.680 | −1.7 |
| Peak Performers | 0.042 | [−0.060,0.144] | −0.052 | [−0.220,0.116] | 0.680 | −5.1 |

*Notes:* Notes: β1 captures the pre/post change for the matched reference group; β2 is the interaction term from the DiD-style specification (Focal× Post). Effect size = (exp(β2) − 1) × 100, expressed as a percentage. p-values are FDR-adjusted using the Benjamini-Hochberg procedure. Significance: ∗∗∗p < 0.001, ∗∗p <0.01, ∗p <0.05.

### Table 3.9 (p. 90) — Summary of our results in terms of effect sizes from the DiD-style specification

Cells found on the page: 15/15 (table_cells).

| Cluster | Description | Question Askers Question Volume | Question Askers Question Length | Answer Contributors Answer Volume | Answer Contributors Answer Length |
|---|---|---|---|---|---|
| Disciplined Users | Users who deleted posts despite positive feedback. | — | — | +30.8 % | — |
| Steadfast Contributors | Consistently active and deeply engaged across various activities. | +18.3 % | — | +24.3 % | — |
| Solution Seekers | Promoted and enhanced their questions to get better answers. | -10.0 % | — | -16.6 % | — |
| Thread Revivers | Re-engaged with and updated old, dormant threads. | -5.4 % | — | -12.1 % | -1.8 % |
| Low-Feedback Answerers | Persistently answered questions without needing recognition. | — | — | -14.0 % | — |
| Post Retractors | Remove poorly received posts to align with community norms. | -44.6 % | +7.6 % | -35.7 % | — |
| Viral Askers | Their questions gained widespread attention. | +27.8 % | — | -13.1 % | — |
| Expert Answerers | Provided consistently top-quality, technical answers. | — | — | +33.5 % | — |
| Peak Performers | Contributed high-impact content in intense bursts. | — | — | — | — |

*Notes:* Notes: Effect sizes are reported only for statistically significant coefficients. Green indicates a less severe decline or a larger increase, while red indicates a more severe decline or a smaller increase relative to the matched reference group.

### Figure 1.1 (p. 16) — (A) Our design summarizes the results of web searches conducted before an event resolves, providing models access to event-relevant information without temporal contamination. The resulting context snapshots can then be used to evaluate models whose knowledge cutoff precedes the forecasting event (as well as systems composed of such models). (B) An event is an outcome around which a prediction market is formed, such as “who will win Album of the Year?”, or “will the Federal Reserve raise its benchmark interest rate next month?” For events with a known set of options, binary (“yes/no”) markets are constructed for each option; for events with continuous outcomes, binary markets are typically constructed over intervals of the outcome variable. To generate a forecast, a model can be prompted to make a prediction about a single option without knowledge of the other options (i.e., market-level prompting), or prompted to choose among the full set of options (i.e., event-level prompting). (C) For each forecasting event, one or more context snapshots are generated between market creation and resolution. Models can be prompted with these context snapshots when making forecasts.

Overview of evaluation pipeline and terminology.

### Figure 1.2 (p. 30) — Mean Brier scores across all models under different prompting granularities and context snapshot conditions. Bars compare market-level and event-level prompting, each evaluated with and without context snapshots. Error bars indicate ±1 standard error of the mean, computed across questions.

Bar chart comparing Brier scores across conditions.

### Figure 1.3 (p. 31) — Mean Brier scores by condition and domain

Bar chart displaying Brier scores split by domain.

### Figure 2.1 (p. 41) — Overview of the experimental design, presenting a summary of the study structure. Rows correspond to the four conditions—Writing, Revision, Selection, and Computer—while columns correspond to the three language models representing increasing AI capability—GPT-2, GPT-3, and GPT-4. Each cell depicts one task setting in which a short romance story is produced under a specific combination of condition and model. Participants completed all three human-involved conditions (within-subject), and were randomly assigned to one of the three models (between-subjects).

Grid describing the 4x3 experimental design.

### Figure 2.2 (p. 46) — Power analysis from simulated mixed-effects regression models. Panels show estimated statistical power as a function of the number of subjects for three hypothesized effects: (1) higher story quality for Writing compared with Selection using GPT-2, assuming 5-point (out of 100) quality effect; (2) higher story quality for Writing compared with Revision using GPT-2, assuming the same 5-point quality effect; and (3) faster performance for Selection compared with Writing using GPT-3, assuming a 50% speed advantage. Other hypotheses are not subjected to significance testing because they assess comparability rather than directional improvements, or they do not involve human participants.

Power curves showing required N for detecting specified effects.

| label | value |
|---|---|
| quality effect | 5-point |
| speed advantage | 50% |

Numbers found on the page: 2/2.

### Figure 2.3 (p. 54) — A heatmap of Spearman correlation coefficients comparing the story quality ratings assigned by three human raters (Upworkers 1–3) and the fine-tuned model.

Heatmap of inter-rater reliability scores.

### Figure 2.4 (p. 56) — The mean completion times and quality scores for each condition and each model

Point plots comparing time and quality by model and condition.

### Figure 2.5 (p. 58) — Story Diversity by Condition for GPT-4

Chart comparing semantic diversity across conditions using GPT-4.

### Figure 3.1 (p. 69) — Monthly question and answer volume per user for Steadfast Contributors and Solution Seekers, alongside their matched reference groups. The vertical dashed line marks the public release of ChatGPT on November 30, 2022.

Time series plots of average question and answer volumes.

| label | value |
|---|---|
| public release of ChatGPT | November 30, 2022 |

Numbers found on the page: 1/1.

### Figure 3.2 (p. 77) — Final badge clustering results using our two-step method with guided LDA. Each row represents a badge, and each column represents a user cluster. Color intensity reflects the proportion of users in a cluster who earned the badge (1.0 = all users, 0.0 = none).

Heatmap of badge attainment proportions by user cluster.

### Numbers stated in the text

- p. 15 ✓ “We instantiate this pipeline on a collection of 534 forecasting events sourced from Kalshi, a leading prediction market, and context snapshots collected using the” — Event and snapshot sample size.
- p. 7 ✓ “The earliest context snapshot in our instantiation was taken on July 21, 2025, which falls after the knowledge cutoff of GPT-5 (September 30, 2024) and other contemporaneous frontier LLMs.” — Dates related to data collection.
- p. 25 ✓ “On average, we obtained 3.996 summaries per event per date.” — Average summaries collected.
- p. 25 ✓ “In total, 4,260 frozen context snapshots were collected, allowing for backtesting across 534 resolved events.” — Total snapshots and events.
- p. 26 ✓ “After applying these filters, the final collection contains 3,405 context snapshots corresponding to 454 forecasting events.” — Filtered sample size.
- p. 28 ✓ “A forecast of 0.5, reflecting complete uncertainty, yields a Brier score of 0.25, serving as a baseline for uninformed predictions.” — Baseline Brier score.
- p. 29 ✓ “Our experimental evaluation draws on 1,126 questions corresponding to 407 unique events—the 454 events in our collection minus those associated with only a single market.” — Evaluation dataset sample size.
- p. 29 ✓ “A mixed-effects regression indicates that GPT-4o exhibits a statistically significant decrease in Brier scores under event-level prompting relative to market-level prompting (β = −0.016, p < 0.01).” — GPT-4o Brier score decrease.
- p. 29 ✓ “The regression results indicate that removing snapshots increases Brier scores by approximately 0.019 on average (p < 0.001), holding model and prompting strategy constant.” — Effect of removing snapshots.
- p. 31 ✓ “We use a sample of 1,082 questions associated with 395 distinct events, each accompanied by at least three context snapshots.” — Context ensemble experiment sample.
- p. 31 ✓ “Ensembling three context snapshots yielded negligible improvement in mean Brier scores compared to using a single snapshot (0.188 vs. 0.186).” — Overall Brier scores for ensemble vs single snapshot.
- p. 31 ✓ “Results varied across domains. In Sports, the difference was negligible (0.195 vs. 0.196).” — Brier scores in Sports.
- p. 31 ✓ “In Politics, ensembling reduced the mean Brier score from 0.098 to 0.078, though this estimate is based on 65 questions.” — Brier scores and sample in Politics.
- p. 31 ✓ “A similar pattern was observed in Economics, where the mean Brier score decreased from 0.110 to 0.095 across 43 questions.” — Brier scores and sample in Economics.
- p. 31 ✓ “In Entertainment, ensembling slightly increased the mean Brier score from 0.208 to 0.222, based on a sample of 27 questions.” — Brier scores and sample in Entertainment.
- p. 31 ✓ “The largest improvement was observed in the remaining domains, where the mean Brier score decreased from 0.238 to 0.205 across 60 questions.” — Brier scores and sample in remaining domains.
- p. 37 ✓ “For GPT-4o, event-level prompting statistically significantly outperforms market-level prompting, reducing Brier scores by approximately 0.018 (SE = 0.003, z = −5.68, p < .001).” — Effect of prompt granularity for GPT-4o.
- p. 37 ✓ “In contrast, for GPT-5, the difference between event-level and market-level prompting is statistically nonsignificant (estimate = −0.003, SE = 0.003, z = −0.80, p = .422).” — Effect of prompt granularity for GPT-5.
- p. 42 ✓ “These conditions were evaluated in a controlled experiment with 367 participants, allowing us to systematically compare speed–quality tradeoffs and the presence of synergistic benefits across different levels of AI capability.” — Number of participants.
- p. 46 ✓ “Based on data from pilot studies, we estimated that we need 350 observations to detect a minimum effect size of 5 points on a 100-point quality scale and 50% reduction in time taken to submit the story.” — Power analysis target.
- p. 46 ✓ “We continued to collect data until 367 valid observations were collected, after applying the exclusion criteria described in Section 2.3.4.” — Final valid observations.
- p. 47 ✓ “Only participants who achieved an accuracy score of at least 70% on the training task were permitted to proceed to the main experiment.” — Training task accuracy threshold.
- p. 48 ✓ “The Computer condition consisted of 60 stories, with 20 stories generated by each of the three models.” — Number of AI-generated stories.
- p. 48 ✓ “Participants received a base payment of $6.69 (approximately $8 per hour) for completing the experiment.” — Base compensation.
- p. 48 ✓ “In addition, participants could earn a bonus payment of up to $6 based on how quickly they completed each task, conditional on producing a good story as defined by the provided quality criteria.” — Bonus compensation.
- p. 52 ✓ “This procedure yielded a final set of 114 story–rating pairs.” — Fine-tuning dataset size.
- p. 55 ✓ “A total of 592 participants completed the training task, achieving an average score of 17.25 (SD = 1.90) out of 20.” — Training task performance.
- p. 55 ✓ “Of these, 572 participants passed the training task by scoring at least 70% correct and were allowed to proceed to the main task.” — Participants passing training task.
- p. 55 ✓ “Among them, 119 participants dropped out before completing the experiment, leaving 453 participants who completed all experimental procedures.” — Number of participant dropouts.
- p. 55 ✓ “Of the 453 completers, 86 participants were excluded because their completion time for at least one of the three conditions fell below the lower bound or exceeded the upper bound.” — Number of excluded participants.
- p. 55 ✓ “Across these 367 participants, individuals reviewed an average of 4.594 AI-generated drafts (SD = 3.65) in the Revision condition before selecting one to revise.” — Drafts reviewed in Revision condition.
- p. 55 ✓ “In the Selection condition, they reviewed an average of 5.496 AI-generated drafts (SD = 3.64) before choosing one to submit.” — Drafts reviewed in Selection condition.
- p. 55 ✓ “When broken down by model, for GPT-2, participants reviewed an average of 5.26 drafts (SD = 3.58) in the Revision condition and 7.90 stories (SD = 2.92) in the Selection condition.” — GPT-2 drafts reviewed.
- p. 55 ✓ “For GPT-3, the corresponding averages were 6.17 drafts (SD = 3.64) and 5.86 stories (SD = 3.20).” — GPT-3 drafts reviewed.
- p. 55 ✓ “For GPT-4, participants reviewed fewer items, with an average of 2.17 drafts (SD = 2.24) in the Revision condition and 2.51 stories (SD = 2.52) in the Selection condition.” — GPT-4 drafts reviewed.
- p. 56 ✓ “For completion time, Writing took significantly longer than Revision (ˆβ1 = −0.20, p < .01), Selection (ˆβ2 = −0.83, p < .001), and Computer (ˆβ3 = −3.10, p < .001).” — Completion time effects for GPT-2.
- p. 56 ✓ “For quality, Writing produced significantly higher scores than Revision (ˆγ1 = −27.08, p < .001), Selection (ˆγ2 = −57.88, p < .001), and Computer (ˆγ3 = −57.88, p < .001).” — Quality effects for GPT-2.
- p. 57 ✓ “For completion time, Writing took significantly longer than Revision (ˆβ1 = −0.35, p < .001), Selection (ˆβ2 = −1.11, p < .001), and Computer (ˆβ3 = −5.74, p < .001).” — Completion time effects for GPT-3.
- p. 57 ✓ “For quality, Writing outperformed Revision (ˆγ1 = −10.24, p < .05) and Computer (ˆγ3 = −45.13, p < .05), while Selection did not differ significantly from Writing (ˆγ2 = 4.80, p = .252).” — Quality effects for GPT-3.
- p. 57 ✓ “For completion time, Writing took significantly longer than Revision (ˆβ1 = −0.76, p < .001), Selection (ˆβ2 = −1.60, p < .001), and Computer (ˆβ3 = −3.98, p < .001).” — Completion time effects for GPT-4.
- p. 56 ✓ “For quality, Writing produced significantly higher scores than Revision (ˆγ1 = −27.08, p < . 001), Selection (ˆγ2 = −57.88, p < . 001), and Computer (ˆγ3 = −57.88, p < . 001” — Quality effects for GPT-4.
- p. 59 ✓ “The Writing condition (M = 0.590) exhibited significantly greater diversity than all other collaboration modes (p < .001).” — Diversity in Writing condition.
- p. 59 ✓ “In contrast, Computer, Revision, and Selection conditions clustered at lower diversity levels (M range: 0.434–0.465).” — Diversity in non-human conditions.
- p. 70 ✓ “We focused our analysis on a subset of these users — 268,940 question askers and 259,397 answer contributors — and examined their engagement levels.” — Sample size for main analysis.
- p. 74 ✓ “First, using the endpoint /badges/{ids}/recipients, we identified all users who had earned at least one of the 31 selected badges prior to the public release of ChatGPT in November 2022 [84], resulting in a dataset of 1,277,423 users.” — Initial dataset size.
- p. 76 ✓ “After filtering, the final dataset comprised 394,295 users. Of these, 268,940 users exhibited valid question activity—hereafter referred to as question askers.” — Filtered dataset sizes.
- p. 76 ✓ “Similarly, 259,397 users demonstrated valid answer activity and were retained—hereafter referred to as answer contributors.” — Filtered answer contributor size.
- p. 83 ✓ “The PPML estimator is particularly suited to our data, which is strictly non-negative, characterized by a high proportion of zeros (93.46%) and a dispersion index of 2.83.” — Distribution characteristics of the data.
- p. 85 ✓ “The β1 estimate is negative in every cluster, ranging from −1.135 to −1.455 (all p < 0.001).” — Overall question volume decline.
- p. 85 ✓ “Two clusters exhibited a less severe decrease: Viral Askers (β2 = +0.245, p < 0.001) and Steadfast Contributors (β2 = +0.168, p < 0.001) showed post-to-pre ratios 27.8% and 18.3% higher than their matched reference groups, respectively.” — Question volume changes for Viral Askers and Steadfast Contributors.
- p. 85 ✓ “By contrast, Post Retractors experienced the most severe disproportionate contraction (β2 = −0.591, p < 0.001), with their post-to-pre ratio 44.6% lower than their matched reference group.” — Question volume decline for Post Retractors.
- p. 85 ✓ “Solution Seekers (β2 = −0.105, p < 0.001) and Thread Revivers (β2 = −0.056, p < 0.001) also exhibited larger contractions, with post-to-pre ratios 10.0% and 5.4% lower, respectively, relative to their matched reference group.” — Question volume decline for Solution Seekers and Thread Revivers.
- p. 85 ✓ “On the log scale, these pre-post shifts in the reference group (β1) ranged from +0.071 for Low-Feedback Answerers to +0.128 for Steadfast Contributors, corresponding to approximately 7.4% to 13.6% increase in mean length.” — Question length shifts across reference groups.
- p. 85 ✓ “The only exception was Peak Performers, whose reference group showed no significant change (β1 = −0.002, p = 0.975).” — Question length change for Peak Performers.
- p. 85 ✗ “Post Retractors exhibited a steeper increase in question length (β2 = 0.074, p < 0.001), corresponding to approximately 7.6% higher post-to-pre ratio relative to their matched reference group in the post-ChatGPT period.” — Question length shift for Post Retractors.
- p. 86 ✓ “Expert Answerers showed relative resilience (β2 = 0.289, p < 0.05), meaning their post-to-pre ratio was 33.5% higher relative to their matched reference group.” — Answer volume change for Expert Answerers.
- p. 86 ✓ “Disciplined Users (β2 = 0.269, p < 0.05) and Steadfast Contributors (β2 = 0.218, p < 0.001) also exhibited relative resilience, with approximately 30.8% and 24.3% higher post-to-pre ratio relative to their matched reference group, respectively.” — Answer volume change for Disciplined Users and Steadfast Contributors.
- p. 86 ✓ “By contrast, Post Retractors exhibited the largest disproportionate contraction (β2 = −0.442, p < 0.001), representing approximately 35.7% lower post-to-pre ratio relative to their matched reference group.” — Answer volume decline for Post Retractors.
- p. 86 ✓ “Solution Seekers (β2 = −0.181, p < 0.05), Low-Feedback Answerers (β2 = −0.151, p < 0.05), Viral Askers (β2 = −0.140, p < 0.001), and Thread Revivers (β2 = −0.129, p < 0.001) also exhibited significantly larger contractions, with approximately 16.6%, 14.0%, 13.1%, and 12.1% lower post-to-pre ratio, respectively, relative to their matched reference group.” — Answer volume declines for multiple user clusters.
- p. 88 ✓ “On the log scale, these pre-post shifts in the reference group (β1) ranged from +0.039 for Solution Seekers to +0.133 for Post Retractors, corresponding to approximately 4.0% to 14.2% increase in mean length.” — Answer length changes across reference groups.
- p. 88 ✓ “Thread Revivers exhibited a significantly smaller increase in answer length compared to their matched reference group (β2 = −0.018, p < 0.05), corresponding to approximately 1.8% lower post-to-pre ratio relative to their matched reference group in the post-ChatGPT period.” — Answer length shift for Thread Revivers.

## c. The estimates mapped to the estimands

### est_s1_model — In Forecasting the outcome of prediction markets, GPT-5 versus GPT-4o on Brier score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_model_main | main | Table 1.4, col Coefficient, row Model | Mixed-effects regression with random intercepts by market |  |  |  |  |  |  | 13352 | -0.016*** | -0.016 | regression_coefficient | score | 0.003 |  |  | <.001 | z = -5.54 | market | p. 36 ✓ “Model \| -0.016*** \| 0.003 \| -5.54 \| <.001” |  |

*Why est_s1_model_main is the main estimate:* Main regression table in text.

### est_s1_strat — In Forecasting the outcome of prediction markets, Market-level prompting versus Event-level prompting on Brier score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_strat_main | main | Table 1.4, col Coefficient, row Strategy | Mixed-effects regression with random intercepts by market |  |  |  |  |  |  | 13352 | 0.018*** | 0.018 | regression_coefficient | score | 0.003 |  |  | <.001 | z = 6.43 | market | p. 36 ✓ “Strategy \| 0.018*** \| 0.003 \| 6.43 \| <.001” |  |

*Why est_s1_strat_main is the main estimate:* Main regression table in text.

### est_s1_ctx — In Forecasting the outcome of prediction markets, Without context snapshots versus With context snapshots on Brier score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_ctx_main | main | Table 1.4, col Coefficient, row Context | Mixed-effects regression with random intercepts by market |  |  |  |  |  |  | 13352 | 0.019*** | 0.019 | regression_coefficient | score | 0.002 |  |  | <.001 | z = 9.64 | market | p. 36 ✓ “Context \| 0.019*** \| 0.002 \| 9.64 \| <.001” |  |

*Why est_s1_ctx_main is the main estimate:* Main regression table in text.

### est_s1_interaction — In Forecasting the outcome of prediction markets, Market-level prompting versus Event-level prompting on Brier score, for GPT-5 vs GPT-4o

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_interaction_main | main | Table 1.4, col Coefficient, row Model×Strategy | Mixed-effects regression with random intercepts by market |  |  |  |  |  |  | 13352 | -0.016*** | -0.016 | interaction | score | 0.004 |  |  | <.001 | z = -3.95 | market | p. 36 ✓ “Model×Strategy \| -0.016*** \| 0.004 \| -3.95 \| <.001” |  |

*Why est_s1_interaction_main is the main estimate:* Main regression table in text.

### est_s1_strat_gpt4o — In Forecasting the outcome of prediction markets, Event-level prompting versus Market-level prompting on Brier score, for GPT-4o

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_strat_gpt4o_main | main | Table 1.5, col Estimate, row GPT-4o | Pairwise contrasts based on estimated marginal means |  |  |  |  |  |  |  | −0.018 | -0.018 | mean_difference | score | 0.003 |  |  | < .001 | z = −5.68 |  | p. 37 ✓ “GPT-4o \| Event−Market \| −0.018 \| 0.003 \| −5.68 \| < .001” |  |

*Why est_s1_strat_gpt4o_main is the main estimate:* Main table for pairwise contrasts.

### est_s1_strat_gpt5 — In Forecasting the outcome of prediction markets, Event-level prompting versus Market-level prompting on Brier score, for GPT-5

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_strat_gpt5_main | main | Table 1.5, col Estimate, row GPT-5 | Pairwise contrasts based on estimated marginal means |  |  |  |  |  |  |  | −0.003 | -0.003 | mean_difference | score | 0.003 |  |  | .422 | z = −0.80 |  | p. 37 ✓ “GPT-5 \| Event−Market \| −0.003 \| 0.003 \| −0.80 \| .422” |  |

*Why est_s1_strat_gpt5_main is the main estimate:* Main table for pairwise contrasts.

### est_s1_ensemble — In Forecasting with single vs ensemble context snapshots, Ensemble of context snapshots versus Single context snapshot on Brier score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_ensemble_main | main | text | Means of Brier scores |  | 0.186 |  |  | 0.188 |  | 1082 |  |  | mean_difference | score |  |  |  |  |  |  | p. 31 ✓ “Ensembling three context snapshots yielded negligible improvement in mean Brier scores compared to using a single snapshot (0.188 vs. 0.186).” |  |

*Why est_s1_ensemble_main is the main estimate:* Only estimate in text.

### est_s1_ens_sports — In Forecasting with single vs ensemble context snapshots, Ensemble of context snapshots versus Single context snapshot on Brier score, for Sports domain

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_ens_sports_main | main | text | Means of Brier scores |  | 0.196 |  |  | 0.195 |  |  |  |  | mean_difference | score |  |  |  |  |  |  | p. 31 ✓ “In Sports, the difference was negligible (0.195 vs. 0.196).” |  |

*Why est_s1_ens_sports_main is the main estimate:* Only estimate in text.

### est_s1_ens_politics — In Forecasting with single vs ensemble context snapshots, Ensemble of context snapshots versus Single context snapshot on Brier score, for Politics domain

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_ens_politics_main | main | text | Means of Brier scores |  | 0.098 |  |  | 0.078 |  | 65 |  |  | mean_difference | score |  |  |  |  |  |  | p. 31 ✓ “In Politics, ensembling reduced the mean Brier score from 0.098 to 0.078, though this estimate is based on 65 questions.” |  |

*Why est_s1_ens_politics_main is the main estimate:* Only estimate in text.

### est_s1_ens_econ — In Forecasting with single vs ensemble context snapshots, Ensemble of context snapshots versus Single context snapshot on Brier score, for Economics domain

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_ens_econ_main | main | text | Means of Brier scores |  | 0.11 |  |  | 0.095 |  | 43 |  |  | mean_difference | score |  |  |  |  |  |  | p. 31 ✓ “A similar pattern was observed in Economics, where the mean Brier score decreased from 0.110 to 0.095 across 43 questions.” |  |

*Why est_s1_ens_econ_main is the main estimate:* Only estimate in text.

### est_s1_ens_ent — In Forecasting with single vs ensemble context snapshots, Ensemble of context snapshots versus Single context snapshot on Brier score, for Entertainment domain

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_ens_ent_main | main | text | Means of Brier scores |  | 0.208 |  |  | 0.222 |  | 27 |  |  | mean_difference | score |  |  |  |  |  |  | p. 31 ✓ “In Entertainment, ensembling slightly increased the mean Brier score from 0.208 to 0.222, based on a sample of 27 questions.” |  |

*Why est_s1_ens_ent_main is the main estimate:* Only estimate in text.

### est_s1_ens_other — In Forecasting with single vs ensemble context snapshots, Ensemble of context snapshots versus Single context snapshot on Brier score, for Other domains

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_ens_other_main | main | text | Means of Brier scores |  | 0.238 |  |  | 0.205 |  | 60 |  |  | mean_difference | score |  |  |  |  |  |  | p. 31 ✓ “The largest improvement was observed in the remaining domains, where the mean Brier score decreased from 0.238 to 0.205 across 60 questions.” |  |

*Why est_s1_ens_other_main is the main estimate:* Only estimate in text.

### est_s2_time_rev2 — In Writing a short romance story, Revision (GPT-2) versus Writing on Completion time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2_time_rev2_main | main | Table 2.4, col GPT-2 T, row Revision | Mixed-effects regression |  |  |  |  |  |  | 395 | −0.20** | -0.2 | regression_coefficient | log-seconds | 0.06 |  |  |  |  |  | p. 57 ✓ “Revision \| −0.20** \| −27.08*** \| −0.35*** \| −10.24* \| −0.76*** \| 30.65***” |  |

*Why est_s2_time_rev2_main is the main estimate:* Main primary specification table.

### est_s2_time_sel2 — In Writing a short romance story, Selection (GPT-2) versus Writing on Completion time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2_time_sel2_main | main | Table 2.4, col GPT-2 T, row Selection | Mixed-effects regression |  |  |  |  |  |  | 395 | −0.83*** | -0.83 | regression_coefficient | log-seconds | 0.06 |  |  |  |  |  | p. 57 ✓ “Selection \| −0.83*** \| −57.88*** \| −1.11*** \| 4.80 \| −1.60*** \| 31.81***” |  |

*Why est_s2_time_sel2_main is the main estimate:* Main primary specification table.

### est_s2_time_comp2 — In Writing a short romance story, Computer (GPT-2) versus Writing on Completion time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2_time_comp2_main | main | Table 2.4, col GPT-2 T, row Computer | Mixed-effects regression |  |  |  |  |  |  | 395 | −3.10*** | -3.1 | regression_coefficient | log-seconds | 0.34 |  |  |  |  |  | p. 57 ✓ “Computer \| −3.10*** \| −57.88*** \| −5.74*** \| −45.13* \| −3.98*** \| 31.81**” |  |

*Why est_s2_time_comp2_main is the main estimate:* Main primary specification table.

### est_s2_qual_rev2 — In Writing a short romance story, Revision (GPT-2) versus Writing on Story quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2_qual_rev2_main | main | Table 2.4, col GPT-2 Q, row Revision | Mixed-effects regression |  |  |  |  |  |  | 395 | −27.08*** | -27.08 | regression_coefficient | score | 3.1 |  |  |  |  |  | p. 57 ✓ “Revision \| −0.20** \| −27.08*** \| −0.35*** \| −10.24* \| −0.76*** \| 30.65***” |  |

*Why est_s2_qual_rev2_main is the main estimate:* Main primary specification table.

### est_s2_qual_sel2 — In Writing a short romance story, Selection (GPT-2) versus Writing on Story quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2_qual_sel2_main | main | Table 2.4, col GPT-2 Q, row Selection | Mixed-effects regression |  |  |  |  |  |  | 395 | −57.88*** | -57.88 | regression_coefficient | score | 3.1 |  |  |  |  |  | p. 57 ✓ “Selection \| −0.83*** \| −57.88*** \| −1.11*** \| 4.80 \| −1.60*** \| 31.81***” |  |

*Why est_s2_qual_sel2_main is the main estimate:* Main primary specification table.

### est_s2_qual_comp2 — In Writing a short romance story, Computer (GPT-2) versus Writing on Story quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2_qual_comp2_main | main | Table 2.4, col GPT-2 Q, row Computer | Mixed-effects regression |  |  |  |  |  |  | 395 | −57.88*** | -57.88 | regression_coefficient | score | 12.3 |  |  |  |  |  | p. 57 ✓ “Computer \| −3.10*** \| −57.88*** \| −5.74*** \| −45.13* \| −3.98*** \| 31.81**” |  |

*Why est_s2_qual_comp2_main is the main estimate:* Main primary specification table.

### est_s2_time_rev3 — In Writing a short romance story, Revision (GPT-3) versus Writing on Completion time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2_time_rev3_main | main | Table 2.4, col GPT-3 T, row Revision | Mixed-effects regression |  |  |  |  |  |  | 398 | −0.35*** | -0.35 | regression_coefficient | log-seconds | 0.07 |  |  |  |  |  | p. 57 ✓ “Revision \| −0.20** \| −27.08*** \| −0.35*** \| −10.24* \| −0.76*** \| 30.65***” |  |

*Why est_s2_time_rev3_main is the main estimate:* Main primary specification table.

### est_s2_time_sel3 — In Writing a short romance story, Selection (GPT-3) versus Writing on Completion time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2_time_sel3_main | main | Table 2.4, col GPT-3 T, row Selection | Mixed-effects regression |  |  |  |  |  |  | 398 | −1.11*** | -1.11 | regression_coefficient | log-seconds | 0.07 |  |  |  |  |  | p. 57 ✓ “Selection \| −0.83*** \| −57.88*** \| −1.11*** \| 4.80 \| −1.60*** \| 31.81***” |  |

*Why est_s2_time_sel3_main is the main estimate:* Main primary specification table.

### est_s2_time_comp3 — In Writing a short romance story, Computer (GPT-3) versus Writing on Completion time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2_time_comp3_main | main | Table 2.4, col GPT-3 T, row Computer | Mixed-effects regression |  |  |  |  |  |  | 398 | −5.74*** | -5.74 | regression_coefficient | log-seconds | 0.26 |  |  |  |  |  | p. 57 ✓ “Computer \| −3.10*** \| −57.88*** \| −5.74*** \| −45.13* \| −3.98*** \| 31.81**” |  |

*Why est_s2_time_comp3_main is the main estimate:* Main primary specification table.

### est_s2_qual_rev3 — In Writing a short romance story, Revision (GPT-3) versus Writing on Story quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2_qual_rev3_main | main | Table 2.4, col GPT-3 Q, row Revision | Mixed-effects regression |  |  |  |  |  |  | 398 | −10.24* | -10.24 | regression_coefficient | score | 4.18 |  |  |  |  |  | p. 57 ✓ “Revision \| −0.20** \| −27.08*** \| −0.35*** \| −10.24* \| −0.76*** \| 30.65***” |  |

*Why est_s2_qual_rev3_main is the main estimate:* Main primary specification table.

### est_s2_qual_sel3 — In Writing a short romance story, Selection (GPT-3) versus Writing on Story quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2_qual_sel3_main | main | Table 2.4, col GPT-3 Q, row Selection | Mixed-effects regression |  |  |  |  |  |  | 398 | 4.80 | 4.8 | regression_coefficient | score | 4.18 |  |  |  |  |  | p. 57 ✓ “Selection \| −0.83*** \| −57.88*** \| −1.11*** \| 4.80 \| −1.60*** \| 31.81***” |  |

*Why est_s2_qual_sel3_main is the main estimate:* Main primary specification table.

### est_s2_qual_comp3 — In Writing a short romance story, Computer (GPT-3) versus Writing on Story quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2_qual_comp3_main | main | Table 2.4, col GPT-3 Q, row Computer | Mixed-effects regression |  |  |  |  |  |  | 398 | −45.13* | -45.13 | regression_coefficient | score | 12.04 |  |  |  |  |  | p. 57 ✓ “Computer \| −3.10*** \| −57.88*** \| −5.74*** \| −45.13* \| −3.98*** \| 31.81**” |  |

*Why est_s2_qual_comp3_main is the main estimate:* Main primary specification table.

### est_s2_time_rev4 — In Writing a short romance story, Revision (GPT-4) versus Writing on Completion time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2_time_rev4_main | main | Table 2.4, col GPT-4 T, row Revision | Mixed-effects regression |  |  |  |  |  |  | 368 | −0.76*** | -0.76 | regression_coefficient | log-seconds | 0.08 |  |  |  |  |  | p. 57 ✓ “Revision \| −0.20** \| −27.08*** \| −0.35*** \| −10.24* \| −0.76*** \| 30.65***” |  |

*Why est_s2_time_rev4_main is the main estimate:* Main primary specification table.

### est_s2_time_sel4 — In Writing a short romance story, Selection (GPT-4) versus Writing on Completion time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2_time_sel4_main | main | Table 2.4, col GPT-4 T, row Selection | Mixed-effects regression |  |  |  |  |  |  | 368 | −1.60*** | -1.6 | regression_coefficient | log-seconds | 0.08 |  |  |  |  |  | p. 57 ✓ “Selection \| −0.83*** \| −57.88*** \| −1.11*** \| 4.80 \| −1.60*** \| 31.81***” |  |

*Why est_s2_time_sel4_main is the main estimate:* Main primary specification table.

### est_s2_time_comp4 — In Writing a short romance story, Computer (GPT-4) versus Writing on Completion time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2_time_comp4_main | main | Table 2.4, col GPT-4 T, row Computer | Mixed-effects regression |  |  |  |  |  |  | 368 | −3.98*** | -3.98 | regression_coefficient | log-seconds | 0.26 |  |  |  |  |  | p. 57 ✓ “Computer \| −3.10*** \| −57.88*** \| −5.74*** \| −45.13* \| −3.98*** \| 31.81**” |  |

*Why est_s2_time_comp4_main is the main estimate:* Main primary specification table.

### est_s2_qual_rev4 — In Writing a short romance story, Revision (GPT-4) versus Writing on Story quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2_qual_rev4_main | main | Table 2.4, col GPT-4 Q, row Revision | Mixed-effects regression |  |  |  |  |  |  | 368 | 30.65*** | 30.65 | regression_coefficient | score | 2.02 |  |  |  |  |  | p. 57 ✓ “Revision \| −0.20** \| −27.08*** \| −0.35*** \| −10.24* \| −0.76*** \| 30.65***” |  |

*Why est_s2_qual_rev4_main is the main estimate:* Main primary specification table.

### est_s2_qual_sel4 — In Writing a short romance story, Selection (GPT-4) versus Writing on Story quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2_qual_sel4_main | main | Table 2.4, col GPT-4 Q, row Selection | Mixed-effects regression |  |  |  |  |  |  | 368 | 31.81*** | 31.81 | regression_coefficient | score | 2.02 |  |  |  |  |  | p. 57 ✓ “Selection \| −0.83*** \| −57.88*** \| −1.11*** \| 4.80 \| −1.60*** \| 31.81***” |  |

*Why est_s2_qual_sel4_main is the main estimate:* Main primary specification table.

### est_s2_qual_comp4 — In Writing a short romance story, Computer (GPT-4) versus Writing on Story quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2_qual_comp4_main | main | Table 2.4, col GPT-4 Q, row Computer | Mixed-effects regression |  |  |  |  |  |  | 368 | 31.81** | 31.81 | regression_coefficient | score | 3.72 |  |  |  |  |  | p. 57 ✓ “Computer \| −3.10*** \| −57.88*** \| −5.74*** \| −45.13* \| −3.98*** \| 31.81**” |  |

*Why est_s2_qual_comp4_main is the main estimate:* Main primary specification table.

### est_s2_time_rev2_sel2 — In Writing a short romance story, Revision (GPT-2) versus Selection (GPT-2) on Completion time, for full sample

*No estimate mapped.*

### est_s2_time_rev2_comp2 — In Writing a short romance story, Revision (GPT-2) versus Computer (GPT-2) on Completion time, for full sample

*No estimate mapped.*

### est_s2_time_sel2_comp2 — In Writing a short romance story, Selection (GPT-2) versus Computer (GPT-2) on Completion time, for full sample

*No estimate mapped.*

### est_s2_qual_rev2_sel2 — In Writing a short romance story, Revision (GPT-2) versus Selection (GPT-2) on Story quality, for full sample

*No estimate mapped.*

### est_s2_qual_rev2_comp2 — In Writing a short romance story, Revision (GPT-2) versus Computer (GPT-2) on Story quality, for full sample

*No estimate mapped.*

### est_s2_qual_sel2_comp2 — In Writing a short romance story, Selection (GPT-2) versus Computer (GPT-2) on Story quality, for full sample

*No estimate mapped.*

### est_s2_time_rev3_sel3 — In Writing a short romance story, Revision (GPT-3) versus Selection (GPT-3) on Completion time, for full sample

*No estimate mapped.*

### est_s2_time_rev3_comp3 — In Writing a short romance story, Revision (GPT-3) versus Computer (GPT-3) on Completion time, for full sample

*No estimate mapped.*

### est_s2_time_sel3_comp3 — In Writing a short romance story, Selection (GPT-3) versus Computer (GPT-3) on Completion time, for full sample

*No estimate mapped.*

### est_s2_qual_sel3_rev3 — In Writing a short romance story, Selection (GPT-3) versus Revision (GPT-3) on Story quality, for full sample

*No estimate mapped.*

### est_s2_qual_rev3_comp3 — In Writing a short romance story, Revision (GPT-3) versus Computer (GPT-3) on Story quality, for full sample

*No estimate mapped.*

### est_s2_qual_sel3_comp3 — In Writing a short romance story, Selection (GPT-3) versus Computer (GPT-3) on Story quality, for full sample

*No estimate mapped.*

### est_s2_time_rev4_sel4 — In Writing a short romance story, Revision (GPT-4) versus Selection (GPT-4) on Completion time, for full sample

*No estimate mapped.*

### est_s2_time_rev4_comp4 — In Writing a short romance story, Revision (GPT-4) versus Computer (GPT-4) on Completion time, for full sample

*No estimate mapped.*

### est_s2_time_sel4_comp4 — In Writing a short romance story, Selection (GPT-4) versus Computer (GPT-4) on Completion time, for full sample

*No estimate mapped.*

### est_s2_qual_rev4_sel4 — In Writing a short romance story, Revision (GPT-4) versus Selection (GPT-4) on Story quality, for full sample

*No estimate mapped.*

### est_s2_qual_rev4_comp4 — In Writing a short romance story, Revision (GPT-4) versus Computer (GPT-4) on Story quality, for full sample

*No estimate mapped.*

### est_s2_qual_sel4_comp4 — In Writing a short romance story, Selection (GPT-4) versus Computer (GPT-4) on Story quality, for full sample

*No estimate mapped.*

### est_s2_div_rev4_write — In Writing a short romance story, Revision (GPT-4) versus Writing on Story diversity, for full sample

*No estimate mapped.*

### est_s2_div_sel4_write — In Writing a short romance story, Selection (GPT-4) versus Writing on Story diversity, for full sample

*No estimate mapped.*

### est_s2_div_comp4_write — In Writing a short romance story, Computer (GPT-4) versus Writing on Story diversity, for full sample

*No estimate mapped.*

### est_s2_div_rev4_sel4 — In Writing a short romance story, Revision (GPT-4) versus Selection (GPT-4) on Story diversity, for full sample

*No estimate mapped.*

### est_s2_div_rev4_comp4 — In Writing a short romance story, Revision (GPT-4) versus Computer (GPT-4) on Story diversity, for full sample

*No estimate mapped.*

### est_s2_div_comp4_sel4 — In Writing a short romance story, Computer (GPT-4) versus Selection (GPT-4) on Story diversity, for full sample

*No estimate mapped.*

### est_s3_qvol_b1_disciplined — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for matched reference group for Disciplined Users

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qvol_b1_disciplined_main | main | Table 3.5, col β1 Estimate, row Disciplined Users | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −1.191*** | -1.191 | regression_coefficient | log points |  | [-1.309, -1.073] |  |  |  | user | p. 87 ✓ “Disciplined Users \| −1.191*** \| [−1.309,−1.073]” |  |

*Why est_s3_qvol_b1_disciplined_main is the main estimate:* Main DiD specification table.

### est_s3_qvol_b2_disciplined — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for Disciplined Users vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qvol_b2_disciplined_main | main | Table 3.5, col β2 Estimate, row Disciplined Users | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.083 | -0.083 | difference_in_differences | log points |  | [-0.24, 0.074] | 0.3 |  |  | user | p. 87 ✓ “−0.083 \| [−0.240,0.074] \| 0.300 \| −8.0” |  |

*Why est_s3_qvol_b2_disciplined_main is the main estimate:* Main DiD specification table.

### est_s3_qvol_b1_steadfast — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for matched reference group for Steadfast Contributors

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qvol_b1_steadfast_main | main | Table 3.5, col β1 Estimate, row Steadfast Contributors | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −1.238*** | -1.238 | regression_coefficient | log points |  | [-1.274, -1.202] |  |  |  | user | p. 87 ✓ “Steadfast Contributors \| −1.238*** \| [−1.274,−1.202]” |  |

*Why est_s3_qvol_b1_steadfast_main is the main estimate:* Main DiD specification table.

### est_s3_qvol_b2_steadfast — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for Steadfast Contributors vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qvol_b2_steadfast_main | main | Table 3.5, col β2 Estimate, row Steadfast Contributors | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.168*** | 0.168 | difference_in_differences | log points |  | [0.119, 0.217] |  | <0.001 |  | user | p. 87 ✓ “0.168*** \| [0.119,0.217] \| <0.001 \| +18.3” |  |

*Why est_s3_qvol_b2_steadfast_main is the main estimate:* Main DiD specification table.

### est_s3_qvol_b1_solution — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for matched reference group for Solution Seekers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qvol_b1_solution_main | main | Table 3.5, col β1 Estimate, row Solution Seekers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −1.224*** | -1.224 | regression_coefficient | log points |  | [-1.259, -1.19] |  |  |  | user | p. 87 ✓ “Solution Seekers \| −1.224*** \| [−1.259,−1.190]” |  |

*Why est_s3_qvol_b1_solution_main is the main estimate:* Main DiD specification table.

### est_s3_qvol_b2_solution — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for Solution Seekers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qvol_b2_solution_main | main | Table 3.5, col β2 Estimate, row Solution Seekers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.105*** | -0.105 | difference_in_differences | log points |  | [-0.151, -0.059] |  | <0.001 |  | user | p. 87 ✓ “−0.105*** \| [−0.151,−0.059] \| <0.001 \| −10.0” |  |

*Why est_s3_qvol_b2_solution_main is the main estimate:* Main DiD specification table.

### est_s3_qvol_b1_thread — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for matched reference group for Thread Revivers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qvol_b1_thread_main | main | Table 3.5, col β1 Estimate, row Thread Revivers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −1.151*** | -1.151 | regression_coefficient | log points |  | [-1.17, -1.132] |  |  |  | user | p. 87 ✓ “Thread Revivers \| −1.151*** \| [−1.170,−1.132]” |  |

*Why est_s3_qvol_b1_thread_main is the main estimate:* Main DiD specification table.

### est_s3_qvol_b2_thread — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for Thread Revivers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qvol_b2_thread_main | main | Table 3.5, col β2 Estimate, row Thread Revivers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.056*** | -0.056 | difference_in_differences | log points |  | [-0.083, -0.029] |  | <0.001 |  | user | p. 87 ✓ “−0.056*** \| [−0.083,−0.029] \| <0.001 \| −5.4” |  |

*Why est_s3_qvol_b2_thread_main is the main estimate:* Main DiD specification table.

### est_s3_qvol_b1_lowfeed — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for matched reference group for Low-Feedback Answerers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qvol_b1_lowfeed_main | main | Table 3.5, col β1 Estimate, row Low-Feedback Answerers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −1.149*** | -1.149 | regression_coefficient | log points |  | [-1.21, -1.089] |  |  |  | user | p. 87 ✓ “Low-Feedback Answerers \| −1.149*** \| [−1.210,−1.089]” |  |

*Why est_s3_qvol_b1_lowfeed_main is the main estimate:* Main DiD specification table.

### est_s3_qvol_b2_lowfeed — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for Low-Feedback Answerers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qvol_b2_lowfeed_main | main | Table 3.5, col β2 Estimate, row Low-Feedback Answerers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.057 | -0.057 | difference_in_differences | log points |  | [-0.146, 0.031] | 0.227 |  |  | user | p. 87 ✓ “−0.057 \| [−0.146,0.031] \| 0.227 \| −5.6” |  |

*Why est_s3_qvol_b2_lowfeed_main is the main estimate:* Main DiD specification table.

### est_s3_qvol_b1_postret — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for matched reference group for Post Retractors

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qvol_b1_postret_main | main | Table 3.5, col β1 Estimate, row Post Retractors | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −1.174*** | -1.174 | regression_coefficient | log points |  | [-1.196, -1.153] |  |  |  | user | p. 87 ✓ “Post Retractors \| −1.174*** \| [−1.196,−1.153]” |  |

*Why est_s3_qvol_b1_postret_main is the main estimate:* Main DiD specification table.

### est_s3_qvol_b2_postret — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for Post Retractors vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qvol_b2_postret_main | main | Table 3.5, col β2 Estimate, row Post Retractors | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.591*** | -0.591 | difference_in_differences | log points |  | [-0.627, -0.555] |  | <0.001 |  | user | p. 87 ✓ “−0.591*** \| [−0.627,−0.555] \| <0.001 \| −44.6” |  |

*Why est_s3_qvol_b2_postret_main is the main estimate:* Main DiD specification table.

### est_s3_qvol_b1_viral — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for matched reference group for Viral Askers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qvol_b1_viral_main | main | Table 3.5, col β1 Estimate, row Viral Askers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −1.339*** | -1.339 | regression_coefficient | log points |  | [-1.357, -1.321] |  |  |  | user | p. 87 ✓ “Viral Askers \| −1.339*** \| [−1.357,−1.321]” |  |

*Why est_s3_qvol_b1_viral_main is the main estimate:* Main DiD specification table.

### est_s3_qvol_b2_viral — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for Viral Askers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qvol_b2_viral_main | main | Table 3.5, col β2 Estimate, row Viral Askers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.245*** | 0.245 | difference_in_differences | log points |  | [0.22, 0.27] |  | <0.001 |  | user | p. 87 ✓ “0.245*** \| [0.220,0.270] \| <0.001 \| +27.8” |  |

*Why est_s3_qvol_b2_viral_main is the main estimate:* Main DiD specification table.

### est_s3_qvol_b1_expert — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for matched reference group for Expert Answerers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qvol_b1_expert_main | main | Table 3.5, col β1 Estimate, row Expert Answerers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −1.135*** | -1.135 | regression_coefficient | log points |  | [-1.254, -1.016] |  |  |  | user | p. 87 ✓ “Expert Answerers \| −1.135*** \| [−1.254,−1.016]” |  |

*Why est_s3_qvol_b1_expert_main is the main estimate:* Main DiD specification table.

### est_s3_qvol_b2_expert — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for Expert Answerers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qvol_b2_expert_main | main | Table 3.5, col β2 Estimate, row Expert Answerers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.105 | 0.105 | difference_in_differences | log points |  | [-0.055, 0.265] | 0.227 |  |  | user | p. 87 ✓ “0.105 \| [−0.055,0.265] \| 0.227 \| +11.1” |  |

*Why est_s3_qvol_b2_expert_main is the main estimate:* Main DiD specification table.

### est_s3_qvol_b1_peak — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for matched reference group for Peak Performers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qvol_b1_peak_main | main | Table 3.5, col β1 Estimate, row Peak Performers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −1.455*** | -1.455 | regression_coefficient | log points |  | [-1.655, -1.254] |  |  |  | user | p. 87 ✓ “Peak Performers \| −1.455*** \| [−1.655,−1.254]” |  |

*Why est_s3_qvol_b1_peak_main is the main estimate:* Main DiD specification table.

### est_s3_qvol_b2_peak — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly questions, for Peak Performers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qvol_b2_peak_main | main | Table 3.5, col β2 Estimate, row Peak Performers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.257 | -0.257 | difference_in_differences | log points |  | [-0.56, 0.046] | 0.145 |  |  | user | p. 87 ✓ “−0.257 \| [−0.560,0.046] \| 0.145 \| −22.7” |  |

*Why est_s3_qvol_b2_peak_main is the main estimate:* Main DiD specification table.

### est_s3_qlen_b1_disciplined — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for matched reference group for Disciplined Users

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qlen_b1_disciplined_main | main | Table 3.6, col β1 Estimate, row Disciplined Users | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.115*** | 0.115 | regression_coefficient | log points |  | [0.056, 0.174] |  |  |  | user | p. 87 ✓ “Disciplined Users \| 0.115*** \| [0.056,0.174]” |  |

*Why est_s3_qlen_b1_disciplined_main is the main estimate:* Main DiD specification table.

### est_s3_qlen_b2_disciplined — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for Disciplined Users vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qlen_b2_disciplined_main | main | Table 3.6, col β2 Estimate, row Disciplined Users | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.043 | -0.043 | difference_in_differences | log points |  | [-0.129, 0.042] | 0.426 |  |  | user | p. 87 ✓ “−0.043 \| [−0.129,0.042] \| 0.426 \| −4.2” |  |

*Why est_s3_qlen_b2_disciplined_main is the main estimate:* Main DiD specification table.

### est_s3_qlen_b1_steadfast — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for matched reference group for Steadfast Contributors

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qlen_b1_steadfast_main | main | Table 3.6, col β1 Estimate, row Steadfast Contributors | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.128*** | 0.128 | regression_coefficient | log points |  | [0.109, 0.147] |  |  |  | user | p. 87 ✓ “Steadfast Contributors \| 0.128*** \| [0.109,0.147]” |  |

*Why est_s3_qlen_b1_steadfast_main is the main estimate:* Main DiD specification table.

### est_s3_qlen_b2_steadfast — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for Steadfast Contributors vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qlen_b2_steadfast_main | main | Table 3.6, col β2 Estimate, row Steadfast Contributors | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.030 | -0.03 | difference_in_differences | log points |  | [-0.056, -0.003] | 0.082 |  |  | user | p. 87 ✓ “−0.030 \| [−0.056,−0.003] \| 0.082 \| −2.9” |  |

*Why est_s3_qlen_b2_steadfast_main is the main estimate:* Main DiD specification table.

### est_s3_qlen_b1_solution — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for matched reference group for Solution Seekers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qlen_b1_solution_main | main | Table 3.6, col β1 Estimate, row Solution Seekers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.084*** | 0.084 | regression_coefficient | log points |  | [0.068, 0.1] |  |  |  | user | p. 87 ✓ “Solution Seekers \| 0.084*** \| [0.068,0.100]” |  |

*Why est_s3_qlen_b1_solution_main is the main estimate:* Main DiD specification table.

### est_s3_qlen_b2_solution — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for Solution Seekers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qlen_b2_solution_main | main | Table 3.6, col β2 Estimate, row Solution Seekers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.006 | -0.006 | difference_in_differences | log points |  | [-0.028, 0.016] | 0.587 |  |  | user | p. 87 ✓ “−0.006 \| [−0.028,0.016] \| 0.587 \| −0.6” |  |

*Why est_s3_qlen_b2_solution_main is the main estimate:* Main DiD specification table.

### est_s3_qlen_b1_thread — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for matched reference group for Thread Revivers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qlen_b1_thread_main | main | Table 3.6, col β1 Estimate, row Thread Revivers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.123*** | 0.123 | regression_coefficient | log points |  | [0.108, 0.137] |  |  |  | user | p. 87 ✓ “Thread Revivers \| 0.123*** \| [0.108,0.137]” |  |

*Why est_s3_qlen_b1_thread_main is the main estimate:* Main DiD specification table.

### est_s3_qlen_b2_thread — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for Thread Revivers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qlen_b2_thread_main | main | Table 3.6, col β2 Estimate, row Thread Revivers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.025 | -0.025 | difference_in_differences | log points |  | [-0.044, -0.005] | 0.063 |  |  | user | p. 87 ✓ “−0.025 \| [−0.044,−0.005] \| 0.063 \| −2.4” |  |

*Why est_s3_qlen_b2_thread_main is the main estimate:* Main DiD specification table.

### est_s3_qlen_b1_lowfeed — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for matched reference group for Low-Feedback Answerers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qlen_b1_lowfeed_main | main | Table 3.6, col β1 Estimate, row Low-Feedback Answerers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.071*** | 0.071 | regression_coefficient | log points |  | [0.033, 0.109] |  |  |  | user | p. 87 ✓ “Low-Feedback Answerers \| 0.071*** \| [0.033,0.109]” |  |

*Why est_s3_qlen_b1_lowfeed_main is the main estimate:* Main DiD specification table.

### est_s3_qlen_b2_lowfeed — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for Low-Feedback Answerers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qlen_b2_lowfeed_main | main | Table 3.6, col β2 Estimate, row Low-Feedback Answerers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.040 | 0.04 | difference_in_differences | log points |  | [-0.016, 0.096] | 0.3 |  |  | user | p. 87 ✓ “0.040 \| [−0.016,0.096] \| 0.300 \| +4.1” |  |

*Why est_s3_qlen_b2_lowfeed_main is the main estimate:* Main DiD specification table.

### est_s3_qlen_b1_postret — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for matched reference group for Post Retractors

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qlen_b1_postret_main | main | Table 3.6, col β1 Estimate, row Post Retractors | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.118*** | 0.118 | regression_coefficient | log points |  | [0.104, 0.132] |  |  |  | user | p. 87 ✓ “Post Retractors \| 0.118*** \| [0.104,0.132]” |  |

*Why est_s3_qlen_b1_postret_main is the main estimate:* Main DiD specification table.

### est_s3_qlen_b2_postret — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for Post Retractors vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qlen_b2_postret_main | main | Table 3.6, col β2 Estimate, row Post Retractors | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.074*** | 0.074 | difference_in_differences | log points |  | [0.051, 0.096] |  | <0.001 |  | user | p. 87 ✓ “0.074*** \| [0.051,0.096] \| <0.001 \| +7.6” |  |

*Why est_s3_qlen_b2_postret_main is the main estimate:* Main DiD specification table.

### est_s3_qlen_b1_viral — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for matched reference group for Viral Askers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qlen_b1_viral_main | main | Table 3.6, col β1 Estimate, row Viral Askers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.123*** | 0.123 | regression_coefficient | log points |  | [0.113, 0.133] |  |  |  | user | p. 87 ✓ “Viral Askers \| 0.123*** \| [0.113,0.133]” |  |

*Why est_s3_qlen_b1_viral_main is the main estimate:* Main DiD specification table.

### est_s3_qlen_b2_viral — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for Viral Askers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qlen_b2_viral_main | main | Table 3.6, col β2 Estimate, row Viral Askers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.011 | -0.011 | difference_in_differences | log points |  | [-0.024, 0.002] | 0.234 |  |  | user | p. 87 ✓ “−0.011 \| [−0.024,0.002] \| 0.234 \| −1.1” |  |

*Why est_s3_qlen_b2_viral_main is the main estimate:* Main DiD specification table.

### est_s3_qlen_b1_expert — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for matched reference group for Expert Answerers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qlen_b1_expert_main | main | Table 3.6, col β1 Estimate, row Expert Answerers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.114* | 0.114 | regression_coefficient | log points |  | [0.012, 0.216] |  |  |  | user | p. 87 ✓ “Expert Answerers \| 0.114* \| [0.012,0.216]” |  |

*Why est_s3_qlen_b1_expert_main is the main estimate:* Main DiD specification table.

### est_s3_qlen_b2_expert — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for Expert Answerers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qlen_b2_expert_main | main | Table 3.6, col β2 Estimate, row Expert Answerers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.038 | -0.038 | difference_in_differences | log points |  | [-0.169, 0.093] | 0.587 |  |  | user | p. 87 ✓ “−0.038 \| [−0.169,0.093] \| 0.587 \| −3.7” |  |

*Why est_s3_qlen_b2_expert_main is the main estimate:* Main DiD specification table.

### est_s3_qlen_b1_peak — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for matched reference group for Peak Performers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qlen_b1_peak_main | main | Table 3.6, col β1 Estimate, row Peak Performers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.002 | -0.002 | regression_coefficient | log points |  | [-0.155, 0.15] |  |  |  | user | p. 87 ✓ “Peak Performers \| −0.002 \| [−0.155,0.150]” |  |

*Why est_s3_qlen_b1_peak_main is the main estimate:* Main DiD specification table.

### est_s3_qlen_b2_peak — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average question length, for Peak Performers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_qlen_b2_peak_main | main | Table 3.6, col β2 Estimate, row Peak Performers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.101 | 0.101 | difference_in_differences | log points |  | [-0.103, 0.306] | 0.426 |  |  | user | p. 87 ✓ “0.101 \| [−0.103,0.306] \| 0.426 \| +10.7” |  |

*Why est_s3_qlen_b2_peak_main is the main estimate:* Main DiD specification table.

### est_s3_avol_b1_disciplined — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for matched reference group for Disciplined Users

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_avol_b1_disciplined_main | main | Table 3.7, col β1 Estimate, row Disciplined Users | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −1.083*** | -1.083 | regression_coefficient | log points |  | [-1.218, -0.948] |  |  |  | user | p. 89 ✓ “Disciplined Users \| −1.083*** \| [−1.218,−0.948]” |  |

*Why est_s3_avol_b1_disciplined_main is the main estimate:* Main DiD specification table.

### est_s3_avol_b2_disciplined — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for Disciplined Users vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_avol_b2_disciplined_main | main | Table 3.7, col β2 Estimate, row Disciplined Users | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.269* | 0.269 | difference_in_differences | log points |  | [0.051, 0.487] | 0.021 |  |  | user | p. 89 ✓ “0.269* \| [0.051,0.487] \| 0.021 \| +30.8” |  |

*Why est_s3_avol_b2_disciplined_main is the main estimate:* Main DiD specification table.

### est_s3_avol_b1_steadfast — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for matched reference group for Steadfast Contributors

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_avol_b1_steadfast_main | main | Table 3.7, col β1 Estimate, row Steadfast Contributors | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −1.278*** | -1.278 | regression_coefficient | log points |  | [-1.334, -1.222] |  |  |  | user | p. 89 ✓ “Steadfast Contributors \| −1.278*** \| [−1.334,−1.222]” |  |

*Why est_s3_avol_b1_steadfast_main is the main estimate:* Main DiD specification table.

### est_s3_avol_b2_steadfast — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for Steadfast Contributors vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_avol_b2_steadfast_main | main | Table 3.7, col β2 Estimate, row Steadfast Contributors | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.218*** | 0.218 | difference_in_differences | log points |  | [0.135, 0.301] |  | <0.001 |  | user | p. 89 ✓ “0.218*** \| [0.135,0.301] \| <0.001 \| +24.3” |  |

*Why est_s3_avol_b2_steadfast_main is the main estimate:* Main DiD specification table.

### est_s3_avol_b1_solution — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for matched reference group for Solution Seekers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_avol_b1_solution_main | main | Table 3.7, col β1 Estimate, row Solution Seekers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −1.207*** | -1.207 | regression_coefficient | log points |  | [-1.333, -1.081] |  |  |  | user | p. 89 ✓ “Solution Seekers \| −1.207*** \| [−1.333,−1.081]” |  |

*Why est_s3_avol_b1_solution_main is the main estimate:* Main DiD specification table.

### est_s3_avol_b2_solution — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for Solution Seekers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_avol_b2_solution_main | main | Table 3.7, col β2 Estimate, row Solution Seekers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.181* | -0.181 | difference_in_differences | log points |  | [-0.329, -0.033] | 0.021 |  |  | user | p. 89 ✓ “−0.181* \| [−0.329,−0.033] \| 0.021 \| −16.6” |  |

*Why est_s3_avol_b2_solution_main is the main estimate:* Main DiD specification table.

### est_s3_avol_b1_thread — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for matched reference group for Thread Revivers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_avol_b1_thread_main | main | Table 3.7, col β1 Estimate, row Thread Revivers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −1.061*** | -1.061 | regression_coefficient | log points |  | [-1.114, -1.008] |  |  |  | user | p. 89 ✓ “Thread Revivers \| −1.061*** \| [−1.114,−1.008]” |  |

*Why est_s3_avol_b1_thread_main is the main estimate:* Main DiD specification table.

### est_s3_avol_b2_thread — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for Thread Revivers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_avol_b2_thread_main | main | Table 3.7, col β2 Estimate, row Thread Revivers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.129*** | -0.129 | difference_in_differences | log points |  | [-0.189, -0.07] |  | <0.001 |  | user | p. 89 ✓ “−0.129*** \| [−0.189,−0.070] \| <0.001 \| −12.1” |  |

*Why est_s3_avol_b2_thread_main is the main estimate:* Main DiD specification table.

### est_s3_avol_b1_lowfeed — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for matched reference group for Low-Feedback Answerers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_avol_b1_lowfeed_main | main | Table 3.7, col β1 Estimate, row Low-Feedback Answerers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −1.257*** | -1.257 | regression_coefficient | log points |  | [-1.348, -1.167] |  |  |  | user | p. 89 ✓ “Low-Feedback Answerers \| −1.257*** \| [−1.348,−1.167]” |  |

*Why est_s3_avol_b1_lowfeed_main is the main estimate:* Main DiD specification table.

### est_s3_avol_b2_lowfeed — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for Low-Feedback Answerers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_avol_b2_lowfeed_main | main | Table 3.7, col β2 Estimate, row Low-Feedback Answerers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.151* | -0.151 | difference_in_differences | log points |  | [-0.284, -0.018] | 0.03 |  |  | user | p. 89 ✓ “−0.151* \| [−0.284,−0.018] \| 0.030 \| −14.0” |  |

*Why est_s3_avol_b2_lowfeed_main is the main estimate:* Main DiD specification table.

### est_s3_avol_b1_postret — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for matched reference group for Post Retractors

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_avol_b1_postret_main | main | Table 3.7, col β1 Estimate, row Post Retractors | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −1.176*** | -1.176 | regression_coefficient | log points |  | [-1.256, -1.097] |  |  |  | user | p. 89 ✓ “Post Retractors \| −1.176*** \| [−1.256,−1.097]” |  |

*Why est_s3_avol_b1_postret_main is the main estimate:* Main DiD specification table.

### est_s3_avol_b2_postret — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for Post Retractors vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_avol_b2_postret_main | main | Table 3.7, col β2 Estimate, row Post Retractors | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.442*** | -0.442 | difference_in_differences | log points |  | [-0.54, -0.344] |  | <0.001 |  | user | p. 89 ✓ “−0.442*** \| [−0.540,−0.344] \| <0.001 \| −35.7” |  |

*Why est_s3_avol_b2_postret_main is the main estimate:* Main DiD specification table.

### est_s3_avol_b1_viral — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for matched reference group for Viral Askers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_avol_b1_viral_main | main | Table 3.7, col β1 Estimate, row Viral Askers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −1.009*** | -1.009 | regression_coefficient | log points |  | [-1.067, -0.951] |  |  |  | user | p. 89 ✓ “Viral Askers \| −1.009*** \| [−1.067,−0.951]” |  |

*Why est_s3_avol_b1_viral_main is the main estimate:* Main DiD specification table.

### est_s3_avol_b2_viral — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for Viral Askers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_avol_b2_viral_main | main | Table 3.7, col β2 Estimate, row Viral Askers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.140*** | -0.14 | difference_in_differences | log points |  | [-0.21, -0.07] |  | <0.001 |  | user | p. 89 ✓ “−0.140*** \| [−0.210,−0.070] \| <0.001 \| −13.1” |  |

*Why est_s3_avol_b2_viral_main is the main estimate:* Main DiD specification table.

### est_s3_avol_b1_expert — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for matched reference group for Expert Answerers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_avol_b1_expert_main | main | Table 3.7, col β1 Estimate, row Expert Answerers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −1.094*** | -1.094 | regression_coefficient | log points |  | [-1.231, -0.956] |  |  |  | user | p. 89 ✓ “Expert Answerers \| −1.094*** \| [−1.231,−0.956]” |  |

*Why est_s3_avol_b1_expert_main is the main estimate:* Main DiD specification table.

### est_s3_avol_b2_expert — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for Expert Answerers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_avol_b2_expert_main | main | Table 3.7, col β2 Estimate, row Expert Answerers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.289* | 0.289 | difference_in_differences | log points |  | [0.072, 0.505] | 0.016 |  |  | user | p. 89 ✓ “0.289* \| [0.072,0.505] \| 0.016 \| +33.5” |  |

*Why est_s3_avol_b2_expert_main is the main estimate:* Main DiD specification table.

### est_s3_avol_b1_peak — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for matched reference group for Peak Performers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_avol_b1_peak_main | main | Table 3.7, col β1 Estimate, row Peak Performers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −1.688*** | -1.688 | regression_coefficient | log points |  | [-2.036, -1.339] |  |  |  | user | p. 89 ✓ “Peak Performers \| −1.688*** \| [−2.036,−1.339]” |  |

*Why est_s3_avol_b1_peak_main is the main estimate:* Main DiD specification table.

### est_s3_avol_b2_peak — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average monthly answers, for Peak Performers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_avol_b2_peak_main | main | Table 3.7, col β2 Estimate, row Peak Performers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.116 | 0.116 | difference_in_differences | log points |  | [-0.441, 0.674] | 0.683 |  |  | user | p. 89 ✓ “0.116 \| [−0.441,0.674] \| 0.683 \| +12.3” |  |

*Why est_s3_avol_b2_peak_main is the main estimate:* Main DiD specification table.

### est_s3_alen_b1_disciplined — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for matched reference group for Disciplined Users

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_alen_b1_disciplined_main | main | Table 3.8, col β1 Estimate, row Disciplined Users | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.049** | 0.049 | regression_coefficient | log points |  | [0.015, 0.083] |  |  |  | user | p. 89 ✓ “Disciplined Users \| 0.049** \| [0.015,0.083]” |  |

*Why est_s3_alen_b1_disciplined_main is the main estimate:* Main DiD specification table.

### est_s3_alen_b2_disciplined — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for Disciplined Users vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_alen_b2_disciplined_main | main | Table 3.8, col β2 Estimate, row Disciplined Users | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.028 | 0.028 | difference_in_differences | log points |  | [-0.019, 0.075] | 0.447 |  |  | user | p. 89 ✓ “0.028 \| [−0.019,0.075] \| 0.447 \| +2.8” |  |

*Why est_s3_alen_b2_disciplined_main is the main estimate:* Main DiD specification table.

### est_s3_alen_b1_steadfast — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for matched reference group for Steadfast Contributors

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_alen_b1_steadfast_main | main | Table 3.8, col β1 Estimate, row Steadfast Contributors | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.060*** | 0.06 | regression_coefficient | log points |  | [0.048, 0.071] |  |  |  | user | p. 89 ✓ “Steadfast Contributors \| 0.060*** \| [0.048,0.071]” |  |

*Why est_s3_alen_b1_steadfast_main is the main estimate:* Main DiD specification table.

### est_s3_alen_b2_steadfast — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for Steadfast Contributors vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_alen_b2_steadfast_main | main | Table 3.8, col β2 Estimate, row Steadfast Contributors | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.013 | 0.013 | difference_in_differences | log points |  | [-0.003, 0.029] | 0.356 |  |  | user | p. 89 ✓ “0.013 \| [−0.003,0.029] \| 0.356 \| +1.3” |  |

*Why est_s3_alen_b2_steadfast_main is the main estimate:* Main DiD specification table.

### est_s3_alen_b1_solution — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for matched reference group for Solution Seekers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_alen_b1_solution_main | main | Table 3.8, col β1 Estimate, row Solution Seekers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.039** | 0.039 | regression_coefficient | log points |  | [0.015, 0.063] |  |  |  | user | p. 89 ✓ “Solution Seekers \| 0.039** \| [0.015,0.063]” |  |

*Why est_s3_alen_b1_solution_main is the main estimate:* Main DiD specification table.

### est_s3_alen_b2_solution — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for Solution Seekers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_alen_b2_solution_main | main | Table 3.8, col β2 Estimate, row Solution Seekers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.022 | 0.022 | difference_in_differences | log points |  | [-0.012, 0.056] | 0.447 |  |  | user | p. 89 ✓ “0.022 \| [−0.012,0.056] \| 0.447 \| +2.2” |  |

*Why est_s3_alen_b2_solution_main is the main estimate:* Main DiD specification table.

### est_s3_alen_b1_thread — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for matched reference group for Thread Revivers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_alen_b1_thread_main | main | Table 3.8, col β1 Estimate, row Thread Revivers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.052*** | 0.052 | regression_coefficient | log points |  | [0.043, 0.06] |  |  |  | user | p. 89 ✓ “Thread Revivers \| 0.052*** \| [0.043,0.060]” |  |

*Why est_s3_alen_b1_thread_main is the main estimate:* Main DiD specification table.

### est_s3_alen_b2_thread — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for Thread Revivers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_alen_b2_thread_main | main | Table 3.8, col β2 Estimate, row Thread Revivers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.018* | -0.018 | difference_in_differences | log points |  | [-0.03, -0.006] | 0.028 |  |  | user | p. 89 ✓ “−0.018* \| [−0.030,−0.006] \| 0.028 \| −1.8” |  |

*Why est_s3_alen_b2_thread_main is the main estimate:* Main DiD specification table.

### est_s3_alen_b1_lowfeed — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for matched reference group for Low-Feedback Answerers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_alen_b1_lowfeed_main | main | Table 3.8, col β1 Estimate, row Low-Feedback Answerers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.085*** | 0.085 | regression_coefficient | log points |  | [0.068, 0.101] |  |  |  | user | p. 89 ✓ “Low-Feedback Answerers \| 0.085*** \| [0.068,0.101]” |  |

*Why est_s3_alen_b1_lowfeed_main is the main estimate:* Main DiD specification table.

### est_s3_alen_b2_lowfeed — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for Low-Feedback Answerers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_alen_b2_lowfeed_main | main | Table 3.8, col β2 Estimate, row Low-Feedback Answerers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.012 | 0.012 | difference_in_differences | log points |  | [-0.014, 0.037] | 0.55 |  |  | user | p. 89 ✓ “0.012 \| [−0.014,0.037] \| 0.550 \| +1.2” |  |

*Why est_s3_alen_b2_lowfeed_main is the main estimate:* Main DiD specification table.

### est_s3_alen_b1_postret — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for matched reference group for Post Retractors

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_alen_b1_postret_main | main | Table 3.8, col β1 Estimate, row Post Retractors | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.133*** | 0.133 | regression_coefficient | log points |  | [0.107, 0.159] |  |  |  | user | p. 89 ✓ “Post Retractors \| 0.133*** \| [0.107,0.159]” |  |

*Why est_s3_alen_b1_postret_main is the main estimate:* Main DiD specification table.

### est_s3_alen_b2_postret — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for Post Retractors vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_alen_b2_postret_main | main | Table 3.8, col β2 Estimate, row Post Retractors | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.003 | -0.003 | difference_in_differences | log points |  | [-0.043, 0.037] | 0.897 |  |  | user | p. 89 ✓ “−0.003 \| [−0.043,0.037] \| 0.897 \| −0.3” |  |

*Why est_s3_alen_b2_postret_main is the main estimate:* Main DiD specification table.

### est_s3_alen_b1_viral — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for matched reference group for Viral Askers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_alen_b1_viral_main | main | Table 3.8, col β1 Estimate, row Viral Askers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.052*** | 0.052 | regression_coefficient | log points |  | [0.038, 0.067] |  |  |  | user | p. 89 ✓ “Viral Askers \| 0.052*** \| [0.038,0.067]” |  |

*Why est_s3_alen_b1_viral_main is the main estimate:* Main DiD specification table.

### est_s3_alen_b2_viral — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for Viral Askers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_alen_b2_viral_main | main | Table 3.8, col β2 Estimate, row Viral Askers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.023 | -0.023 | difference_in_differences | log points |  | [-0.044, -0.002] | 0.137 |  |  | user | p. 89 ✓ “−0.023 \| [−0.044,−0.002] \| 0.137 \| −2.3” |  |

*Why est_s3_alen_b2_viral_main is the main estimate:* Main DiD specification table.

### est_s3_alen_b1_expert — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for matched reference group for Expert Answerers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_alen_b1_expert_main | main | Table 3.8, col β1 Estimate, row Expert Answerers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.048 | 0.048 | regression_coefficient | log points |  | [-0.001, 0.098] |  |  |  | user | p. 89 ✓ “Expert Answerers \| 0.048 \| [−0.001,0.098]” |  |

*Why est_s3_alen_b1_expert_main is the main estimate:* Main DiD specification table.

### est_s3_alen_b2_expert — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for Expert Answerers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_alen_b2_expert_main | main | Table 3.8, col β2 Estimate, row Expert Answerers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.017 | -0.017 | difference_in_differences | log points |  | [-0.082, 0.048] | 0.68 |  |  | user | p. 89 ✓ “−0.017 \| [−0.082,0.048] \| 0.680 \| −1.7” |  |

*Why est_s3_alen_b2_expert_main is the main estimate:* Main DiD specification table.

### est_s3_alen_b1_peak — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for matched reference group for Peak Performers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_alen_b1_peak_main | main | Table 3.8, col β1 Estimate, row Peak Performers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | 0.042 | 0.042 | regression_coefficient | log points |  | [-0.06, 0.144] |  |  |  | user | p. 89 ✓ “Peak Performers \| 0.042 \| [−0.060,0.144]” |  |

*Why est_s3_alen_b1_peak_main is the main estimate:* Main DiD specification table.

### est_s3_alen_b2_peak — In Stack Overflow Participation, Post-ChatGPT versus Pre-ChatGPT on Average answer length, for Peak Performers vs matched reference group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3_alen_b2_peak_main | main | Table 3.8, col β2 Estimate, row Peak Performers | Matched panel comparison with a DiD-style specification |  |  |  |  |  |  |  | −0.052 | -0.052 | difference_in_differences | log points |  | [-0.22, 0.116] | 0.68 |  |  | user | p. 89 ✓ “−0.052 \| [−0.220,0.116] \| 0.680 \| −5.1” |  |

*Why est_s3_alen_b2_peak_main is the main estimate:* Main DiD specification table.

### Estimands without a number

- est_s2_time_rev2_sel2: Text reports p-values for differences but no point estimate.
- est_s2_time_rev2_comp2: Text reports p-values for differences but no point estimate.
- est_s2_time_sel2_comp2: Text reports p-values for differences but no point estimate.
- est_s2_qual_rev2_sel2: Text reports p-values for differences but no point estimate.
- est_s2_qual_rev2_comp2: Text reports p-values for differences but no point estimate.
- est_s2_qual_sel2_comp2: Text reports p-values for differences but no point estimate.
- est_s2_time_rev3_sel3: Text reports p-values for differences but no point estimate.
- est_s2_time_rev3_comp3: Text reports p-values for differences but no point estimate.
- est_s2_time_sel3_comp3: Text reports p-values for differences but no point estimate.
- est_s2_qual_sel3_rev3: Text reports p-values for differences but no point estimate.
- est_s2_qual_rev3_comp3: Text reports p-values for differences but no point estimate.
- est_s2_qual_sel3_comp3: Text reports p-values for differences but no point estimate.
- est_s2_time_rev4_sel4: Text reports p-values for differences but no point estimate.
- est_s2_time_rev4_comp4: Text reports p-values for differences but no point estimate.
- est_s2_time_sel4_comp4: Text reports p-values for differences but no point estimate.
- est_s2_qual_rev4_sel4: Text reports p-values for differences but no point estimate.
- est_s2_qual_rev4_comp4: Text reports p-values for differences but no point estimate.
- est_s2_qual_sel4_comp4: Text reports p-values for differences but no point estimate.
- est_s2_div_rev4_write: Text reports only one mean or range of means, not exact effect value.
- est_s2_div_sel4_write: Text reports only one mean or range of means, not exact effect value.
- est_s2_div_comp4_write: Text reports only one mean or range of means, not exact effect value.
- est_s2_div_rev4_sel4: Text reports only one mean or range of means, not exact effect value.
- est_s2_div_rev4_comp4: Text reports only one mean or range of means, not exact effect value.
- est_s2_div_comp4_sel4: Text reports only one mean or range of means, not exact effect value.

### Effect estimates in the exhibits that belong to no estimand

- Table 1.4, Row 'Random intercept variance (Market Identifier)': Random intercept variance parameter
- Table 2.4, Row 'Intercept': Mean outcome under reference arm (Writing condition)
- Table 2.7, Columns 'Statistical' and 'None': Alternative exclusion robustness checks for completion time
- Table 2.8, Columns 'Statistical' and 'None': Alternative exclusion robustness checks for story quality
- Table 3.3, All entries: Standardized mean differences in pre-period between groups
- Table 3.4, All entries: Difference in pre-ChatGPT slopes between focal and matched reference groups
- Table 3.5, Column 'Effect size (%)': Transformed percentage effect sizes for volume of questions
- Table 3.6, Column 'Effect size (%)': Transformed percentage effect sizes for length of questions
- Table 3.7, Column 'Effect size (%)': Transformed percentage effect sizes for volume of answers
- Table 3.8, Column 'Effect size (%)': Transformed percentage effect sizes for length of answers

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 70 ✓) |
| research_design | "online_rct" (p. 46 ✓) |
| identification_strategy | "random_assignment" (p. 47 ✓) |
| experimental_design | "within_person" (p. 41 ✓) |
| unit_of_analysis | "individual" (p. 50 ✓) |
| data_source | ["experimental_data", "online_platform_data"] (p. 46 ✓) |
| period_start_year | 2020 (p. 76 ✓) |
| period_start_month | 9 |
| period_end_year | 2022 (p. 76 ✓) |
| period_end_month | 11 |
| sample_size | 367 (p. 55 ✓) |
| preregistered | "yes" (p. 47 ✓) |
| incentivized | "yes" (p. 48 ✓) |
| focus_topic | "substitute_complement" (p. 42 ✓) |
| focus_topic_secondary | ["productivity"] (p. 42 ✓) |
| focus_dimension | ["supply"] (p. 70 ✓) |
| study_notes | "The paper comprises three separate essays: an AI-only forecasting evaluation, an online RCT comparing humans/AI for creative writing, and an observational DiD study on Stack Overflow users post-ChatGPT. Variables for the study's overall design reflect the online RCT (Essay 2), which evaluates humans using AI for a work outcome." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Forecasting the outcome of prediction markets" |
| task_label | "forecasting" (p. 18 ✓) |
| soc_major_group | "not_applicable" (p. 23 ✓) |
| task_structure | "closed" (p. 23 ✓) |
| task_embodiment | "remote" (p. 16 ✓) |
| task_notes | "AI-only forecasting task comparing prompt strategies and models." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "GPT-4o" |
| is_baseline | true |
| control_type | "other_ai" (p. 29 ✓) |
| sample_population | "questions corresponding to 407 unique events" (p. 29 ✓) |
| sample_population_type | "other" [proposed: prediction market questions] (p. 23 ✓) |
| sample_expertise | "not_applicable" (p. 23 ✓) |
| sample_representativeness | "non_representative_sample" (p. 31 ✓) |
| countries | ["online, unspecified"] (p. 23 ✓) |
| n_arm | 1126 (p. 29 ✓) |
| arm_description | "GPT-4o model" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 29 ✓) |
| ai_role | "ai_only" (p. 16 ✓) |
| is_agentic | false (p. 35 ✗) |
| ai_measure | "experimental_access" (p. 29 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GPT-5" |
| is_baseline | false |
| control_type | null (p. 29 ✓) |
| sample_population | "questions corresponding to 407 unique events" (p. 29 ✓) |
| sample_population_type | "other" [proposed: prediction market questions] (p. 23 ✓) |
| sample_expertise | "not_applicable" (p. 23 ✓) |
| sample_representativeness | "non_representative_sample" (p. 31 ✓) |
| countries | ["online, unspecified"] (p. 23 ✓) |
| n_arm | 1126 (p. 29 ✓) |
| arm_description | "GPT-5 model" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "GPT-5" (p. 29 ✓) |
| ai_role | "ai_only" (p. 16 ✓) |
| is_agentic | false (p. 35 ✗) |
| ai_measure | "experimental_access" (p. 29 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Event-level prompting" |
| is_baseline | true |
| control_type | "other_ai" (p. 29 ✓) |
| sample_population | "questions corresponding to 407 unique events" (p. 29 ✓) |
| sample_population_type | "other" [proposed: prediction market questions] (p. 23 ✓) |
| sample_expertise | "not_applicable" (p. 23 ✓) |
| sample_representativeness | "non_representative_sample" (p. 31 ✓) |
| countries | ["online, unspecified"] (p. 23 ✓) |
| n_arm | 1126 (p. 29 ✓) |
| arm_description | "Event-level prompting strategy" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o and GPT-5" (p. 29 ✓) |
| ai_role | "ai_only" (p. 16 ✓) |
| is_agentic | false (p. 35 ✗) |
| ai_measure | "experimental_access" (p. 29 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Market-level prompting" |
| is_baseline | false |
| control_type | null (p. 29 ✓) |
| sample_population | "questions corresponding to 407 unique events" (p. 29 ✓) |
| sample_population_type | "other" [proposed: prediction market questions] (p. 23 ✓) |
| sample_expertise | "not_applicable" (p. 23 ✓) |
| sample_representativeness | "non_representative_sample" (p. 31 ✓) |
| countries | ["online, unspecified"] (p. 23 ✓) |
| n_arm | 1126 (p. 29 ✓) |
| arm_description | "Market-level prompting strategy" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o and GPT-5" (p. 29 ✓) |
| ai_role | "ai_only" (p. 16 ✓) |
| is_agentic | false (p. 35 ✗) |
| ai_measure | "experimental_access" (p. 29 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "With context snapshots" |
| is_baseline | true |
| control_type | "other_ai" (p. 29 ✓) |
| sample_population | "questions corresponding to 407 unique events" (p. 29 ✓) |
| sample_population_type | "other" [proposed: prediction market questions] (p. 23 ✓) |
| sample_expertise | "not_applicable" (p. 23 ✓) |
| sample_representativeness | "non_representative_sample" (p. 31 ✓) |
| countries | ["online, unspecified"] (p. 23 ✓) |
| n_arm | 1126 (p. 29 ✓) |
| arm_description | "Inclusion of context snapshots" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o and GPT-5" (p. 29 ✓) |
| ai_role | "ai_only" (p. 16 ✓) |
| is_agentic | false (p. 35 ✗) |
| ai_measure | "experimental_access" (p. 29 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Without context snapshots" |
| is_baseline | false |
| control_type | null (p. 29 ✓) |
| sample_population | "questions corresponding to 407 unique events" (p. 29 ✓) |
| sample_population_type | "other" [proposed: prediction market questions] (p. 23 ✓) |
| sample_expertise | "not_applicable" (p. 23 ✓) |
| sample_representativeness | "non_representative_sample" (p. 31 ✓) |
| countries | ["online, unspecified"] (p. 23 ✓) |
| n_arm | 1126 (p. 29 ✓) |
| arm_description | "Exclusion of context snapshots" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o and GPT-5" (p. 29 ✓) |
| ai_role | "ai_only" (p. 16 ✓) |
| is_agentic | false (p. 35 ✗) |
| ai_measure | "experimental_access" (p. 29 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Forecasting with single vs ensemble context snapshots" |
| task_label | "forecasting" (p. 30 ✓) |
| soc_major_group | "not_applicable" (p. 31 ✓) |
| task_structure | "closed" (p. 28 ✓) |
| task_embodiment | "remote" (p. 16 ✓) |
| task_notes | "AI-only context ensembling effect." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Single context snapshot" |
| is_baseline | true |
| control_type | "other_ai" (p. 30 ✓) |
| sample_population | "questions associated with 395 distinct events" (p. 31 ✓) |
| sample_population_type | "other" [proposed: prediction market questions] (p. 23 ✓) |
| sample_expertise | "not_applicable" (p. 23 ✓) |
| sample_representativeness | "non_representative_sample" (p. 31 ✓) |
| countries | ["online, unspecified"] (p. 23 ✓) |
| n_arm | 1082 (p. 31 ✓) |
| arm_description | "Prompting with a single context snapshot" (p. 30 ✓) |
| arm_notes | null |
| ai_model | "GPT-5" (p. 30 ✓) |
| ai_role | "ai_only" (p. 16 ✓) |
| is_agentic | false (p. 35 ✗) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Ensemble of context snapshots" |
| is_baseline | false |
| control_type | null (p. 30 ✓) |
| sample_population | "questions associated with 395 distinct events" (p. 31 ✓) |
| sample_population_type | "other" [proposed: prediction market questions] (p. 23 ✓) |
| sample_expertise | "not_applicable" (p. 23 ✓) |
| sample_representativeness | "non_representative_sample" (p. 31 ✓) |
| countries | ["online, unspecified"] (p. 23 ✓) |
| n_arm | 1082 (p. 31 ✓) |
| arm_description | "Prompting with an ensemble of exactly three context snapshots" (p. 30 ✓) |
| arm_notes | null |
| ai_model | "GPT-5" (p. 30 ✓) |
| ai_role | "ai_only" (p. 16 ✓) |
| is_agentic | false (p. 35 ✗) |
| ai_measure | "experimental_access" (p. 30 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Writing a short romance story" |
| task_label | "writing" (p. 42 ✓) |
| soc_major_group | "27" (p. 42 ✓) |
| task_structure | "open_ended" (p. 49 ✓) |
| task_embodiment | "remote" (p. 46 ✓) |
| task_notes | "Participants completed 3 conditions within-subject and were assigned 1 of 3 AI models between-subject." |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Writing" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 47 ✓) |
| sample_population | "Participants recruited through Prolific" (p. 46 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 46 ✓) |
| sample_expertise | "novice" (p. 46 ✓) |
| sample_representativeness | "non_representative_sample" (p. 55 ✓) |
| countries | ["United States", "United Kingdom"] (p. 46 ✓) |
| n_arm | 367 (p. 55 ✓) |
| arm_description | "Writing a short romance story from scratch" (p. 47 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 47 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Revision (GPT-2)" |
| is_baseline | false |
| control_type | null (p. 47 ✓) |
| sample_population | "Participants recruited through Prolific" (p. 46 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 46 ✓) |
| sample_expertise | "novice" (p. 46 ✓) |
| sample_representativeness | "non_representative_sample" (p. 55 ✓) |
| countries | ["United States", "United Kingdom"] (p. 46 ✓) |
| n_arm | 125 (p. 57 ✓) |
| arm_description | "Revising a GPT-2 generated story draft" (p. 47 ✓) |
| arm_notes | null |
| ai_model | "GPT-2" (p. 48 ✓) |
| ai_role | "human_review" (p. 47 ✓) |
| is_agentic | false (p. 48 ✓) |
| ai_measure | "experimental_access" (p. 47 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Selection (GPT-2)" |
| is_baseline | false |
| control_type | null (p. 47 ✓) |
| sample_population | "Participants recruited through Prolific" (p. 46 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 46 ✓) |
| sample_expertise | "novice" (p. 46 ✓) |
| sample_representativeness | "non_representative_sample" (p. 55 ✓) |
| countries | ["United States", "United Kingdom"] (p. 46 ✓) |
| n_arm | 125 (p. 57 ✓) |
| arm_description | "Selecting a GPT-2 generated story draft" (p. 47 ✓) |
| arm_notes | null |
| ai_model | "GPT-2" (p. 48 ✓) |
| ai_role | "human_review" (p. 47 ✓) |
| is_agentic | false (p. 48 ✓) |
| ai_measure | "experimental_access" (p. 47 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Computer (GPT-2)" |
| is_baseline | false |
| control_type | null (p. 47 ✓) |
| sample_population | "GPT-2 model runs" (p. 48 ✓) |
| sample_population_type | "not_applicable" (p. 50 ✓) |
| sample_expertise | "not_applicable" (p. 50 ✓) |
| sample_representativeness | "non_representative_sample" (p. 48 ✓) |
| countries | ["online, unspecified"] (p. 47 ✓) |
| n_arm | 20 (p. 48 ✓) |
| arm_description | "GPT-2 generating stories independently" (p. 47 ✓) |
| arm_notes | null |
| ai_model | "GPT-2" (p. 48 ✓) |
| ai_role | "ai_only" (p. 47 ✓) |
| is_agentic | false (p. 48 ✓) |
| ai_measure | "experimental_access" (p. 47 ✓) |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "Revision (GPT-3)" |
| is_baseline | false |
| control_type | null (p. 47 ✓) |
| sample_population | "Participants recruited through Prolific" (p. 46 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 46 ✓) |
| sample_expertise | "novice" (p. 46 ✓) |
| sample_representativeness | "non_representative_sample" (p. 55 ✓) |
| countries | ["United States", "United Kingdom"] (p. 46 ✓) |
| n_arm | 126 (p. 57 ✓) |
| arm_description | "Revising a GPT-3 generated story draft" (p. 47 ✓) |
| arm_notes | null |
| ai_model | "GPT-3" (p. 48 ✓) |
| ai_role | "human_review" (p. 47 ✓) |
| is_agentic | false (p. 48 ✓) |
| ai_measure | "experimental_access" (p. 47 ✓) |

**Arm T9**

| field | value |
|---|---|
| arm_id | "T9" |
| arm_label | "Selection (GPT-3)" |
| is_baseline | false |
| control_type | null (p. 47 ✓) |
| sample_population | "Participants recruited through Prolific" (p. 46 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 46 ✓) |
| sample_expertise | "novice" (p. 46 ✓) |
| sample_representativeness | "non_representative_sample" (p. 55 ✓) |
| countries | ["United States", "United Kingdom"] (p. 46 ✓) |
| n_arm | 126 (p. 57 ✓) |
| arm_description | "Selecting a GPT-3 generated story draft" (p. 47 ✓) |
| arm_notes | null |
| ai_model | "GPT-3" (p. 48 ✓) |
| ai_role | "human_review" (p. 47 ✓) |
| is_agentic | false (p. 48 ✓) |
| ai_measure | "experimental_access" (p. 47 ✓) |

**Arm T10**

| field | value |
|---|---|
| arm_id | "T10" |
| arm_label | "Computer (GPT-3)" |
| is_baseline | false |
| control_type | null (p. 47 ✓) |
| sample_population | "GPT-3 model runs" (p. 48 ✓) |
| sample_population_type | "not_applicable" (p. 50 ✓) |
| sample_expertise | "not_applicable" (p. 50 ✓) |
| sample_representativeness | "non_representative_sample" (p. 48 ✓) |
| countries | ["online, unspecified"] (p. 47 ✓) |
| n_arm | 20 (p. 48 ✓) |
| arm_description | "GPT-3 generating stories independently" (p. 47 ✓) |
| arm_notes | null |
| ai_model | "GPT-3" (p. 48 ✓) |
| ai_role | "ai_only" (p. 47 ✓) |
| is_agentic | false (p. 48 ✓) |
| ai_measure | "experimental_access" (p. 47 ✓) |

**Arm T11**

| field | value |
|---|---|
| arm_id | "T11" |
| arm_label | "Revision (GPT-4)" |
| is_baseline | false |
| control_type | null (p. 47 ✓) |
| sample_population | "Participants recruited through Prolific" (p. 46 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 46 ✓) |
| sample_expertise | "novice" (p. 46 ✓) |
| sample_representativeness | "non_representative_sample" (p. 55 ✓) |
| countries | ["United States", "United Kingdom"] (p. 46 ✓) |
| n_arm | 116 (p. 57 ✓) |
| arm_description | "Revising a GPT-4 generated story draft" (p. 47 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 48 ✓) |
| ai_role | "human_review" (p. 47 ✓) |
| is_agentic | false (p. 48 ✓) |
| ai_measure | "experimental_access" (p. 47 ✓) |

**Arm T12**

| field | value |
|---|---|
| arm_id | "T12" |
| arm_label | "Selection (GPT-4)" |
| is_baseline | false |
| control_type | null (p. 47 ✓) |
| sample_population | "Participants recruited through Prolific" (p. 46 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 46 ✓) |
| sample_expertise | "novice" (p. 46 ✓) |
| sample_representativeness | "non_representative_sample" (p. 55 ✓) |
| countries | ["United States", "United Kingdom"] (p. 46 ✓) |
| n_arm | 116 (p. 57 ✓) |
| arm_description | "Selecting a GPT-4 generated story draft" (p. 47 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 48 ✓) |
| ai_role | "human_review" (p. 47 ✓) |
| is_agentic | false (p. 48 ✓) |
| ai_measure | "experimental_access" (p. 47 ✓) |

**Arm T13**

| field | value |
|---|---|
| arm_id | "T13" |
| arm_label | "Computer (GPT-4)" |
| is_baseline | false |
| control_type | null (p. 47 ✓) |
| sample_population | "GPT-4 model runs" (p. 48 ✓) |
| sample_population_type | "not_applicable" (p. 50 ✓) |
| sample_expertise | "not_applicable" (p. 50 ✓) |
| sample_representativeness | "non_representative_sample" (p. 48 ✓) |
| countries | ["online, unspecified"] (p. 47 ✓) |
| n_arm | 20 (p. 48 ✓) |
| arm_description | "GPT-4 generating stories independently" (p. 47 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 48 ✓) |
| ai_role | "ai_only" (p. 47 ✓) |
| is_agentic | false (p. 48 ✓) |
| ai_measure | "experimental_access" (p. 47 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Stack Overflow Participation" |
| task_label | "programming" (p. 69 ✓) |
| soc_major_group | "15" (p. 69 ✓) |
| task_structure | "open_ended" (p. 69 ✓) |
| task_embodiment | "remote" (p. 69 ✓) |
| task_notes | "Observational study of Stack Overflow engagement before and after ChatGPT release." |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Pre-ChatGPT" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 70 ✓) |
| sample_population | "question askers and answer contributors" (p. 70 ✓) |
| sample_population_type | "other" [proposed: Stack Overflow contributors] (p. 70 ✓) |
| sample_expertise | "mixed" (p. 72 ✓) |
| sample_representativeness | "non_representative_sample" (p. 70 ✓) |
| countries | ["online, unspecified"] (p. 69 ✓) |
| n_arm | 394295 (p. 76 ✓) |
| arm_description | "Pre-ChatGPT baseline" (p. 70 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 81 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T14**

| field | value |
|---|---|
| arm_id | "T14" |
| arm_label | "Post-ChatGPT" |
| is_baseline | false |
| control_type | null (p. 81 ✓) |
| sample_population | "question askers and answer contributors" (p. 70 ✓) |
| sample_population_type | "other" [proposed: Stack Overflow contributors] (p. 70 ✓) |
| sample_expertise | "mixed" (p. 72 ✓) |
| sample_representativeness | "non_representative_sample" (p. 70 ✓) |
| countries | ["online, unspecified"] (p. 69 ✓) |
| n_arm | 394295 (p. 76 ✓) |
| arm_description | "Post-ChatGPT period" (p. 81 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 81 ✓) |
| ai_role | "open_ended_assistance" (p. 92 ✓) |
| is_agentic | false (p. 92 ✓) |
| ai_measure | "adoption" (p. 81 ✓) |

## The assembled record and its checks

4 task(s), 20 arm(s), 188 result row(s) (86 reference-arm rows, 188 marked main). Quotes found: 561/570.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Brier score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1.4, col Coefficient, row Model |
| T1 | T1 | C | Brier score | full sample |  | main | ✓ |  |  |  | -0.016*** | 0.003 | <.001 | Table 1.4, col Coefficient, row Model |
| T1 | C2 |  | Brier score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1.4, col Coefficient, row Strategy |
| T1 | T2 | C2 | Brier score | full sample |  | main | ✓ |  |  |  | 0.018*** | 0.003 | <.001 | Table 1.4, col Coefficient, row Strategy |
| T1 | C3 |  | Brier score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1.4, col Coefficient, row Context |
| T1 | T3 | C3 | Brier score | full sample |  | main | ✓ |  |  |  | 0.019*** | 0.002 | <.001 | Table 1.4, col Coefficient, row Context |
| T1 | C2 |  | Brier score | GPT-5 vs GPT-4o |  | reference | ✓ |  |  |  |  |  |  | Table 1.4, col Coefficient, row Model×Strategy |
| T1 | T2 | C2 | Brier score | GPT-5 vs GPT-4o |  | main | ✓ |  |  |  | -0.016*** | 0.004 | <.001 | Table 1.4, col Coefficient, row Model×Strategy |
| T1 | T2 |  | Brier score | GPT-4o |  | reference | ✓ |  |  |  |  |  |  | Table 1.5, col Estimate, row GPT-4o |
| T1 | C2 | T2 | Brier score | GPT-4o |  | main | ✓ |  |  |  | −0.018 | 0.003 | < .001 | Table 1.5, col Estimate, row GPT-4o |
| T1 | T2 |  | Brier score | GPT-5 |  | reference | ✓ |  |  |  |  |  |  | Table 1.5, col Estimate, row GPT-5 |
| T1 | C2 | T2 | Brier score | GPT-5 |  | main | ✓ |  |  |  | −0.003 | 0.003 | .422 | Table 1.5, col Estimate, row GPT-5 |
| T2 | C4 |  | Brier score | full sample |  | reference | ✓ |  | 0.186 |  |  |  |  | text |
| T2 | T4 | C4 | Brier score | full sample |  | main | ✓ |  | 0.188 |  |  |  |  | text |
| T2 | C4 |  | Brier score | Sports domain |  | reference | ✓ |  | 0.196 |  |  |  |  | text |
| T2 | T4 | C4 | Brier score | Sports domain |  | main | ✓ |  | 0.195 |  |  |  |  | text |
| T2 | C4 |  | Brier score | Politics domain |  | reference | ✓ |  | 0.098 |  |  |  |  | text |
| T2 | T4 | C4 | Brier score | Politics domain |  | main | ✓ |  | 0.078 |  |  |  |  | text |
| T2 | C4 |  | Brier score | Economics domain |  | reference | ✓ |  | 0.11 |  |  |  |  | text |
| T2 | T4 | C4 | Brier score | Economics domain |  | main | ✓ |  | 0.095 |  |  |  |  | text |
| T2 | C4 |  | Brier score | Entertainment domain |  | reference | ✓ |  | 0.208 |  |  |  |  | text |
| T2 | T4 | C4 | Brier score | Entertainment domain |  | main | ✓ |  | 0.222 |  |  |  |  | text |
| T2 | C4 |  | Brier score | Other domains |  | reference | ✓ |  | 0.238 |  |  |  |  | text |
| T2 | T4 | C4 | Brier score | Other domains |  | main | ✓ |  | 0.205 |  |  |  |  | text |
| T3 | C5 |  | Completion time | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2.4, col GPT-2 T, row Revision |
| T3 | T5 | C5 | Completion time | full sample |  | main | ✓ |  |  |  | −0.20** | 0.06 |  | Table 2.4, col GPT-2 T, row Revision |
| T3 | T6 | C5 | Completion time | full sample |  | main | ✓ |  |  |  | −0.83*** | 0.06 |  | Table 2.4, col GPT-2 T, row Selection |
| T3 | T7 | C5 | Completion time | full sample |  | main | ✓ |  |  |  | −3.10*** | 0.34 |  | Table 2.4, col GPT-2 T, row Computer |
| T3 | C5 |  | Story quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2.4, col GPT-2 Q, row Revision |
| T3 | T5 | C5 | Story quality | full sample |  | main | ✓ |  |  |  | −27.08*** | 3.1 |  | Table 2.4, col GPT-2 Q, row Revision |
| T3 | T6 | C5 | Story quality | full sample |  | main | ✓ |  |  |  | −57.88*** | 3.1 |  | Table 2.4, col GPT-2 Q, row Selection |
| T3 | T7 | C5 | Story quality | full sample |  | main | ✓ |  |  |  | −57.88*** | 12.3 |  | Table 2.4, col GPT-2 Q, row Computer |
| T3 | T8 | C5 | Completion time | full sample |  | main | ✓ |  |  |  | −0.35*** | 0.07 |  | Table 2.4, col GPT-3 T, row Revision |
| T3 | T9 | C5 | Completion time | full sample |  | main | ✓ |  |  |  | −1.11*** | 0.07 |  | Table 2.4, col GPT-3 T, row Selection |
| T3 | T10 | C5 | Completion time | full sample |  | main | ✓ |  |  |  | −5.74*** | 0.26 |  | Table 2.4, col GPT-3 T, row Computer |
| T3 | T8 | C5 | Story quality | full sample |  | main | ✓ |  |  |  | −10.24* | 4.18 |  | Table 2.4, col GPT-3 Q, row Revision |
| T3 | T9 | C5 | Story quality | full sample |  | main | ✓ |  |  |  | 4.80 | 4.18 |  | Table 2.4, col GPT-3 Q, row Selection |
| T3 | T10 | C5 | Story quality | full sample |  | main | ✓ |  |  |  | −45.13* | 12.04 |  | Table 2.4, col GPT-3 Q, row Computer |
| T3 | T11 | C5 | Completion time | full sample |  | main | ✓ |  |  |  | −0.76*** | 0.08 |  | Table 2.4, col GPT-4 T, row Revision |
| T3 | T12 | C5 | Completion time | full sample |  | main | ✓ |  |  |  | −1.60*** | 0.08 |  | Table 2.4, col GPT-4 T, row Selection |
| T3 | T13 | C5 | Completion time | full sample |  | main | ✓ |  |  |  | −3.98*** | 0.26 |  | Table 2.4, col GPT-4 T, row Computer |
| T3 | T11 | C5 | Story quality | full sample |  | main | ✓ |  |  |  | 30.65*** | 2.02 |  | Table 2.4, col GPT-4 Q, row Revision |
| T3 | T12 | C5 | Story quality | full sample |  | main | ✓ |  |  |  | 31.81*** | 2.02 |  | Table 2.4, col GPT-4 Q, row Selection |
| T3 | T13 | C5 | Story quality | full sample |  | main | ✓ |  |  |  | 31.81** | 3.72 |  | Table 2.4, col GPT-4 Q, row Computer |
| T4 | C6 |  | Average monthly questions | matched reference group for Disciplined Users |  | reference | ✓ |  |  |  |  |  |  | Table 3.5, col β1 Estimate, row Disciplined Users |
| T4 | T14 | C6 | Average monthly questions | matched reference group for Disciplined Users |  | main | ✓ |  |  |  | −1.191*** |  |  | Table 3.5, col β1 Estimate, row Disciplined Users |
| T4 | C6 |  | Average monthly questions | Disciplined Users vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.5, col β2 Estimate, row Disciplined Users |
| T4 | T14 | C6 | Average monthly questions | Disciplined Users vs matched reference group |  | main | ✓ |  |  |  | −0.083 |  | 0.3 | Table 3.5, col β2 Estimate, row Disciplined Users |
| T4 | C6 |  | Average monthly questions | matched reference group for Steadfast Contributors |  | reference | ✓ |  |  |  |  |  |  | Table 3.5, col β1 Estimate, row Steadfast Contributors |
| T4 | T14 | C6 | Average monthly questions | matched reference group for Steadfast Contributors |  | main | ✓ |  |  |  | −1.238*** |  |  | Table 3.5, col β1 Estimate, row Steadfast Contributors |
| T4 | C6 |  | Average monthly questions | Steadfast Contributors vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.5, col β2 Estimate, row Steadfast Contributors |
| T4 | T14 | C6 | Average monthly questions | Steadfast Contributors vs matched reference group |  | main | ✓ |  |  |  | 0.168*** |  | <0.001 | Table 3.5, col β2 Estimate, row Steadfast Contributors |
| T4 | C6 |  | Average monthly questions | matched reference group for Solution Seekers |  | reference | ✓ |  |  |  |  |  |  | Table 3.5, col β1 Estimate, row Solution Seekers |
| T4 | T14 | C6 | Average monthly questions | matched reference group for Solution Seekers |  | main | ✓ |  |  |  | −1.224*** |  |  | Table 3.5, col β1 Estimate, row Solution Seekers |
| T4 | C6 |  | Average monthly questions | Solution Seekers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.5, col β2 Estimate, row Solution Seekers |
| T4 | T14 | C6 | Average monthly questions | Solution Seekers vs matched reference group |  | main | ✓ |  |  |  | −0.105*** |  | <0.001 | Table 3.5, col β2 Estimate, row Solution Seekers |
| T4 | C6 |  | Average monthly questions | matched reference group for Thread Revivers |  | reference | ✓ |  |  |  |  |  |  | Table 3.5, col β1 Estimate, row Thread Revivers |
| T4 | T14 | C6 | Average monthly questions | matched reference group for Thread Revivers |  | main | ✓ |  |  |  | −1.151*** |  |  | Table 3.5, col β1 Estimate, row Thread Revivers |
| T4 | C6 |  | Average monthly questions | Thread Revivers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.5, col β2 Estimate, row Thread Revivers |
| T4 | T14 | C6 | Average monthly questions | Thread Revivers vs matched reference group |  | main | ✓ |  |  |  | −0.056*** |  | <0.001 | Table 3.5, col β2 Estimate, row Thread Revivers |
| T4 | C6 |  | Average monthly questions | matched reference group for Low-Feedback Answerers |  | reference | ✓ |  |  |  |  |  |  | Table 3.5, col β1 Estimate, row Low-Feedback Answerers |
| T4 | T14 | C6 | Average monthly questions | matched reference group for Low-Feedback Answerers |  | main | ✓ |  |  |  | −1.149*** |  |  | Table 3.5, col β1 Estimate, row Low-Feedback Answerers |
| T4 | C6 |  | Average monthly questions | Low-Feedback Answerers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.5, col β2 Estimate, row Low-Feedback Answerers |
| T4 | T14 | C6 | Average monthly questions | Low-Feedback Answerers vs matched reference group |  | main | ✓ |  |  |  | −0.057 |  | 0.227 | Table 3.5, col β2 Estimate, row Low-Feedback Answerers |
| T4 | C6 |  | Average monthly questions | matched reference group for Post Retractors |  | reference | ✓ |  |  |  |  |  |  | Table 3.5, col β1 Estimate, row Post Retractors |
| T4 | T14 | C6 | Average monthly questions | matched reference group for Post Retractors |  | main | ✓ |  |  |  | −1.174*** |  |  | Table 3.5, col β1 Estimate, row Post Retractors |
| T4 | C6 |  | Average monthly questions | Post Retractors vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.5, col β2 Estimate, row Post Retractors |
| T4 | T14 | C6 | Average monthly questions | Post Retractors vs matched reference group |  | main | ✓ |  |  |  | −0.591*** |  | <0.001 | Table 3.5, col β2 Estimate, row Post Retractors |
| T4 | C6 |  | Average monthly questions | matched reference group for Viral Askers |  | reference | ✓ |  |  |  |  |  |  | Table 3.5, col β1 Estimate, row Viral Askers |
| T4 | T14 | C6 | Average monthly questions | matched reference group for Viral Askers |  | main | ✓ |  |  |  | −1.339*** |  |  | Table 3.5, col β1 Estimate, row Viral Askers |
| T4 | C6 |  | Average monthly questions | Viral Askers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.5, col β2 Estimate, row Viral Askers |
| T4 | T14 | C6 | Average monthly questions | Viral Askers vs matched reference group |  | main | ✓ |  |  |  | 0.245*** |  | <0.001 | Table 3.5, col β2 Estimate, row Viral Askers |
| T4 | C6 |  | Average monthly questions | matched reference group for Expert Answerers |  | reference | ✓ |  |  |  |  |  |  | Table 3.5, col β1 Estimate, row Expert Answerers |
| T4 | T14 | C6 | Average monthly questions | matched reference group for Expert Answerers |  | main | ✓ |  |  |  | −1.135*** |  |  | Table 3.5, col β1 Estimate, row Expert Answerers |
| T4 | C6 |  | Average monthly questions | Expert Answerers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.5, col β2 Estimate, row Expert Answerers |
| T4 | T14 | C6 | Average monthly questions | Expert Answerers vs matched reference group |  | main | ✓ |  |  |  | 0.105 |  | 0.227 | Table 3.5, col β2 Estimate, row Expert Answerers |
| T4 | C6 |  | Average monthly questions | matched reference group for Peak Performers |  | reference | ✓ |  |  |  |  |  |  | Table 3.5, col β1 Estimate, row Peak Performers |
| T4 | T14 | C6 | Average monthly questions | matched reference group for Peak Performers |  | main | ✓ |  |  |  | −1.455*** |  |  | Table 3.5, col β1 Estimate, row Peak Performers |
| T4 | C6 |  | Average monthly questions | Peak Performers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.5, col β2 Estimate, row Peak Performers |
| T4 | T14 | C6 | Average monthly questions | Peak Performers vs matched reference group |  | main | ✓ |  |  |  | −0.257 |  | 0.145 | Table 3.5, col β2 Estimate, row Peak Performers |
| T4 | C6 |  | Average question length | matched reference group for Disciplined Users |  | reference | ✓ |  |  |  |  |  |  | Table 3.6, col β1 Estimate, row Disciplined Users |
| T4 | T14 | C6 | Average question length | matched reference group for Disciplined Users |  | main | ✓ |  |  |  | 0.115*** |  |  | Table 3.6, col β1 Estimate, row Disciplined Users |
| T4 | C6 |  | Average question length | Disciplined Users vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.6, col β2 Estimate, row Disciplined Users |
| T4 | T14 | C6 | Average question length | Disciplined Users vs matched reference group |  | main | ✓ |  |  |  | −0.043 |  | 0.426 | Table 3.6, col β2 Estimate, row Disciplined Users |
| T4 | C6 |  | Average question length | matched reference group for Steadfast Contributors |  | reference | ✓ |  |  |  |  |  |  | Table 3.6, col β1 Estimate, row Steadfast Contributors |
| T4 | T14 | C6 | Average question length | matched reference group for Steadfast Contributors |  | main | ✓ |  |  |  | 0.128*** |  |  | Table 3.6, col β1 Estimate, row Steadfast Contributors |
| T4 | C6 |  | Average question length | Steadfast Contributors vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.6, col β2 Estimate, row Steadfast Contributors |
| T4 | T14 | C6 | Average question length | Steadfast Contributors vs matched reference group |  | main | ✓ |  |  |  | −0.030 |  | 0.082 | Table 3.6, col β2 Estimate, row Steadfast Contributors |
| T4 | C6 |  | Average question length | matched reference group for Solution Seekers |  | reference | ✓ |  |  |  |  |  |  | Table 3.6, col β1 Estimate, row Solution Seekers |
| T4 | T14 | C6 | Average question length | matched reference group for Solution Seekers |  | main | ✓ |  |  |  | 0.084*** |  |  | Table 3.6, col β1 Estimate, row Solution Seekers |
| T4 | C6 |  | Average question length | Solution Seekers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.6, col β2 Estimate, row Solution Seekers |
| T4 | T14 | C6 | Average question length | Solution Seekers vs matched reference group |  | main | ✓ |  |  |  | −0.006 |  | 0.587 | Table 3.6, col β2 Estimate, row Solution Seekers |
| T4 | C6 |  | Average question length | matched reference group for Thread Revivers |  | reference | ✓ |  |  |  |  |  |  | Table 3.6, col β1 Estimate, row Thread Revivers |
| T4 | T14 | C6 | Average question length | matched reference group for Thread Revivers |  | main | ✓ |  |  |  | 0.123*** |  |  | Table 3.6, col β1 Estimate, row Thread Revivers |
| T4 | C6 |  | Average question length | Thread Revivers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.6, col β2 Estimate, row Thread Revivers |
| T4 | T14 | C6 | Average question length | Thread Revivers vs matched reference group |  | main | ✓ |  |  |  | −0.025 |  | 0.063 | Table 3.6, col β2 Estimate, row Thread Revivers |
| T4 | C6 |  | Average question length | matched reference group for Low-Feedback Answerers |  | reference | ✓ |  |  |  |  |  |  | Table 3.6, col β1 Estimate, row Low-Feedback Answerers |
| T4 | T14 | C6 | Average question length | matched reference group for Low-Feedback Answerers |  | main | ✓ |  |  |  | 0.071*** |  |  | Table 3.6, col β1 Estimate, row Low-Feedback Answerers |
| T4 | C6 |  | Average question length | Low-Feedback Answerers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.6, col β2 Estimate, row Low-Feedback Answerers |
| T4 | T14 | C6 | Average question length | Low-Feedback Answerers vs matched reference group |  | main | ✓ |  |  |  | 0.040 |  | 0.3 | Table 3.6, col β2 Estimate, row Low-Feedback Answerers |
| T4 | C6 |  | Average question length | matched reference group for Post Retractors |  | reference | ✓ |  |  |  |  |  |  | Table 3.6, col β1 Estimate, row Post Retractors |
| T4 | T14 | C6 | Average question length | matched reference group for Post Retractors |  | main | ✓ |  |  |  | 0.118*** |  |  | Table 3.6, col β1 Estimate, row Post Retractors |
| T4 | C6 |  | Average question length | Post Retractors vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.6, col β2 Estimate, row Post Retractors |
| T4 | T14 | C6 | Average question length | Post Retractors vs matched reference group |  | main | ✓ |  |  |  | 0.074*** |  | <0.001 | Table 3.6, col β2 Estimate, row Post Retractors |
| T4 | C6 |  | Average question length | matched reference group for Viral Askers |  | reference | ✓ |  |  |  |  |  |  | Table 3.6, col β1 Estimate, row Viral Askers |
| T4 | T14 | C6 | Average question length | matched reference group for Viral Askers |  | main | ✓ |  |  |  | 0.123*** |  |  | Table 3.6, col β1 Estimate, row Viral Askers |
| T4 | C6 |  | Average question length | Viral Askers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.6, col β2 Estimate, row Viral Askers |
| T4 | T14 | C6 | Average question length | Viral Askers vs matched reference group |  | main | ✓ |  |  |  | −0.011 |  | 0.234 | Table 3.6, col β2 Estimate, row Viral Askers |
| T4 | C6 |  | Average question length | matched reference group for Expert Answerers |  | reference | ✓ |  |  |  |  |  |  | Table 3.6, col β1 Estimate, row Expert Answerers |
| T4 | T14 | C6 | Average question length | matched reference group for Expert Answerers |  | main | ✓ |  |  |  | 0.114* |  |  | Table 3.6, col β1 Estimate, row Expert Answerers |
| T4 | C6 |  | Average question length | Expert Answerers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.6, col β2 Estimate, row Expert Answerers |
| T4 | T14 | C6 | Average question length | Expert Answerers vs matched reference group |  | main | ✓ |  |  |  | −0.038 |  | 0.587 | Table 3.6, col β2 Estimate, row Expert Answerers |
| T4 | C6 |  | Average question length | matched reference group for Peak Performers |  | reference | ✓ |  |  |  |  |  |  | Table 3.6, col β1 Estimate, row Peak Performers |
| T4 | T14 | C6 | Average question length | matched reference group for Peak Performers |  | main | ✓ |  |  |  | −0.002 |  |  | Table 3.6, col β1 Estimate, row Peak Performers |
| T4 | C6 |  | Average question length | Peak Performers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.6, col β2 Estimate, row Peak Performers |
| T4 | T14 | C6 | Average question length | Peak Performers vs matched reference group |  | main | ✓ |  |  |  | 0.101 |  | 0.426 | Table 3.6, col β2 Estimate, row Peak Performers |
| T4 | C6 |  | Average monthly answers | matched reference group for Disciplined Users |  | reference | ✓ |  |  |  |  |  |  | Table 3.7, col β1 Estimate, row Disciplined Users |
| T4 | T14 | C6 | Average monthly answers | matched reference group for Disciplined Users |  | main | ✓ |  |  |  | −1.083*** |  |  | Table 3.7, col β1 Estimate, row Disciplined Users |
| T4 | C6 |  | Average monthly answers | Disciplined Users vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.7, col β2 Estimate, row Disciplined Users |
| T4 | T14 | C6 | Average monthly answers | Disciplined Users vs matched reference group |  | main | ✓ |  |  |  | 0.269* |  | 0.021 | Table 3.7, col β2 Estimate, row Disciplined Users |
| T4 | C6 |  | Average monthly answers | matched reference group for Steadfast Contributors |  | reference | ✓ |  |  |  |  |  |  | Table 3.7, col β1 Estimate, row Steadfast Contributors |
| T4 | T14 | C6 | Average monthly answers | matched reference group for Steadfast Contributors |  | main | ✓ |  |  |  | −1.278*** |  |  | Table 3.7, col β1 Estimate, row Steadfast Contributors |
| T4 | C6 |  | Average monthly answers | Steadfast Contributors vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.7, col β2 Estimate, row Steadfast Contributors |
| T4 | T14 | C6 | Average monthly answers | Steadfast Contributors vs matched reference group |  | main | ✓ |  |  |  | 0.218*** |  | <0.001 | Table 3.7, col β2 Estimate, row Steadfast Contributors |
| T4 | C6 |  | Average monthly answers | matched reference group for Solution Seekers |  | reference | ✓ |  |  |  |  |  |  | Table 3.7, col β1 Estimate, row Solution Seekers |
| T4 | T14 | C6 | Average monthly answers | matched reference group for Solution Seekers |  | main | ✓ |  |  |  | −1.207*** |  |  | Table 3.7, col β1 Estimate, row Solution Seekers |
| T4 | C6 |  | Average monthly answers | Solution Seekers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.7, col β2 Estimate, row Solution Seekers |
| T4 | T14 | C6 | Average monthly answers | Solution Seekers vs matched reference group |  | main | ✓ |  |  |  | −0.181* |  | 0.021 | Table 3.7, col β2 Estimate, row Solution Seekers |
| T4 | C6 |  | Average monthly answers | matched reference group for Thread Revivers |  | reference | ✓ |  |  |  |  |  |  | Table 3.7, col β1 Estimate, row Thread Revivers |
| T4 | T14 | C6 | Average monthly answers | matched reference group for Thread Revivers |  | main | ✓ |  |  |  | −1.061*** |  |  | Table 3.7, col β1 Estimate, row Thread Revivers |
| T4 | C6 |  | Average monthly answers | Thread Revivers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.7, col β2 Estimate, row Thread Revivers |
| T4 | T14 | C6 | Average monthly answers | Thread Revivers vs matched reference group |  | main | ✓ |  |  |  | −0.129*** |  | <0.001 | Table 3.7, col β2 Estimate, row Thread Revivers |
| T4 | C6 |  | Average monthly answers | matched reference group for Low-Feedback Answerers |  | reference | ✓ |  |  |  |  |  |  | Table 3.7, col β1 Estimate, row Low-Feedback Answerers |
| T4 | T14 | C6 | Average monthly answers | matched reference group for Low-Feedback Answerers |  | main | ✓ |  |  |  | −1.257*** |  |  | Table 3.7, col β1 Estimate, row Low-Feedback Answerers |
| T4 | C6 |  | Average monthly answers | Low-Feedback Answerers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.7, col β2 Estimate, row Low-Feedback Answerers |
| T4 | T14 | C6 | Average monthly answers | Low-Feedback Answerers vs matched reference group |  | main | ✓ |  |  |  | −0.151* |  | 0.03 | Table 3.7, col β2 Estimate, row Low-Feedback Answerers |
| T4 | C6 |  | Average monthly answers | matched reference group for Post Retractors |  | reference | ✓ |  |  |  |  |  |  | Table 3.7, col β1 Estimate, row Post Retractors |
| T4 | T14 | C6 | Average monthly answers | matched reference group for Post Retractors |  | main | ✓ |  |  |  | −1.176*** |  |  | Table 3.7, col β1 Estimate, row Post Retractors |
| T4 | C6 |  | Average monthly answers | Post Retractors vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.7, col β2 Estimate, row Post Retractors |
| T4 | T14 | C6 | Average monthly answers | Post Retractors vs matched reference group |  | main | ✓ |  |  |  | −0.442*** |  | <0.001 | Table 3.7, col β2 Estimate, row Post Retractors |
| T4 | C6 |  | Average monthly answers | matched reference group for Viral Askers |  | reference | ✓ |  |  |  |  |  |  | Table 3.7, col β1 Estimate, row Viral Askers |
| T4 | T14 | C6 | Average monthly answers | matched reference group for Viral Askers |  | main | ✓ |  |  |  | −1.009*** |  |  | Table 3.7, col β1 Estimate, row Viral Askers |
| T4 | C6 |  | Average monthly answers | Viral Askers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.7, col β2 Estimate, row Viral Askers |
| T4 | T14 | C6 | Average monthly answers | Viral Askers vs matched reference group |  | main | ✓ |  |  |  | −0.140*** |  | <0.001 | Table 3.7, col β2 Estimate, row Viral Askers |
| T4 | C6 |  | Average monthly answers | matched reference group for Expert Answerers |  | reference | ✓ |  |  |  |  |  |  | Table 3.7, col β1 Estimate, row Expert Answerers |
| T4 | T14 | C6 | Average monthly answers | matched reference group for Expert Answerers |  | main | ✓ |  |  |  | −1.094*** |  |  | Table 3.7, col β1 Estimate, row Expert Answerers |
| T4 | C6 |  | Average monthly answers | Expert Answerers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.7, col β2 Estimate, row Expert Answerers |
| T4 | T14 | C6 | Average monthly answers | Expert Answerers vs matched reference group |  | main | ✓ |  |  |  | 0.289* |  | 0.016 | Table 3.7, col β2 Estimate, row Expert Answerers |
| T4 | C6 |  | Average monthly answers | matched reference group for Peak Performers |  | reference | ✓ |  |  |  |  |  |  | Table 3.7, col β1 Estimate, row Peak Performers |
| T4 | T14 | C6 | Average monthly answers | matched reference group for Peak Performers |  | main | ✓ |  |  |  | −1.688*** |  |  | Table 3.7, col β1 Estimate, row Peak Performers |
| T4 | C6 |  | Average monthly answers | Peak Performers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.7, col β2 Estimate, row Peak Performers |
| T4 | T14 | C6 | Average monthly answers | Peak Performers vs matched reference group |  | main | ✓ |  |  |  | 0.116 |  | 0.683 | Table 3.7, col β2 Estimate, row Peak Performers |
| T4 | C6 |  | Average answer length | matched reference group for Disciplined Users |  | reference | ✓ |  |  |  |  |  |  | Table 3.8, col β1 Estimate, row Disciplined Users |
| T4 | T14 | C6 | Average answer length | matched reference group for Disciplined Users |  | main | ✓ |  |  |  | 0.049** |  |  | Table 3.8, col β1 Estimate, row Disciplined Users |
| T4 | C6 |  | Average answer length | Disciplined Users vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.8, col β2 Estimate, row Disciplined Users |
| T4 | T14 | C6 | Average answer length | Disciplined Users vs matched reference group |  | main | ✓ |  |  |  | 0.028 |  | 0.447 | Table 3.8, col β2 Estimate, row Disciplined Users |
| T4 | C6 |  | Average answer length | matched reference group for Steadfast Contributors |  | reference | ✓ |  |  |  |  |  |  | Table 3.8, col β1 Estimate, row Steadfast Contributors |
| T4 | T14 | C6 | Average answer length | matched reference group for Steadfast Contributors |  | main | ✓ |  |  |  | 0.060*** |  |  | Table 3.8, col β1 Estimate, row Steadfast Contributors |
| T4 | C6 |  | Average answer length | Steadfast Contributors vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.8, col β2 Estimate, row Steadfast Contributors |
| T4 | T14 | C6 | Average answer length | Steadfast Contributors vs matched reference group |  | main | ✓ |  |  |  | 0.013 |  | 0.356 | Table 3.8, col β2 Estimate, row Steadfast Contributors |
| T4 | C6 |  | Average answer length | matched reference group for Solution Seekers |  | reference | ✓ |  |  |  |  |  |  | Table 3.8, col β1 Estimate, row Solution Seekers |
| T4 | T14 | C6 | Average answer length | matched reference group for Solution Seekers |  | main | ✓ |  |  |  | 0.039** |  |  | Table 3.8, col β1 Estimate, row Solution Seekers |
| T4 | C6 |  | Average answer length | Solution Seekers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.8, col β2 Estimate, row Solution Seekers |
| T4 | T14 | C6 | Average answer length | Solution Seekers vs matched reference group |  | main | ✓ |  |  |  | 0.022 |  | 0.447 | Table 3.8, col β2 Estimate, row Solution Seekers |
| T4 | C6 |  | Average answer length | matched reference group for Thread Revivers |  | reference | ✓ |  |  |  |  |  |  | Table 3.8, col β1 Estimate, row Thread Revivers |
| T4 | T14 | C6 | Average answer length | matched reference group for Thread Revivers |  | main | ✓ |  |  |  | 0.052*** |  |  | Table 3.8, col β1 Estimate, row Thread Revivers |
| T4 | C6 |  | Average answer length | Thread Revivers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.8, col β2 Estimate, row Thread Revivers |
| T4 | T14 | C6 | Average answer length | Thread Revivers vs matched reference group |  | main | ✓ |  |  |  | −0.018* |  | 0.028 | Table 3.8, col β2 Estimate, row Thread Revivers |
| T4 | C6 |  | Average answer length | matched reference group for Low-Feedback Answerers |  | reference | ✓ |  |  |  |  |  |  | Table 3.8, col β1 Estimate, row Low-Feedback Answerers |
| T4 | T14 | C6 | Average answer length | matched reference group for Low-Feedback Answerers |  | main | ✓ |  |  |  | 0.085*** |  |  | Table 3.8, col β1 Estimate, row Low-Feedback Answerers |
| T4 | C6 |  | Average answer length | Low-Feedback Answerers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.8, col β2 Estimate, row Low-Feedback Answerers |
| T4 | T14 | C6 | Average answer length | Low-Feedback Answerers vs matched reference group |  | main | ✓ |  |  |  | 0.012 |  | 0.55 | Table 3.8, col β2 Estimate, row Low-Feedback Answerers |
| T4 | C6 |  | Average answer length | matched reference group for Post Retractors |  | reference | ✓ |  |  |  |  |  |  | Table 3.8, col β1 Estimate, row Post Retractors |
| T4 | T14 | C6 | Average answer length | matched reference group for Post Retractors |  | main | ✓ |  |  |  | 0.133*** |  |  | Table 3.8, col β1 Estimate, row Post Retractors |
| T4 | C6 |  | Average answer length | Post Retractors vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.8, col β2 Estimate, row Post Retractors |
| T4 | T14 | C6 | Average answer length | Post Retractors vs matched reference group |  | main | ✓ |  |  |  | −0.003 |  | 0.897 | Table 3.8, col β2 Estimate, row Post Retractors |
| T4 | C6 |  | Average answer length | matched reference group for Viral Askers |  | reference | ✓ |  |  |  |  |  |  | Table 3.8, col β1 Estimate, row Viral Askers |
| T4 | T14 | C6 | Average answer length | matched reference group for Viral Askers |  | main | ✓ |  |  |  | 0.052*** |  |  | Table 3.8, col β1 Estimate, row Viral Askers |
| T4 | C6 |  | Average answer length | Viral Askers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.8, col β2 Estimate, row Viral Askers |
| T4 | T14 | C6 | Average answer length | Viral Askers vs matched reference group |  | main | ✓ |  |  |  | −0.023 |  | 0.137 | Table 3.8, col β2 Estimate, row Viral Askers |
| T4 | C6 |  | Average answer length | matched reference group for Expert Answerers |  | reference | ✓ |  |  |  |  |  |  | Table 3.8, col β1 Estimate, row Expert Answerers |
| T4 | T14 | C6 | Average answer length | matched reference group for Expert Answerers |  | main | ✓ |  |  |  | 0.048 |  |  | Table 3.8, col β1 Estimate, row Expert Answerers |
| T4 | C6 |  | Average answer length | Expert Answerers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.8, col β2 Estimate, row Expert Answerers |
| T4 | T14 | C6 | Average answer length | Expert Answerers vs matched reference group |  | main | ✓ |  |  |  | −0.017 |  | 0.68 | Table 3.8, col β2 Estimate, row Expert Answerers |
| T4 | C6 |  | Average answer length | matched reference group for Peak Performers |  | reference | ✓ |  |  |  |  |  |  | Table 3.8, col β1 Estimate, row Peak Performers |
| T4 | T14 | C6 | Average answer length | matched reference group for Peak Performers |  | main | ✓ |  |  |  | 0.042 |  |  | Table 3.8, col β1 Estimate, row Peak Performers |
| T4 | C6 |  | Average answer length | Peak Performers vs matched reference group |  | reference | ✓ |  |  |  |  |  |  | Table 3.8, col β2 Estimate, row Peak Performers |
| T4 | T14 | C6 | Average answer length | Peak Performers vs matched reference group |  | main | ✓ |  |  |  | −0.052 |  | 0.68 | Table 3.8, col β2 Estimate, row Peak Performers |

### Checks: 12 failing, 153 warnings

- **fail** `tasks[0].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 35): "without tool calling"
- **fail** `tasks[0].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 35): "without tool calling"
- **fail** `tasks[0].arms[2].is_agentic` quote_not_found: quote not found in the PDF text (p. 35): "without tool calling"
- **fail** `tasks[0].arms[3].is_agentic` quote_not_found: quote not found in the PDF text (p. 35): "without tool calling"
- **fail** `tasks[0].arms[4].is_agentic` quote_not_found: quote not found in the PDF text (p. 35): "without tool calling"
- **fail** `tasks[0].arms[5].is_agentic` quote_not_found: quote not found in the PDF text (p. 35): "without tool calling"
- **fail** `tasks[1].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 35): "without tool calling"
- **fail** `tasks[1].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 35): "without tool calling"
- **fail** `tasks[2].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 65): "A story can be considered good when it satisfies the following four conditions... story elements... romance story... coh"
- **fail** `tasks[2].arms[3].sample_population_type` not_in_options: 'not_applicable' is not a category of sample_population_type
- **fail** `tasks[2].arms[6].sample_population_type` not_in_options: 'not_applicable' is not a category of sample_population_type
- **fail** `tasks[2].arms[9].sample_population_type` not_in_options: 'not_applicable' is not a category of sample_population_type
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 13352 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 13352 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 13352 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 13352 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1082 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 395 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:se` number_on_page_not_in_quote: se = 0.06 is on the cited page but not in the quote
- **warn** `tasks[2].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 395 is on the cited page but not in the quote
- **warn** `tasks[2].results[2].effect:se` number_on_page_not_in_quote: se = 0.06 is on the cited page but not in the quote
- **warn** `tasks[2].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 395 is on the cited page but not in the quote
- **warn** `tasks[2].results[3].effect:se` number_on_page_not_in_quote: se = 0.34 is on the cited page but not in the quote
- **warn** `tasks[2].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 395 is on the cited page but not in the quote
- **warn** `tasks[2].results[5].effect:se` number_on_page_not_in_quote: se = 3.1 is on the cited page but not in the quote
- **warn** `tasks[2].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 395 is on the cited page but not in the quote
- **warn** `tasks[2].results[6].effect:se` number_on_page_not_in_quote: se = 3.1 is on the cited page but not in the quote
- **warn** `tasks[2].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 395 is on the cited page but not in the quote
- **warn** `tasks[2].results[7].effect:se` number_on_page_not_in_quote: se = 12.3 is on the cited page but not in the quote
- **warn** `tasks[2].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 398 is on the cited page but not in the quote
- **warn** `tasks[2].results[8].effect:se` number_on_page_not_in_quote: se = 0.07 is on the cited page but not in the quote
- **warn** `tasks[2].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 398 is on the cited page but not in the quote
- **warn** `tasks[2].results[9].effect:se` number_on_page_not_in_quote: se = 0.07 is on the cited page but not in the quote
- **warn** `tasks[2].results[10].effect:se` number_on_page_not_in_quote: se = 0.26 is on the cited page but not in the quote
- **warn** `tasks[2].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 398 is on the cited page but not in the quote
- **warn** `tasks[2].results[11].effect:se` number_on_page_not_in_quote: se = 4.18 is on the cited page but not in the quote
- **warn** `tasks[2].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 398 is on the cited page but not in the quote
- **warn** `tasks[2].results[12].effect:se` number_on_page_not_in_quote: se = 4.18 is on the cited page but not in the quote
- **warn** `tasks[2].results[13].effect:se` number_on_page_not_in_quote: se = 12.04 is on the cited page but not in the quote
- **warn** `tasks[2].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 368 is on the cited page but not in the quote
- **warn** `tasks[2].results[14].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[2].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 368 is on the cited page but not in the quote
- **warn** `tasks[2].results[15].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[2].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 368 is on the cited page but not in the quote
- **warn** `tasks[2].results[16].effect:se` number_on_page_not_in_quote: se = 0.26 is on the cited page but not in the quote
- **warn** `tasks[2].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 368 is on the cited page but not in the quote
- **warn** `tasks[2].results[17].effect:se` number_on_page_not_in_quote: se = 2.02 is on the cited page but not in the quote
- **warn** `tasks[2].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 368 is on the cited page but not in the quote
- **warn** `tasks[2].results[18].effect:se` number_on_page_not_in_quote: se = 2.02 is on the cited page but not in the quote
- **warn** `tasks[2].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 368 is on the cited page but not in the quote
- **warn** `tasks[2].results[19].effect:se` number_on_page_not_in_quote: se = 3.72 is on the cited page but not in the quote
- **warn** `tasks[3].results[3].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.074 is on the cited page but not in the quote
- **warn** `tasks[3].results[7].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.217 is on the cited page but not in the quote
- **warn** `tasks[3].results[19].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.031 is on the cited page but not in the quote
- **warn** `tasks[3].results[31].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.265 is on the cited page but not in the quote
- **warn** `tasks[3].results[35].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.046 is on the cited page but not in the quote
- **warn** `tasks[3].results[37].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.174 is on the cited page but not in the quote
- **warn** `tasks[3].results[41].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.147 is on the cited page but not in the quote
- **warn** `tasks[3].results[45].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.1 is on the cited page but not in the quote
- **warn** `tasks[3].results[47].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.016 is on the cited page but not in the quote
- **warn** `tasks[3].results[49].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.137 is on the cited page but not in the quote
- **warn** `tasks[3].results[53].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.109 is on the cited page but not in the quote
- **warn** `tasks[3].results[55].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.096 is on the cited page but not in the quote
- **warn** `tasks[3].results[57].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.132 is on the cited page but not in the quote
- **warn** `tasks[3].results[59].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.096 is on the cited page but not in the quote
- **warn** `tasks[3].results[61].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.133 is on the cited page but not in the quote
- **warn** `tasks[3].results[63].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.002 is on the cited page but not in the quote
- **warn** `tasks[3].results[65].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.216 is on the cited page but not in the quote
- **warn** `tasks[3].results[67].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.093 is on the cited page but not in the quote
- **warn** `tasks[3].results[69].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.15 is on the cited page but not in the quote
- **warn** `tasks[3].results[71].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.306 is on the cited page but not in the quote
- **warn** `tasks[3].results[75].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.487 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 4 of 4 aligned (4 in r2); arms 20 of 20; outcomes 8 of 8
- estimands: 126 in both runs, 0 only here, 0 only in r2
- estimates: 102 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 15/16, arms 146/160
- design cells over 0 runs and the primary: 169 agree, 14 settled by a majority (uncertainty marker), 3 unsettled (for a coder)

Disagreements:

- `study.period_end_year`: 2022 by 2 of 3 readings; also None (1)
- `study.sample_size`: 367 by 2 of 3 readings; also 394295 (1)
- `study.focus_topic`: 'substitute_complement' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also ('substitute_complement',) (1)
- `tasks[2].arms[3].sample_population_type`: 3 readings, no majority: not_applicable (1), crowdworkers_online_panel (1), other (1)
- `tasks[2].arms[3].sample_expertise`: 'not_applicable' by 2 of 3 readings; also novice (1)
- `tasks[2].arms[6].sample_population_type`: 3 readings, no majority: not_applicable (1), crowdworkers_online_panel (1), other (1)
- `tasks[2].arms[6].sample_expertise`: 'not_applicable' by 2 of 3 readings; also novice (1)
- `tasks[2].arms[9].sample_population_type`: 3 readings, no majority: not_applicable (1), crowdworkers_online_panel (1), other (1)
- `tasks[2].arms[9].sample_expertise`: 'not_applicable' by 2 of 3 readings; also novice (1)
- `tasks[3].task_label`: 'other' by 2 of 3 readings; also programming (1)
- `tasks[3].arms[0].sample_population_type`: 'other' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[3].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[3].arms[1].sample_population_type`: 'other' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[3].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[3].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also other (1)
- `tasks[3].arms[1].ai_measure`: 'adoption' by 2 of 3 readings; also exposure (1)
