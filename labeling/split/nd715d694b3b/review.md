# Split extraction, a trial — Generative artificial intelligence enhances creativity but reduces the diversity of novel content (nd715d694b3b)

Four passes run 2026-12-03 05:33 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 326,380 input and 225,922 output tokens, about $3.36. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Short Story Writing and Evaluation | Writers were assigned to write an eight-sentence short story, with varying levels of access to AI-generated story ideas. The final stories were self-evaluated by the writers and subsequently evaluated by a separate independent group of evaluators on various creative, emotional, and ownership metrics. Textual similarity of the stories to AI ideas and other stories was also measured. | 293 writers and 600 evaluators from the Prolific platform | p. 2 ✓ “In the first phase of our study, we recruited a group of N=293 participants (“writers”) who are asked to write a short, eight sentence story.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Human only | Writers were assigned the story writing task without any access to generative AI. | Writers on Prolific | 95 | p. 22 ✓ “Human only condition ... Observations 95” | p. 2 ✓ “In our Human only baseline condition, writers are assigned the task with no mention of or access to GenAI.” |
| T1 | T1 |  |  | Human with 1 GenAI idea | Writers were given the choice to request a single GenAI story idea to inspire their writing. | Writers on Prolific | 100 | p. 5 ✓ “Of the 100 writers in the Human with 1 GenAI idea condition, 82 opted to generate one” | p. 5 ✓ “writers in the Human with 1 GenAI idea condition are given the choice to request a single GenAI story idea” |
| T2 | T1 |  |  | Human with 5 GenAI ideas | Writers were given the option to request up to five GenAI story ideas to inspire their writing. | Writers on Prolific | 98 | p. 5 ✓ “while 93 out of 98 writers in the Human with 5 GenAI Ideas condition did so.” | p. 5 ✓ “writers in the Human with 5 GenAI ideas condition are given the option to access up to five GenAI story ideas.” |
| T3 | T1 |  |  | Human with GenAI idea(s) (combined) | A pooled condition of writers who had access to either 1 or up to 5 GenAI story ideas. | Writers on Prolific | 198 | p. 4 ✓ “participants who had access to (1 or 5) GenAI ideas combined.” | p. 4 ✓ “participants who had access to (1 or 5) GenAI ideas combined.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_eval_novelty_idx | Evaluator assessment of Novelty index | 9-point scale | up | performance | rating | productivity_quality | output | Evaluators assessed novelty, originality, and rarity on a 9-point scale, which were averaged. | p. 14 ✓ “Our novelty index has three components (novel, original, and rare), with which we create an average value.” |
| O_eval_novel | Evaluator assessment of story novelty | 9-point scale | up | performance | rating | productivity_quality | output | Evaluators answered how novel they thought the story was on a 9-point scale. | p. 19 ✓ “1 How novel do you think the / your story is?” |
| O_eval_original | Evaluator assessment of story originality | 9-point scale | up | performance | rating | productivity_quality | output | Evaluators answered how original they thought the story was on a 9-point scale. | p. 19 ✓ “2 How original do you think the / your story is?” |
| O_eval_rare | Evaluator assessment of story rarity | 9-point scale | up | performance | rating | productivity_quality | output | Evaluators answered how rare they thought the story was on a 9-point scale. | p. 19 ✓ “3 How rare (i.e., unusual) do you think the / your story is?” |
| O_eval_usefulness_idx | Evaluator assessment of Usefulness index | 9-point scale | up | performance | rating | productivity_quality | output | Evaluators assessed appropriateness, feasibility, and publishability on a 9-point scale, which were averaged. | p. 14 ✓ “The usefulness index also has three components (appropriate, feasible, and publishable), with which we also create an average value.” |
| O_eval_appropriate | Evaluator assessment of story appropriateness | 9-point scale | up | performance | rating | productivity_quality | output | Evaluators answered how appropriate they thought the story was on a 9-point scale. | p. 19 ✓ “4 How appropriate do you think the / your story is for the intended audience?” |
| O_eval_feasible | Evaluator assessment of story feasibility | 9-point scale | up | performance | rating | productivity_quality | output | Evaluators answered how feasible they thought it would be to develop the story into a book on a 9-point scale. | p. 19 ✓ “5 How feasible do you think the / your story is to be developed into a complete book?” |
| O_eval_publishable | Evaluator assessment of story publishability | 9-point scale | up | performance | rating | productivity_quality | output | Evaluators answered how likely the story is to be turned into a complete book if read by a publisher on a 9-point scale. | p. 19 ✓ “6 How likely do you think it would be that the / your story is turned into a complete book if a publisher read it” |
| O_eval_well_written | Evaluator assessment of how well written the story is | 9-point scale | up | performance | rating | productivity_quality | output | Evaluators rated agreement that the story is well written on a 9-point scale. | p. 19 ✓ “8 This story is well written.” |
| O_eval_enjoyed | Evaluator enjoyment of the story | 9-point scale | up | performance | rating | productivity_quality | output | Evaluators rated agreement that they enjoyed reading the story on a 9-point scale. | p. 19 ✓ “7 I enjoyed reading / writing this story.” |
| O_eval_funny | Evaluator assessment of how funny the story is | 9-point scale | up | performance | rating | productivity_quality | output | Evaluators rated agreement that the story is funny on a 9-point scale. | p. 19 ✗ “11 This story is funny.” |
| O_eval_future | Evaluator assessment of story changing future expectations | 9-point scale | up | performance | rating | productivity_quality | output | Evaluators rated agreement that the story changed their expectations of future stories on a 9-point scale. | p. 19 ✓ “10 This story has changed what I expect of future stories I will read.” |
| O_eval_twist | Evaluator assessment of story having a surprising twist | 9-point scale | up | performance | rating | productivity_quality | output | Evaluators rated agreement that the story has a surprising twist on a 9-point scale. | p. 20 ✓ “12 This story has a surprising twist.” |
| O_eval_boring | Evaluator assessment of how boring the story is | 9-point scale | down | performance | rating | productivity_quality | output | Evaluators rated agreement that the story is boring on a 9-point scale. | p. 19 ✓ “9 This story is boring.” |
| O_writer_novelty_idx | Writer self-assessment of Novelty index | 9-point scale | up | subjective |  | secondary_outcome | worker | Writers assessed their own story's novelty, originality, and rarity, which were averaged. | p. 2 ✗ “After completing their story, writers are asked to self-evaluate their story on novelty, usefulness, and several emotional characteristics” |
| O_writer_novel | Writer self-assessment of story novelty | 9-point scale | up | subjective |  | secondary_outcome | worker | Writers self-assessed the novelty of their story on a 9-point scale. | p. 25 ✓ “Supplementary Table 6. Writer self-evaluation of creativity ... story novel” |
| O_writer_original | Writer self-assessment of story originality | 9-point scale | up | subjective |  | secondary_outcome | worker | Writers self-assessed the originality of their story on a 9-point scale. | p. 25 ✓ “Supplementary Table 6. Writer self-evaluation of creativity ... story original” |
| O_writer_rare | Writer self-assessment of story rarity | 9-point scale | up | subjective |  | secondary_outcome | worker | Writers self-assessed the rarity of their story on a 9-point scale. | p. 25 ✓ “Supplementary Table 6. Writer self-evaluation of creativity ... story rare” |
| O_writer_usefulness_idx | Writer self-assessment of Usefulness index | 9-point scale | up | subjective |  | secondary_outcome | worker | Writers assessed their own story's appropriateness, feasibility, and publishability, which were averaged. | p. 25 ✓ “Supplementary Table 6. Writer self-evaluation of creativity ... writer useful index” |
| O_writer_appropriate | Writer self-assessment of story appropriateness | 9-point scale | up | subjective |  | secondary_outcome | worker | Writers self-assessed the appropriateness of their story on a 9-point scale. | p. 25 ✓ “Supplementary Table 6. Writer self-evaluation of creativity ... story appropriate” |
| O_writer_feasible | Writer self-assessment of story feasibility | 9-point scale | up | subjective |  | secondary_outcome | worker | Writers self-assessed the feasibility of their story on a 9-point scale. | p. 25 ✓ “Supplementary Table 6. Writer self-evaluation of creativity ... story feasible” |
| O_writer_publishable | Writer self-assessment of story publishability | 9-point scale | up | subjective |  | secondary_outcome | worker | Writers self-assessed the publishability of their story on a 9-point scale. | p. 25 ✓ “Supplementary Table 6. Writer self-evaluation of creativity ... story publishable” |
| O_writer_well_written | Writer self-assessment of how well written the story is | 9-point scale | up | subjective |  | secondary_outcome | worker | Writers rated agreement that their story is well written on a 9-point scale. | p. 26 ✓ “Supplementary Table 8. Writer self-evaluation of emotional characteristics ... writer well written” |
| O_writer_enjoyed | Writer self-assessment of enjoyment of the story | 9-point scale | up | subjective |  | secondary_outcome | worker | Writers rated agreement that they enjoyed writing the story on a 9-point scale. | p. 26 ✓ “Supplementary Table 8. Writer self-evaluation of emotional characteristics ... writer enjoyed” |
| O_writer_funny | Writer self-assessment of how funny the story is | 9-point scale | up | subjective |  | secondary_outcome | worker | Writers rated agreement that their story is funny on a 9-point scale. | p. 26 ✓ “Supplementary Table 8. Writer self-evaluation of emotional characteristics ... writer funny” |
| O_writer_future | Writer self-assessment of story changing future expectations | 9-point scale | up | subjective |  | secondary_outcome | worker | Writers rated agreement that their story changed their expectations of future stories on a 9-point scale. | p. 26 ✓ “Supplementary Table 8. Writer self-evaluation of emotional characteristics ... writer future” |
| O_writer_twist | Writer self-assessment of story having a surprising twist | 9-point scale | up | subjective |  | secondary_outcome | worker | Writers rated agreement that their story has a surprising twist on a 9-point scale. | p. 26 ✓ “Supplementary Table 8. Writer self-evaluation of emotional characteristics ... writer twist” |
| O_writer_boring | Writer self-assessment of how boring the story is | 9-point scale | down | subjective |  | secondary_outcome | worker | Writers rated agreement that their story is boring on a 9-point scale. | p. 26 ✓ “Supplementary Table 8. Writer self-evaluation of emotional characteristics ... writer boring” |
| O_used_ai | Writer opted to use AI idea | Probability | up | behaviour |  | adoption_usage | worker | Whether the writer requested at least one GenAI idea when given the option. | p. 5 ✓ “Across the two GenAI conditions, 88.4% participants choose to call upon GenAI at least once to provide an initial story idea.” |
| O_ai_assistance | Evaluator assessment of AI assistance | Percentage (0-100) | neutral | subjective |  | secondary_outcome | output | Evaluators assessed how likely the story was written by an AI versus a human on a 0 to 100 scale. | p. 20 ✓ “14 Please indicate the extent (if any) to which you think this story was based on inputs from an AI tool” |
| O_eval_ownership_idx | Evaluator assessment of ownership index | 9-point scale | up | subjective |  | secondary_outcome | output | Average of evaluator responses regarding the writer's own ideas and ownership claim. | p. 14 ✓ “These two questions are averaged to create an ownership index.” |
| O_eval_authors_ideas | Evaluator assessment of story reflecting author's ideas | 9-point scale | up | subjective |  | secondary_outcome | output | Evaluators rated the extent to which the story reflected the author's ideas. | p. 20 ✓ “15 To what extent do you think the / your story reflects the author's / your own ideas?” |
| O_eval_ownership_claim | Evaluator assessment of author's ownership claim | 9-point scale | up | subjective |  | secondary_outcome | output | Evaluators rated the extent to which the author had an ownership claim to the final story. | p. 20 ✓ “16 To what extent does the author have an “ownership” claim to the final story?” |
| O_eval_profit_share | Evaluator assessment of profit share for the writer | Percentage (0-100) | up | subjective |  | secondary_outcome | output | Evaluators stated what percentage of hypothetical profits should go to the human writer versus the AI creators. | p. 20 ✓ “17 If this story were published and sold tomorrow, how much of the story's profit do you believe should belong to (you / the author)” |
| O_sim_ai_idea | Similarity of story to AI idea | Cosine similarity score (0-100) | neutral | performance | other | output_diversity | output | Cosine similarity of the story text embeddings to the AI-generated idea embeddings. | p. 15 ✓ “We compute measures of the writer’s story to a GenAI idea ... by computing the cosine similarity of the embeddings” |
| O_sim_other_stories | Similarity of story to other stories | Cosine similarity score (0-100) | neutral | performance | other | output_diversity | output | Cosine similarity of the story text embeddings to the average embeddings of other stories in the same condition. | p. 15 ✓ “for the similarity measure to all other stories, we take the cosine similarity of the embedding of the focal story with the average embedding for all other stories in the same condition.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_T3_C_eval_novelty_idx | T1 | T3 vs C | O_eval_novelty_idx | full sample |  | ai_vs_no_ai |  | Supplementary Table 3, Figure 2, Supplementary Figure 1 | In Short Story Writing and Evaluation, Human with GenAI idea(s) (combined) versus Human only on Evaluator assessment of Novelty index. | p. 4 ✓ “We find that evaluators assess that stories composed by writers in the two GenAI conditions are more creative, in terms of both novelty and usefulness” |
| E_T3_C_eval_novel | T1 | T3 vs C | O_eval_novel | full sample |  | ai_vs_no_ai |  | Supplementary Table 3, Figure 2 | In Short Story Writing and Evaluation, Human with GenAI idea(s) (combined) versus Human only on Evaluator assessment of story novelty. | p. 4 ✓ “Results for each of the constituent components of the novelty index (whether the story is novel, original, and rare) and usefulness index (whether the story is appropriate, feasible, and publishable) are consistent” |
| E_T3_C_eval_original | T1 | T3 vs C | O_eval_original | full sample |  | ai_vs_no_ai |  | Supplementary Table 3, Figure 2 | In Short Story Writing and Evaluation, Human with GenAI idea(s) (combined) versus Human only on Evaluator assessment of story originality. | p. 4 ✓ “Results for each of the constituent components of the novelty index (whether the story is novel, original, and rare) and usefulness index (whether the story is appropriate, feasible, and publishable) are consistent” |
| E_T3_C_eval_rare | T1 | T3 vs C | O_eval_rare | full sample |  | ai_vs_no_ai |  | Supplementary Table 3, Figure 2 | In Short Story Writing and Evaluation, Human with GenAI idea(s) (combined) versus Human only on Evaluator assessment of story rarity. | p. 4 ✓ “Results for each of the constituent components of the novelty index (whether the story is novel, original, and rare) and usefulness index (whether the story is appropriate, feasible, and publishable) are consistent” |
| E_T3_C_eval_usefulness_idx | T1 | T3 vs C | O_eval_usefulness_idx | full sample |  | ai_vs_no_ai |  | Supplementary Table 3, Figure 2, Supplementary Figure 1 | In Short Story Writing and Evaluation, Human with GenAI idea(s) (combined) versus Human only on Evaluator assessment of Usefulness index. | p. 4 ✓ “We find that evaluators assess that stories composed by writers in the two GenAI conditions are more creative, in terms of both novelty and usefulness” |
| E_T3_C_eval_appropriate | T1 | T3 vs C | O_eval_appropriate | full sample |  | ai_vs_no_ai |  | Supplementary Table 3, Figure 2 | In Short Story Writing and Evaluation, Human with GenAI idea(s) (combined) versus Human only on Evaluator assessment of story appropriateness. | p. 4 ✓ “Results for each of the constituent components of the novelty index (whether the story is novel, original, and rare) and usefulness index (whether the story is appropriate, feasible, and publishable) are consistent” |
| E_T3_C_eval_feasible | T1 | T3 vs C | O_eval_feasible | full sample |  | ai_vs_no_ai |  | Supplementary Table 3, Figure 2 | In Short Story Writing and Evaluation, Human with GenAI idea(s) (combined) versus Human only on Evaluator assessment of story feasibility. | p. 4 ✓ “Results for each of the constituent components of the novelty index (whether the story is novel, original, and rare) and usefulness index (whether the story is appropriate, feasible, and publishable) are consistent” |
| E_T3_C_eval_publishable | T1 | T3 vs C | O_eval_publishable | full sample |  | ai_vs_no_ai |  | Supplementary Table 3, Figure 2 | In Short Story Writing and Evaluation, Human with GenAI idea(s) (combined) versus Human only on Evaluator assessment of story publishability. | p. 4 ✓ “Results for each of the constituent components of the novelty index (whether the story is novel, original, and rare) and usefulness index (whether the story is appropriate, feasible, and publishable) are consistent” |
| E_A1_C_eval_novelty_idx | T1 | T1 vs C | O_eval_novelty_idx | full sample |  | ai_vs_no_ai |  | Supplementary Table 4, Supplementary Table 5, Figure 2, Supplementary Figure 2 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of Novelty index. | p. 5 ✓ “With respect to novelty, writers in the Human with 1 GenAI idea condition experienced an increase of 5.4% (b=0.207, p=0.021, see Table S4) over writers without GenAI access” |
| E_A2_C_eval_novelty_idx | T1 | T2 vs C | O_eval_novelty_idx | full sample |  | ai_vs_no_ai |  | Supplementary Table 4, Supplementary Table 5, Figure 2, Supplementary Figure 2 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of Novelty index. | p. 5 ✓ “whereas writers in the Human with 5 GenAI ideas condition showed an increase in novelty of 8.1% (b=0.311, p<0.001) over writers without GenAI access.” |
| E_A1_C_eval_novel | T1 | T1 vs C | O_eval_novel | full sample |  | ai_vs_no_ai |  | Supplementary Table 4, Figure 2 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story novelty. | p. 24 ✓ “Supplementary Table 4. Evaluator assessment of creativity (separate AI idea conditions)” |
| E_A2_C_eval_novel | T1 | T2 vs C | O_eval_novel | full sample |  | ai_vs_no_ai |  | Supplementary Table 4, Figure 2 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story novelty. | p. 24 ✓ “Supplementary Table 4. Evaluator assessment of creativity (separate AI idea conditions)” |
| E_A1_C_eval_original | T1 | T1 vs C | O_eval_original | full sample |  | ai_vs_no_ai |  | Supplementary Table 4, Figure 2 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story originality. | p. 24 ✓ “Supplementary Table 4. Evaluator assessment of creativity (separate AI idea conditions)” |
| E_A2_C_eval_original | T1 | T2 vs C | O_eval_original | full sample |  | ai_vs_no_ai |  | Supplementary Table 4, Figure 2 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story originality. | p. 24 ✓ “Supplementary Table 4. Evaluator assessment of creativity (separate AI idea conditions)” |
| E_A1_C_eval_rare | T1 | T1 vs C | O_eval_rare | full sample |  | ai_vs_no_ai |  | Supplementary Table 4, Figure 2 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story rarity. | p. 24 ✓ “Supplementary Table 4. Evaluator assessment of creativity (separate AI idea conditions)” |
| E_A2_C_eval_rare | T1 | T2 vs C | O_eval_rare | full sample |  | ai_vs_no_ai |  | Supplementary Table 4, Figure 2 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story rarity. | p. 24 ✓ “Supplementary Table 4. Evaluator assessment of creativity (separate AI idea conditions)” |
| E_A1_C_eval_usefulness_idx | T1 | T1 vs C | O_eval_usefulness_idx | full sample |  | ai_vs_no_ai |  | Supplementary Table 4, Supplementary Table 5, Figure 2, Supplementary Figure 2 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of Usefulness index. | p. 5 ✓ “The usefulness of stories from writers with access to one GenAI idea is 3.7% (b=0.185, p=0.039) higher than that of writers with no GenAI access.” |
| E_A2_C_eval_usefulness_idx | T1 | T2 vs C | O_eval_usefulness_idx | full sample |  | ai_vs_no_ai |  | Supplementary Table 4, Supplementary Table 5, Figure 2, Supplementary Figure 2 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of Usefulness index. | p. 5 ✓ “Having access to up to five AI ideas increased usefulness by 9.0% (b=0.453, p<0.001) over those with no GenAI access” |
| E_A1_C_eval_appropriate | T1 | T1 vs C | O_eval_appropriate | full sample |  | ai_vs_no_ai |  | Supplementary Table 4, Figure 2 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story appropriateness. | p. 24 ✓ “Supplementary Table 4. Evaluator assessment of creativity (separate AI idea conditions)” |
| E_A2_C_eval_appropriate | T1 | T2 vs C | O_eval_appropriate | full sample |  | ai_vs_no_ai |  | Supplementary Table 4, Figure 2 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story appropriateness. | p. 24 ✓ “Supplementary Table 4. Evaluator assessment of creativity (separate AI idea conditions)” |
| E_A1_C_eval_feasible | T1 | T1 vs C | O_eval_feasible | full sample |  | ai_vs_no_ai |  | Supplementary Table 4, Figure 2 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story feasibility. | p. 24 ✓ “Supplementary Table 4. Evaluator assessment of creativity (separate AI idea conditions)” |
| E_A2_C_eval_feasible | T1 | T2 vs C | O_eval_feasible | full sample |  | ai_vs_no_ai |  | Supplementary Table 4, Figure 2 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story feasibility. | p. 24 ✓ “Supplementary Table 4. Evaluator assessment of creativity (separate AI idea conditions)” |
| E_A1_C_eval_publishable | T1 | T1 vs C | O_eval_publishable | full sample |  | ai_vs_no_ai |  | Supplementary Table 4, Figure 2 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story publishability. | p. 24 ✓ “Supplementary Table 4. Evaluator assessment of creativity (separate AI idea conditions)” |
| E_A2_C_eval_publishable | T1 | T2 vs C | O_eval_publishable | full sample |  | ai_vs_no_ai |  | Supplementary Table 4, Figure 2 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story publishability. | p. 24 ✓ “Supplementary Table 4. Evaluator assessment of creativity (separate AI idea conditions)” |
| E_A1_C_eval_enjoyed | T1 | T1 vs C | O_eval_enjoyed | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Figure 2 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator enjoyment of the story. | p. 6 ✓ “we find that stories written by writers with access to GenAI ideas are more enjoyable (Human with 1 GenAI idea: b=0.216, p=0.028” |
| E_A2_C_eval_enjoyed | T1 | T2 vs C | O_eval_enjoyed | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Figure 2 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator enjoyment of the story. | p. 6 ✓ “we find that stories written by writers with access to GenAI ideas are more enjoyable ... Human with 5 GenAI ideas: b=0.375, p<0.001, see Table S7)” |
| E_A1_C_eval_well_written | T1 | T1 vs C | O_eval_well_written | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Figure 2 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of how well written the story is. | p. 26 ✓ “Supplementary Table 7. Evaluator assessment of emotional characteristics” |
| E_A2_C_eval_well_written | T1 | T2 vs C | O_eval_well_written | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Figure 2 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of how well written the story is. | p. 6 ✓ “when the writer has access to up to five GenAI ideas, the stories are considered to be better written (b=0.372, p<0.001)” |
| E_A1_C_eval_funny | T1 | T1 vs C | O_eval_funny | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Figure 2 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of how funny the story is. | p. 26 ✓ “Supplementary Table 7. Evaluator assessment of emotional characteristics” |
| E_A2_C_eval_funny | T1 | T2 vs C | O_eval_funny | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Figure 2 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of how funny the story is. | p. 6 ✓ “Stories in the Human with 5 GenAI ideas are, however, not evaluated as more funny than Human only; if anything the coefficient is negative but not significant (b= –0.106, p=0.115).” |
| E_A1_C_eval_future | T1 | T1 vs C | O_eval_future | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Figure 2 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story changing future expectations. | p. 26 ✓ “Supplementary Table 7. Evaluator assessment of emotional characteristics” |
| E_A2_C_eval_future | T1 | T2 vs C | O_eval_future | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Figure 2 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story changing future expectations. | p. 6 ✓ “when the writer has access to up to five GenAI ideas, the stories are considered to ... have more of an effect on the evaluator’s expectations of future stories (b=0.251, p=0.005)” |
| E_A1_C_eval_twist | T1 | T1 vs C | O_eval_twist | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Figure 2 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story having a surprising twist. | p. 6 ✓ “and are more likely to have plot twists (Human with 1 GenAI idea: b=0.384, p<0.001” |
| E_A2_C_eval_twist | T1 | T2 vs C | O_eval_twist | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Figure 2 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story having a surprising twist. | p. 6 ✓ “and are more likely to have plot twists ... Human with 5 GenAI ideas: b=0.468, p<0.001).” |
| E_A1_C_eval_boring | T1 | T1 vs C | O_eval_boring | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Figure 2 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of how boring the story is. | p. 26 ✓ “Supplementary Table 7. Evaluator assessment of emotional characteristics” |
| E_A2_C_eval_boring | T1 | T2 vs C | O_eval_boring | full sample |  | ai_vs_no_ai |  | Supplementary Table 7, Figure 2 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of how boring the story is. | p. 6 ✓ “when the writer has access to up to five GenAI ideas, the stories are considered to be ... less boring (b= –0.200, p=0.049).” |
| E_A1_C_writer_novelty_idx | T1 | T1 vs C | O_writer_novelty_idx | full sample |  | ai_vs_no_ai |  | Supplementary Table 6 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of Novelty index. | p. 5 ✓ “In contrast, writers self-assessing their own stories showed no significant differences in the novelty and usefulness between authors who were offered GenAI ideas and those who were not (see Tables S6).” |
| E_A2_C_writer_novelty_idx | T1 | T2 vs C | O_writer_novelty_idx | full sample |  | ai_vs_no_ai |  | Supplementary Table 6 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of Novelty index. | p. 5 ✓ “In contrast, writers self-assessing their own stories showed no significant differences in the novelty and usefulness between authors who were offered GenAI ideas and those who were not (see Tables S6).” |
| E_A1_C_writer_novel | T1 | T1 vs C | O_writer_novel | full sample |  | ai_vs_no_ai |  | Supplementary Table 6 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of story novelty. | p. 25 ✓ “Supplementary Table 6. Writer self-evaluation of creativity” |
| E_A2_C_writer_novel | T1 | T2 vs C | O_writer_novel | full sample |  | ai_vs_no_ai |  | Supplementary Table 6 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of story novelty. | p. 25 ✓ “Supplementary Table 6. Writer self-evaluation of creativity” |
| E_A1_C_writer_original | T1 | T1 vs C | O_writer_original | full sample |  | ai_vs_no_ai |  | Supplementary Table 6 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of story originality. | p. 25 ✓ “Supplementary Table 6. Writer self-evaluation of creativity” |
| E_A2_C_writer_original | T1 | T2 vs C | O_writer_original | full sample |  | ai_vs_no_ai |  | Supplementary Table 6 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of story originality. | p. 25 ✓ “Supplementary Table 6. Writer self-evaluation of creativity” |
| E_A1_C_writer_rare | T1 | T1 vs C | O_writer_rare | full sample |  | ai_vs_no_ai |  | Supplementary Table 6 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of story rarity. | p. 25 ✓ “Supplementary Table 6. Writer self-evaluation of creativity” |
| E_A2_C_writer_rare | T1 | T2 vs C | O_writer_rare | full sample |  | ai_vs_no_ai |  | Supplementary Table 6 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of story rarity. | p. 25 ✓ “Supplementary Table 6. Writer self-evaluation of creativity” |
| E_A1_C_writer_usefulness_idx | T1 | T1 vs C | O_writer_usefulness_idx | full sample |  | ai_vs_no_ai |  | Supplementary Table 6 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of Usefulness index. | p. 5 ✓ “In contrast, writers self-assessing their own stories showed no significant differences in the novelty and usefulness between authors who were offered GenAI ideas and those who were not (see Tables S6).” |
| E_A2_C_writer_usefulness_idx | T1 | T2 vs C | O_writer_usefulness_idx | full sample |  | ai_vs_no_ai |  | Supplementary Table 6 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of Usefulness index. | p. 5 ✓ “In contrast, writers self-assessing their own stories showed no significant differences in the novelty and usefulness between authors who were offered GenAI ideas and those who were not (see Tables S6).” |
| E_A1_C_writer_appropriate | T1 | T1 vs C | O_writer_appropriate | full sample |  | ai_vs_no_ai |  | Supplementary Table 6 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of story appropriateness. | p. 25 ✓ “Supplementary Table 6. Writer self-evaluation of creativity” |
| E_A2_C_writer_appropriate | T1 | T2 vs C | O_writer_appropriate | full sample |  | ai_vs_no_ai |  | Supplementary Table 6 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of story appropriateness. | p. 25 ✓ “Supplementary Table 6. Writer self-evaluation of creativity” |
| E_A1_C_writer_feasible | T1 | T1 vs C | O_writer_feasible | full sample |  | ai_vs_no_ai |  | Supplementary Table 6 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of story feasibility. | p. 25 ✓ “Supplementary Table 6. Writer self-evaluation of creativity” |
| E_A2_C_writer_feasible | T1 | T2 vs C | O_writer_feasible | full sample |  | ai_vs_no_ai |  | Supplementary Table 6 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of story feasibility. | p. 25 ✓ “Supplementary Table 6. Writer self-evaluation of creativity” |
| E_A1_C_writer_publishable | T1 | T1 vs C | O_writer_publishable | full sample |  | ai_vs_no_ai |  | Supplementary Table 6 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of story publishability. | p. 25 ✓ “Supplementary Table 6. Writer self-evaluation of creativity” |
| E_A2_C_writer_publishable | T1 | T2 vs C | O_writer_publishable | full sample |  | ai_vs_no_ai |  | Supplementary Table 6 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of story publishability. | p. 25 ✓ “Supplementary Table 6. Writer self-evaluation of creativity” |
| E_A1_C_writer_well_written | T1 | T1 vs C | O_writer_well_written | full sample |  | ai_vs_no_ai |  | Supplementary Table 8 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of how well written the story is. | p. 6 ✓ “Again, writers’ self-assessment of their own stories showed no significant differences in the story characteristics across conditions (see Tables S8).” |
| E_A2_C_writer_well_written | T1 | T2 vs C | O_writer_well_written | full sample |  | ai_vs_no_ai |  | Supplementary Table 8 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of how well written the story is. | p. 6 ✓ “Again, writers’ self-assessment of their own stories showed no significant differences in the story characteristics across conditions (see Tables S8).” |
| E_A1_C_writer_enjoyed | T1 | T1 vs C | O_writer_enjoyed | full sample |  | ai_vs_no_ai |  | Supplementary Table 8 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of enjoyment of the story. | p. 26 ✓ “Supplementary Table 8. Writer self-evaluation of emotional characteristics” |
| E_A2_C_writer_enjoyed | T1 | T2 vs C | O_writer_enjoyed | full sample |  | ai_vs_no_ai |  | Supplementary Table 8 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of enjoyment of the story. | p. 26 ✓ “Supplementary Table 8. Writer self-evaluation of emotional characteristics” |
| E_A1_C_writer_funny | T1 | T1 vs C | O_writer_funny | full sample |  | ai_vs_no_ai |  | Supplementary Table 8 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of how funny the story is. | p. 26 ✓ “Supplementary Table 8. Writer self-evaluation of emotional characteristics” |
| E_A2_C_writer_funny | T1 | T2 vs C | O_writer_funny | full sample |  | ai_vs_no_ai |  | Supplementary Table 8 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of how funny the story is. | p. 26 ✓ “Supplementary Table 8. Writer self-evaluation of emotional characteristics” |
| E_A1_C_writer_future | T1 | T1 vs C | O_writer_future | full sample |  | ai_vs_no_ai |  | Supplementary Table 8 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of story changing future expectations. | p. 26 ✓ “Supplementary Table 8. Writer self-evaluation of emotional characteristics” |
| E_A2_C_writer_future | T1 | T2 vs C | O_writer_future | full sample |  | ai_vs_no_ai |  | Supplementary Table 8 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of story changing future expectations. | p. 26 ✓ “Supplementary Table 8. Writer self-evaluation of emotional characteristics” |
| E_A1_C_writer_twist | T1 | T1 vs C | O_writer_twist | full sample |  | ai_vs_no_ai |  | Supplementary Table 8 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of story having a surprising twist. | p. 26 ✓ “Supplementary Table 8. Writer self-evaluation of emotional characteristics” |
| E_A2_C_writer_twist | T1 | T2 vs C | O_writer_twist | full sample |  | ai_vs_no_ai |  | Supplementary Table 8 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of story having a surprising twist. | p. 26 ✓ “Supplementary Table 8. Writer self-evaluation of emotional characteristics” |
| E_A1_C_writer_boring | T1 | T1 vs C | O_writer_boring | full sample |  | ai_vs_no_ai |  | Supplementary Table 8 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of how boring the story is. | p. 26 ✓ “Supplementary Table 8. Writer self-evaluation of emotional characteristics” |
| E_A2_C_writer_boring | T1 | T2 vs C | O_writer_boring | full sample |  | ai_vs_no_ai |  | Supplementary Table 8 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of how boring the story is. | p. 26 ✓ “Supplementary Table 8. Writer self-evaluation of emotional characteristics” |
| E_A2_A1_used_ai | T1 | T2 vs T1 | O_used_ai | full sample |  | dose |  | Supplementary Table 9 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human with 1 GenAI idea on Writer opted to use AI idea. | p. 6 ✓ “we do not find differences between more creative writers and less creative writers in how frequently they access GenAI ideas in the two GenAI conditions (see Table S9).” |
| E_A2_A1_used_ai_int | T1 | T2 vs T1 | O_used_ai | interaction with writer DAT score |  | interaction |  | Supplementary Table 9 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human with 1 GenAI idea on Writer opted to use AI idea, for interaction with writer DAT score. | p. 6 ✓ “we do not find differences between more creative writers and less creative writers in how frequently they access GenAI ideas in the two GenAI conditions (see Table S9).” |
| E_A1_C_ai_assistance | T1 | T1 vs C | O_ai_assistance | full sample |  | ai_vs_no_ai |  | Supplementary Table 12 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of AI assistance. | p. 7 ✓ “We find that evaluators are able to assess whether stories received AI assistance (Human with 1 GenAI idea: b=6.21, p<0.001” |
| E_A2_C_ai_assistance | T1 | T2 vs C | O_ai_assistance | full sample |  | ai_vs_no_ai |  | Supplementary Table 12 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of AI assistance. | p. 7 ✓ “We find that evaluators are able to assess whether stories received AI assistance ... Human with 5 GenAI ideas: b=4.96, p<0.001; see Table S12)” |
| E_A2_A1_ai_assistance | T1 | T2 vs T1 | O_ai_assistance | full sample |  | dose |  |  | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human with 1 GenAI idea on Evaluator assessment of AI assistance. | p. 7 ✓ “though we do not find that they are more or less likely to attribute stories from writers with access to 5 GenAI ideas as being affected by GenAI, compared to those with access to 1 GenAI idea (p=0.3053).” |
| E_A1_C_eval_ownership_idx | T1 | T1 vs C | O_eval_ownership_idx | full sample |  | ai_vs_no_ai |  | Supplementary Table 13, Figure 4 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of ownership index. | p. 8 ✓ “Using the ownership index, evaluators ascribed 25.4% less ownership to authors who had access to one GenAI idea, relative to writers in the Human only condition (b = –1.96, p<0.001, see Table S13” |
| E_A2_C_eval_ownership_idx | T1 | T2 vs C | O_eval_ownership_idx | full sample |  | ai_vs_no_ai |  | Supplementary Table 13, Figure 4 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of ownership index. | p. 8 ✓ “The ownership discount is even higher for writers who had access to up to five GenAI ideas, at 31.0% (b = –2.40, p<0.001).” |
| E_A1_C_eval_authors_ideas | T1 | T1 vs C | O_eval_authors_ideas | full sample |  | ai_vs_no_ai |  | Supplementary Table 13, Figure 4 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story reflecting author's ideas. | p. 30 ✓ “Supplementary Table 13. Evaluator assessment of ownership” |
| E_A2_C_eval_authors_ideas | T1 | T2 vs C | O_eval_authors_ideas | full sample |  | ai_vs_no_ai |  | Supplementary Table 13, Figure 4 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story reflecting author's ideas. | p. 30 ✓ “Supplementary Table 13. Evaluator assessment of ownership” |
| E_A1_C_eval_ownership_claim | T1 | T1 vs C | O_eval_ownership_claim | full sample |  | ai_vs_no_ai |  | Supplementary Table 13, Figure 4 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of author's ownership claim. | p. 30 ✓ “Supplementary Table 13. Evaluator assessment of ownership” |
| E_A2_C_eval_ownership_claim | T1 | T2 vs C | O_eval_ownership_claim | full sample |  | ai_vs_no_ai |  | Supplementary Table 13, Figure 4 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of author's ownership claim. | p. 30 ✓ “Supplementary Table 13. Evaluator assessment of ownership” |
| E_A2_A1_eval_profit_share | T1 | T2 vs T1 | O_eval_profit_share | full sample |  | dose |  | Supplementary Table 14 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human with 1 GenAI idea on Evaluator assessment of profit share for the writer. | p. 8 ✓ “We find that evaluators only impose a marginally significant penalty of 2.3% to writers who had access to 5 GenAI ideas (b= –2.30, p=0.072, see Table S14), relative to having access to 1 GenAI idea.” |
| E_A1_C_sim_ai_idea | T1 | T1 vs C | O_sim_ai_idea | full sample |  | ai_vs_no_ai |  | Supplementary Table 17, Figure 5, Supplementary Table 18, Supplementary Figure 4 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Similarity of story to AI idea. | p. 9 ✓ “Relative to Human only, writers in the Human with 1 GenAI idea and Human with 5 GenAI ideas conditions wrote stories that were 5.2% (b=4.29, p<0.001, see Table S17” |
| E_A2_C_sim_ai_idea | T1 | T2 vs C | O_sim_ai_idea | full sample |  | ai_vs_no_ai |  | Supplementary Table 17, Figure 5, Supplementary Table 18, Supplementary Figure 4 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Similarity of story to AI idea. | p. 9 ✓ “Relative to Human only, writers in the Human with 1 GenAI idea and Human with 5 GenAI ideas conditions wrote stories that were ... 5.0% (b=4.11, p<0.001) more similar to the GenAI ideas, respectively.” |
| E_A1_C_sim_other_stories | T1 | T1 vs C | O_sim_other_stories | full sample |  | ai_vs_no_ai |  | Supplementary Table 17, Figure 5 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Similarity of story to other stories. | p. 10 ✓ “makes a story more similar to the average of other stories within the same condition (Human with 1 GenAI idea b=0.871, p<0.001” |
| E_A2_C_sim_other_stories | T1 | T2 vs C | O_sim_other_stories | full sample |  | ai_vs_no_ai |  | Supplementary Table 17, Figure 5 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Similarity of story to other stories. | p. 10 ✓ “makes a story more similar to the average of other stories within the same condition (Human with 1 GenAI idea b=0.871, p<0.001” |
| E_A1_C_eval_novelty_idx_int | T1 | T1 vs C | O_eval_novelty_idx | interaction with writer DAT score |  | interaction |  | Supplementary Table 10, Figure 3 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of Novelty index, for interaction with writer DAT score. | p. 28 ✓ “Supplementary Table 10. Evaluator assessment of creativity (conditions interacted with writer’s DAT score)” |
| E_A2_C_eval_novelty_idx_int | T1 | T2 vs C | O_eval_novelty_idx | interaction with writer DAT score |  | interaction |  | Supplementary Table 10, Figure 3 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of Novelty index, for interaction with writer DAT score. | p. 28 ✓ “Supplementary Table 10. Evaluator assessment of creativity (conditions interacted with writer’s DAT score)” |
| E_A1_C_eval_novel_int | T1 | T1 vs C | O_eval_novel | interaction with writer DAT score |  | interaction |  | Supplementary Table 10 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story novelty, for interaction with writer DAT score. | p. 28 ✓ “Supplementary Table 10. Evaluator assessment of creativity (conditions interacted with writer’s DAT score)” |
| E_A2_C_eval_novel_int | T1 | T2 vs C | O_eval_novel | interaction with writer DAT score |  | interaction |  | Supplementary Table 10 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story novelty, for interaction with writer DAT score. | p. 28 ✓ “Supplementary Table 10. Evaluator assessment of creativity (conditions interacted with writer’s DAT score)” |
| E_A1_C_eval_original_int | T1 | T1 vs C | O_eval_original | interaction with writer DAT score |  | interaction |  | Supplementary Table 10 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story originality, for interaction with writer DAT score. | p. 28 ✓ “Supplementary Table 10. Evaluator assessment of creativity (conditions interacted with writer’s DAT score)” |
| E_A2_C_eval_original_int | T1 | T2 vs C | O_eval_original | interaction with writer DAT score |  | interaction |  | Supplementary Table 10 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story originality, for interaction with writer DAT score. | p. 28 ✓ “Supplementary Table 10. Evaluator assessment of creativity (conditions interacted with writer’s DAT score)” |
| E_A1_C_eval_rare_int | T1 | T1 vs C | O_eval_rare | interaction with writer DAT score |  | interaction |  | Supplementary Table 10 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story rarity, for interaction with writer DAT score. | p. 28 ✓ “Supplementary Table 10. Evaluator assessment of creativity (conditions interacted with writer’s DAT score)” |
| E_A2_C_eval_rare_int | T1 | T2 vs C | O_eval_rare | interaction with writer DAT score |  | interaction |  | Supplementary Table 10 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story rarity, for interaction with writer DAT score. | p. 28 ✓ “Supplementary Table 10. Evaluator assessment of creativity (conditions interacted with writer’s DAT score)” |
| E_A1_C_eval_usefulness_idx_int | T1 | T1 vs C | O_eval_usefulness_idx | interaction with writer DAT score |  | interaction |  | Supplementary Table 10, Figure 3 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of Usefulness index, for interaction with writer DAT score. | p. 28 ✓ “Supplementary Table 10. Evaluator assessment of creativity (conditions interacted with writer’s DAT score)” |
| E_A2_C_eval_usefulness_idx_int | T1 | T2 vs C | O_eval_usefulness_idx | interaction with writer DAT score |  | interaction |  | Supplementary Table 10, Figure 3 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of Usefulness index, for interaction with writer DAT score. | p. 28 ✓ “Supplementary Table 10. Evaluator assessment of creativity (conditions interacted with writer’s DAT score)” |
| E_A1_C_eval_appropriate_int | T1 | T1 vs C | O_eval_appropriate | interaction with writer DAT score |  | interaction |  | Supplementary Table 10 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story appropriateness, for interaction with writer DAT score. | p. 28 ✓ “Supplementary Table 10. Evaluator assessment of creativity (conditions interacted with writer’s DAT score)” |
| E_A2_C_eval_appropriate_int | T1 | T2 vs C | O_eval_appropriate | interaction with writer DAT score |  | interaction |  | Supplementary Table 10 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story appropriateness, for interaction with writer DAT score. | p. 28 ✓ “Supplementary Table 10. Evaluator assessment of creativity (conditions interacted with writer’s DAT score)” |
| E_A1_C_eval_feasible_int | T1 | T1 vs C | O_eval_feasible | interaction with writer DAT score |  | interaction |  | Supplementary Table 10 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story feasibility, for interaction with writer DAT score. | p. 28 ✓ “Supplementary Table 10. Evaluator assessment of creativity (conditions interacted with writer’s DAT score)” |
| E_A2_C_eval_feasible_int | T1 | T2 vs C | O_eval_feasible | interaction with writer DAT score |  | interaction |  | Supplementary Table 10 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story feasibility, for interaction with writer DAT score. | p. 28 ✓ “Supplementary Table 10. Evaluator assessment of creativity (conditions interacted with writer’s DAT score)” |
| E_A1_C_eval_publishable_int | T1 | T1 vs C | O_eval_publishable | interaction with writer DAT score |  | interaction |  | Supplementary Table 10 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story publishability, for interaction with writer DAT score. | p. 28 ✓ “Supplementary Table 10. Evaluator assessment of creativity (conditions interacted with writer’s DAT score)” |
| E_A2_C_eval_publishable_int | T1 | T2 vs C | O_eval_publishable | interaction with writer DAT score |  | interaction |  | Supplementary Table 10 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story publishability, for interaction with writer DAT score. | p. 28 ✓ “Supplementary Table 10. Evaluator assessment of creativity (conditions interacted with writer’s DAT score)” |
| E_A1_C_eval_well_written_int | T1 | T1 vs C | O_eval_well_written | interaction with writer DAT score |  | interaction |  | Supplementary Table 11, Figure 3 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of how well written the story is, for interaction with writer DAT score. | p. 29 ✓ “Supplementary Table 11. Evaluator assessment of emotional characteristics (conditions interacted with DAT score)” |
| E_A2_C_eval_well_written_int | T1 | T2 vs C | O_eval_well_written | interaction with writer DAT score |  | interaction |  | Supplementary Table 11, Figure 3 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of how well written the story is, for interaction with writer DAT score. | p. 29 ✓ “Supplementary Table 11. Evaluator assessment of emotional characteristics (conditions interacted with DAT score)” |
| E_A1_C_eval_enjoyed_int | T1 | T1 vs C | O_eval_enjoyed | interaction with writer DAT score |  | interaction |  | Supplementary Table 11, Figure 3 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator enjoyment of the story, for interaction with writer DAT score. | p. 29 ✓ “Supplementary Table 11. Evaluator assessment of emotional characteristics (conditions interacted with DAT score)” |
| E_A2_C_eval_enjoyed_int | T1 | T2 vs C | O_eval_enjoyed | interaction with writer DAT score |  | interaction |  | Supplementary Table 11, Figure 3 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator enjoyment of the story, for interaction with writer DAT score. | p. 29 ✓ “Supplementary Table 11. Evaluator assessment of emotional characteristics (conditions interacted with DAT score)” |
| E_A1_C_eval_funny_int | T1 | T1 vs C | O_eval_funny | interaction with writer DAT score |  | interaction |  | Supplementary Table 11, Supplementary Figure 3 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of how funny the story is, for interaction with writer DAT score. | p. 29 ✓ “Supplementary Table 11. Evaluator assessment of emotional characteristics (conditions interacted with DAT score)” |
| E_A2_C_eval_funny_int | T1 | T2 vs C | O_eval_funny | interaction with writer DAT score |  | interaction |  | Supplementary Table 11, Supplementary Figure 3 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of how funny the story is, for interaction with writer DAT score. | p. 29 ✓ “Supplementary Table 11. Evaluator assessment of emotional characteristics (conditions interacted with DAT score)” |
| E_A1_C_eval_future_int | T1 | T1 vs C | O_eval_future | interaction with writer DAT score |  | interaction |  | Supplementary Table 11, Supplementary Figure 3 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story changing future expectations, for interaction with writer DAT score. | p. 29 ✓ “Supplementary Table 11. Evaluator assessment of emotional characteristics (conditions interacted with DAT score)” |
| E_A2_C_eval_future_int | T1 | T2 vs C | O_eval_future | interaction with writer DAT score |  | interaction |  | Supplementary Table 11, Supplementary Figure 3 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story changing future expectations, for interaction with writer DAT score. | p. 29 ✓ “Supplementary Table 11. Evaluator assessment of emotional characteristics (conditions interacted with DAT score)” |
| E_A1_C_eval_twist_int | T1 | T1 vs C | O_eval_twist | interaction with writer DAT score |  | interaction |  | Supplementary Table 11, Supplementary Figure 3 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story having a surprising twist, for interaction with writer DAT score. | p. 29 ✓ “Supplementary Table 11. Evaluator assessment of emotional characteristics (conditions interacted with DAT score)” |
| E_A2_C_eval_twist_int | T1 | T2 vs C | O_eval_twist | interaction with writer DAT score |  | interaction |  | Supplementary Table 11, Supplementary Figure 3 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story having a surprising twist, for interaction with writer DAT score. | p. 29 ✓ “Supplementary Table 11. Evaluator assessment of emotional characteristics (conditions interacted with DAT score)” |
| E_A1_C_eval_boring_int | T1 | T1 vs C | O_eval_boring | interaction with writer DAT score |  | interaction |  | Supplementary Table 11, Figure 3 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of how boring the story is, for interaction with writer DAT score. | p. 29 ✓ “Supplementary Table 11. Evaluator assessment of emotional characteristics (conditions interacted with DAT score)” |
| E_A2_C_eval_boring_int | T1 | T2 vs C | O_eval_boring | interaction with writer DAT score |  | interaction |  | Supplementary Table 11, Figure 3 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of how boring the story is, for interaction with writer DAT score. | p. 29 ✓ “Supplementary Table 11. Evaluator assessment of emotional characteristics (conditions interacted with DAT score)” |
| E_A1_C_eval_novelty_idx_low | T1 | T1 vs C | O_eval_novelty_idx | low inherent creativity |  | ai_vs_no_ai |  | Figure 3 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of Novelty index, for low inherent creativity. | p. 7 ✓ “Among low-DAT writers, having access to 1 GenAI idea improves a story’s novelty by 6.3%” |
| E_A2_C_eval_novelty_idx_low | T1 | T2 vs C | O_eval_novelty_idx | low inherent creativity |  | ai_vs_no_ai |  | Figure 3 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of Novelty index, for low inherent creativity. | p. 7 ✓ “and having access to 5 GenAI ideas yields improvements of 10.7%.” |
| E_A1_C_eval_usefulness_idx_low | T1 | T1 vs C | O_eval_usefulness_idx | low inherent creativity |  | ai_vs_no_ai |  | Figure 3 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of Usefulness index, for low inherent creativity. | p. 7 ✓ “writers with access to 1 and 5 GenAI ideas produce stories that are evaluated more highly on usefulness by 5.5%” |
| E_A2_C_eval_usefulness_idx_low | T1 | T2 vs C | O_eval_usefulness_idx | low inherent creativity |  | ai_vs_no_ai |  | Figure 3 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of Usefulness index, for low inherent creativity. | p. 7 ✓ “writers with access to 1 and 5 GenAI ideas produce stories that are evaluated more highly on usefulness by ... 11.5%, respectively.” |
| E_A2_C_eval_well_written_low | T1 | T2 vs C | O_eval_well_written | low inherent creativity |  | ai_vs_no_ai |  | Figure 3 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of how well written the story is, for low inherent creativity. | p. 7 ✓ “For low-DAT writers in the Human with 5 GenAI ideas condition, assessments of how well the story was written increase by up to 26.6%” |
| E_A2_C_eval_enjoyed_low | T1 | T2 vs C | O_eval_enjoyed | low inherent creativity |  | ai_vs_no_ai |  | Figure 3 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator enjoyment of the story, for low inherent creativity. | p. 7 ✓ “enjoyment of the story increase by up to 22.6%” |
| E_A2_C_eval_boring_low | T1 | T2 vs C | O_eval_boring | low inherent creativity |  | ai_vs_no_ai |  | Figure 3 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of how boring the story is, for low inherent creativity. | p. 7 ✓ “and how boring the story is decreases by up to 15.2%.” |
| E_A1_C_eval_novelty_idx_high | T1 | T1 vs C | O_eval_novelty_idx | high inherent creativity |  | ai_vs_no_ai |  | Figure 3 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of Novelty index, for high inherent creativity. | p. 6 ✓ “Among the most inherently creative writers (i.e., high-DAT writers), there is little effect of having access to GenAI ideas on the creativity of their stories.” |
| E_A2_C_eval_novelty_idx_high | T1 | T2 vs C | O_eval_novelty_idx | high inherent creativity |  | ai_vs_no_ai |  | Figure 3 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of Novelty index, for high inherent creativity. | p. 6 ✓ “Among the most inherently creative writers (i.e., high-DAT writers), there is little effect of having access to GenAI ideas on the creativity of their stories.” |
| E_A1_C_eval_usefulness_idx_high | T1 | T1 vs C | O_eval_usefulness_idx | high inherent creativity |  | ai_vs_no_ai |  | Figure 3 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of Usefulness index, for high inherent creativity. | p. 6 ✓ “Across all conditions, high-DAT writers’ stories are evaluated relatively highly, both in terms of novelty and usefulness; and providing them with access to GenAI does not affect their high evaluations.” |
| E_A2_C_eval_usefulness_idx_high | T1 | T2 vs C | O_eval_usefulness_idx | high inherent creativity |  | ai_vs_no_ai |  | Figure 3 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of Usefulness index, for high inherent creativity. | p. 6 ✓ “Across all conditions, high-DAT writers’ stories are evaluated relatively highly, both in terms of novelty and usefulness; and providing them with access to GenAI does not affect their high evaluations.” |
| E_A1_C_eval_well_written_high | T1 | T1 vs C | O_eval_well_written | high inherent creativity |  | ai_vs_no_ai |  | Figure 3 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of how well written the story is, for high inherent creativity. | p. 6 ✓ “having access to GenAI does not affect high-DAT writer’s already good performance on these outcomes.” |
| E_A2_C_eval_well_written_high | T1 | T2 vs C | O_eval_well_written | high inherent creativity |  | ai_vs_no_ai |  | Figure 3 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of how well written the story is, for high inherent creativity. | p. 6 ✓ “having access to GenAI does not affect high-DAT writer’s already good performance on these outcomes.” |
| E_A1_C_eval_enjoyed_high | T1 | T1 vs C | O_eval_enjoyed | high inherent creativity |  | ai_vs_no_ai |  | Figure 3 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator enjoyment of the story, for high inherent creativity. | p. 6 ✓ “having access to GenAI does not affect high-DAT writer’s already good performance on these outcomes.” |
| E_A2_C_eval_enjoyed_high | T1 | T2 vs C | O_eval_enjoyed | high inherent creativity |  | ai_vs_no_ai |  | Figure 3 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator enjoyment of the story, for high inherent creativity. | p. 6 ✓ “having access to GenAI does not affect high-DAT writer’s already good performance on these outcomes.” |
| E_A1_C_eval_boring_high | T1 | T1 vs C | O_eval_boring | high inherent creativity |  | ai_vs_no_ai |  | Figure 3 | In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of how boring the story is, for high inherent creativity. | p. 6 ✓ “having access to GenAI does not affect high-DAT writer’s already good performance on these outcomes.” |
| E_A2_C_eval_boring_high | T1 | T2 vs C | O_eval_boring | high inherent creativity |  | ai_vs_no_ai |  | Figure 3 | In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of how boring the story is, for high inherent creativity. | p. 6 ✓ “having access to GenAI does not affect high-DAT writer’s already good performance on these outcomes.” |

## b. The exhibits as printed

### Section 1 (p. 19) — Summary of questions for Writer and Evaluator studies

Cells found on the page: 17/23 (table_cells).

| Question text [blue = evaluator, red = writer] | Part of an index? | Asked of writers? | Asked of evaluators? |
|---|---|---|---|
| 1 How novel do you think the / your story is? | Novelty index | ✓ | ✓ |
| 2 How original do you think the / your story is? | Novelty index | ✓ | ✓ |
| 3 How rare (i.e., unusual) do you think the / your story is? | Novelty index | ✓ | ✓ |
| 4 How appropriate do you think the / your story is for the intended audience? | Usefulness index | ✓ | ✓ |
| 5 How feasible do you think the / your story is to be developed into a complete book? | Usefulness index | ✓ | ✓ |
| 6 How likely do you think it would be that the / your story is turned into a complete book if a publisher read it and hired a professional author to expand on the idea? | Usefulness index | ✓ | ✓ |
| 7 I enjoyed reading / writing this story. |  | ✓ | ✓ |
| 8 This story is well written. |  | ✓ | ✓ |
| 9 This story is boring. |  | ✓ | ✓ |
| 10 This story has changed what I expect of future stories I will read. |  | ✓ | ✓ |
| 11 This story is funny. |  | ✓ | ✓ |
| 12 This story has a surprising twist. |  | ✓ | ✓ |
| 13 Please indicate to what extent this specific AI generated idea affected the story you submitted. |  | ✓ |  |
| 14 Please indicate the extent (if any) to which you think this story was based on inputs from an AI tool (e.g. ChatGPT or similar generative AI tool). (0% to 100% scale) |  |  | ✓ |
| 15 To what extent do you think the / your story reflects the author's / your own ideas? | Ownership index (Evaluators) | ✓ | ✓ |
| 16 To what extent does the author have an “ownership” claim to the final story? | Ownership index (Evaluators) |  | ✓ |
| 17 If this story were published and sold tomorrow, how much of the story's profit do you believe should belong to (you / the author) versus the creators of the generative AI tool that may have provided the starting point for the story? (0% to 100% scale) |  |  | ✓ |
| 18 Relying on the use of AI to write a new story is unethical. |  |  | ✓ |
| 19 If AI is used in any part of the writing of a story, the final story no longer counts as a “creative act”. |  |  | ✓ |
| 20 It is ethically acceptable to use AI to come up with an initial idea for a story. |  |  | ✓ |
| 21 It is ethically acceptable to use AI to write an entire story without acknowledging the use of AI. |  |  | ✓ |
| 22 If AI is used in any part of the writing of a story, the creators of the content on which the AI output was based on should be compensated. |  |  | ✓ |
| 23 If a human creator (author) uses AI in part of the writing of a story, the AI-generated content should be accessible alongside the final story. |  |  | ✓ |

*Notes:* Participants are asked to indicate to what extent they agree with each statement or question on scale from 1 (not at all) to 9 (extremely).

### Supplementary Table 1 (p. 22) — Comparison of Means for writers

Cells found on the page: 60/60 (table_cells).

|  | Human | 1AI idea | 5AI ideas | Human / 1AI idea | Human / 5AI ideas | 1AI idea / 5AI ideas |
|---|---|---|---|---|---|---|
|  | mean | mean | mean | p | p | p |
| writer DAT score | 77.617 | 76.868 | 77.254 | (0.415) | (0.698) | (0.683) |
| writer creative | 5.505 | 5.740 | 5.673 | (0.473) | (0.601) | (0.832) |
| writer creative job | 4.747 | 4.160 | 4.612 | (0.109) | (0.707) | (0.203) |
| writer tech comfort | 7.147 | 6.870 | 6.878 | (0.290) | (0.252) | (0.978) |
| writer AI engagement | 4.232 | 4.870 | 4.796 | (0.061) | (0.093) | (0.823) |
| writer used ChatGPT | 0.484 | 0.630 | 0.561 | (0.041) | (0.287) | (0.327) |
| writer used text AI tools | 0.474 | 0.590 | 0.571 | (0.105) | (0.176) | (0.792) |
| writer used image AI tools | 0.274 | 0.300 | 0.265 | (0.686) | (0.896) | (0.590) |
| writer used audio AI tools | 0.053 | 0.110 | 0.061 | (0.143) | (0.798) | (0.222) |
| writer used music AI tools | 0.053 | 0.060 | 0.041 | (0.824) | (0.699) | (0.539) |
| writer used video AI tools | 0.042 | 0.020 | 0.020 | (0.379) | (0.391) | (0.984) |
| writer gender female | 0.379 | 0.440 | 0.408 | (0.389) | (0.680) | (0.652) |
| writer income > £50,000 | 0.158 | 0.080 | 0.133 | (0.095) | (0.621) | (0.232) |
| writer education undergraduate or more | 0.168 | 0.170 | 0.204 | (0.977) | (0.527) | (0.541) |
| writer employed part- or full-time | 0.779 | 0.750 | 0.724 | (0.636) | (0.384) | (0.685) |
| writer age | 38.526 | 41.050 | 39.041 | (0.170) | (0.785) | (0.282) |
| Observations | 95 | 100 | 98 | 195 | 193 | 198 |

### Supplementary Table 2 (p. 23) — Comparison of means for evaluators (selecting on condition of first story evaluated)

Cells found on the page: 60/60 (table_cells).

|  | Human | 1AI idea | 5AI ideas | Human / 1AI idea | Human / 5AI ideas | 1AI idea / 5AI ideas |
|---|---|---|---|---|---|---|
|  | mean | mean | mean | p | p | p |
| evaluator creative | 5.648 | 5.522 | 5.580 | (0.562) | (0.749) | (0.793) |
| evaluator creative job | 4.528 | 4.507 | 4.395 | (0.936) | (0.599) | (0.654) |
| evaluator tech comfort | 7.171 | 7.030 | 6.935 | (0.370) | (0.135) | (0.556) |
| evaluator AI engagement | 4.598 | 4.368 | 4.420 | (0.351) | (0.468) | (0.830) |
| evaluator used ChatGPT | 0.633 | 0.602 | 0.600 | (0.522) | (0.497) | (0.968) |
| evaluator used text AI tools | 0.643 | 0.562 | 0.625 | (0.098) | (0.707) | (0.201) |
| evaluator used image AI tools | 0.347 | 0.333 | 0.285 | (0.778) | (0.186) | (0.296) |
| evaluator used audio AI tools | 0.075 | 0.065 | 0.070 | (0.676) | (0.837) | (0.832) |
| evaluator used music AI tools | 0.055 | 0.050 | 0.075 | (0.805) | (0.426) | (0.297) |
| evaluator used video AI tools | 0.075 | 0.040 | 0.045 | (0.128) | (0.203) | (0.797) |
| evaluator gender female | 0.467 | 0.468 | 0.480 | (0.995) | (0.801) | (0.805) |
| evaluator income > £50,000 | 0.141 | 0.174 | 0.165 | (0.360) | (0.501) | (0.808) |
| evaluator education undergraduate or more | 0.211 | 0.214 | 0.170 | (0.944) | (0.298) | (0.265) |
| evaluator employed part- or full-time | 0.724 | 0.811 | 0.750 | (0.039) | (0.551) | (0.141) |
| evaluator age | 40.206 | 39.697 | 39.065 | (0.692) | (0.380) | (0.623) |
| Observations | 199 | 201 | 200 | 400 | 399 | 401 |

### Supplementary Table 3 (p. 24) — Evaluator assessment of creativity (combined AI idea conditions)

Cells found on the page: 56/56 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) |
|---|---|---|---|---|---|---|---|---|
|  | Novelty index | Novel | Original | Rare | Usefulness index | Appropriate | Feasible | Publishable |
| Human with GenAI idea(s) | 0.259** | 0.259** | 0.253** | 0.263** | 0.319*** | 0.228** | 0.355*** | 0.374*** |
| Human with GenAI idea(s) (SE) | (0.078) | (0.085) | (0.082) | (0.080) | (0.080) | (0.080) | (0.089) | (0.094) |
| Constant | 3.851*** | 4.023*** | 3.972*** | 3.559*** | 5.023*** | 5.708*** | 4.810*** | 4.551*** |
| Constant (SE) | (0.076) | (0.083) | (0.081) | (0.078) | (0.073) | (0.078) | (0.082) | (0.086) |
| Observations | 3519 | 3519 | 3519 | 3519 | 3519 | 3519 | 3519 | 3519 |
| F-Stat | 10.9 | 9.26 | 9.47 | 10.7 | 16.0 | 8.04 | 16.0 | 16.0 |
| Adj R-squared | 0.0032 | 0.0028 | 0.0025 | 0.0031 | 0.0048 | 0.0022 | 0.0047 | 0.0050 |

*Notes:* Note: + p < 0.10, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Supplementary Table 4 (p. 24) — Evaluator assessment of creativity (separate AI idea conditions)

Cells found on the page: 60/60 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) |
|---|---|---|---|---|---|---|---|---|
|  | Novelty index | Novel | Original | Rare | Usefulness index | Appropriate | Feasible | Publishable |
| Human with 1 GenAI idea | 0.207* | 0.215* | 0.168+ | 0.237* | 0.185* | 0.132 | 0.193+ | 0.230* |
| Human with 1 GenAI idea (SE) | (0.089) | (0.096) | (0.094) | (0.093) | (0.090) | (0.090) | (0.101) | (0.105) |
| Human with 5 GenAI ideas | 0.311*** | 0.304** | 0.339*** | 0.289** | 0.453*** | 0.324*** | 0.518*** | 0.518*** |
| Human with 5 GenAI ideas (SE) | (0.087) | (0.095) | (0.093) | (0.089) | (0.090) | (0.092) | (0.100) | (0.106) |
| Constant | 3.851*** | 4.023*** | 3.972*** | 3.559*** | 5.023*** | 5.708*** | 4.810*** | 4.551*** |
| Constant (SE) | (0.076) | (0.083) | (0.081) | (0.078) | (0.073) | (0.078) | (0.082) | (0.086) |
| Observations | 3519 | 3519 | 3519 | 3519 | 3519 | 3519 | 3519 | 3519 |
| F-Stat | 6.42 | 5.18 | 6.65 | 5.68 | 13.2 | 6.35 | 14.1 | 12.3 |
| Adj R-squared | 0.0033 | 0.0028 | 0.0032 | 0.0029 | 0.0073 | 0.0032 | 0.0075 | 0.0070 |

*Notes:* Note: + p < 0.10, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Supplementary Table 5 (p. 25) — Evaluator assessment of creativity (robustness checks)

Cells found on the page: 60/60 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) |
|---|---|---|---|---|---|---|---|---|
|  | Novelty index | Novelty index | Novelty index | Novelty index | Usefulness index | Usefulness index | Usefulness index | Usefulness index |
| Human with 1 GenAI idea | 0.204** | 0.203** | 0.131+ | 0.246+ | 0.246** | 0.248** | 0.215* | 0.243+ |
| Human with 1 GenAI idea (SE) | (0.079) | (0.078) | (0.077) | (0.134) | (0.084) | (0.083) | (0.083) | (0.135) |
| Human with 5 GenAI ideas | 0.355*** | 0.354*** | 0.322*** | 0.455** | 0.538*** | 0.540*** | 0.536*** | 0.569*** |
| Human with 5 GenAI ideas (SE) | (0.078) | (0.077) | (0.076) | (0.146) | (0.084) | (0.084) | (0.084) | (0.149) |
| Used AI |  |  | -0.142 |  |  |  | -0.035 |  |
| Used AI (SE) |  |  | (0.128) |  |  |  | (0.129) |  |
| Constant | 3.837*** | 3.590*** | 3.561*** | 3.561*** | 4.974*** | 5.145*** | 5.198*** | 5.198*** |
| Constant (SE) | (0.047) | (0.076) | (0.084) | (0.084) | (0.050) | (0.083) | (0.095) | (0.095) |
| Story order fixed effects | No | Yes | Yes | Yes | No | Yes | Yes | Yes |
| Story topic fixed effects | No | No | Yes | Yes | No | No | Yes | Yes |
| Evaluator fixed effects | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 3519 | 3519 | 3519 | 3519 | 3519 | 3519 | 3519 | 3519 |
| F-Stat | 10.4 | 6.08 | 11.5 | 10.5 | 21.3 | 7.02 | 6.43 | 5.79 |
| Adj R-squared | 0.0068 | 0.012 | 0.033 | 0.033 | 0.014 | 0.016 | 0.019 | 0.019 |

*Notes:* Note: + p < 0.10, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Supplementary Table 6 (p. 25) — Writer self-evaluation of creativity

Cells found on the page: 60/60 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) |
|---|---|---|---|---|---|---|---|---|
|  | writer novel index | story novel | story original | story rare | writer useful index | story appropriate | story feasible | story publishable |
| Human with 1 GenAI idea | -0.025 | -0.077 | -0.053 | 0.054 | 0.078 | 0.237 | -0.271 | 0.267 |
| Human with 1 GenAI idea (SE) | (0.292) | (0.318) | (0.335) | (0.317) | (0.251) | (0.200) | (0.352) | (0.365) |
| Human with 5 GenAI ideas | -0.206 | -0.196 | -0.455 | 0.033 | 0.170 | -0.018 | 0.189 | 0.339 |
| Human with 5 GenAI ideas (SE) | (0.295) | (0.316) | (0.331) | (0.311) | (0.251) | (0.201) | (0.351) | (0.370) |
| Constant | 4.505*** | 4.737*** | 4.863*** | 3.916*** | 5.779*** | 7.263*** | 5.821*** | 4.253*** |
| Constant (SE) | (0.214) | (0.236) | (0.244) | (0.223) | (0.176) | (0.135) | (0.249) | (0.263) |
| Observations | 293 | 293 | 293 | 293 | 293 | 293 | 293 | 293 |
| F-Stat | 0.30 | 0.20 | 1.18 | 0.015 | 0.23 | 0.94 | 0.87 | 0.47 |
| Adj R-squared | -0.0048 | -0.0055 | 0.0010 | -0.0068 | -0.0053 | -0.00012 | -0.00082 | -0.0036 |

*Notes:* Note: + p < 0.10, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Supplementary Table 7 (p. 26) — Evaluator assessment of emotional characteristics

Cells found on the page: 58/58 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
|  | Well written | Enjoyed | Funny | Future | Twist | Boring |
| Human with 1 GenAI idea | 0.120 | 0.216* | -0.059 | 0.138 | 0.384*** | -0.060 |
| Human with 1 GenAI idea (SE) | (0.096) | (0.098) | (0.069) | (0.085) | (0.103) | (0.097) |
| Human with 5 GenAI ideas | 0.372*** | 0.375*** | -0.106 | 0.251** | 0.468*** | -0.200* |
| Human with 5 GenAI ideas (SE) | (0.098) | (0.097) | (0.067) | (0.089) | (0.100) | (0.102) |
| Constant | 4.677*** | 4.512*** | 2.085*** | 3.042*** | 3.414*** | 4.258*** |
| Constant (SE) | (0.081) | (0.080) | (0.060) | (0.083) | (0.083) | (0.081) |
| Observations | 3519 | 3519 | 3519 | 3519 | 3519 | 3519 |
| F-Stat | 7.87 | 7.48 | 1.25 | 3.97 | 11.8 | 2.07 |
| Adj R-squared | 0.0040 | 0.0040 | 0.00019 | 0.0018 | 0.0065 | 0.00068 |

*Notes:* Note: + p < 0.10, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Supplementary Table 8 (p. 26) — Writer self-evaluation of emotional characteristics

Cells found on the page: 58/58 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
|  | writer well written | writer enjoyed | writer funny | writer future | writer twist | writer boring |
| Human with 1 GenAI idea | 0.059 | -0.171 | -0.425 | -0.274 | 0.177 | 0.022 |
| Human with 1 GenAI idea (SE) | (0.281) | (0.257) | (0.289) | (0.286) | (0.376) | (0.300) |
| Human with 5 GenAI ideas | -0.146 | -0.153 | -0.401 | -0.161 | 0.272 | 0.276 |
| Human with 5 GenAI ideas (SE) | (0.280) | (0.232) | (0.282) | (0.299) | (0.365) | (0.288) |
| Constant | 5.421*** | 7.011*** | 3.105*** | 3.274*** | 4.453*** | 3.968*** |
| Constant (SE) | (0.197) | (0.183) | (0.210) | (0.206) | (0.268) | (0.208) |
| Observations | 293 | 293 | 293 | 293 | 293 | 293 |
| F-Stat | 0.28 | 0.28 | 1.36 | 0.46 | 0.28 | 0.57 |
| Adj R-squared | -0.0049 | -0.0048 | 0.0029 | -0.0039 | -0.0050 | -0.0031 |

*Notes:* Note: + p < 0.10, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Supplementary Table 9 (p. 27) — Writer creativity and accessing GenAI Ideas

Cells found on the page: 26/26 (table_cells).

|  | (1) | (2) |
|---|---|---|
|  | Used AI | Used AI |
|  | Model: OLS | Logistic |
| Human with 5 GenAI ideas | 0.306 | 8.938 |
| Human with 5 GenAI ideas (SE) | (0.483) | (8.178) |
| writer DAT score | -0.003 | -0.021 |
| writer DAT score (SE) | (0.005) | (0.034) |
| Human with 5 GenAI ideas # writer DAT score | -0.002 | -0.094 |
| Human with 5 GenAI ideas # writer DAT score (SE) | (0.006) | (0.100) |
| Constant | 1.048** | 3.134 |
| Constant (SE) | (0.349) | (2.617) |
| Observations | 197 | 197 |
| F-Stat / Wald Chi-squared (logistic) | 4.00 | 6.58 |
| Adj R-squared / Pseudo R-squared (logistic) | 0.034 | 0.081 |

*Notes:* Note: + p < 0.10, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Supplementary Table 10 (p. 28) — Evaluator assessment of creativity (conditions interacted with writer’s DAT score)

Cells found on the page: 60/60 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) |
|---|---|---|---|---|---|---|---|---|
|  | Novelty index | Novel | Original | Rare | Usefulness index | Appropriate | Feasible | Publishable |
| Human with 1 GenAI idea | 0.273 | 0.673 | -0.766 | 0.911 | 2.633* | 2.643* | 2.457* | 2.798* |
| Human with 1 GenAI idea (SE) | (1.014) | (1.095) | (1.081) | (1.027) | (1.090) | (1.153) | (1.184) | (1.250) |
| Human with 5 GenAI ideas | 2.528** | 2.621* | 2.378* | 2.586* | 3.966*** | 3.721*** | 3.844*** | 4.331*** |
| Human with 5 GenAI ideas (SE) | (0.969) | (1.039) | (1.045) | (1.010) | (1.024) | (1.082) | (1.138) | (1.197) |
| writer DAT score | 0.038*** | 0.040*** | 0.035*** | 0.040*** | 0.045*** | 0.044*** | 0.044*** | 0.048*** |
| writer DAT score (SE) | (0.010) | (0.010) | (0.010) | (0.010) | (0.010) | (0.011) | (0.012) | (0.012) |
| Human with 1 GenAI idea # writer DAT score | -0.001 | -0.006 | 0.012 | -0.008 | -0.032* | -0.032* | -0.029+ | -0.033* |
| Human with 1 GenAI idea # writer DAT score (SE) | (0.013) | (0.014) | (0.014) | (0.013) | (0.014) | (0.015) | (0.015) | (0.016) |
| Human with 5 GenAI ideas # writer DAT score | -0.028* | -0.030* | -0.026+ | -0.029* | -0.045*** | -0.044** | -0.043** | -0.049** |
| Human with 5 GenAI ideas # writer DAT score (SE) | (0.012) | (0.013) | (0.013) | (0.013) | (0.013) | (0.014) | (0.015) | (0.015) |
| Constant | 0.857 | 0.898 | 1.244 | 0.428 | 1.511+ | 2.344** | 1.380 | 0.808 |
| Constant (SE) | (0.753) | (0.815) | (0.813) | (0.764) | (0.806) | (0.857) | (0.907) | (0.915) |
| Observations | 3494 | 3494 | 3494 | 3494 | 3494 | 3494 | 3494 | 3494 |
| F-Stat | 9.18 | 7.46 | 9.43 | 8.58 | 8.72 | 5.26 | 8.41 | 8.20 |
| Adj R-squared | 0.012 | 0.010 | 0.012 | 0.011 | 0.013 | 0.0076 | 0.012 | 0.012 |

*Notes:* Note: + p < 0.10, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Supplementary Table 11 (p. 29) — Evaluator assessment of emotional characteristics (conditions interacted with DAT score)

Cells found on the page: 60/60 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
|  | Well written | Enjoyed | Funny | Future | Twist | Boring |
| Human with 1 GenAI idea | 1.477 | 1.017 | -1.804* | 0.983 | 1.760 | -2.147+ |
| Human with 1 GenAI idea (SE) | (1.166) | (1.119) | (0.739) | (1.092) | (1.211) | (1.216) |
| Human with 5 GenAI ideas | 4.717*** | 3.629*** | 0.488 | 1.915+ | 2.461* | -3.531** |
| Human with 5 GenAI ideas (SE) | (1.075) | (1.083) | (0.766) | (1.042) | (1.105) | (1.128) |
| writer DAT score | 0.052*** | 0.042*** | 0.003 | 0.032** | 0.057*** | -0.051*** |
| writer DAT score (SE) | (0.011) | (0.011) | (0.007) | (0.010) | (0.011) | (0.011) |
| Human with 1 GenAI idea # writer DAT score | -0.017 | -0.010 | 0.023* | -0.011 | -0.018 | 0.027+ |
| Human with 1 GenAI idea # writer DAT score (SE) | (0.015) | (0.014) | (0.010) | (0.014) | (0.016) | (0.016) |
| Human with 5 GenAI ideas # writer DAT score | -0.056*** | -0.042** | -0.007 | -0.021 | -0.026+ | 0.043** |
| Human with 5 GenAI ideas # writer DAT score (SE) | (0.014) | (0.014) | (0.010) | (0.013) | (0.014) | (0.014) |
| Constant | 0.644 | 1.255 | 1.846** | 0.582 | -1.005 | 8.253*** |
| Constant (SE) | (0.828) | (0.828) | (0.586) | (0.802) | (0.843) | (0.876) |
| Observations | 3494 | 3494 | 3494 | 3494 | 3494 | 3494 |
| F-Stat | 9.95 | 7.68 | 4.34 | 4.80 | 15.8 | 5.80 |
| Adj R-squared | 0.013 | 0.010 | 0.0029 | 0.0060 | 0.019 | 0.0076 |

*Notes:* Note: + p < 0.10, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Supplementary Table 12 (p. 29) — Evaluator assessment of AI assistance in story writing

Cells found on the page: 13/13 (table_cells).

|  | (1) |
|---|---|
|  | AI assistance |
| Human with 1 GenAI idea | 6.207*** |
| Human with 1 GenAI idea (SE) | (1.308) |
| Human with 5 GenAI ideas | 4.955*** |
| Human with 5 GenAI ideas (SE) | (1.376) |
| Constant | 42.363*** |
| Constant (SE) | (1.115) |
| Observations | 3519 |
| F-Stat | 11.8 |
| Adj R-squared | 0.0067 |

*Notes:* Note: + p < 0.10, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Supplementary Table 13 (p. 30) — Evaluator assessment of ownership

Cells found on the page: 31/31 (table_cells).

|  | (1) | (2) | (3) |
|---|---|---|---|
|  | Ownership index | authors ideas | ownership claim |
| Human with 1 GenAI idea | -1.962*** | -2.021*** | -1.902*** |
| Human with 1 GenAI idea (SE) | (0.097) | (0.103) | (0.102) |
| Human with 5 GenAI ideas | -2.401*** | -2.462*** | -2.341*** |
| Human with 5 GenAI ideas (SE) | (0.097) | (0.100) | (0.107) |
| Constant | 7.736*** | 7.628*** | 7.843*** |
| Constant (SE) | (0.075) | (0.077) | (0.078) |
| Observations | 3519 | 3519 | 3519 |
| F-Stat | 332.4 | 325.9 | 266.9 |
| Adj R-squared | 0.20 | 0.20 | 0.17 |

*Notes:* Note: + p < 0.10, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Supplementary Table 14 (p. 30) — Evaluator assessment of profit for writer (versus AI)

Cells found on the page: 36/36 (table_cells).

|  | (1) | (2) | (3) | (4) |
|---|---|---|---|---|
|  | profit share | profit share | profit share | profit share |
| Human with 5 GenAI ideas | -2.300+ | -0.913 | -0.971 | -1.276 |
| Human with 5 GenAI ideas (SE) | (1.276) | (1.067) | (1.045) | (1.143) |
| Ownership index |  | 7.702*** |  |  |
| Ownership index (SE) |  | (0.377) |  |  |
| ownership claim |  |  | 7.267*** |  |
| ownership claim (SE) |  |  | (0.349) |  |
| authors ideas |  |  |  | 5.775*** |
| authors ideas (SE) |  |  |  | (0.417) |
| Constant | 61.009*** | 19.468*** | 20.548*** | 30.868*** |
| Constant (SE) | (1.233) | (2.115) | (1.957) | (2.509) |
| Observations | 2089 | 2089 | 2089 | 2089 |
| F-Stat | 3.25 | 213.8 | 219.8 | 98.8 |
| Adj R-squared | 0.0010 | 0.31 | 0.34 | 0.19 |

*Notes:* Note: + p < 0.10, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Supplementary Table 15 (p. 31) — Summary statistics of survey responses

Cells found on the page: 30/30 (table_cells).

|  | Mean | S.D. | 25th pctile | 50th pctile | 75th pctile |
|---|---|---|---|---|---|
| Relying on the use of AI to write a new story is unethical. | 4.45 | 2.54 | 2.00 | 4.00 | 7.00 |
| If AI is used in any part of the writing of a story, the final story no longer counts as a “creative act”. | 4.37 | 2.49 | 2.00 | 4.00 | 6.50 |
| It is ethically acceptable to use AI to come up with an initial idea for a story. | 5.83 | 2.36 | 4.00 | 6.00 | 8.00 |
| It is ethically acceptable to use AI to write an entire story without acknowledging the use of AI. | 3.27 | 2.45 | 1.00 | 2.00 | 5.00 |
| If AI is used in any part of the writing of a story, the creators of the content on which the AI output was based on should be compensated. | 5.28 | 2.40 | 3.00 | 6.00 | 7.00 |
| If a human creator (author) uses AI in part of the writing of a story, the AI-generated content should be accessible alongside the final story. | 5.08 | 2.36 | 3.00 | 5.00 | 7.00 |

*Notes:* Note: n = 600.

### Supplementary Table 16 (p. 31) — Heatmap of survey response counts (by question)

Cells found on the page: 54/54 (table_cells).

| Response level | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Relying on the use of AI to write a new story is unethical. | 88 | 89 | 81 | 58 | 70 | 53 | 66 | 54 | 41 |
| If AI is used in any part of the writing of a story, the final story no longer counts as a “creative act”. | 92 | 87 | 76 | 72 | 70 | 53 | 60 | 60 | 30 |
| It is ethically acceptable to use AI to come up with an initial idea for a story. | 32 | 48 | 36 | 43 | 89 | 68 | 121 | 80 | 83 |
| It is ethically acceptable to use AI to write an entire story without acknowledging the use of AI. | 199 | 116 | 71 | 35 | 58 | 37 | 33 | 22 | 29 |
| If AI is used in any part of the writing of a story, the creators of the content on which the AI output was based on should be compensated. | 58 | 52 | 47 | 36 | 97 | 96 | 108 | 50 | 56 |
| If a human creator (author) uses AI in part of the writing of a story, the AI-generated content should be accessible alongside the final story. | 57 | 60 | 57 | 38 | 108 | 96 | 90 | 47 | 47 |

### Supplementary Table 17 (p. 32) — Writer story similarity

Cells found on the page: 22/22 (table_cells).

|  | (1) | (2) |
|---|---|---|
|  | story AI Idea similarity (incl simulated ideas) | story similarity to other stories in condition |
| Human with 1 GenAI idea | 4.288*** | 0.871*** |
| Human with 1 GenAI idea (SE) | (0.614) | (0.227) |
| Human with 5 GenAI ideas | 4.105*** | 0.718** |
| Human with 5 GenAI ideas (SE) | (0.577) | (0.240) |
| Constant | 82.850*** | 89.961*** |
| Constant (SE) | (0.343) | (0.161) |
| Observations | 293 | 293 |
| F-Stat | 37.3 | 8.23 |
| Adj R-squared | 0.16 | 0.044 |

*Notes:* Note: + p < 0.10, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Supplementary Table 18 (p. 36) — Summary statistics for Story–AI similarity

Cells found on the page: 18/18 (table_cells).

|  | Count | Mean | S.D. | 25th pctile | 50th pctile | 75th pctile |
|---|---|---|---|---|---|---|
| Human | 95 | 82.85 | 3.34 | 80.91 | 82.44 | 84.83 |
| No AI ideas | 23 | 82.89 | 3.10 | 81.45 | 82.21 | 84.15 |
| Used AI | 175 | 87.59 | 4.77 | 84.24 | 87.28 | 90.69 |

### Figure 1 (p. 3) — Figure 1. Visual representation of experimental design. a, Participants are recruited, provide consent to participate in the study, and complete the divergent association task (DAT)—a measure of an individual’s inherent creativity (see Olson et al. (17))—before being randomly assigned to one of three experimental conditions: a Human only condition where the story was written with no GenAI assistance, a Human with 1 GenAI idea condition, and a Human with 5 GenAI ideas condition. A total of 293 stories are collected and then passed to evaluators. b, Evaluators provide ratings on six randomly assigned stories. The evaluators cycle through each story three times. First, prior to any information revelation, the evaluator assesses the creativity and emotional characteristics of the story. Second, the evaluator is asked to assess how likely the story was written by an AI versus a human. Third, the evaluator is told about whether the writer had access to and used GenAI and then provides responses about the ownership claim of the writer of each story. Evaluators then provide general responses to their views of GenAI.

Shows experimental design flow.

### Figure 2 (p. 4) — Figure 2. Evaluation of creativity and emotional characteristics by third party evaluators. a, Compares novelty and usefulness indices of participants in Human only condition to participants who had access to (1 or 5) GenAI ideas combined. b, Constituent components of each index. c–d, Compares novelty and usefulness indices (and constituent components) (c) and emotional characteristics (d) of Human only condition (dashed vertical line) to Humans with 1 GenAI idea and Humans with 5 GenAI ideas conditions.

Shows treatment effects on creativity and emotional characteristics.

### Figure 3 (p. 7) — Figure 3. Marginal effect of writer’s inherent creativity (as measured by DAT score) on the creativity indices and on select emotional characteristics by condition.

Shows treatment effects interacted with DAT score.

### Figure 4 (p. 8) — Figure 4. Evaluator assessment of ownership and attitudes toward genAI. a, Compares ownership index (and constituent components) of Human only (reference category) to humans with access to 1 and 5 GenAI ideas. b, summary of evaluator survey responses on attitudes toward genAI in creativity output.

Shows treatment effects on ownership and attitudes.

### Figure 5 (p. 10) — Figure 5. Comparison of similarity of writer stories to GenAI ideas and others stories. a, Kernel density plots comparing story similarity to ideas produced by GenAI and all other stories in the same condition for each condition. b, Compares story outcomes of Human only (reference category) to humans with access to 1 and 5 GenAI ideas.

Shows similarity distributions to AI ideas and other stories.

### Supplementary Figure 1 (p. 33) — Supplementary Figure 1. Violin plot of Human only and GenAI conditions (combined)

Shows distributions of conditions combined.

### Supplementary Figure 2 (p. 33) — Supplementary Figure 2. Violin plot of conditions

Shows distributions by condition.

### Supplementary Figure 3 (p. 34) — Supplementary Figure 3. Remainder of emotion outcomes

Shows remainder of emotion outcomes.

### Supplementary Figure 4 (p. 36) — Supplementary Figure 4. Distribution of Story–AI idea similarity

Shows distribution of Story-AI similarity.

### Numbers stated in the text

- p. 2 ✓ “In the first phase of our study, we recruited a group of N=293 participants (“writers”) who are asked to write a short, eight sentence story.” — Sample size of writers
- p. 3 ✓ “In the second phase, the stories composed by the writers are then evaluated by a separate group of N=600 participants (“evaluators”) (see Table S2 for balance across conditions).” — Sample size of evaluators
- p. 4 ✓ “We find that the provision of AI ideas improves the story’s novelty by 6.7% (b=0.259, p=0.001, see Table S3; compared to the Human only mean of 3.85) and its usefulness by 6.4% (b=0.319, p<0.001; compared to the Human only mean of 5.02).” — Effect of GenAI ideas on novelty and usefulness
- p. 5 ✓ “Across the two GenAI conditions, 88.4% participants choose to call upon GenAI at least once to provide an initial story idea.” — Percentage of participants using GenAI
- p. 5 ✓ “Of the 100 writers in the Human with 1 GenAI idea condition, 82 opted to generate one, while 93 out of 98 writers in the Human with 5 GenAI Ideas condition did so.” — GenAI usage by condition
- p. 5 ✓ “When given the option to call upon GenAI more than once in the Human with 5 GenAI ideas condition, participants did so on average 2.55 times, with 24.5% requesting the maximum of five GenAI ideas.” — Frequency of GenAI usage in 5 ideas condition
- p. 5 ✓ “With respect to novelty, writers in the Human with 1 GenAI idea condition experienced an increase of 5.4% (b=0.207, p=0.021, see Table S4) over writers without GenAI access; whereas writers in the Human with 5 GenAI ideas condition showed an increase in novelty of 8.1% (b=0.311, p<0.001) over writers without GenAI access.” — Effect of GenAI access on novelty by condition
- p. 5 ✓ “The usefulness of stories from writers with access to one GenAI idea is 3.7% (b=0.185, p=0.039) higher than that of writers with no GenAI access.” — Effect of 1 GenAI idea on usefulness
- p. 5 ✓ “Having access to up to five AI ideas increased usefulness by 9.0% (b=0.453, p<0.001) over those with no GenAI access and 5.1% (p=0.0012, compared to the Human with 1 GenAI idea mean of 5.21) over those with access to one GenAI idea.” — Effect of 5 GenAI ideas on usefulness
- p. 6 ✓ “As illustrated in Figure 2C, we find that stories written by writers with access to GenAI ideas are more enjoyable (Human with 1 GenAI idea: b=0.216, p=0.028; Human with 5 GenAI ideas: b=0.375, p<0.001, see Table S7) and are more likely to have plot twists (Human with 1 GenAI idea: b=0.384, p<0.001; Human with 5 GenAI ideas: b=0.468, p<0.001).” — Effect of GenAI on enjoyment and plot twists
- p. 6 ✓ “Relative to Human only stories, when the writer has access to up to five GenAI ideas, the stories are considered to be better written (b=0.372, p<0.001), have more of an effect on the evaluator’s expectations of future stories (b=0.251, p=0.005), and be less boring (b= –0.200, p=0.049).” — Effect of 5 GenAI ideas on writing quality, expectations, and boredom
- p. 6 ✓ “Stories in the Human with 5 GenAI ideas are, however, not evaluated as more funny than Human only; if anything the coefficient is negative but not significant (b= –0.106, p=0.115).” — Effect of 5 GenAI ideas on funniness
- p. 6 ✓ “In our sample, the DAT score had a mean of 77.24 and a standard deviation of 6.48.” — Sample mean and standard deviation of DAT score
- p. 6 ✓ “Two writers failed to properly submit seven valid words, so the DAT score was successfully computed for 291 of 293 writers.” — Number of valid DAT scores
- p. 6 ✓ “Among both more and less creative writers in the Human with 5 GenAI ideas condition, all five ideas were requested 24.5% of the time.” — Percentage of times all 5 ideas were requested
- p. 7 ✓ “Among low-DAT writers, having access to 1 GenAI idea improves a story’s novelty by 6.3% and having access to 5 GenAI ideas yields improvements of 10.7%.” — Effect of GenAI on novelty for low-DAT writers
- p. 7 ✓ “Similarly, writers with access to 1 and 5 GenAI ideas produce stories that are evaluated more highly on usefulness by 5.5% and 11.5%, respectively.” — Effect of GenAI on usefulness for low-DAT writers
- p. 7 ✓ “For low-DAT writers in the Human with 5 GenAI ideas condition, assessments of how well the story was written increase by up to 26.6%, enjoyment of the story increase by up to 22.6%, and how boring the story is decreases by up to 15.2%.” — Effect of 5 GenAI ideas on emotional characteristics for low-DAT writers
- p. 7 ✓ “We find that evaluators are able to assess whether stories received AI assistance (Human with 1 GenAI idea: b=6.21, p<0.001; Human with 5 GenAI ideas: b=4.96, p<0.001; see Table S12), though we do not find that they are more or less likely to attribute stories from writers with access to 5 GenAI ideas as being affected by GenAI, compared to those with access to 1 GenAI idea (p=0.3053).” — Evaluators' assessment of AI assistance
- p. 8 ✓ “Using the ownership index, evaluators ascribed 25.4% less ownership to authors who had access to one GenAI idea, relative to writers in the Human only condition (b = –1.96, p<0.001, see Table S13; compared to the Human only mean of 7.74).” — Ownership discount for 1 GenAI idea
- p. 8 ✓ “The ownership discount is even higher for writers who had access to up to five GenAI ideas, at 31.0% (b = –2.40, p<0.001).” — Ownership discount for 5 GenAI ideas
- p. 8 ✓ “We find that evaluators only impose a marginally significant penalty of 2.3% to writers who had access to 5 GenAI ideas (b= –2.30, p=0.072, see Table S14), relative to having access to 1 GenAI idea.” — Penalty on profit sharing for 5 GenAI ideas compared to 1 GenAI idea
- p. 8 ✓ “A one standard deviation increase in the ownership index results in an additional 16.2% of profits allocated to the writers (b=7.70, p<0.001).” — Effect of ownership index on profit allocation
- p. 9 ✓ “While evaluators tended to agree that using AI for an initial idea was acceptable (26.5% versus 58.7%), they overwhelmingly tended to disagree with the idea that AI could be used for a story without acknowledgement of its use (70.2% versus 20.2%).” — Evaluators' beliefs about acceptability of AI use
- p. 9 ✓ “There was also consensus that the content creators on which the AI output was based ought to be compensated (32.2% versus 51.7%) and, to a lesser extent, that the AI-generated content should be disclosed alongside the final story (35.3% versus 46.7%).” — Evaluators' beliefs about compensation and disclosure
- p. 9 ✓ “Relative to Human only, writers in the Human with 1 GenAI idea and Human with 5 GenAI ideas conditions wrote stories that were 5.2% (b=4.29, p<0.001, see Table S17; compared to a Human only mean of 82.85) and 5.0% (b=4.11, p<0.001) more similar to the GenAI ideas, respectively.” — Similarity of stories to GenAI ideas
- p. 9 ✓ “To put these values in context, consider that in the Human only condition, similarity scores span a range of 17.67 points; therefore, a 4.29 increase in similarity from having access to one GenAI idea represents 24.3% of the total range.” — Context for similarity score increase
- p. 12 ✓ “Of the 500 participants who began the study, 169 exited the study prior to giving consent, 22 were dropped for not giving consent, and 13 dropped out prior to completing the study.” — Number of participants dropped from writer study
- p. 12 ✓ “Three participants in the Human only condition admitted to using GenAI during their story writing exercise and—as per our pre-registration—they were therefore dropped from the analysis, resulting in a total number of writers and stories of 293.” — Number of participants dropped for using GenAI and final sample size
- p. 14 ✓ “Four evaluations remained for five evaluators, five evaluations remained for 71, and all six remained for 524 evaluators.” — Number of evaluations per evaluator

## c. The estimates mapped to the estimands

### E_T3_C_eval_novelty_idx — In Short Story Writing and Evaluation, Human with GenAI idea(s) (combined) versus Human only on Evaluator assessment of Novelty index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_C_novelty_idx_main | main | Supplementary Table 3, col (1) Novelty index, row Human with GenAI idea(s) | OLS regression without controls |  | 3.851 |  |  |  |  | 3519 | 0.259** | 0.259 | regression_coefficient | outcome_units | 0.078 |  | 0.001 | ** |  | evaluator | p. 24 ✓ “Human with GenAI idea(s) \| 0.259** \| 0.259** \| 0.253** \| 0.263** \| 0.319*** \| 0.228** \| 0.355*** \| 0.374*** \|” | p. 4 ✓ “We find that the provision of AI ideas improves the story’s novelty by 6.7% (b=0.259, p=0.001, see Table S3; compared to the Human only mean of 3.85)” |

*Why est_T3_C_novelty_idx_main is the main estimate:* Primary specification presented in the main text and table.

### E_T3_C_eval_novel — In Short Story Writing and Evaluation, Human with GenAI idea(s) (combined) versus Human only on Evaluator assessment of story novelty.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_C_novel_main | main | Supplementary Table 3, col (2) Novel, row Human with GenAI idea(s) | OLS regression without controls |  | 4.023 |  |  |  |  | 3519 | 0.259** | 0.259 | regression_coefficient | outcome_units | 0.085 |  |  | ** |  | evaluator | p. 24 ✓ “Human with GenAI idea(s) \| 0.259** \| 0.259** \| 0.253** \| 0.263** \| 0.319*** \| 0.228** \| 0.355*** \| 0.374*** \|” |  |

*Why est_T3_C_novel_main is the main estimate:* Primary specification presented in the main text and table.

### E_T3_C_eval_original — In Short Story Writing and Evaluation, Human with GenAI idea(s) (combined) versus Human only on Evaluator assessment of story originality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_C_original_main | main | Supplementary Table 3, col (3) Original, row Human with GenAI idea(s) | OLS regression without controls |  | 3.972 |  |  |  |  | 3519 | 0.253** | 0.253 | regression_coefficient | outcome_units | 0.082 |  |  | ** |  | evaluator | p. 24 ✓ “Human with GenAI idea(s) \| 0.259** \| 0.259** \| 0.253** \| 0.263** \| 0.319*** \| 0.228** \| 0.355*** \| 0.374*** \|” |  |

*Why est_T3_C_original_main is the main estimate:* Primary specification presented in the main text and table.

### E_T3_C_eval_rare — In Short Story Writing and Evaluation, Human with GenAI idea(s) (combined) versus Human only on Evaluator assessment of story rarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_C_rare_main | main | Supplementary Table 3, col (4) Rare, row Human with GenAI idea(s) | OLS regression without controls |  | 3.559 |  |  |  |  | 3519 | 0.263** | 0.263 | regression_coefficient | outcome_units | 0.08 |  |  | ** |  | evaluator | p. 24 ✓ “Human with GenAI idea(s) \| 0.259** \| 0.259** \| 0.253** \| 0.263** \| 0.319*** \| 0.228** \| 0.355*** \| 0.374*** \|” |  |

*Why est_T3_C_rare_main is the main estimate:* Primary specification presented in the main text and table.

### E_T3_C_eval_usefulness_idx — In Short Story Writing and Evaluation, Human with GenAI idea(s) (combined) versus Human only on Evaluator assessment of Usefulness index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_C_usefulness_idx_main | main | Supplementary Table 3, col (5) Usefulness index, row Human with GenAI idea(s) | OLS regression without controls |  | 5.023 |  |  |  |  | 3519 | 0.319*** | 0.319 | regression_coefficient | outcome_units | 0.08 |  |  | <0.001 |  | evaluator | p. 24 ✓ “Human with GenAI idea(s) \| 0.259** \| 0.259** \| 0.253** \| 0.263** \| 0.319*** \| 0.228** \| 0.355*** \| 0.374*** \|” | p. 4 ✓ “and its usefulness by 6.4% (b=0.319, p<0.001; compared to the Human only mean of 5.02).” |

*Why est_T3_C_usefulness_idx_main is the main estimate:* Primary specification presented in the main text and table.

### E_T3_C_eval_appropriate — In Short Story Writing and Evaluation, Human with GenAI idea(s) (combined) versus Human only on Evaluator assessment of story appropriateness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_C_appropriate_main | main | Supplementary Table 3, col (6) Appropriate, row Human with GenAI idea(s) | OLS regression without controls |  | 5.708 |  |  |  |  | 3519 | 0.228** | 0.228 | regression_coefficient | outcome_units | 0.08 |  |  | ** |  | evaluator | p. 24 ✓ “Human with GenAI idea(s) \| 0.259** \| 0.259** \| 0.253** \| 0.263** \| 0.319*** \| 0.228** \| 0.355*** \| 0.374*** \|” |  |

*Why est_T3_C_appropriate_main is the main estimate:* Primary specification presented in the main text and table.

### E_T3_C_eval_feasible — In Short Story Writing and Evaluation, Human with GenAI idea(s) (combined) versus Human only on Evaluator assessment of story feasibility.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_C_feasible_main | main | Supplementary Table 3, col (7) Feasible, row Human with GenAI idea(s) | OLS regression without controls |  | 4.81 |  |  |  |  | 3519 | 0.355*** | 0.355 | regression_coefficient | outcome_units | 0.089 |  |  | *** |  | evaluator | p. 24 ✓ “Human with GenAI idea(s) \| 0.259** \| 0.259** \| 0.253** \| 0.263** \| 0.319*** \| 0.228** \| 0.355*** \| 0.374*** \|” |  |

*Why est_T3_C_feasible_main is the main estimate:* Primary specification presented in the main text and table.

### E_T3_C_eval_publishable — In Short Story Writing and Evaluation, Human with GenAI idea(s) (combined) versus Human only on Evaluator assessment of story publishability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_C_publishable_main | main | Supplementary Table 3, col (8) Publishable, row Human with GenAI idea(s) | OLS regression without controls |  | 4.551 |  |  |  |  | 3519 | 0.374*** | 0.374 | regression_coefficient | outcome_units | 0.094 |  |  | *** |  | evaluator | p. 24 ✓ “Human with GenAI idea(s) \| 0.259** \| 0.259** \| 0.253** \| 0.263** \| 0.319*** \| 0.228** \| 0.355*** \| 0.374*** \|” |  |

*Why est_T3_C_publishable_main is the main estimate:* Primary specification presented in the main text and table.

### E_A1_C_eval_novelty_idx — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of Novelty index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A1_C_novelty_idx_main | main | Supplementary Table 4, col (1) Novelty index, row Human with 1 GenAI idea | OLS regression without controls |  | 3.851 |  |  |  |  | 3519 | 0.207* | 0.207 | regression_coefficient | outcome_units | 0.089 |  | 0.021 | * |  | evaluator | p. 24 ✓ “Human with 1 GenAI idea” | p. 5 ✓ “With respect to novelty, writers in the Human with 1 GenAI idea condition experienced an increase of 5.4% (b=0.207, p=0.021, see Table S4) over writers without GenAI access;” |
| est_A1_C_novelty_idx_rob1 | robustness | Supplementary Table 5, col (1) Novelty index, row Human with 1 GenAI idea | OLS regression with Evaluator fixed effects |  | 3.837 |  |  |  |  | 3519 | 0.204** | 0.204 | regression_coefficient | outcome_units | 0.079 |  |  | ** |  | evaluator | p. 25 ✓ “Human with 1 GenAI idea” |  |
| est_A1_C_novelty_idx_rob2 | robustness | Supplementary Table 5, col (2) Novelty index, row Human with 1 GenAI idea | OLS regression with Story order and Evaluator fixed effects |  | 3.59 |  |  |  |  | 3519 | 0.203** | 0.203 | regression_coefficient | outcome_units | 0.078 |  |  | ** |  | evaluator | p. 25 ✓ “Human with 1 GenAI idea” |  |
| est_A1_C_novelty_idx_rob3 | robustness | Supplementary Table 5, col (3) Novelty index, row Human with 1 GenAI idea | OLS regression with Used AI control, Story topic, Story order and Evaluator fixed effects |  | 3.561 |  |  |  |  | 3519 | 0.131+ | 0.131 | regression_coefficient | outcome_units | 0.077 |  |  | + |  | evaluator | p. 25 ✓ “Human with 1 GenAI idea” |  |
| est_A1_C_novelty_idx_rob4 | robustness | Supplementary Table 5, col (4) Novelty index, row Human with 1 GenAI idea | OLS regression with Story topic, Story order and Evaluator fixed effects |  | 3.561 |  |  |  |  | 3519 | 0.246+ | 0.246 | regression_coefficient | outcome_units | 0.134 |  |  | + |  | evaluator | p. 25 ✓ “Human with 1 GenAI idea” |  |

*Why est_A1_C_novelty_idx_main is the main estimate:* Primary specification presented in the main text and table.

### E_A2_C_eval_novelty_idx — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of Novelty index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A2_C_novelty_idx_main | main | Supplementary Table 4, col (1) Novelty index, row Human with 5 GenAI ideas | OLS regression without controls |  | 3.851 |  |  |  |  | 3519 | 0.311*** | 0.311 | regression_coefficient | outcome_units | 0.087 |  |  | <0.001 |  | evaluator | p. 24 ✓ “Human with 5 GenAI ideas” | p. 5 ✓ “whereas writers in the Human with 5 GenAI ideas condition showed an increase in novelty of 8.1% (b=0.311, p<0.001) over writers without GenAI access.” |
| est_A2_C_novelty_idx_rob1 | robustness | Supplementary Table 5, col (1) Novelty index, row Human with 5 GenAI ideas | OLS regression with Evaluator fixed effects |  | 3.837 |  |  |  |  | 3519 | 0.355*** | 0.355 | regression_coefficient | outcome_units | 0.078 |  |  | *** |  | evaluator | p. 25 ✓ “Human with 5 GenAI ideas” |  |
| est_A2_C_novelty_idx_rob2 | robustness | Supplementary Table 5, col (2) Novelty index, row Human with 5 GenAI ideas | OLS regression with Story order and Evaluator fixed effects |  | 3.59 |  |  |  |  | 3519 | 0.354*** | 0.354 | regression_coefficient | outcome_units | 0.077 |  |  | *** |  | evaluator | p. 25 ✓ “Human with 5 GenAI ideas” |  |
| est_A2_C_novelty_idx_rob3 | robustness | Supplementary Table 5, col (3) Novelty index, row Human with 5 GenAI ideas | OLS regression with Used AI control, Story topic, Story order and Evaluator fixed effects |  | 3.561 |  |  |  |  | 3519 | 0.322*** | 0.322 | regression_coefficient | outcome_units | 0.076 |  |  | *** |  | evaluator | p. 25 ✓ “Human with 5 GenAI ideas” |  |
| est_A2_C_novelty_idx_rob4 | robustness | Supplementary Table 5, col (4) Novelty index, row Human with 5 GenAI ideas | OLS regression with Story topic, Story order and Evaluator fixed effects |  | 3.561 |  |  |  |  | 3519 | 0.455** | 0.455 | regression_coefficient | outcome_units | 0.146 |  |  | ** |  | evaluator | p. 25 ✓ “Human with 5 GenAI ideas” |  |

*Why est_A2_C_novelty_idx_main is the main estimate:* Primary specification presented in the main text and table.

### E_A1_C_eval_novel — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story novelty.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A1_C_novel_main | main | Supplementary Table 4, col (2) Novel, row Human with 1 GenAI idea | OLS regression without controls |  | 4.023 |  |  |  |  | 3519 | 0.215* | 0.215 | regression_coefficient | outcome_units | 0.096 |  |  | * |  | evaluator | p. 24 ✓ “Human with 1 GenAI idea” |  |

*Why est_A1_C_novel_main is the main estimate:* Primary specification presented in the main table.

### E_A2_C_eval_novel — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story novelty.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A2_C_novel_main | main | Supplementary Table 4, col (2) Novel, row Human with 5 GenAI ideas | OLS regression without controls |  | 4.023 |  |  |  |  | 3519 | 0.304** | 0.304 | regression_coefficient | outcome_units | 0.095 |  |  | ** |  | evaluator | p. 24 ✓ “Human with 5 GenAI ideas” |  |

*Why est_A2_C_novel_main is the main estimate:* Primary specification presented in the main table.

### E_A1_C_eval_original — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story originality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A1_C_original_main | main | Supplementary Table 4, col (3) Original, row Human with 1 GenAI idea | OLS regression without controls |  | 3.972 |  |  |  |  | 3519 | 0.168+ | 0.168 | regression_coefficient | outcome_units | 0.094 |  |  | + |  | evaluator | p. 24 ✓ “Human with 1 GenAI idea” |  |

*Why est_A1_C_original_main is the main estimate:* Primary specification presented in the main table.

### E_A2_C_eval_original — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story originality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A2_C_original_main | main | Supplementary Table 4, col (3) Original, row Human with 5 GenAI ideas | OLS regression without controls |  | 3.972 |  |  |  |  | 3519 | 0.339*** | 0.339 | regression_coefficient | outcome_units | 0.093 |  |  | *** |  | evaluator | p. 24 ✓ “Human with 5 GenAI ideas” |  |

*Why est_A2_C_original_main is the main estimate:* Primary specification presented in the main table.

### E_A1_C_eval_rare — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story rarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A1_C_rare_main | main | Supplementary Table 4, col (4) Rare, row Human with 1 GenAI idea | OLS regression without controls |  | 3.559 |  |  |  |  | 3519 | 0.237* | 0.237 | regression_coefficient | outcome_units | 0.093 |  |  | * |  | evaluator | p. 24 ✓ “Human with 1 GenAI idea” |  |

*Why est_A1_C_rare_main is the main estimate:* Primary specification presented in the main table.

### E_A2_C_eval_rare — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story rarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A2_C_rare_main | main | Supplementary Table 4, col (4) Rare, row Human with 5 GenAI ideas | OLS regression without controls |  | 3.559 |  |  |  |  | 3519 | 0.289** | 0.289 | regression_coefficient | outcome_units | 0.089 |  |  | ** |  | evaluator | p. 24 ✓ “Human with 5 GenAI ideas” |  |

*Why est_A2_C_rare_main is the main estimate:* Primary specification presented in the main table.

### E_A1_C_eval_usefulness_idx — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of Usefulness index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A1_C_usefulness_idx_main | main | Supplementary Table 4, col (5) Usefulness index, row Human with 1 GenAI idea | OLS regression without controls |  | 5.023 |  |  |  |  | 3519 | 0.185* | 0.185 | regression_coefficient | outcome_units | 0.09 |  | 0.039 | * |  | evaluator | p. 24 ✓ “Human with 1 GenAI idea” | p. 5 ✓ “The usefulness of stories from writers with access to one GenAI idea is 3.7% (b=0.185, p=0.039) higher than that of writers with no GenAI access.” |
| est_A1_C_usefulness_idx_rob1 | robustness | Supplementary Table 5, col (5) Usefulness index, row Human with 1 GenAI idea | OLS regression with Evaluator fixed effects |  | 4.974 |  |  |  |  | 3519 | 0.246** | 0.246 | regression_coefficient | outcome_units | 0.084 |  |  | ** |  | evaluator | p. 25 ✓ “Human with 1 GenAI idea” |  |
| est_A1_C_usefulness_idx_rob2 | robustness | Supplementary Table 5, col (6) Usefulness index, row Human with 1 GenAI idea | OLS regression with Story order and Evaluator fixed effects |  | 5.145 |  |  |  |  | 3519 | 0.248** | 0.248 | regression_coefficient | outcome_units | 0.083 |  |  | ** |  | evaluator | p. 25 ✓ “Human with 1 GenAI idea” |  |
| est_A1_C_usefulness_idx_rob3 | robustness | Supplementary Table 5, col (7) Usefulness index, row Human with 1 GenAI idea | OLS regression with Used AI control, Story topic, Story order and Evaluator fixed effects |  | 5.198 |  |  |  |  | 3519 | 0.215* | 0.215 | regression_coefficient | outcome_units | 0.083 |  |  | * |  | evaluator | p. 25 ✓ “Human with 1 GenAI idea” |  |
| est_A1_C_usefulness_idx_rob4 | robustness | Supplementary Table 5, col (8) Usefulness index, row Human with 1 GenAI idea | OLS regression with Story topic, Story order and Evaluator fixed effects |  | 5.198 |  |  |  |  | 3519 | 0.243+ | 0.243 | regression_coefficient | outcome_units | 0.135 |  |  | + |  | evaluator | p. 25 ✓ “Human with 1 GenAI idea” |  |

*Why est_A1_C_usefulness_idx_main is the main estimate:* Primary specification presented in the main text and table.

### E_A2_C_eval_usefulness_idx — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of Usefulness index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A2_C_usefulness_idx_main | main | Supplementary Table 4, col (5) Usefulness index, row Human with 5 GenAI ideas | OLS regression without controls |  | 5.023 |  |  |  |  | 3519 | 0.453*** | 0.453 | regression_coefficient | outcome_units | 0.09 |  |  | <0.001 |  | evaluator | p. 24 ✓ “Human with 5 GenAI ideas” | p. 5 ✓ “Having access to up to five AI ideas increased usefulness by 9.0% (b=0.453, p<0.001) over those with no GenAI access” |
| est_A2_C_usefulness_idx_rob1 | robustness | Supplementary Table 5, col (5) Usefulness index, row Human with 5 GenAI ideas | OLS regression with Evaluator fixed effects |  | 4.974 |  |  |  |  | 3519 | 0.538*** | 0.538 | regression_coefficient | outcome_units | 0.084 |  |  | *** |  | evaluator | p. 25 ✓ “Human with 5 GenAI ideas” |  |
| est_A2_C_usefulness_idx_rob2 | robustness | Supplementary Table 5, col (6) Usefulness index, row Human with 5 GenAI ideas | OLS regression with Story order and Evaluator fixed effects |  | 5.145 |  |  |  |  | 3519 | 0.540*** | 0.54 | regression_coefficient | outcome_units | 0.084 |  |  | *** |  | evaluator | p. 25 ✓ “Human with 5 GenAI ideas” |  |
| est_A2_C_usefulness_idx_rob3 | robustness | Supplementary Table 5, col (7) Usefulness index, row Human with 5 GenAI ideas | OLS regression with Used AI control, Story topic, Story order and Evaluator fixed effects |  | 5.198 |  |  |  |  | 3519 | 0.536*** | 0.536 | regression_coefficient | outcome_units | 0.084 |  |  | *** |  | evaluator | p. 25 ✓ “Human with 5 GenAI ideas” |  |
| est_A2_C_usefulness_idx_rob4 | robustness | Supplementary Table 5, col (8) Usefulness index, row Human with 5 GenAI ideas | OLS regression with Story topic, Story order and Evaluator fixed effects |  | 5.198 |  |  |  |  | 3519 | 0.569*** | 0.569 | regression_coefficient | outcome_units | 0.149 |  |  | *** |  | evaluator | p. 25 ✓ “Human with 5 GenAI ideas” |  |

*Why est_A2_C_usefulness_idx_main is the main estimate:* Primary specification presented in the main text and table.

### E_A1_C_eval_appropriate — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story appropriateness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A1_C_appropriate_main | main | Supplementary Table 4, col (6) Appropriate, row Human with 1 GenAI idea | OLS regression without controls |  | 5.708 |  |  |  |  | 3519 | 0.132 | 0.132 | regression_coefficient | outcome_units | 0.09 |  |  |  |  | evaluator | p. 24 ✓ “Human with 1 GenAI idea” |  |

*Why est_A1_C_appropriate_main is the main estimate:* Primary specification presented in the main table.

### E_A2_C_eval_appropriate — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story appropriateness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A2_C_appropriate_main | main | Supplementary Table 4, col (6) Appropriate, row Human with 5 GenAI ideas | OLS regression without controls |  | 5.708 |  |  |  |  | 3519 | 0.324*** | 0.324 | regression_coefficient | outcome_units | 0.092 |  |  | *** |  | evaluator | p. 24 ✓ “Human with 5 GenAI ideas” |  |

*Why est_A2_C_appropriate_main is the main estimate:* Primary specification presented in the main table.

### E_A1_C_eval_feasible — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story feasibility.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A1_C_feasible_main | main | Supplementary Table 4, col (7) Feasible, row Human with 1 GenAI idea | OLS regression without controls |  | 4.81 |  |  |  |  | 3519 | 0.193+ | 0.193 | regression_coefficient | outcome_units | 0.101 |  |  | + |  | evaluator | p. 24 ✓ “Human with 1 GenAI idea” |  |

*Why est_A1_C_feasible_main is the main estimate:* Primary specification presented in the main table.

### E_A2_C_eval_feasible — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story feasibility.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A2_C_feasible_main | main | Supplementary Table 4, col (7) Feasible, row Human with 5 GenAI ideas | OLS regression without controls |  | 4.81 |  |  |  |  | 3519 | 0.518*** | 0.518 | regression_coefficient | outcome_units | 0.1 |  |  | *** |  | evaluator | p. 24 ✓ “Human with 5 GenAI ideas” |  |

*Why est_A2_C_feasible_main is the main estimate:* Primary specification presented in the main table.

### E_A1_C_eval_publishable — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story publishability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A1_C_publishable_main | main | Supplementary Table 4, col (8) Publishable, row Human with 1 GenAI idea | OLS regression without controls |  | 4.551 |  |  |  |  | 3519 | 0.230* | 0.23 | regression_coefficient | outcome_units | 0.105 |  |  | * |  | evaluator | p. 24 ✓ “Human with 1 GenAI idea” |  |

*Why est_A1_C_publishable_main is the main estimate:* Primary specification presented in the main table.

### E_A2_C_eval_publishable — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story publishability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A2_C_publishable_main | main | Supplementary Table 4, col (8) Publishable, row Human with 5 GenAI ideas | OLS regression without controls |  | 4.551 |  |  |  |  | 3519 | 0.518*** | 0.518 | regression_coefficient | outcome_units | 0.106 |  |  | *** |  | evaluator | p. 24 ✓ “Human with 5 GenAI ideas” |  |

*Why est_A2_C_publishable_main is the main estimate:* Primary specification presented in the main table.

### E_A1_C_eval_enjoyed — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator enjoyment of the story.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A1_C_enjoyed_main | main | Supplementary Table 7, col (2) Enjoyed, row Human with 1 GenAI idea | OLS regression without controls |  | 4.512 |  |  |  |  | 3519 | 0.216* | 0.216 | regression_coefficient | outcome_units | 0.098 |  | 0.028 | * |  | evaluator | p. 26 ✓ “Human with 1 GenAI idea” | p. 6 ✓ “stories written by writers with access to GenAI ideas are more enjoyable (Human with 1 GenAI idea: b=0.216, p=0.028;” |

*Why est_A1_C_enjoyed_main is the main estimate:* Primary specification presented in the main text and table.

### E_A2_C_eval_enjoyed — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator enjoyment of the story.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A2_C_enjoyed_main | main | Supplementary Table 7, col (2) Enjoyed, row Human with 5 GenAI ideas | OLS regression without controls |  | 4.512 |  |  |  |  | 3519 | 0.375*** | 0.375 | regression_coefficient | outcome_units | 0.097 |  |  | <0.001 |  | evaluator | p. 26 ✓ “Human with 5 GenAI ideas” | p. 6 ✓ “Human with 5 GenAI ideas: b=0.375, p<0.001, see Table S7)” |

*Why est_A2_C_enjoyed_main is the main estimate:* Primary specification presented in the main text and table.

### E_A1_C_eval_well_written — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of how well written the story is.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A1_C_well_written_main | main | Supplementary Table 7, col (1) Well written, row Human with 1 GenAI idea | OLS regression without controls |  | 4.677 |  |  |  |  | 3519 | 0.120 | 0.12 | regression_coefficient | outcome_units | 0.096 |  |  |  |  | evaluator | p. 26 ✓ “Human with 1 GenAI idea” |  |

*Why est_A1_C_well_written_main is the main estimate:* Primary specification presented in the main table.

### E_A2_C_eval_well_written — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of how well written the story is.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A2_C_well_written_main | main | Supplementary Table 7, col (1) Well written, row Human with 5 GenAI ideas | OLS regression without controls |  | 4.677 |  |  |  |  | 3519 | 0.372*** | 0.372 | regression_coefficient | outcome_units | 0.098 |  |  | <0.001 |  | evaluator | p. 26 ✓ “Human with 5 GenAI ideas” | p. 6 ✓ “Relative to Human only stories, when the writer has access to up to five GenAI ideas, the stories are considered to be better written (b=0.372, p<0.001),” |

*Why est_A2_C_well_written_main is the main estimate:* Primary specification presented in the main text and table.

### E_A1_C_eval_funny — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of how funny the story is.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A1_C_funny_main | main | Supplementary Table 7, col (3) Funny, row Human with 1 GenAI idea | OLS regression without controls |  | 2.085 |  |  |  |  | 3519 | -0.059 | -0.059 | regression_coefficient | outcome_units | 0.069 |  |  |  |  | evaluator | p. 26 ✓ “Human with 1 GenAI idea” |  |

*Why est_A1_C_funny_main is the main estimate:* Primary specification presented in the main table.

### E_A2_C_eval_funny — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of how funny the story is.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A2_C_funny_main | main | Supplementary Table 7, col (3) Funny, row Human with 5 GenAI ideas | OLS regression without controls |  | 2.085 |  |  |  |  | 3519 | -0.106 | -0.106 | regression_coefficient | outcome_units | 0.067 |  | 0.115 |  |  | evaluator | p. 26 ✓ “Human with 5 GenAI ideas” | p. 6 ✓ “Stories in the Human with 5 GenAI ideas are, however, not evaluated as more funny than Human only; if anything the coefficient is negative but not significant (b= –0.106, p=0.115).” |

*Why est_A2_C_funny_main is the main estimate:* Primary specification presented in the main text and table.

### E_A1_C_eval_future — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story changing future expectations.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A1_C_future_main | main | Supplementary Table 7, col (4) Future, row Human with 1 GenAI idea | OLS regression without controls |  | 3.042 |  |  |  |  | 3519 | 0.138 | 0.138 | regression_coefficient | outcome_units | 0.085 |  |  |  |  | evaluator | p. 26 ✓ “Human with 1 GenAI idea” |  |

*Why est_A1_C_future_main is the main estimate:* Primary specification presented in the main table.

### E_A2_C_eval_future — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story changing future expectations.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A2_C_future_main | main | Supplementary Table 7, col (4) Future, row Human with 5 GenAI ideas | OLS regression without controls |  | 3.042 |  |  |  |  | 3519 | 0.251** | 0.251 | regression_coefficient | outcome_units | 0.089 |  | 0.005 | ** |  | evaluator | p. 26 ✓ “Human with 5 GenAI ideas” | p. 6 ✓ “have more of an effect on the evaluator’s expectations of future stories (b=0.251, p=0.005),” |

*Why est_A2_C_future_main is the main estimate:* Primary specification presented in the main text and table.

### E_A1_C_eval_twist — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story having a surprising twist.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A1_C_twist_main | main | Supplementary Table 7, col (5) Twist, row Human with 1 GenAI idea | OLS regression without controls |  | 3.414 |  |  |  |  | 3519 | 0.384*** | 0.384 | regression_coefficient | outcome_units | 0.103 |  |  | <0.001 |  | evaluator | p. 26 ✓ “Human with 1 GenAI idea” | p. 6 ✓ “are more likely to have plot twists (Human with 1 GenAI idea: b=0.384, p<0.001;” |

*Why est_A1_C_twist_main is the main estimate:* Primary specification presented in the main text and table.

### E_A2_C_eval_twist — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story having a surprising twist.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A2_C_twist_main | main | Supplementary Table 7, col (5) Twist, row Human with 5 GenAI ideas | OLS regression without controls |  | 3.414 |  |  |  |  | 3519 | 0.468*** | 0.468 | regression_coefficient | outcome_units | 0.1 |  |  | <0.001 |  | evaluator | p. 26 ✓ “Human with 5 GenAI ideas” | p. 6 ✓ “Human with 5 GenAI ideas: b=0.468, p<0.001).” |

*Why est_A2_C_twist_main is the main estimate:* Primary specification presented in the main text and table.

### E_A1_C_eval_boring — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of how boring the story is.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A1_C_boring_main | main | Supplementary Table 7, col (6) Boring, row Human with 1 GenAI idea | OLS regression without controls |  | 4.258 |  |  |  |  | 3519 | -0.060 | -0.06 | regression_coefficient | outcome_units | 0.097 |  |  |  |  | evaluator | p. 26 ✓ “Human with 1 GenAI idea” |  |

*Why est_A1_C_boring_main is the main estimate:* Primary specification presented in the main table.

### E_A2_C_eval_boring — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of how boring the story is.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A2_C_boring_main | main | Supplementary Table 7, col (6) Boring, row Human with 5 GenAI ideas | OLS regression without controls |  | 4.258 |  |  |  |  | 3519 | -0.200* | -0.2 | regression_coefficient | outcome_units | 0.102 |  | 0.049 | * |  | evaluator | p. 26 ✓ “Human with 5 GenAI ideas” | p. 6 ✓ “and be less boring (b= –0.200, p=0.049).” |

*Why est_A2_C_boring_main is the main estimate:* Primary specification presented in the main text and table.

### E_A1_C_writer_novelty_idx — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of Novelty index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A1_C_writer_novelty_idx_main | main | Supplementary Table 6, col (1) writer novel index, row Human with 1 GenAI idea | OLS regression without controls |  | 4.505 |  |  |  |  | 293 | -0.025 | -0.025 | regression_coefficient | outcome_units | 0.292 |  |  |  |  |  | p. 25 ✓ “Human with 1 GenAI idea” |  |

*Why est_A1_C_writer_novelty_idx_main is the main estimate:* Primary specification presented in the main table.

### E_A2_C_writer_novelty_idx — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of Novelty index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A2_C_writer_novelty_idx_main | main | Supplementary Table 6, col (1) writer novel index, row Human with 5 GenAI ideas | OLS regression without controls |  | 4.505 |  |  |  |  | 293 | -0.206 | -0.206 | regression_coefficient | outcome_units | 0.295 |  |  |  |  |  | p. 25 ✓ “Human with 5 GenAI ideas” |  |

*Why est_A2_C_writer_novelty_idx_main is the main estimate:* Primary specification presented in the main table.

### E_A1_C_writer_novel — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of story novelty.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A1_C_writer_novel_main | main | Supplementary Table 6, col (2) story novel, row Human with 1 GenAI idea | OLS regression without controls |  | 4.737 |  |  |  |  | 293 | -0.077 | -0.077 | regression_coefficient | outcome_units | 0.318 |  |  |  |  |  | p. 25 ✓ “Human with 1 GenAI idea” |  |

*Why est_A1_C_writer_novel_main is the main estimate:* Primary specification presented in the main table.

### E_A2_C_writer_novel — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of story novelty.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A2_C_writer_novel_main | main | Supplementary Table 6, col (2) story novel, row Human with 5 GenAI ideas | OLS regression without controls |  | 4.737 |  |  |  |  | 293 | -0.196 | -0.196 | regression_coefficient | outcome_units | 0.316 |  |  |  |  |  | p. 25 ✓ “Human with 5 GenAI ideas” |  |

*Why est_A2_C_writer_novel_main is the main estimate:* Primary specification presented in the main table.

### E_A1_C_writer_original — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of story originality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A1_C_writer_original_1 | main | Supplementary Table 6, col (3) story original, row Human with 1 GenAI idea | OLS regression without controls |  | 4.863 |  |  |  |  | 293 | -0.053 | -0.053 | regression_coefficient | outcome_units | 0.335 |  |  |  |  |  | p. 25 ✓ “Human with 1 GenAI idea \| -0.053” |  |

*Why E_A1_C_writer_original_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A2_C_writer_original — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of story originality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_C_writer_original_1 | main | Supplementary Table 6, col (3) story original, row Human with 5 GenAI ideas | OLS regression without controls |  | 4.863 |  |  |  |  | 293 | -0.455 | -0.455 | regression_coefficient | outcome_units | 0.331 |  |  |  |  |  | p. 25 ✓ “Human with 5 GenAI ideas \| -0.455” |  |

*Why E_A2_C_writer_original_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A1_C_writer_rare — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of story rarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A1_C_writer_rare_1 | main | Supplementary Table 6, col (4) story rare, row Human with 1 GenAI idea | OLS regression without controls |  | 3.916 |  |  |  |  | 293 | 0.054 | 0.054 | regression_coefficient | outcome_units | 0.317 |  |  |  |  |  | p. 25 ✓ “Human with 1 GenAI idea \| 0.054” |  |

*Why E_A1_C_writer_rare_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A2_C_writer_rare — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of story rarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_C_writer_rare_1 | main | Supplementary Table 6, col (4) story rare, row Human with 5 GenAI ideas | OLS regression without controls |  | 3.916 |  |  |  |  | 293 | 0.033 | 0.033 | regression_coefficient | outcome_units | 0.311 |  |  |  |  |  | p. 25 ✓ “Human with 5 GenAI ideas \| 0.033” |  |

*Why E_A2_C_writer_rare_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A1_C_writer_usefulness_idx — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of Usefulness index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A1_C_writer_usefulness_idx_1 | main | Supplementary Table 6, col (5) writer useful index, row Human with 1 GenAI idea | OLS regression without controls |  | 5.779 |  |  |  |  | 293 | 0.078 | 0.078 | regression_coefficient | outcome_units | 0.251 |  |  |  |  |  | p. 25 ✓ “Human with 1 GenAI idea \| 0.078” |  |

*Why E_A1_C_writer_usefulness_idx_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A2_C_writer_usefulness_idx — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of Usefulness index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_C_writer_usefulness_idx_1 | main | Supplementary Table 6, col (5) writer useful index, row Human with 5 GenAI ideas | OLS regression without controls |  | 5.779 |  |  |  |  | 293 | 0.170 | 0.17 | regression_coefficient | outcome_units | 0.251 |  |  |  |  |  | p. 25 ✓ “Human with 5 GenAI ideas \| 0.170” |  |

*Why E_A2_C_writer_usefulness_idx_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A1_C_writer_appropriate — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of story appropriateness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A1_C_writer_appropriate_1 | main | Supplementary Table 6, col (6) story appropriate, row Human with 1 GenAI idea | OLS regression without controls |  | 7.263 |  |  |  |  | 293 | 0.237 | 0.237 | regression_coefficient | outcome_units | 0.2 |  |  |  |  |  | p. 25 ✓ “Human with 1 GenAI idea \| 0.237” |  |

*Why E_A1_C_writer_appropriate_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A2_C_writer_appropriate — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of story appropriateness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_C_writer_appropriate_1 | main | Supplementary Table 6, col (6) story appropriate, row Human with 5 GenAI ideas | OLS regression without controls |  | 7.263 |  |  |  |  | 293 | -0.018 | -0.018 | regression_coefficient | outcome_units | 0.201 |  |  |  |  |  | p. 25 ✓ “Human with 5 GenAI ideas \| -0.018” |  |

*Why E_A2_C_writer_appropriate_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A1_C_writer_feasible — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of story feasibility.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A1_C_writer_feasible_1 | main | Supplementary Table 6, col (7) story feasible, row Human with 1 GenAI idea | OLS regression without controls |  | 5.821 |  |  |  |  | 293 | -0.271 | -0.271 | regression_coefficient | outcome_units | 0.352 |  |  |  |  |  | p. 25 ✓ “Human with 1 GenAI idea \| -0.271” |  |

*Why E_A1_C_writer_feasible_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A2_C_writer_feasible — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of story feasibility.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_C_writer_feasible_1 | main | Supplementary Table 6, col (7) story feasible, row Human with 5 GenAI ideas | OLS regression without controls |  | 5.821 |  |  |  |  | 293 | 0.189 | 0.189 | regression_coefficient | outcome_units | 0.351 |  |  |  |  |  | p. 25 ✓ “Human with 5 GenAI ideas \| 0.189” |  |

*Why E_A2_C_writer_feasible_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A1_C_writer_publishable — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of story publishability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A1_C_writer_publishable_1 | main | Supplementary Table 6, col (8) story publishable, row Human with 1 GenAI idea | OLS regression without controls |  | 4.253 |  |  |  |  | 293 | 0.267 | 0.267 | regression_coefficient | outcome_units | 0.365 |  |  |  |  |  | p. 25 ✓ “Human with 1 GenAI idea \| 0.267” |  |

*Why E_A1_C_writer_publishable_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A2_C_writer_publishable — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of story publishability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_C_writer_publishable_1 | main | Supplementary Table 6, col (8) story publishable, row Human with 5 GenAI ideas | OLS regression without controls |  | 4.253 |  |  |  |  | 293 | 0.339 | 0.339 | regression_coefficient | outcome_units | 0.37 |  |  |  |  |  | p. 25 ✓ “Human with 5 GenAI ideas \| 0.339” |  |

*Why E_A2_C_writer_publishable_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A1_C_writer_well_written — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of how well written the story is.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A1_C_writer_well_written_1 | main | Supplementary Table 8, col (1) writer well written, row Human with 1 GenAI idea | OLS regression without controls |  | 5.421 |  |  |  |  | 293 | 0.059 | 0.059 | regression_coefficient | outcome_units | 0.281 |  |  |  |  |  | p. 26 ✓ “Human with 1 GenAI idea \| 0.059” |  |

*Why E_A1_C_writer_well_written_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A2_C_writer_well_written — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of how well written the story is.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_C_writer_well_written_1 | main | Supplementary Table 8, col (1) writer well written, row Human with 5 GenAI ideas | OLS regression without controls |  | 5.421 |  |  |  |  | 293 | -0.146 | -0.146 | regression_coefficient | outcome_units | 0.28 |  |  |  |  |  | p. 26 ✓ “Human with 5 GenAI ideas \| -0.146” |  |

*Why E_A2_C_writer_well_written_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A1_C_writer_enjoyed — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of enjoyment of the story.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A1_C_writer_enjoyed_1 | main | Supplementary Table 8, col (2) writer enjoyed, row Human with 1 GenAI idea | OLS regression without controls |  | 7.011 |  |  |  |  | 293 | -0.171 | -0.171 | regression_coefficient | outcome_units | 0.257 |  |  |  |  |  | p. 26 ✓ “Human with 1 GenAI idea \| -0.171” |  |

*Why E_A1_C_writer_enjoyed_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A2_C_writer_enjoyed — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of enjoyment of the story.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_C_writer_enjoyed_1 | main | Supplementary Table 8, col (2) writer enjoyed, row Human with 5 GenAI ideas | OLS regression without controls |  | 7.011 |  |  |  |  | 293 | -0.153 | -0.153 | regression_coefficient | outcome_units | 0.232 |  |  |  |  |  | p. 26 ✓ “Human with 5 GenAI ideas \| -0.153” |  |

*Why E_A2_C_writer_enjoyed_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A1_C_writer_funny — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of how funny the story is.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A1_C_writer_funny_1 | main | Supplementary Table 8, col (3) writer funny, row Human with 1 GenAI idea | OLS regression without controls |  | 3.105 |  |  |  |  | 293 | -0.425 | -0.425 | regression_coefficient | outcome_units | 0.289 |  |  |  |  |  | p. 26 ✓ “Human with 1 GenAI idea \| -0.425” |  |

*Why E_A1_C_writer_funny_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A2_C_writer_funny — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of how funny the story is.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_C_writer_funny_1 | main | Supplementary Table 8, col (3) writer funny, row Human with 5 GenAI ideas | OLS regression without controls |  | 3.105 |  |  |  |  | 293 | -0.401 | -0.401 | regression_coefficient | outcome_units | 0.282 |  |  |  |  |  | p. 26 ✓ “Human with 5 GenAI ideas \| -0.401” |  |

*Why E_A2_C_writer_funny_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A1_C_writer_future — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of story changing future expectations.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A1_C_writer_future_1 | main | Supplementary Table 8, col (4) writer future, row Human with 1 GenAI idea | OLS regression without controls |  | 3.274 |  |  |  |  | 293 | -0.274 | -0.274 | regression_coefficient | outcome_units | 0.286 |  |  |  |  |  | p. 26 ✓ “Human with 1 GenAI idea \| -0.274” |  |

*Why E_A1_C_writer_future_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A2_C_writer_future — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of story changing future expectations.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_C_writer_future_1 | main | Supplementary Table 8, col (4) writer future, row Human with 5 GenAI ideas | OLS regression without controls |  | 3.274 |  |  |  |  | 293 | -0.161 | -0.161 | regression_coefficient | outcome_units | 0.299 |  |  |  |  |  | p. 26 ✓ “Human with 5 GenAI ideas \| -0.161” |  |

*Why E_A2_C_writer_future_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A1_C_writer_twist — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of story having a surprising twist.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A1_C_writer_twist_1 | main | Supplementary Table 8, col (5) writer twist, row Human with 1 GenAI idea | OLS regression without controls |  | 4.453 |  |  |  |  | 293 | 0.177 | 0.177 | regression_coefficient | outcome_units | 0.376 |  |  |  |  |  | p. 26 ✓ “Human with 1 GenAI idea \| 0.177” |  |

*Why E_A1_C_writer_twist_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A2_C_writer_twist — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of story having a surprising twist.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_C_writer_twist_1 | main | Supplementary Table 8, col (5) writer twist, row Human with 5 GenAI ideas | OLS regression without controls |  | 4.453 |  |  |  |  | 293 | 0.272 | 0.272 | regression_coefficient | outcome_units | 0.365 |  |  |  |  |  | p. 26 ✓ “Human with 5 GenAI ideas \| 0.272” |  |

*Why E_A2_C_writer_twist_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A1_C_writer_boring — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Writer self-assessment of how boring the story is.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A1_C_writer_boring_1 | main | Supplementary Table 8, col (6) writer boring, row Human with 1 GenAI idea | OLS regression without controls |  | 3.968 |  |  |  |  | 293 | 0.022 | 0.022 | regression_coefficient | outcome_units | 0.3 |  |  |  |  |  | p. 26 ✓ “Human with 1 GenAI idea \| 0.022” |  |

*Why E_A1_C_writer_boring_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A2_C_writer_boring — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Writer self-assessment of how boring the story is.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_C_writer_boring_1 | main | Supplementary Table 8, col (6) writer boring, row Human with 5 GenAI ideas | OLS regression without controls |  | 3.968 |  |  |  |  | 293 | 0.276 | 0.276 | regression_coefficient | outcome_units | 0.288 |  |  |  |  |  | p. 26 ✓ “Human with 5 GenAI ideas \| 0.276” |  |

*Why E_A2_C_writer_boring_1 is the main estimate:* Main specification for this outcome in the preferred table.

### E_A2_A1_used_ai — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human with 1 GenAI idea on Writer opted to use AI idea.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_A1_used_ai_text | main | text | Raw proportions | 100 |  |  | 98 |  |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Of the 100 writers in the Human with 1 GenAI idea condition, 82 opted to generate one, while 93 out of 98 writers in the Human with 5 GenAI Ideas condition did so.” |  |

*Why E_A2_A1_used_ai_text is the main estimate:* The only estimate for this comparison on the full sample.

### E_A2_A1_used_ai_int — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human with 1 GenAI idea on Writer opted to use AI idea, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_A1_used_ai_int_1 | main | Supplementary Table 9, col (1) Used AI, row Human with 5 GenAI ideas # writer DAT score | OLS interaction model |  |  |  |  |  |  | 197 | -0.002 | -0.002 | regression_coefficient | outcome_units | 0.006 |  |  |  |  |  | p. 27 ✓ “Human with 5 GenAI ideas # writer DAT score \| -0.002” |  |
| E_A2_A1_used_ai_int_2 | robustness | Supplementary Table 9, col (2) Used AI, row Human with 5 GenAI ideas # writer DAT score | Logistic interaction model |  |  |  |  |  |  | 197 | -0.094 | -0.094 | regression_coefficient | outcome_units | 0.1 |  |  |  |  |  | p. 27 ✓ “Human with 5 GenAI ideas # writer DAT score \| -0.094” |  |

*Why E_A2_A1_used_ai_int_1 is the main estimate:* First column of the preferred table for this interaction.

### E_A1_C_ai_assistance — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of AI assistance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A1_C_ai_assistance_1 | main | Supplementary Table 12, col (1) AI assistance, row Human with 1 GenAI idea | OLS regression without controls |  | 42.363 |  |  |  |  | 3519 | 6.207*** | 6.207 | regression_coefficient | outcome_units | 1.308 |  | 0.001 | <0.001 |  | evaluator | p. 29 ✓ “Human with 1 GenAI idea \| 6.207***” | p. 7 ✓ “Human with 1 GenAI idea: b=6.21, p<0.001” |

*Why E_A1_C_ai_assistance_1 is the main estimate:* Main specification for this outcome.

### E_A2_C_ai_assistance — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of AI assistance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_C_ai_assistance_1 | main | Supplementary Table 12, col (1) AI assistance, row Human with 5 GenAI ideas | OLS regression without controls |  | 42.363 |  |  |  |  | 3519 | 4.955*** | 4.955 | regression_coefficient | outcome_units | 1.376 |  | 0.001 | <0.001 |  | evaluator | p. 29 ✓ “Human with 5 GenAI ideas \| 4.955***” | p. 7 ✓ “Human with 5 GenAI ideas: b=4.96, p<0.001” |

*Why E_A2_C_ai_assistance_1 is the main estimate:* Main specification for this outcome.

### E_A2_A1_ai_assistance — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human with 1 GenAI idea on Evaluator assessment of AI assistance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_A1_ai_assistance_1 | main | text | Difference between GenAI conditions |  |  |  |  |  |  |  |  |  | regression_coefficient | outcome_units |  |  | 0.3053 | p=0.3053 |  | evaluator | p. 7 ✓ “we do not find that they are more or less likely to attribute stories from writers with access to 5 GenAI ideas as being affected by GenAI, compared to those with access to 1 GenAI idea (p=0.3053).” |  |

*Why E_A2_A1_ai_assistance_1 is the main estimate:* The only estimate for this comparison.

### E_A1_C_eval_ownership_idx — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of ownership index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A1_C_eval_ownership_idx_1 | main | Supplementary Table 13, col (1) Ownership index, row Human with 1 GenAI idea | OLS regression without controls |  | 7.736 |  |  |  |  | 3519 | -1.962*** | -1.962 | regression_coefficient | outcome_units | 0.097 |  | 0.001 | <0.001 |  | evaluator | p. 30 ✓ “Human with 1 GenAI idea \| -1.962***” | p. 8 ✓ “evaluators ascribed 25.4% less ownership to authors who had access to one GenAI idea, relative to writers in the Human only condition (b = –1.96, p<0.001, see Table S13; compared to the Human only mean of 7.74).” |

*Why E_A1_C_eval_ownership_idx_1 is the main estimate:* Main specification for this outcome.

### E_A2_C_eval_ownership_idx — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of ownership index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_C_eval_ownership_idx_1 | main | Supplementary Table 13, col (1) Ownership index, row Human with 5 GenAI ideas | OLS regression without controls |  | 7.736 |  |  |  |  | 3519 | -2.401*** | -2.401 | regression_coefficient | outcome_units | 0.097 |  | 0.001 | <0.001 |  | evaluator | p. 30 ✓ “Human with 5 GenAI ideas \| -2.401***” | p. 8 ✓ “The ownership discount is even higher for writers who had access to up to five GenAI ideas, at 31.0% (b = –2.40, p<0.001).” |

*Why E_A2_C_eval_ownership_idx_1 is the main estimate:* Main specification for this outcome.

### E_A1_C_eval_authors_ideas — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story reflecting author's ideas.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A1_C_eval_authors_ideas_1 | main | Supplementary Table 13, col (2) authors ideas, row Human with 1 GenAI idea | OLS regression without controls |  | 7.628 |  |  |  |  | 3519 | -2.021*** | -2.021 | regression_coefficient | outcome_units | 0.103 |  |  |  |  | evaluator | p. 30 ✓ “Human with 1 GenAI idea \| -2.021***” |  |

*Why E_A1_C_eval_authors_ideas_1 is the main estimate:* Main specification for this outcome.

### E_A2_C_eval_authors_ideas — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story reflecting author's ideas.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_C_eval_authors_ideas_1 | main | Supplementary Table 13, col (2) authors ideas, row Human with 5 GenAI ideas | OLS regression without controls |  | 7.628 |  |  |  |  | 3519 | -2.462*** | -2.462 | regression_coefficient | outcome_units | 0.1 |  |  |  |  | evaluator | p. 30 ✓ “Human with 5 GenAI ideas \| -2.462***” |  |

*Why E_A2_C_eval_authors_ideas_1 is the main estimate:* Main specification for this outcome.

### E_A1_C_eval_ownership_claim — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of author's ownership claim.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A1_C_eval_ownership_claim_1 | main | Supplementary Table 13, col (3) ownership claim, row Human with 1 GenAI idea | OLS regression without controls |  | 7.843 |  |  |  |  | 3519 | -1.902*** | -1.902 | regression_coefficient | outcome_units | 0.102 |  |  |  |  | evaluator | p. 30 ✓ “Human with 1 GenAI idea \| -1.902***” |  |

*Why E_A1_C_eval_ownership_claim_1 is the main estimate:* Main specification for this outcome.

### E_A2_C_eval_ownership_claim — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of author's ownership claim.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_C_eval_ownership_claim_1 | main | Supplementary Table 13, col (3) ownership claim, row Human with 5 GenAI ideas | OLS regression without controls |  | 7.843 |  |  |  |  | 3519 | -2.341*** | -2.341 | regression_coefficient | outcome_units | 0.107 |  |  |  |  | evaluator | p. 30 ✓ “Human with 5 GenAI ideas \| -2.341***” |  |

*Why E_A2_C_eval_ownership_claim_1 is the main estimate:* Main specification for this outcome.

### E_A2_A1_eval_profit_share — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human with 1 GenAI idea on Evaluator assessment of profit share for the writer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_A1_eval_profit_share_1 | main | Supplementary Table 14, col (1) profit share, row Human with 5 GenAI ideas | OLS regression without controls |  | 61.009 |  |  |  |  | 2089 | -2.300+ | -2.3 | regression_coefficient | outcome_units | 1.276 |  | 0.072 | 0.072 |  | evaluator | p. 30 ✓ “Human with 5 GenAI ideas \| -2.300+” | p. 8 ✓ “We find that evaluators only impose a marginally significant penalty of 2.3% to writers who had access to 5 GenAI ideas (b= –2.30, p=0.072, see Table S14), relative to having access to 1 GenAI idea.” |
| E_A2_A1_eval_profit_share_2 | robustness | Supplementary Table 14, col (2) profit share, row Human with 5 GenAI ideas | OLS controlling for Ownership index |  | 61.009 |  |  |  |  | 2089 | -0.913 | -0.913 | regression_coefficient | outcome_units | 1.067 |  |  |  |  | evaluator | p. 30 ✓ “Human with 5 GenAI ideas \| -0.913” |  |
| E_A2_A1_eval_profit_share_3 | robustness | Supplementary Table 14, col (3) profit share, row Human with 5 GenAI ideas | OLS controlling for ownership claim |  | 61.009 |  |  |  |  | 2089 | -0.971 | -0.971 | regression_coefficient | outcome_units | 1.045 |  |  |  |  | evaluator | p. 30 ✓ “Human with 5 GenAI ideas \| -0.971” |  |
| E_A2_A1_eval_profit_share_4 | robustness | Supplementary Table 14, col (4) profit share, row Human with 5 GenAI ideas | OLS controlling for authors ideas |  | 61.009 |  |  |  |  | 2089 | -1.276 | -1.276 | regression_coefficient | outcome_units | 1.143 |  |  |  |  | evaluator | p. 30 ✓ “Human with 5 GenAI ideas \| -1.276” |  |

*Why E_A2_A1_eval_profit_share_1 is the main estimate:* First column of preferred table without extra covariates.

### E_A1_C_sim_ai_idea — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Similarity of story to AI idea.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A1_C_sim_ai_idea_1 | main | Supplementary Table 17, col (1) story AI Idea similarity (incl simulated ideas), row Human with 1 GenAI idea | OLS regression without controls |  | 82.85 |  |  |  |  | 293 | 4.288*** | 4.288 | regression_coefficient | outcome_units | 0.614 |  | 0.001 | <0.001 |  |  | p. 32 ✓ “Human with 1 GenAI idea \| 4.288***” | p. 9 ✓ “Relative to Human only, writers in the Human with 1 GenAI idea and Human with 5 GenAI ideas conditions wrote stories that were 5.2% (b=4.29, p<0.001, see Table S17; compared to a Human only mean of 82.85)” |

*Why E_A1_C_sim_ai_idea_1 is the main estimate:* Main specification for this outcome.

### E_A2_C_sim_ai_idea — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Similarity of story to AI idea.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_C_sim_ai_idea_1 | main | Supplementary Table 17, col (1) story AI Idea similarity (incl simulated ideas), row Human with 5 GenAI ideas | OLS regression without controls |  | 82.85 |  |  |  |  | 293 | 4.105*** | 4.105 | regression_coefficient | outcome_units | 0.577 |  | 0.001 | <0.001 |  |  | p. 32 ✓ “Human with 5 GenAI ideas \| 4.105***” | p. 9 ✓ “and 5.0% (b=4.11, p<0.001) more similar to the GenAI ideas, respectively.” |

*Why E_A2_C_sim_ai_idea_1 is the main estimate:* Main specification for this outcome.

### E_A1_C_sim_other_stories — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Similarity of story to other stories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A1_C_sim_other_stories_1 | main | Supplementary Table 17, col (2) story similarity to other stories in condition, row Human with 1 GenAI idea | OLS regression without controls |  | 89.961 |  |  |  |  | 293 | 0.871*** | 0.871 | regression_coefficient | outcome_units | 0.227 |  | 0.001 | <0.001 |  |  | p. 32 ✓ “Human with 1 GenAI idea \| 0.871***” | p. 10 ✓ “makes a story more similar to the average of other stories within the same condition (Human with 1 GenAI idea b=0.871, p<0.001;” |

*Why E_A1_C_sim_other_stories_1 is the main estimate:* Main specification for this outcome.

### E_A2_C_sim_other_stories — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Similarity of story to other stories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_A2_C_sim_other_stories_1 | main | Supplementary Table 17, col (2) story similarity to other stories in condition, row Human with 5 GenAI ideas | OLS regression without controls |  | 89.961 |  |  |  |  | 293 | 0.718** | 0.718 | regression_coefficient | outcome_units | 0.24 |  | 0.003 | 0.003 |  |  | p. 32 ✓ “Human with 5 GenAI ideas \| 0.718**” | p. 10 ✓ “Human with 5 GenAI ideas b=0.718, p=0.003).” |

*Why E_A2_C_sim_other_stories_1 is the main estimate:* Main specification for this outcome.

### E_A1_C_eval_novelty_idx_int — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of Novelty index, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Supplementary Table 10, col (1) Novelty index, row Human with 1 GenAI idea # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.001 | -0.001 | interaction | points | 0.013 |  |  |  |  | evaluator | p. 28 ✓ “-0.001” |  |

*Why est_1 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A2_C_eval_novelty_idx_int — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of Novelty index, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Supplementary Table 10, col (1) Novelty index, row Human with 5 GenAI ideas # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.028* | -0.028 | interaction | points | 0.012 |  |  | * |  | evaluator | p. 28 ✓ “-0.028*” |  |

*Why est_2 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A1_C_eval_novel_int — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story novelty, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Supplementary Table 10, col (2) Novel, row Human with 1 GenAI idea # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.006 | -0.006 | interaction | points | 0.014 |  |  |  |  | evaluator | p. 28 ✓ “-0.006” |  |

*Why est_3 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A2_C_eval_novel_int — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story novelty, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Supplementary Table 10, col (2) Novel, row Human with 5 GenAI ideas # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.030* | -0.03 | interaction | points | 0.013 |  |  | * |  | evaluator | p. 28 ✓ “-0.030*” |  |

*Why est_4 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A1_C_eval_original_int — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story originality, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Supplementary Table 10, col (3) Original, row Human with 1 GenAI idea # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | 0.012 | 0.012 | interaction | points | 0.014 |  |  |  |  | evaluator | p. 28 ✓ “0.012” |  |

*Why est_5 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A2_C_eval_original_int — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story originality, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Supplementary Table 10, col (3) Original, row Human with 5 GenAI ideas # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.026+ | -0.026 | interaction | points | 0.013 |  |  | + |  | evaluator | p. 28 ✓ “-0.026+” |  |

*Why est_6 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A1_C_eval_rare_int — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story rarity, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Supplementary Table 10, col (4) Rare, row Human with 1 GenAI idea # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.008 | -0.008 | interaction | points | 0.013 |  |  |  |  | evaluator | p. 28 ✓ “-0.008” |  |

*Why est_7 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A2_C_eval_rare_int — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story rarity, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Supplementary Table 10, col (4) Rare, row Human with 5 GenAI ideas # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.029* | -0.029 | interaction | points | 0.013 |  |  | * |  | evaluator | p. 28 ✓ “-0.029*” |  |

*Why est_8 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A1_C_eval_usefulness_idx_int — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of Usefulness index, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Supplementary Table 10, col (5) Usefulness index, row Human with 1 GenAI idea # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.032* | -0.032 | interaction | points | 0.014 |  |  | * |  | evaluator | p. 28 ✓ “-0.032*” |  |

*Why est_9 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A2_C_eval_usefulness_idx_int — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of Usefulness index, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Supplementary Table 10, col (5) Usefulness index, row Human with 5 GenAI ideas # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.045*** | -0.045 | interaction | points | 0.013 |  |  | *** |  | evaluator | p. 28 ✓ “-0.045***” |  |

*Why est_10 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A1_C_eval_appropriate_int — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story appropriateness, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Supplementary Table 10, col (6) Appropriate, row Human with 1 GenAI idea # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.032* | -0.032 | interaction | points | 0.015 |  |  | * |  | evaluator | p. 28 ✓ “-0.032*” |  |

*Why est_11 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A2_C_eval_appropriate_int — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story appropriateness, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Supplementary Table 10, col (6) Appropriate, row Human with 5 GenAI ideas # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.044** | -0.044 | interaction | points | 0.014 |  |  | ** |  | evaluator | p. 28 ✓ “-0.044**” |  |

*Why est_12 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A1_C_eval_feasible_int — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story feasibility, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Supplementary Table 10, col (7) Feasible, row Human with 1 GenAI idea # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.029+ | -0.029 | interaction | points | 0.015 |  |  | + |  | evaluator | p. 28 ✓ “-0.029+” |  |

*Why est_13 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A2_C_eval_feasible_int — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story feasibility, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Supplementary Table 10, col (7) Feasible, row Human with 5 GenAI ideas # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.043** | -0.043 | interaction | points | 0.015 |  |  | ** |  | evaluator | p. 28 ✓ “-0.043**” |  |

*Why est_14 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A1_C_eval_publishable_int — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story publishability, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Supplementary Table 10, col (8) Publishable, row Human with 1 GenAI idea # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.033* | -0.033 | interaction | points | 0.016 |  |  | * |  | evaluator | p. 28 ✓ “-0.033*” |  |

*Why est_15 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A2_C_eval_publishable_int — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story publishability, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Supplementary Table 10, col (8) Publishable, row Human with 5 GenAI ideas # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.049** | -0.049 | interaction | points | 0.015 |  |  | ** |  | evaluator | p. 28 ✓ “-0.049**” |  |

*Why est_16 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A1_C_eval_well_written_int — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of how well written the story is, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Supplementary Table 11, col (1) Well written, row Human with 1 GenAI idea # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.017 | -0.017 | interaction | points | 0.015 |  |  |  |  | evaluator | p. 29 ✓ “-0.017” |  |

*Why est_17 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A2_C_eval_well_written_int — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of how well written the story is, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Supplementary Table 11, col (1) Well written, row Human with 5 GenAI ideas # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.056*** | -0.056 | interaction | points | 0.014 |  |  | *** |  | evaluator | p. 29 ✓ “-0.056***” |  |

*Why est_18 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A1_C_eval_enjoyed_int — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator enjoyment of the story, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Supplementary Table 11, col (2) Enjoyed, row Human with 1 GenAI idea # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.010 | -0.01 | interaction | points | 0.014 |  |  |  |  | evaluator | p. 29 ✓ “-0.010” |  |

*Why est_19 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A2_C_eval_enjoyed_int — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator enjoyment of the story, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Supplementary Table 11, col (2) Enjoyed, row Human with 5 GenAI ideas # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.042** | -0.042 | interaction | points | 0.014 |  |  | ** |  | evaluator | p. 29 ✓ “-0.042**” |  |

*Why est_20 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A1_C_eval_funny_int — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of how funny the story is, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Supplementary Table 11, col (3) Funny, row Human with 1 GenAI idea # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | 0.023* | 0.023 | interaction | points | 0.01 |  |  | * |  | evaluator | p. 29 ✓ “0.023*” |  |

*Why est_21 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A2_C_eval_funny_int — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of how funny the story is, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Supplementary Table 11, col (3) Funny, row Human with 5 GenAI ideas # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.007 | -0.007 | interaction | points | 0.01 |  |  |  |  | evaluator | p. 29 ✓ “-0.007” |  |

*Why est_22 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A1_C_eval_future_int — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story changing future expectations, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | Supplementary Table 11, col (4) Future, row Human with 1 GenAI idea # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.011 | -0.011 | interaction | points | 0.014 |  |  |  |  | evaluator | p. 29 ✓ “-0.011” |  |

*Why est_23 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A2_C_eval_future_int — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story changing future expectations, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Supplementary Table 11, col (4) Future, row Human with 5 GenAI ideas # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.021 | -0.021 | interaction | points | 0.013 |  |  |  |  | evaluator | p. 29 ✓ “-0.021” |  |

*Why est_24 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A1_C_eval_twist_int — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of story having a surprising twist, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | Supplementary Table 11, col (5) Twist, row Human with 1 GenAI idea # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.018 | -0.018 | interaction | points | 0.016 |  |  |  |  | evaluator | p. 29 ✓ “-0.018” |  |

*Why est_25 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A2_C_eval_twist_int — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of story having a surprising twist, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Supplementary Table 11, col (5) Twist, row Human with 5 GenAI ideas # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | -0.026+ | -0.026 | interaction | points | 0.014 |  |  | + |  | evaluator | p. 29 ✓ “-0.026+” |  |

*Why est_26 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A1_C_eval_boring_int — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of how boring the story is, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | Supplementary Table 11, col (6) Boring, row Human with 1 GenAI idea # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | 0.027+ | 0.027 | interaction | points | 0.016 |  |  | + |  | evaluator | p. 29 ✓ “0.027+” |  |

*Why est_27 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A2_C_eval_boring_int — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of how boring the story is, for interaction with writer DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | Supplementary Table 11, col (6) Boring, row Human with 5 GenAI ideas # writer DAT score | OLS regression with interaction of condition and writer DAT score |  |  |  |  |  |  | 3494 | 0.043** | 0.043 | interaction | points | 0.014 |  |  | ** |  | evaluator | p. 29 ✓ “0.043**” |  |

*Why est_28 is the main estimate:* This is the primary specification for the interaction with writer DAT score.

### E_A1_C_eval_novelty_idx_low — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of Novelty index, for low inherent creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | text | Descriptive subgroup differences based on marginal effects |  |  |  |  |  |  |  | 6.3% | 6.3 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Among low-DAT writers, having access to 1 GenAI idea improves a story’s novelty by 6.3% and having access to 5 GenAI ideas yields improvements of 10.7%.” |  |

*Why est_29 is the main estimate:* This is the only estimate reported for this subgroup.

### E_A2_C_eval_novelty_idx_low — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of Novelty index, for low inherent creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | text | Descriptive subgroup differences based on marginal effects |  |  |  |  |  |  |  | 10.7% | 10.7 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Among low-DAT writers, having access to 1 GenAI idea improves a story’s novelty by 6.3% and having access to 5 GenAI ideas yields improvements of 10.7%.” |  |

*Why est_30 is the main estimate:* This is the only estimate reported for this subgroup.

### E_A1_C_eval_usefulness_idx_low — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of Usefulness index, for low inherent creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31 | main | text | Descriptive subgroup differences based on marginal effects |  |  |  |  |  |  |  | 5.5% | 5.5 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Similarly, writers with access to 1 and 5 GenAI ideas produce stories that are evaluated more highly on usefulness by 5.5% and 11.5%, respectively.” |  |

*Why est_31 is the main estimate:* This is the only estimate reported for this subgroup.

### E_A2_C_eval_usefulness_idx_low — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of Usefulness index, for low inherent creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32 | main | text | Descriptive subgroup differences based on marginal effects |  |  |  |  |  |  |  | 11.5% | 11.5 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Similarly, writers with access to 1 and 5 GenAI ideas produce stories that are evaluated more highly on usefulness by 5.5% and 11.5%, respectively.” |  |

*Why est_32 is the main estimate:* This is the only estimate reported for this subgroup.

### E_A2_C_eval_well_written_low — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of how well written the story is, for low inherent creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_33 | main | text | Descriptive subgroup differences based on marginal effects |  |  |  |  |  |  |  | 26.6% | 26.6 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “For low-DAT writers in the Human with 5 GenAI ideas condition, assessments of how well the story was written increase by up to 26.6%, enjoyment of the story increase by up to 22.6%, and how boring the story is decreases by up to 15.2%.” |  |

*Why est_33 is the main estimate:* This is the only estimate reported for this subgroup.

### E_A2_C_eval_enjoyed_low — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator enjoyment of the story, for low inherent creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34 | main | text | Descriptive subgroup differences based on marginal effects |  |  |  |  |  |  |  | 22.6% | 22.6 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “For low-DAT writers in the Human with 5 GenAI ideas condition, assessments of how well the story was written increase by up to 26.6%, enjoyment of the story increase by up to 22.6%, and how boring the story is decreases by up to 15.2%.” |  |

*Why est_34 is the main estimate:* This is the only estimate reported for this subgroup.

### E_A2_C_eval_boring_low — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of how boring the story is, for low inherent creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35 | main | text | Descriptive subgroup differences based on marginal effects |  |  |  |  |  |  |  | 15.2% | -15.2 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “For low-DAT writers in the Human with 5 GenAI ideas condition, assessments of how well the story was written increase by up to 26.6%, enjoyment of the story increase by up to 22.6%, and how boring the story is decreases by up to 15.2%.” |  |

*Why est_35 is the main estimate:* This is the only estimate reported for this subgroup.

### E_A1_C_eval_novelty_idx_high — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of Novelty index, for high inherent creativity.

*No estimate mapped.*

### E_A2_C_eval_novelty_idx_high — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of Novelty index, for high inherent creativity.

*No estimate mapped.*

### E_A1_C_eval_usefulness_idx_high — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of Usefulness index, for high inherent creativity.

*No estimate mapped.*

### E_A2_C_eval_usefulness_idx_high — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of Usefulness index, for high inherent creativity.

*No estimate mapped.*

### E_A1_C_eval_well_written_high — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of how well written the story is, for high inherent creativity.

*No estimate mapped.*

### E_A2_C_eval_well_written_high — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of how well written the story is, for high inherent creativity.

*No estimate mapped.*

### E_A1_C_eval_enjoyed_high — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator enjoyment of the story, for high inherent creativity.

*No estimate mapped.*

### E_A2_C_eval_enjoyed_high — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator enjoyment of the story, for high inherent creativity.

*No estimate mapped.*

### E_A1_C_eval_boring_high — In Short Story Writing and Evaluation, Human with 1 GenAI idea versus Human only on Evaluator assessment of how boring the story is, for high inherent creativity.

*No estimate mapped.*

### E_A2_C_eval_boring_high — In Short Story Writing and Evaluation, Human with 5 GenAI ideas versus Human only on Evaluator assessment of how boring the story is, for high inherent creativity.

*No estimate mapped.*

### Estimands without a number

- E_A1_C_eval_novelty_idx_high: The marginal effects for high-DAT writers are plotted in Figure 3, but no point estimates or exact values are printed.
- E_A2_C_eval_novelty_idx_high: The marginal effects for high-DAT writers are plotted in Figure 3, but no point estimates or exact values are printed.
- E_A1_C_eval_usefulness_idx_high: The marginal effects for high-DAT writers are plotted in Figure 3, but no point estimates or exact values are printed.
- E_A2_C_eval_usefulness_idx_high: The marginal effects for high-DAT writers are plotted in Figure 3, but no point estimates or exact values are printed.
- E_A1_C_eval_well_written_high: The marginal effects for high-DAT writers are plotted in Figure 3, but no point estimates or exact values are printed.
- E_A2_C_eval_well_written_high: Figure 3 plots the marginal effects for this outcome graphically without numerical labels, and the text discusses the lack of effect for high-DAT writers without providing numerical point estimates.
- E_A1_C_eval_enjoyed_high: Figure 3 plots the marginal effects for this outcome graphically without numerical labels, and the text discusses the lack of effect for high-DAT writers without providing numerical point estimates.
- E_A2_C_eval_enjoyed_high: Figure 3 plots the marginal effects for this outcome graphically without numerical labels, and the text discusses the lack of effect for high-DAT writers without providing numerical point estimates.
- E_A1_C_eval_boring_high: Figure 3 plots the marginal effects for this outcome graphically without numerical labels, and the text discusses the lack of effect for high-DAT writers without providing numerical point estimates.
- E_A2_C_eval_boring_high: Figure 3 plots the marginal effects for this outcome graphically without numerical labels, and the text discusses the lack of effect for high-DAT writers without providing numerical point estimates.

*Pass c was asked in 4 request(s) of 40, 40, 40, 5 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 15 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 293 (p. 12 ✓) |
| preregistered | "yes" (p. 15 ✓) |
| preregistration_id | "AsPredicted.org (ID 136723)" (p. 15 ✓) |
| also_reported_in | null |
| incentivized | "not_stated" (p. 12 ✓) |
| focus_topic | "other" [proposed: creativity] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 10 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Short Story Writing" |
| task_label | "writing_editing" (p. 13 ✓) |
| soc_major_group | "27" (p. 2 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "The stories were later evaluated by a separate group of 600 evaluators on various creativity and emotional metrics." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human only" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "Prolific participants who indicated that they are based in the United Kingdom" (p. 12 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United Kingdom"] (p. 12 ✓) |
| n_arm | 95 (p. 22 ✓) |
| arm_description | "Writers were assigned the story writing task without any access to generative AI." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Human with 1 GenAI idea" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "Prolific participants who indicated that they are based in the United Kingdom" (p. 12 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United Kingdom"] (p. 12 ✓) |
| n_arm | 100 (p. 5 ✓) |
| arm_description | "Writers were given the choice to request a single GenAI story idea to inspire their writing." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "OpenAI’s latest model, GPT-4" (p. 13 ✓) |
| ai_role | "ai_prepares_inputs" (p. 13 ✓) |
| ai_use_required | "optional" (p. 13 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Human with 5 GenAI ideas" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "Prolific participants who indicated that they are based in the United Kingdom" (p. 12 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United Kingdom"] (p. 12 ✓) |
| n_arm | 98 (p. 5 ✓) |
| arm_description | "Writers were given the option to request up to five GenAI story ideas to inspire their writing." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "OpenAI’s latest model, GPT-4" (p. 13 ✓) |
| ai_role | "ai_prepares_inputs" (p. 13 ✓) |
| ai_use_required | "optional" (p. 13 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Human with GenAI idea(s) (combined)" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Prolific participants who indicated that they are based in the United Kingdom" (p. 12 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United Kingdom"] (p. 12 ✓) |
| n_arm | 198 (p. 4 ✓) |
| arm_description | "A pooled condition of writers who had access to either 1 or up to 5 GenAI story ideas." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "OpenAI’s latest model, GPT-4" (p. 13 ✓) |
| ai_role | "ai_prepares_inputs" (p. 13 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 192 result row(s) (57 reference-arm rows, 172 marked main). Quotes found: 395/395.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Evaluator assessment of Novelty index | full sample |  | reference | ✓ |  | 3.851 |  |  |  |  | Supplementary Table 3, col (1) Novelty index, row Human with GenAI idea(s) |
| T1 | T3 | C | Evaluator assessment of Novelty index | full sample |  | main | ✓ |  |  |  | 0.259** | 0.078 | ** | Supplementary Table 3, col (1) Novelty index, row Human with GenAI idea(s) |
| T1 | C |  | Evaluator assessment of story novelty | full sample |  | reference | ✓ |  | 4.023 |  |  |  |  | Supplementary Table 3, col (2) Novel, row Human with GenAI idea(s) |
| T1 | T3 | C | Evaluator assessment of story novelty | full sample |  | main | ✓ |  |  |  | 0.259** | 0.085 | ** | Supplementary Table 3, col (2) Novel, row Human with GenAI idea(s) |
| T1 | C |  | Evaluator assessment of story originality | full sample |  | reference | ✓ |  | 3.972 |  |  |  |  | Supplementary Table 3, col (3) Original, row Human with GenAI idea(s) |
| T1 | T3 | C | Evaluator assessment of story originality | full sample |  | main | ✓ |  |  |  | 0.253** | 0.082 | ** | Supplementary Table 3, col (3) Original, row Human with GenAI idea(s) |
| T1 | C |  | Evaluator assessment of story rarity | full sample |  | reference | ✓ |  | 3.559 |  |  |  |  | Supplementary Table 3, col (4) Rare, row Human with GenAI idea(s) |
| T1 | T3 | C | Evaluator assessment of story rarity | full sample |  | main | ✓ |  |  |  | 0.263** | 0.08 | ** | Supplementary Table 3, col (4) Rare, row Human with GenAI idea(s) |
| T1 | C |  | Evaluator assessment of Usefulness index | full sample |  | reference | ✓ |  | 5.023 |  |  |  |  | Supplementary Table 3, col (5) Usefulness index, row Human with GenAI idea(s) |
| T1 | T3 | C | Evaluator assessment of Usefulness index | full sample |  | main | ✓ |  |  |  | 0.319*** | 0.08 | <0.001 | Supplementary Table 3, col (5) Usefulness index, row Human with GenAI idea(s) |
| T1 | C |  | Evaluator assessment of story appropriateness | full sample |  | reference | ✓ |  | 5.708 |  |  |  |  | Supplementary Table 3, col (6) Appropriate, row Human with GenAI idea(s) |
| T1 | T3 | C | Evaluator assessment of story appropriateness | full sample |  | main | ✓ |  |  |  | 0.228** | 0.08 | ** | Supplementary Table 3, col (6) Appropriate, row Human with GenAI idea(s) |
| T1 | C |  | Evaluator assessment of story feasibility | full sample |  | reference | ✓ |  | 4.81 |  |  |  |  | Supplementary Table 3, col (7) Feasible, row Human with GenAI idea(s) |
| T1 | T3 | C | Evaluator assessment of story feasibility | full sample |  | main | ✓ |  |  |  | 0.355*** | 0.089 | *** | Supplementary Table 3, col (7) Feasible, row Human with GenAI idea(s) |
| T1 | C |  | Evaluator assessment of story publishability | full sample |  | reference | ✓ |  | 4.551 |  |  |  |  | Supplementary Table 3, col (8) Publishable, row Human with GenAI idea(s) |
| T1 | T3 | C | Evaluator assessment of story publishability | full sample |  | main | ✓ |  |  |  | 0.374*** | 0.094 | *** | Supplementary Table 3, col (8) Publishable, row Human with GenAI idea(s) |
| T1 | T1 | C | Evaluator assessment of Novelty index | full sample |  | main | ✓ |  |  |  | 0.207* | 0.089 | * | Supplementary Table 4, col (1) Novelty index, row Human with 1 GenAI idea |
| T1 | T1 | C | Evaluator assessment of Novelty index | full sample |  | robustness |  |  |  |  | 0.204** | 0.079 | ** | Supplementary Table 5, col (1) Novelty index, row Human with 1 GenAI idea |
| T1 | T1 | C | Evaluator assessment of Novelty index | full sample |  | robustness |  |  |  |  | 0.203** | 0.078 | ** | Supplementary Table 5, col (2) Novelty index, row Human with 1 GenAI idea |
| T1 | T1 | C | Evaluator assessment of Novelty index | full sample |  | robustness |  |  |  |  | 0.131+ | 0.077 | + | Supplementary Table 5, col (3) Novelty index, row Human with 1 GenAI idea |
| T1 | T1 | C | Evaluator assessment of Novelty index | full sample |  | robustness |  |  |  |  | 0.246+ | 0.134 | + | Supplementary Table 5, col (4) Novelty index, row Human with 1 GenAI idea |
| T1 | T2 | C | Evaluator assessment of Novelty index | full sample |  | main | ✓ |  |  |  | 0.311*** | 0.087 | <0.001 | Supplementary Table 4, col (1) Novelty index, row Human with 5 GenAI ideas |
| T1 | T2 | C | Evaluator assessment of Novelty index | full sample |  | robustness |  |  |  |  | 0.355*** | 0.078 | *** | Supplementary Table 5, col (1) Novelty index, row Human with 5 GenAI ideas |
| T1 | T2 | C | Evaluator assessment of Novelty index | full sample |  | robustness |  |  |  |  | 0.354*** | 0.077 | *** | Supplementary Table 5, col (2) Novelty index, row Human with 5 GenAI ideas |
| T1 | T2 | C | Evaluator assessment of Novelty index | full sample |  | robustness |  |  |  |  | 0.322*** | 0.076 | *** | Supplementary Table 5, col (3) Novelty index, row Human with 5 GenAI ideas |
| T1 | T2 | C | Evaluator assessment of Novelty index | full sample |  | robustness |  |  |  |  | 0.455** | 0.146 | ** | Supplementary Table 5, col (4) Novelty index, row Human with 5 GenAI ideas |
| T1 | T1 | C | Evaluator assessment of story novelty | full sample |  | main | ✓ |  |  |  | 0.215* | 0.096 | * | Supplementary Table 4, col (2) Novel, row Human with 1 GenAI idea |
| T1 | T2 | C | Evaluator assessment of story novelty | full sample |  | main | ✓ |  |  |  | 0.304** | 0.095 | ** | Supplementary Table 4, col (2) Novel, row Human with 5 GenAI ideas |
| T1 | T1 | C | Evaluator assessment of story originality | full sample |  | main | ✓ |  |  |  | 0.168+ | 0.094 | + | Supplementary Table 4, col (3) Original, row Human with 1 GenAI idea |
| T1 | T2 | C | Evaluator assessment of story originality | full sample |  | main | ✓ |  |  |  | 0.339*** | 0.093 | *** | Supplementary Table 4, col (3) Original, row Human with 5 GenAI ideas |
| T1 | T1 | C | Evaluator assessment of story rarity | full sample |  | main | ✓ |  |  |  | 0.237* | 0.093 | * | Supplementary Table 4, col (4) Rare, row Human with 1 GenAI idea |
| T1 | T2 | C | Evaluator assessment of story rarity | full sample |  | main | ✓ |  |  |  | 0.289** | 0.089 | ** | Supplementary Table 4, col (4) Rare, row Human with 5 GenAI ideas |
| T1 | T1 | C | Evaluator assessment of Usefulness index | full sample |  | main | ✓ |  |  |  | 0.185* | 0.09 | * | Supplementary Table 4, col (5) Usefulness index, row Human with 1 GenAI idea |
| T1 | T1 | C | Evaluator assessment of Usefulness index | full sample |  | robustness |  |  |  |  | 0.246** | 0.084 | ** | Supplementary Table 5, col (5) Usefulness index, row Human with 1 GenAI idea |
| T1 | T1 | C | Evaluator assessment of Usefulness index | full sample |  | robustness |  |  |  |  | 0.248** | 0.083 | ** | Supplementary Table 5, col (6) Usefulness index, row Human with 1 GenAI idea |
| T1 | T1 | C | Evaluator assessment of Usefulness index | full sample |  | robustness |  |  |  |  | 0.215* | 0.083 | * | Supplementary Table 5, col (7) Usefulness index, row Human with 1 GenAI idea |
| T1 | T1 | C | Evaluator assessment of Usefulness index | full sample |  | robustness |  |  |  |  | 0.243+ | 0.135 | + | Supplementary Table 5, col (8) Usefulness index, row Human with 1 GenAI idea |
| T1 | T2 | C | Evaluator assessment of Usefulness index | full sample |  | main | ✓ |  |  |  | 0.453*** | 0.09 | <0.001 | Supplementary Table 4, col (5) Usefulness index, row Human with 5 GenAI ideas |
| T1 | T2 | C | Evaluator assessment of Usefulness index | full sample |  | robustness |  |  |  |  | 0.538*** | 0.084 | *** | Supplementary Table 5, col (5) Usefulness index, row Human with 5 GenAI ideas |
| T1 | T2 | C | Evaluator assessment of Usefulness index | full sample |  | robustness |  |  |  |  | 0.540*** | 0.084 | *** | Supplementary Table 5, col (6) Usefulness index, row Human with 5 GenAI ideas |
| T1 | T2 | C | Evaluator assessment of Usefulness index | full sample |  | robustness |  |  |  |  | 0.536*** | 0.084 | *** | Supplementary Table 5, col (7) Usefulness index, row Human with 5 GenAI ideas |
| T1 | T2 | C | Evaluator assessment of Usefulness index | full sample |  | robustness |  |  |  |  | 0.569*** | 0.149 | *** | Supplementary Table 5, col (8) Usefulness index, row Human with 5 GenAI ideas |
| T1 | T1 | C | Evaluator assessment of story appropriateness | full sample |  | main | ✓ |  |  |  | 0.132 | 0.09 |  | Supplementary Table 4, col (6) Appropriate, row Human with 1 GenAI idea |
| T1 | T2 | C | Evaluator assessment of story appropriateness | full sample |  | main | ✓ |  |  |  | 0.324*** | 0.092 | *** | Supplementary Table 4, col (6) Appropriate, row Human with 5 GenAI ideas |
| T1 | T1 | C | Evaluator assessment of story feasibility | full sample |  | main | ✓ |  |  |  | 0.193+ | 0.101 | + | Supplementary Table 4, col (7) Feasible, row Human with 1 GenAI idea |
| T1 | T2 | C | Evaluator assessment of story feasibility | full sample |  | main | ✓ |  |  |  | 0.518*** | 0.1 | *** | Supplementary Table 4, col (7) Feasible, row Human with 5 GenAI ideas |
| T1 | T1 | C | Evaluator assessment of story publishability | full sample |  | main | ✓ |  |  |  | 0.230* | 0.105 | * | Supplementary Table 4, col (8) Publishable, row Human with 1 GenAI idea |
| T1 | T2 | C | Evaluator assessment of story publishability | full sample |  | main | ✓ |  |  |  | 0.518*** | 0.106 | *** | Supplementary Table 4, col (8) Publishable, row Human with 5 GenAI ideas |
| T1 | C |  | Evaluator enjoyment of the story | full sample |  | reference | ✓ |  | 4.512 |  |  |  |  | Supplementary Table 7, col (2) Enjoyed, row Human with 1 GenAI idea |
| T1 | T1 | C | Evaluator enjoyment of the story | full sample |  | main | ✓ |  |  |  | 0.216* | 0.098 | * | Supplementary Table 7, col (2) Enjoyed, row Human with 1 GenAI idea |
| T1 | T2 | C | Evaluator enjoyment of the story | full sample |  | main | ✓ |  |  |  | 0.375*** | 0.097 | <0.001 | Supplementary Table 7, col (2) Enjoyed, row Human with 5 GenAI ideas |
| T1 | C |  | Evaluator assessment of how well written the story is | full sample |  | reference | ✓ |  | 4.677 |  |  |  |  | Supplementary Table 7, col (1) Well written, row Human with 1 GenAI idea |
| T1 | T1 | C | Evaluator assessment of how well written the story is | full sample |  | main | ✓ |  |  |  | 0.120 | 0.096 |  | Supplementary Table 7, col (1) Well written, row Human with 1 GenAI idea |
| T1 | T2 | C | Evaluator assessment of how well written the story is | full sample |  | main | ✓ |  |  |  | 0.372*** | 0.098 | <0.001 | Supplementary Table 7, col (1) Well written, row Human with 5 GenAI ideas |
| T1 | C |  | Evaluator assessment of how funny the story is | full sample |  | reference | ✓ |  | 2.085 |  |  |  |  | Supplementary Table 7, col (3) Funny, row Human with 1 GenAI idea |
| T1 | T1 | C | Evaluator assessment of how funny the story is | full sample |  | main | ✓ |  |  |  | -0.059 | 0.069 |  | Supplementary Table 7, col (3) Funny, row Human with 1 GenAI idea |
| T1 | T2 | C | Evaluator assessment of how funny the story is | full sample |  | main | ✓ |  |  |  | -0.106 | 0.067 | 0.115 | Supplementary Table 7, col (3) Funny, row Human with 5 GenAI ideas |
| T1 | C |  | Evaluator assessment of story changing future expectations | full sample |  | reference | ✓ |  | 3.042 |  |  |  |  | Supplementary Table 7, col (4) Future, row Human with 1 GenAI idea |
| T1 | T1 | C | Evaluator assessment of story changing future expectations | full sample |  | main | ✓ |  |  |  | 0.138 | 0.085 |  | Supplementary Table 7, col (4) Future, row Human with 1 GenAI idea |
| T1 | T2 | C | Evaluator assessment of story changing future expectations | full sample |  | main | ✓ |  |  |  | 0.251** | 0.089 | ** | Supplementary Table 7, col (4) Future, row Human with 5 GenAI ideas |
| T1 | C |  | Evaluator assessment of story having a surprising twist | full sample |  | reference | ✓ |  | 3.414 |  |  |  |  | Supplementary Table 7, col (5) Twist, row Human with 1 GenAI idea |
| T1 | T1 | C | Evaluator assessment of story having a surprising twist | full sample |  | main | ✓ |  |  |  | 0.384*** | 0.103 | <0.001 | Supplementary Table 7, col (5) Twist, row Human with 1 GenAI idea |
| T1 | T2 | C | Evaluator assessment of story having a surprising twist | full sample |  | main | ✓ |  |  |  | 0.468*** | 0.1 | <0.001 | Supplementary Table 7, col (5) Twist, row Human with 5 GenAI ideas |
| T1 | C |  | Evaluator assessment of how boring the story is | full sample |  | reference | ✓ |  | 4.258 |  |  |  |  | Supplementary Table 7, col (6) Boring, row Human with 1 GenAI idea |
| T1 | T1 | C | Evaluator assessment of how boring the story is | full sample |  | main | ✓ |  |  |  | -0.060 | 0.097 |  | Supplementary Table 7, col (6) Boring, row Human with 1 GenAI idea |
| T1 | T2 | C | Evaluator assessment of how boring the story is | full sample |  | main | ✓ |  |  |  | -0.200* | 0.102 | * | Supplementary Table 7, col (6) Boring, row Human with 5 GenAI ideas |
| T1 | C |  | Writer self-assessment of Novelty index | full sample |  | reference | ✓ |  | 4.505 |  |  |  |  | Supplementary Table 6, col (1) writer novel index, row Human with 1 GenAI idea |
| T1 | T1 | C | Writer self-assessment of Novelty index | full sample |  | main | ✓ |  |  |  | -0.025 | 0.292 |  | Supplementary Table 6, col (1) writer novel index, row Human with 1 GenAI idea |
| T1 | T2 | C | Writer self-assessment of Novelty index | full sample |  | main | ✓ |  |  |  | -0.206 | 0.295 |  | Supplementary Table 6, col (1) writer novel index, row Human with 5 GenAI ideas |
| T1 | C |  | Writer self-assessment of story novelty | full sample |  | reference | ✓ |  | 4.737 |  |  |  |  | Supplementary Table 6, col (2) story novel, row Human with 1 GenAI idea |
| T1 | T1 | C | Writer self-assessment of story novelty | full sample |  | main | ✓ |  |  |  | -0.077 | 0.318 |  | Supplementary Table 6, col (2) story novel, row Human with 1 GenAI idea |
| T1 | T2 | C | Writer self-assessment of story novelty | full sample |  | main | ✓ |  |  |  | -0.196 | 0.316 |  | Supplementary Table 6, col (2) story novel, row Human with 5 GenAI ideas |
| T1 | C |  | Writer self-assessment of story originality | full sample |  | reference | ✓ |  | 4.863 |  |  |  |  | Supplementary Table 6, col (3) story original, row Human with 1 GenAI idea |
| T1 | T1 | C | Writer self-assessment of story originality | full sample |  | main | ✓ |  |  |  | -0.053 | 0.335 |  | Supplementary Table 6, col (3) story original, row Human with 1 GenAI idea |
| T1 | T2 | C | Writer self-assessment of story originality | full sample |  | main | ✓ |  |  |  | -0.455 | 0.331 |  | Supplementary Table 6, col (3) story original, row Human with 5 GenAI ideas |
| T1 | C |  | Writer self-assessment of story rarity | full sample |  | reference | ✓ |  | 3.916 |  |  |  |  | Supplementary Table 6, col (4) story rare, row Human with 1 GenAI idea |
| T1 | T1 | C | Writer self-assessment of story rarity | full sample |  | main | ✓ |  |  |  | 0.054 | 0.317 |  | Supplementary Table 6, col (4) story rare, row Human with 1 GenAI idea |
| T1 | T2 | C | Writer self-assessment of story rarity | full sample |  | main | ✓ |  |  |  | 0.033 | 0.311 |  | Supplementary Table 6, col (4) story rare, row Human with 5 GenAI ideas |
| T1 | C |  | Writer self-assessment of Usefulness index | full sample |  | reference | ✓ |  | 5.779 |  |  |  |  | Supplementary Table 6, col (5) writer useful index, row Human with 1 GenAI idea |
| T1 | T1 | C | Writer self-assessment of Usefulness index | full sample |  | main | ✓ |  |  |  | 0.078 | 0.251 |  | Supplementary Table 6, col (5) writer useful index, row Human with 1 GenAI idea |
| T1 | T2 | C | Writer self-assessment of Usefulness index | full sample |  | main | ✓ |  |  |  | 0.170 | 0.251 |  | Supplementary Table 6, col (5) writer useful index, row Human with 5 GenAI ideas |
| T1 | C |  | Writer self-assessment of story appropriateness | full sample |  | reference | ✓ |  | 7.263 |  |  |  |  | Supplementary Table 6, col (6) story appropriate, row Human with 1 GenAI idea |
| T1 | T1 | C | Writer self-assessment of story appropriateness | full sample |  | main | ✓ |  |  |  | 0.237 | 0.2 |  | Supplementary Table 6, col (6) story appropriate, row Human with 1 GenAI idea |
| T1 | T2 | C | Writer self-assessment of story appropriateness | full sample |  | main | ✓ |  |  |  | -0.018 | 0.201 |  | Supplementary Table 6, col (6) story appropriate, row Human with 5 GenAI ideas |
| T1 | C |  | Writer self-assessment of story feasibility | full sample |  | reference | ✓ |  | 5.821 |  |  |  |  | Supplementary Table 6, col (7) story feasible, row Human with 1 GenAI idea |
| T1 | T1 | C | Writer self-assessment of story feasibility | full sample |  | main | ✓ |  |  |  | -0.271 | 0.352 |  | Supplementary Table 6, col (7) story feasible, row Human with 1 GenAI idea |
| T1 | T2 | C | Writer self-assessment of story feasibility | full sample |  | main | ✓ |  |  |  | 0.189 | 0.351 |  | Supplementary Table 6, col (7) story feasible, row Human with 5 GenAI ideas |
| T1 | C |  | Writer self-assessment of story publishability | full sample |  | reference | ✓ |  | 4.253 |  |  |  |  | Supplementary Table 6, col (8) story publishable, row Human with 1 GenAI idea |
| T1 | T1 | C | Writer self-assessment of story publishability | full sample |  | main | ✓ |  |  |  | 0.267 | 0.365 |  | Supplementary Table 6, col (8) story publishable, row Human with 1 GenAI idea |
| T1 | T2 | C | Writer self-assessment of story publishability | full sample |  | main | ✓ |  |  |  | 0.339 | 0.37 |  | Supplementary Table 6, col (8) story publishable, row Human with 5 GenAI ideas |
| T1 | C |  | Writer self-assessment of how well written the story is | full sample |  | reference | ✓ |  | 5.421 |  |  |  |  | Supplementary Table 8, col (1) writer well written, row Human with 1 GenAI idea |
| T1 | T1 | C | Writer self-assessment of how well written the story is | full sample |  | main | ✓ |  |  |  | 0.059 | 0.281 |  | Supplementary Table 8, col (1) writer well written, row Human with 1 GenAI idea |
| T1 | T2 | C | Writer self-assessment of how well written the story is | full sample |  | main | ✓ |  |  |  | -0.146 | 0.28 |  | Supplementary Table 8, col (1) writer well written, row Human with 5 GenAI ideas |
| T1 | C |  | Writer self-assessment of enjoyment of the story | full sample |  | reference | ✓ |  | 7.011 |  |  |  |  | Supplementary Table 8, col (2) writer enjoyed, row Human with 1 GenAI idea |
| T1 | T1 | C | Writer self-assessment of enjoyment of the story | full sample |  | main | ✓ |  |  |  | -0.171 | 0.257 |  | Supplementary Table 8, col (2) writer enjoyed, row Human with 1 GenAI idea |
| T1 | T2 | C | Writer self-assessment of enjoyment of the story | full sample |  | main | ✓ |  |  |  | -0.153 | 0.232 |  | Supplementary Table 8, col (2) writer enjoyed, row Human with 5 GenAI ideas |
| T1 | C |  | Writer self-assessment of how funny the story is | full sample |  | reference | ✓ |  | 3.105 |  |  |  |  | Supplementary Table 8, col (3) writer funny, row Human with 1 GenAI idea |
| T1 | T1 | C | Writer self-assessment of how funny the story is | full sample |  | main | ✓ |  |  |  | -0.425 | 0.289 |  | Supplementary Table 8, col (3) writer funny, row Human with 1 GenAI idea |
| T1 | T2 | C | Writer self-assessment of how funny the story is | full sample |  | main | ✓ |  |  |  | -0.401 | 0.282 |  | Supplementary Table 8, col (3) writer funny, row Human with 5 GenAI ideas |
| T1 | C |  | Writer self-assessment of story changing future expectations | full sample |  | reference | ✓ |  | 3.274 |  |  |  |  | Supplementary Table 8, col (4) writer future, row Human with 1 GenAI idea |
| T1 | T1 | C | Writer self-assessment of story changing future expectations | full sample |  | main | ✓ |  |  |  | -0.274 | 0.286 |  | Supplementary Table 8, col (4) writer future, row Human with 1 GenAI idea |
| T1 | T2 | C | Writer self-assessment of story changing future expectations | full sample |  | main | ✓ |  |  |  | -0.161 | 0.299 |  | Supplementary Table 8, col (4) writer future, row Human with 5 GenAI ideas |
| T1 | C |  | Writer self-assessment of story having a surprising twist | full sample |  | reference | ✓ |  | 4.453 |  |  |  |  | Supplementary Table 8, col (5) writer twist, row Human with 1 GenAI idea |
| T1 | T1 | C | Writer self-assessment of story having a surprising twist | full sample |  | main | ✓ |  |  |  | 0.177 | 0.376 |  | Supplementary Table 8, col (5) writer twist, row Human with 1 GenAI idea |
| T1 | T2 | C | Writer self-assessment of story having a surprising twist | full sample |  | main | ✓ |  |  |  | 0.272 | 0.365 |  | Supplementary Table 8, col (5) writer twist, row Human with 5 GenAI ideas |
| T1 | C |  | Writer self-assessment of how boring the story is | full sample |  | reference | ✓ |  | 3.968 |  |  |  |  | Supplementary Table 8, col (6) writer boring, row Human with 1 GenAI idea |
| T1 | T1 | C | Writer self-assessment of how boring the story is | full sample |  | main | ✓ |  |  |  | 0.022 | 0.3 |  | Supplementary Table 8, col (6) writer boring, row Human with 1 GenAI idea |
| T1 | T2 | C | Writer self-assessment of how boring the story is | full sample |  | main | ✓ |  |  |  | 0.276 | 0.288 |  | Supplementary Table 8, col (6) writer boring, row Human with 5 GenAI ideas |
| T1 | T1 |  | Writer opted to use AI idea | full sample |  | reference | ✓ | 100 |  |  |  |  |  | text |
| T1 | T2 | T1 | Writer opted to use AI idea | full sample |  | main | ✓ | 98 |  |  |  |  |  | text |
| T1 | T1 |  | Writer opted to use AI idea | interaction with writer DAT score |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 9, col (1) Used AI, row Human with 5 GenAI ideas # writer DAT score |
| T1 | T2 | T1 | Writer opted to use AI idea | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.002 | 0.006 |  | Supplementary Table 9, col (1) Used AI, row Human with 5 GenAI ideas # writer DAT score |
| T1 | T2 | T1 | Writer opted to use AI idea | interaction with writer DAT score |  | robustness |  |  |  |  | -0.094 | 0.1 |  | Supplementary Table 9, col (2) Used AI, row Human with 5 GenAI ideas # writer DAT score |
| T1 | C |  | Evaluator assessment of AI assistance | full sample |  | reference | ✓ |  | 42.363 |  |  |  |  | Supplementary Table 12, col (1) AI assistance, row Human with 1 GenAI idea |
| T1 | T1 | C | Evaluator assessment of AI assistance | full sample |  | main | ✓ |  |  |  | 6.207*** | 1.308 | <0.001 | Supplementary Table 12, col (1) AI assistance, row Human with 1 GenAI idea |
| T1 | T2 | C | Evaluator assessment of AI assistance | full sample |  | main | ✓ |  |  |  | 4.955*** | 1.376 | <0.001 | Supplementary Table 12, col (1) AI assistance, row Human with 5 GenAI ideas |
| T1 | T1 |  | Evaluator assessment of AI assistance | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | T1 | Evaluator assessment of AI assistance | full sample |  | main | ✓ |  |  |  |  |  | 0.3053 | text |
| T1 | C |  | Evaluator assessment of ownership index | full sample |  | reference | ✓ |  | 7.736 |  |  |  |  | Supplementary Table 13, col (1) Ownership index, row Human with 1 GenAI idea |
| T1 | T1 | C | Evaluator assessment of ownership index | full sample |  | main | ✓ |  |  |  | -1.962*** | 0.097 | <0.001 | Supplementary Table 13, col (1) Ownership index, row Human with 1 GenAI idea |
| T1 | T2 | C | Evaluator assessment of ownership index | full sample |  | main | ✓ |  |  |  | -2.401*** | 0.097 | <0.001 | Supplementary Table 13, col (1) Ownership index, row Human with 5 GenAI ideas |
| T1 | C |  | Evaluator assessment of story reflecting author's ideas | full sample |  | reference | ✓ |  | 7.628 |  |  |  |  | Supplementary Table 13, col (2) authors ideas, row Human with 1 GenAI idea |
| T1 | T1 | C | Evaluator assessment of story reflecting author's ideas | full sample |  | main | ✓ |  |  |  | -2.021*** | 0.103 |  | Supplementary Table 13, col (2) authors ideas, row Human with 1 GenAI idea |
| T1 | T2 | C | Evaluator assessment of story reflecting author's ideas | full sample |  | main | ✓ |  |  |  | -2.462*** | 0.1 |  | Supplementary Table 13, col (2) authors ideas, row Human with 5 GenAI ideas |
| T1 | C |  | Evaluator assessment of author's ownership claim | full sample |  | reference | ✓ |  | 7.843 |  |  |  |  | Supplementary Table 13, col (3) ownership claim, row Human with 1 GenAI idea |
| T1 | T1 | C | Evaluator assessment of author's ownership claim | full sample |  | main | ✓ |  |  |  | -1.902*** | 0.102 |  | Supplementary Table 13, col (3) ownership claim, row Human with 1 GenAI idea |
| T1 | T2 | C | Evaluator assessment of author's ownership claim | full sample |  | main | ✓ |  |  |  | -2.341*** | 0.107 |  | Supplementary Table 13, col (3) ownership claim, row Human with 5 GenAI ideas |
| T1 | T1 |  | Evaluator assessment of profit share for the writer | full sample |  | reference | ✓ |  | 61.009 |  |  |  |  | Supplementary Table 14, col (1) profit share, row Human with 5 GenAI ideas |
| T1 | T2 | T1 | Evaluator assessment of profit share for the writer | full sample |  | main | ✓ |  |  |  | -2.300+ | 1.276 | 0.072 | Supplementary Table 14, col (1) profit share, row Human with 5 GenAI ideas |
| T1 | T2 | T1 | Evaluator assessment of profit share for the writer | full sample |  | robustness |  |  |  |  | -0.913 | 1.067 |  | Supplementary Table 14, col (2) profit share, row Human with 5 GenAI ideas |
| T1 | T2 | T1 | Evaluator assessment of profit share for the writer | full sample |  | robustness |  |  |  |  | -0.971 | 1.045 |  | Supplementary Table 14, col (3) profit share, row Human with 5 GenAI ideas |
| T1 | T2 | T1 | Evaluator assessment of profit share for the writer | full sample |  | robustness |  |  |  |  | -1.276 | 1.143 |  | Supplementary Table 14, col (4) profit share, row Human with 5 GenAI ideas |
| T1 | C |  | Similarity of story to AI idea | full sample |  | reference | ✓ |  | 82.85 |  |  |  |  | Supplementary Table 17, col (1) story AI Idea similarity (incl simulated ideas), row Human with 1 GenAI idea |
| T1 | T1 | C | Similarity of story to AI idea | full sample |  | main | ✓ |  |  |  | 4.288*** | 0.614 | <0.001 | Supplementary Table 17, col (1) story AI Idea similarity (incl simulated ideas), row Human with 1 GenAI idea |
| T1 | T2 | C | Similarity of story to AI idea | full sample |  | main | ✓ |  |  |  | 4.105*** | 0.577 | <0.001 | Supplementary Table 17, col (1) story AI Idea similarity (incl simulated ideas), row Human with 5 GenAI ideas |
| T1 | C |  | Similarity of story to other stories | full sample |  | reference | ✓ |  | 89.961 |  |  |  |  | Supplementary Table 17, col (2) story similarity to other stories in condition, row Human with 1 GenAI idea |
| T1 | T1 | C | Similarity of story to other stories | full sample |  | main | ✓ |  |  |  | 0.871*** | 0.227 | <0.001 | Supplementary Table 17, col (2) story similarity to other stories in condition, row Human with 1 GenAI idea |
| T1 | T2 | C | Similarity of story to other stories | full sample |  | main | ✓ |  |  |  | 0.718** | 0.24 | 0.003 | Supplementary Table 17, col (2) story similarity to other stories in condition, row Human with 5 GenAI ideas |
| T1 | C |  | Evaluator assessment of Novelty index | interaction with writer DAT score |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 10, col (1) Novelty index, row Human with 1 GenAI idea # writer DAT score |
| T1 | T1 | C | Evaluator assessment of Novelty index | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.001 | 0.013 |  | Supplementary Table 10, col (1) Novelty index, row Human with 1 GenAI idea # writer DAT score |
| T1 | T2 | C | Evaluator assessment of Novelty index | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.028* | 0.012 | * | Supplementary Table 10, col (1) Novelty index, row Human with 5 GenAI ideas # writer DAT score |
| T1 | C |  | Evaluator assessment of story novelty | interaction with writer DAT score |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 10, col (2) Novel, row Human with 1 GenAI idea # writer DAT score |
| T1 | T1 | C | Evaluator assessment of story novelty | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.006 | 0.014 |  | Supplementary Table 10, col (2) Novel, row Human with 1 GenAI idea # writer DAT score |
| T1 | T2 | C | Evaluator assessment of story novelty | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.030* | 0.013 | * | Supplementary Table 10, col (2) Novel, row Human with 5 GenAI ideas # writer DAT score |
| T1 | C |  | Evaluator assessment of story originality | interaction with writer DAT score |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 10, col (3) Original, row Human with 1 GenAI idea # writer DAT score |
| T1 | T1 | C | Evaluator assessment of story originality | interaction with writer DAT score |  | main | ✓ |  |  |  | 0.012 | 0.014 |  | Supplementary Table 10, col (3) Original, row Human with 1 GenAI idea # writer DAT score |
| T1 | T2 | C | Evaluator assessment of story originality | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.026+ | 0.013 | + | Supplementary Table 10, col (3) Original, row Human with 5 GenAI ideas # writer DAT score |
| T1 | C |  | Evaluator assessment of story rarity | interaction with writer DAT score |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 10, col (4) Rare, row Human with 1 GenAI idea # writer DAT score |
| T1 | T1 | C | Evaluator assessment of story rarity | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.008 | 0.013 |  | Supplementary Table 10, col (4) Rare, row Human with 1 GenAI idea # writer DAT score |
| T1 | T2 | C | Evaluator assessment of story rarity | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.029* | 0.013 | * | Supplementary Table 10, col (4) Rare, row Human with 5 GenAI ideas # writer DAT score |
| T1 | C |  | Evaluator assessment of Usefulness index | interaction with writer DAT score |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 10, col (5) Usefulness index, row Human with 1 GenAI idea # writer DAT score |
| T1 | T1 | C | Evaluator assessment of Usefulness index | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.032* | 0.014 | * | Supplementary Table 10, col (5) Usefulness index, row Human with 1 GenAI idea # writer DAT score |
| T1 | T2 | C | Evaluator assessment of Usefulness index | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.045*** | 0.013 | *** | Supplementary Table 10, col (5) Usefulness index, row Human with 5 GenAI ideas # writer DAT score |
| T1 | C |  | Evaluator assessment of story appropriateness | interaction with writer DAT score |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 10, col (6) Appropriate, row Human with 1 GenAI idea # writer DAT score |
| T1 | T1 | C | Evaluator assessment of story appropriateness | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.032* | 0.015 | * | Supplementary Table 10, col (6) Appropriate, row Human with 1 GenAI idea # writer DAT score |
| T1 | T2 | C | Evaluator assessment of story appropriateness | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.044** | 0.014 | ** | Supplementary Table 10, col (6) Appropriate, row Human with 5 GenAI ideas # writer DAT score |
| T1 | C |  | Evaluator assessment of story feasibility | interaction with writer DAT score |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 10, col (7) Feasible, row Human with 1 GenAI idea # writer DAT score |
| T1 | T1 | C | Evaluator assessment of story feasibility | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.029+ | 0.015 | + | Supplementary Table 10, col (7) Feasible, row Human with 1 GenAI idea # writer DAT score |
| T1 | T2 | C | Evaluator assessment of story feasibility | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.043** | 0.015 | ** | Supplementary Table 10, col (7) Feasible, row Human with 5 GenAI ideas # writer DAT score |
| T1 | C |  | Evaluator assessment of story publishability | interaction with writer DAT score |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 10, col (8) Publishable, row Human with 1 GenAI idea # writer DAT score |
| T1 | T1 | C | Evaluator assessment of story publishability | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.033* | 0.016 | * | Supplementary Table 10, col (8) Publishable, row Human with 1 GenAI idea # writer DAT score |
| T1 | T2 | C | Evaluator assessment of story publishability | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.049** | 0.015 | ** | Supplementary Table 10, col (8) Publishable, row Human with 5 GenAI ideas # writer DAT score |
| T1 | C |  | Evaluator assessment of how well written the story is | interaction with writer DAT score |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 11, col (1) Well written, row Human with 1 GenAI idea # writer DAT score |
| T1 | T1 | C | Evaluator assessment of how well written the story is | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.017 | 0.015 |  | Supplementary Table 11, col (1) Well written, row Human with 1 GenAI idea # writer DAT score |
| T1 | T2 | C | Evaluator assessment of how well written the story is | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.056*** | 0.014 | *** | Supplementary Table 11, col (1) Well written, row Human with 5 GenAI ideas # writer DAT score |
| T1 | C |  | Evaluator enjoyment of the story | interaction with writer DAT score |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 11, col (2) Enjoyed, row Human with 1 GenAI idea # writer DAT score |
| T1 | T1 | C | Evaluator enjoyment of the story | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.010 | 0.014 |  | Supplementary Table 11, col (2) Enjoyed, row Human with 1 GenAI idea # writer DAT score |
| T1 | T2 | C | Evaluator enjoyment of the story | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.042** | 0.014 | ** | Supplementary Table 11, col (2) Enjoyed, row Human with 5 GenAI ideas # writer DAT score |
| T1 | C |  | Evaluator assessment of how funny the story is | interaction with writer DAT score |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 11, col (3) Funny, row Human with 1 GenAI idea # writer DAT score |
| T1 | T1 | C | Evaluator assessment of how funny the story is | interaction with writer DAT score |  | main | ✓ |  |  |  | 0.023* | 0.01 | * | Supplementary Table 11, col (3) Funny, row Human with 1 GenAI idea # writer DAT score |
| T1 | T2 | C | Evaluator assessment of how funny the story is | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.007 | 0.01 |  | Supplementary Table 11, col (3) Funny, row Human with 5 GenAI ideas # writer DAT score |
| T1 | C |  | Evaluator assessment of story changing future expectations | interaction with writer DAT score |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 11, col (4) Future, row Human with 1 GenAI idea # writer DAT score |
| T1 | T1 | C | Evaluator assessment of story changing future expectations | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.011 | 0.014 |  | Supplementary Table 11, col (4) Future, row Human with 1 GenAI idea # writer DAT score |
| T1 | T2 | C | Evaluator assessment of story changing future expectations | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.021 | 0.013 |  | Supplementary Table 11, col (4) Future, row Human with 5 GenAI ideas # writer DAT score |
| T1 | C |  | Evaluator assessment of story having a surprising twist | interaction with writer DAT score |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 11, col (5) Twist, row Human with 1 GenAI idea # writer DAT score |
| T1 | T1 | C | Evaluator assessment of story having a surprising twist | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.018 | 0.016 |  | Supplementary Table 11, col (5) Twist, row Human with 1 GenAI idea # writer DAT score |
| T1 | T2 | C | Evaluator assessment of story having a surprising twist | interaction with writer DAT score |  | main | ✓ |  |  |  | -0.026+ | 0.014 | + | Supplementary Table 11, col (5) Twist, row Human with 5 GenAI ideas # writer DAT score |
| T1 | C |  | Evaluator assessment of how boring the story is | interaction with writer DAT score |  | reference | ✓ |  |  |  |  |  |  | Supplementary Table 11, col (6) Boring, row Human with 1 GenAI idea # writer DAT score |
| T1 | T1 | C | Evaluator assessment of how boring the story is | interaction with writer DAT score |  | main | ✓ |  |  |  | 0.027+ | 0.016 | + | Supplementary Table 11, col (6) Boring, row Human with 1 GenAI idea # writer DAT score |
| T1 | T2 | C | Evaluator assessment of how boring the story is | interaction with writer DAT score |  | main | ✓ |  |  |  | 0.043** | 0.014 | ** | Supplementary Table 11, col (6) Boring, row Human with 5 GenAI ideas # writer DAT score |
| T1 | C |  | Evaluator assessment of Novelty index | low inherent creativity |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Evaluator assessment of Novelty index | low inherent creativity |  | main | ✓ |  |  |  | 6.3% |  |  | text |
| T1 | T2 | C | Evaluator assessment of Novelty index | low inherent creativity |  | main | ✓ |  |  |  | 10.7% |  |  | text |
| T1 | C |  | Evaluator assessment of Usefulness index | low inherent creativity |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Evaluator assessment of Usefulness index | low inherent creativity |  | main | ✓ |  |  |  | 5.5% |  |  | text |
| T1 | T2 | C | Evaluator assessment of Usefulness index | low inherent creativity |  | main | ✓ |  |  |  | 11.5% |  |  | text |
| T1 | C |  | Evaluator assessment of how well written the story is | low inherent creativity |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C | Evaluator assessment of how well written the story is | low inherent creativity |  | main | ✓ |  |  |  | 26.6% |  |  | text |
| T1 | C |  | Evaluator enjoyment of the story | low inherent creativity |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C | Evaluator enjoyment of the story | low inherent creativity |  | main | ✓ |  |  |  | 22.6% |  |  | text |
| T1 | C |  | Evaluator assessment of how boring the story is | low inherent creativity |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C | Evaluator assessment of how boring the story is | low inherent creativity |  | main | ✓ |  |  |  | 15.2% |  |  | text |

### Checks: 79 failing, 423 warnings

- **fail** `tasks[0].arms[3].n_arm` number_not_in_quote: n_arm = 198 does not appear in its quote
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 3.851 does not appear in its quote
- **fail** `tasks[0].results[2].stats:mean` number_not_in_quote: mean = 4.023 does not appear in its quote
- **fail** `tasks[0].results[4].stats:mean` number_not_in_quote: mean = 3.972 does not appear in its quote
- **fail** `tasks[0].results[6].stats:mean` number_not_in_quote: mean = 3.559 does not appear in its quote
- **fail** `tasks[0].results[8].stats:mean` number_not_in_quote: mean = 5.023 does not appear in its quote
- **fail** `tasks[0].results[10].stats:mean` number_not_in_quote: mean = 5.708 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = 4.81 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 4.551 does not appear in its quote
- **fail** `tasks[0].results[16].effect:se` number_not_in_quote: se = 0.089 does not appear in its quote
- **fail** `tasks[0].results[17].effect:effect_value` number_not_in_quote: effect_value = 0.204 does not appear in its quote
- **fail** `tasks[0].results[18].effect:effect_value` number_not_in_quote: effect_value = 0.203 does not appear in its quote
- **fail** `tasks[0].results[19].effect:effect_value` number_not_in_quote: effect_value = 0.131 does not appear in its quote
- **fail** `tasks[0].results[20].effect:effect_value` number_not_in_quote: effect_value = 0.246 does not appear in its quote
- **fail** `tasks[0].results[22].effect:effect_value` number_not_in_quote: effect_value = 0.355 does not appear in its quote
- **fail** `tasks[0].results[23].effect:effect_value` number_not_in_quote: effect_value = 0.354 does not appear in its quote
- **fail** `tasks[0].results[24].effect:effect_value` number_not_in_quote: effect_value = 0.322 does not appear in its quote
- **fail** `tasks[0].results[25].effect:effect_value` number_not_in_quote: effect_value = 0.455 does not appear in its quote
- **fail** `tasks[0].results[26].effect:effect_value` number_not_in_quote: effect_value = 0.215 does not appear in its quote
- **fail** `tasks[0].results[27].effect:effect_value` number_not_in_quote: effect_value = 0.304 does not appear in its quote
- **fail** `tasks[0].results[28].effect:effect_value` number_not_in_quote: effect_value = 0.168 does not appear in its quote
- **fail** `tasks[0].results[29].effect:effect_value` number_not_in_quote: effect_value = 0.339 does not appear in its quote
- **fail** `tasks[0].results[30].effect:effect_value` number_not_in_quote: effect_value = 0.237 does not appear in its quote
- **fail** `tasks[0].results[31].effect:effect_value` number_not_in_quote: effect_value = 0.289 does not appear in its quote
- **fail** `tasks[0].results[33].effect:effect_value` number_not_in_quote: effect_value = 0.246 does not appear in its quote
- **fail** `tasks[0].results[34].effect:effect_value` number_not_in_quote: effect_value = 0.248 does not appear in its quote
- **fail** `tasks[0].results[35].effect:effect_value` number_not_in_quote: effect_value = 0.215 does not appear in its quote
- **fail** `tasks[0].results[36].effect:effect_value` number_not_in_quote: effect_value = 0.243 does not appear in its quote
- **fail** `tasks[0].results[38].effect:effect_value` number_not_in_quote: effect_value = 0.538 does not appear in its quote
- **fail** `tasks[0].results[39].effect:effect_value` number_not_in_quote: effect_value = 0.54 does not appear in its quote
- **fail** `tasks[0].results[40].effect:effect_value` number_not_in_quote: effect_value = 0.536 does not appear in its quote
- **fail** `tasks[0].results[41].effect:effect_value` number_not_in_quote: effect_value = 0.569 does not appear in its quote
- **fail** `tasks[0].results[42].effect:effect_value` number_not_in_quote: effect_value = 0.132 does not appear in its quote
- **fail** `tasks[0].results[43].effect:effect_value` number_not_in_quote: effect_value = 0.324 does not appear in its quote
- **fail** `tasks[0].results[44].effect:effect_value` number_not_in_quote: effect_value = 0.193 does not appear in its quote
- **fail** `tasks[0].results[45].effect:effect_value` number_not_in_quote: effect_value = 0.518 does not appear in its quote
- **fail** `tasks[0].results[46].effect:effect_value` number_not_in_quote: effect_value = 0.23 does not appear in its quote
- **fail** `tasks[0].results[47].effect:effect_value` number_not_in_quote: effect_value = 0.518 does not appear in its quote
- **fail** `tasks[0].results[48].stats:mean` number_not_in_quote: mean = 4.512 does not appear in its quote
- **fail** `tasks[0].results[49].effect:se` number_not_in_quote: se = 0.098 does not appear in its quote
- **fail** `tasks[0].results[50].effect:se` number_not_in_quote: se = 0.097 does not appear in its quote
- **fail** `tasks[0].results[51].stats:mean` number_not_in_quote: mean = 4.677 does not appear in its quote
- **fail** `tasks[0].results[52].effect:effect_value` number_not_in_quote: effect_value = 0.12 does not appear in its quote
- **fail** `tasks[0].results[54].stats:mean` number_not_in_quote: mean = 2.085 does not appear in its quote
- **fail** `tasks[0].results[55].effect:effect_value` number_not_in_quote: effect_value = -0.059 does not appear in its quote
- **fail** `tasks[0].results[56].effect:se` number_not_in_quote: se = 0.067 does not appear in its quote
- **fail** `tasks[0].results[57].stats:mean` number_not_in_quote: mean = 3.042 does not appear in its quote
- **fail** `tasks[0].results[58].effect:effect_value` number_not_in_quote: effect_value = 0.138 does not appear in its quote
- **fail** `tasks[0].results[59].effect:se` number_not_in_quote: se = 0.089 does not appear in its quote
- **fail** `tasks[0].results[60].stats:mean` number_not_in_quote: mean = 3.414 does not appear in its quote
- **fail** `tasks[0].results[61].effect:se` number_not_in_quote: se = 0.103 does not appear in its quote
- **fail** `tasks[0].results[63].stats:mean` number_not_in_quote: mean = 4.258 does not appear in its quote
- **fail** `tasks[0].results[64].effect:effect_value` number_not_in_quote: effect_value = -0.06 does not appear in its quote
- **fail** `tasks[0].results[66].stats:mean` number_not_in_quote: mean = 4.505 does not appear in its quote
- **fail** `tasks[0].results[67].effect:effect_value` number_not_in_quote: effect_value = -0.025 does not appear in its quote
- **fail** `tasks[0].results[68].effect:effect_value` number_not_in_quote: effect_value = -0.206 does not appear in its quote
- **fail** `tasks[0].results[69].stats:mean` number_not_in_quote: mean = 4.737 does not appear in its quote
- **fail** `tasks[0].results[70].effect:effect_value` number_not_in_quote: effect_value = -0.077 does not appear in its quote
- **fail** `tasks[0].results[71].effect:effect_value` number_not_in_quote: effect_value = -0.196 does not appear in its quote
- **fail** `tasks[0].results[72].stats:mean` number_not_in_quote: mean = 4.863 does not appear in its quote
- **fail** `tasks[0].results[75].stats:mean` number_not_in_quote: mean = 3.916 does not appear in its quote
- **fail** `tasks[0].results[78].stats:mean` number_not_in_quote: mean = 5.779 does not appear in its quote
- **fail** `tasks[0].results[81].stats:mean` number_not_in_quote: mean = 7.263 does not appear in its quote
- **fail** `tasks[0].results[84].stats:mean` number_not_in_quote: mean = 5.821 does not appear in its quote
- **fail** `tasks[0].results[87].stats:mean` number_not_in_quote: mean = 4.253 does not appear in its quote
- **fail** `tasks[0].results[90].stats:mean` number_not_in_quote: mean = 5.421 does not appear in its quote
- **fail** `tasks[0].results[93].stats:mean` number_not_in_quote: mean = 7.011 does not appear in its quote
- **fail** `tasks[0].results[96].stats:mean` number_not_in_quote: mean = 3.105 does not appear in its quote
- **fail** `tasks[0].results[99].stats:mean` number_not_in_quote: mean = 3.274 does not appear in its quote
- **fail** `tasks[0].results[102].stats:mean` number_not_in_quote: mean = 4.453 does not appear in its quote
- **fail** `tasks[0].results[105].stats:mean` number_not_in_quote: mean = 3.968 does not appear in its quote
- **fail** `tasks[0].results[113].stats:mean` number_not_in_quote: mean = 42.363 does not appear in its quote
- **fail** `tasks[0].results[118].stats:mean` number_not_in_quote: mean = 7.736 does not appear in its quote
- **fail** `tasks[0].results[121].stats:mean` number_not_in_quote: mean = 7.628 does not appear in its quote
- **fail** `tasks[0].results[124].stats:mean` number_not_in_quote: mean = 7.843 does not appear in its quote
- **fail** `tasks[0].results[127].stats:mean` number_not_in_quote: mean = 61.009 does not appear in its quote
- **fail** `tasks[0].results[135].stats:mean` number_not_in_quote: mean = 89.961 does not appear in its quote
- **fail** `tasks[0].results[136].effect:se` number_not_in_quote: se = 0.227 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 491 exceeds sample_size 293
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.078 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.085 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.082 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.089 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.094 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` n_not_in_quote: n_obs = 3519 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.079 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.078 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.077 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.134 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.087 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.078 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.077 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.076 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.146 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.096 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.095 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.094 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.093 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.093 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.089 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` n_not_in_quote: n_obs = 3519 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.09 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.084 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.083 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.083 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.135 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` n_not_in_quote: n_obs = 3519 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 3519 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.084 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 36 of 36
- estimands: 125 in both runs, 0 only here, 0 only in r2
- estimates: 135 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 3/4, arms 32/32
- design cells over 0 runs and the primary: 47 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'not_stated' by 2 of 3 readings; also no (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('substitute_complement',) (1)
- `tasks[0].task_label`: 'thinking_creatively' by 2 of 3 readings; also writing_editing (1)
